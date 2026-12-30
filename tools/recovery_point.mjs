#!/usr/bin/env node
/**
 * recovery_point.mjs — Cross-version Recovery Point CLI (Plan A: current/ + SSOT version detection)
 * Parity with tools/recovery_point.py.
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, '..');

function detectVersion() {
  for (const [rel, key] of [
    ['settings/canon_bible.json', 'app_version'],
    ['data/manifest.json', 'version'],
  ]) {
    const p = path.join(ROOT, ...rel.split('/'));
    if (fs.existsSync(p)) {
      try {
        const obj = JSON.parse(fs.readFileSync(p, 'utf8'));
        if (obj[key]) {
          const v = String(obj[key]).trim();
          return v.startsWith('v') ? v : `v${v}`;
        }
      } catch {}
    }
  }
  return path.basename(ROOT);
}

const VERSION = detectVersion();
const RP_ROOT = path.resolve(ROOT, '..', 'Recovery_Points');
const RP_DIR = path.join(RP_ROOT, VERSION);
const INDEX_PATH = path.join(RP_DIR, 'index.json');
const README_PATH = path.join(RP_ROOT, 'README.md');

const EXCLUDE_DIRS = new Set(['_temp', 'node_modules', '.git', '__pycache__', '.pytest_cache']);
const EXCLUDE_EXTS = new Set(['.tmp', '.bak', '.orig', '.log', '.pyc', '.pyo', '.zip', '.gdoc']);
const EXCLUDE_NAMES = new Set(['desktop.ini', 'Thumbs.db', '.DS_Store']);
const DUP_RE = / \(\d+\)\.[^.]+$/;

function parseArgs(argv) {
  const cmd = argv[2] || 'list';
  const rest = argv.slice(3);
  const flags = {};
  const positional = [];
  for (let i = 0; i < rest.length; i++) {
    const a = rest[i];
    if (a.startsWith('--')) {
      const key = a.slice(2);
      if (i + 1 < rest.length && !rest[i + 1].startsWith('--')) {
        flags[key] = rest[++i];
      } else {
        flags[key] = true;
      }
    } else {
      positional.push(a);
    }
  }
  return { cmd, flags, positional };
}

function sha256File(filePath) {
  const h = crypto.createHash('sha256');
  h.update(fs.readFileSync(filePath));
  return h.digest('hex');
}

function shouldExclude(relPath, isDir, includeTemp) {
  const parts = relPath.split(/[\\/]/).filter(Boolean);
  const base = parts[parts.length - 1] || '';
  if (EXCLUDE_NAMES.has(base)) return true;
  if (DUP_RE.test(base)) return true;
  if (!includeTemp && parts.some((p) => EXCLUDE_DIRS.has(p))) return true;
  if (includeTemp && parts.some((p) => p === 'node_modules' || p === '.git')) return true;
  if (!isDir) {
    const ext = path.extname(base).toLowerCase();
    if (EXCLUDE_EXTS.has(ext)) return true;
  }
  return false;
}

function walkFiles(baseDir, includeTemp, prefix = '') {
  const out = [];
  const entries = fs.readdirSync(baseDir, { withFileTypes: true });
  for (const e of entries) {
    const rel = prefix ? `${prefix}/${e.name}` : e.name;
    const full = path.join(baseDir, e.name);
    if (e.isDirectory()) {
      if (shouldExclude(rel, true, includeTemp)) continue;
      out.push(...walkFiles(full, includeTemp, rel));
    } else if (e.isFile()) {
      if (shouldExclude(rel, false, includeTemp)) continue;
      out.push({ rel, full });
    }
  }
  return out;
}

function countNovelStats(rootDir = ROOT) {
  const chapRoot = path.join(rootDir, 'data', 'chapters');
  let chapterFiles = 0;
  let cjkChars = 0;
  if (!fs.existsSync(chapRoot)) return { chapterFiles, cjkChars };
  const stack = [chapRoot];
  while (stack.length) {
    const cur = stack.pop();
    for (const e of fs.readdirSync(cur, { withFileTypes: true })) {
      const p = path.join(cur, e.name);
      if (e.isDirectory()) stack.push(p);
      else if (e.isFile() && /\.json$/i.test(e.name) && !DUP_RE.test(e.name)) {
        chapterFiles++;
        const txt = fs.readFileSync(p, 'utf8');
        const m = txt.match(/[\u4e00-\u9fff]/g);
        if (m) cjkChars += m.length;
      }
    }
  }
  return { chapterFiles, cjkChars };
}

function loadIndex(rpDir = RP_DIR, version = VERSION) {
  const p = path.join(rpDir, 'index.json');
  if (!fs.existsSync(p)) {
    return { version, recoveryPoints: [] };
  }
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function saveIndex(idx, rpDir = RP_DIR) {
  fs.mkdirSync(rpDir, { recursive: true });
  fs.writeFileSync(path.join(rpDir, 'index.json'), JSON.stringify(idx, null, 2) + '\n', 'utf8');
}

function updateReadme() {
  fs.mkdirSync(RP_ROOT, { recursive: true });
  const lines = ['# Recovery Points Index', ''];
  const dirs = fs.readdirSync(RP_ROOT, { withFileTypes: true })
    .filter((d) => d.isDirectory() && fs.existsSync(path.join(RP_ROOT, d.name, 'index.json')))
    .map((d) => d.name)
    .sort()
    .reverse();
  for (const ver of dirs) {
    const idx = loadIndex(path.join(RP_ROOT, ver), ver);
    lines.push(`## ${idx.version || ver}`, '');
    lines.push('| ID | File | Tag | Note | SHA-256 | Chapters | CJK Chars | Created |');
    lines.push('| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |');
    for (const rp of idx.recoveryPoints || []) {
      const shortHash = rp.sha256 ? rp.sha256.slice(0, 12) + '…' : '-';
      lines.push(`| ${rp.id} | ${rp.file} | ${rp.tag || '-'} | ${rp.note || '-'} | \`${shortHash}\` | ${rp.chapterFiles ?? '-'} | ${rp.cjkChars ?? '-'} | ${rp.createdAt || '-'} |`);
    }
    lines.push('');
  }
  fs.writeFileSync(README_PATH, lines.join('\n'), 'utf8');
}

function zipDirectory(sourceDir, outZipPath, includeTemp) {
  const staging = fs.mkdtempSync(path.join(os.tmpdir(), 'ashen_rp_stage_'));
  fs.mkdirSync(path.dirname(outZipPath), { recursive: true });
  try {
    const files = walkFiles(sourceDir, includeTemp);
    for (const f of files) {
      const dest = path.join(staging, f.rel);
      fs.mkdirSync(path.dirname(dest), { recursive: true });
      fs.copyFileSync(f.full, dest);
    }
    if (fs.existsSync(outZipPath)) fs.unlinkSync(outZipPath);
    if (process.platform === 'win32') {
      const sEsc = staging.replace(/'/g, "''");
      const zEsc = outZipPath.replace(/'/g, "''");
      const psCmd = `Add-Type -AssemblyName System.IO.Compression.FileSystem; [System.IO.Compression.ZipFile]::CreateFromDirectory('${sEsc}', '${zEsc}', [System.IO.Compression.CompressionLevel]::Optimal, $false)`;
      execFileSync('powershell', ['-NoProfile', '-Command', psCmd], { stdio: 'pipe' });
    } else {
      execFileSync('zip', ['-r', '-q', outZipPath, '.'], { cwd: staging, stdio: 'pipe' });
    }
  } finally {
    fs.rmSync(staging, { recursive: true, force: true });
  }
}

function unzipToDirectory(zipPath, targetDir) {
  fs.mkdirSync(targetDir, { recursive: true });
  if (process.platform === 'win32') {
    const zEsc = zipPath.replace(/'/g, "''");
    const tEsc = targetDir.replace(/'/g, "''");
    const psCmd = `Add-Type -AssemblyName System.IO.Compression.FileSystem; [System.IO.Compression.ZipFile]::ExtractToDirectory('${zEsc}', '${tEsc}')`;
    execFileSync('powershell', ['-NoProfile', '-Command', psCmd], { stdio: 'pipe' });
  } else {
    execFileSync('unzip', ['-q', '-o', zipPath, '-d', targetDir], { stdio: 'pipe' });
  }
}

function nextId(idx) {
  const nums = idx.recoveryPoints
    .map((r) => /^RP(\d+)/i.exec(r.id))
    .filter(Boolean)
    .map((m) => parseInt(m[1], 10));
  const next = nums.length ? Math.max(...nums) + 1 : 1;
  return `RP${String(next).padStart(2, '0')}`;
}

function cmdCreate(flags) {
  const idx = loadIndex();
  const id = flags.id ? String(flags.id).toUpperCase() : nextId(idx);
  const dateStr = new Date().toISOString().slice(0, 10);
  const tag = String(flags.tag || 'Snapshot').replace(/[^A-Za-z0-9_-]/g, '_');
  const note = String(flags.note || '');
  const includeTemp = Boolean(flags['include-temp']);
  const fileName = `${id}_${dateStr}_${tag}.zip`;
  const outPath = path.join(RP_DIR, fileName);

  zipDirectory(ROOT, outPath, includeTemp);
  const hash = sha256File(outPath);
  const stats = countNovelStats(ROOT);

  const entry = {
    id,
    file: fileName,
    tag,
    note,
    sha256: hash,
    sizeBytes: fs.statSync(outPath).size,
    chapterFiles: stats.chapterFiles,
    cjkChars: stats.cjkChars,
    includeTemp,
    createdAt: new Date().toISOString(),
  };
  idx.recoveryPoints = idx.recoveryPoints.filter((r) => r.id.toUpperCase() !== id);
  idx.recoveryPoints.push(entry);
  idx.recoveryPoints.sort((a, b) => a.id.localeCompare(b.id));
  saveIndex(idx);
  updateReadme();
  console.log(JSON.stringify({ status: 'ok', version: VERSION, recoveryPoint: entry }, null, 2));
}

function cmdList() {
  const idx = loadIndex();
  console.log(JSON.stringify({ version: VERSION, rpDir: RP_DIR, recoveryPoints: idx.recoveryPoints }, null, 2));
}

function cmdVerify(positional) {
  const idx = loadIndex();
  const filterId = positional[0];
  const targets = filterId
    ? idx.recoveryPoints.filter((r) => r.id.toUpperCase() === filterId.toUpperCase())
    : idx.recoveryPoints;
  if (!targets.length) {
    console.error(`No recovery point found${filterId ? ` for ${filterId}` : ''} in ${VERSION}.`);
    process.exit(1);
  }
  let allOk = true;
  const results = [];
  for (const rp of targets) {
    const p = path.join(RP_DIR, rp.file);
    if (!fs.existsSync(p)) {
      allOk = false;
      results.push({ id: rp.id, file: rp.file, ok: false, reason: 'missing_file' });
      continue;
    }
    const actual = sha256File(p);
    const ok = actual === rp.sha256;
    if (!ok) allOk = false;
    results.push({ id: rp.id, file: rp.file, ok, expected: rp.sha256, actual });
  }
  console.log(JSON.stringify({ version: VERSION, ok: allOk, results }, null, 2));
  if (!allOk) process.exit(1);
}

function cmdRestore(positional, flags) {
  const id = positional[0];
  if (!id) {
    console.error('Usage: recovery_point.mjs restore <RPxx> [--yes] [--wipe-temp]');
    process.exit(1);
  }
  const idx = loadIndex();
  const rp = idx.recoveryPoints.find((r) => r.id.toUpperCase() === id.toUpperCase());
  if (!rp) {
    console.error(`Recovery point not found: ${id}`);
    process.exit(1);
  }
  const zipPath = path.join(RP_DIR, rp.file);
  if (!fs.existsSync(zipPath)) {
    console.error(`Archive missing: ${zipPath}`);
    process.exit(1);
  }
  const actual = sha256File(zipPath);
  if (actual !== rp.sha256) {
    console.error(`SHA-256 mismatch for ${rp.id}: expected ${rp.sha256}, got ${actual}`);
    process.exit(1);
  }
  if (!flags.yes) {
    console.log(JSON.stringify({ dryRun: true, version: VERSION, target: rp, sha256Verified: true, hint: 'Pass --yes to apply restore.' }, null, 2));
    return;
  }
  const safetyDir = path.join(RP_DIR, '_safety_pre_restore', `${rp.id}_${Date.now()}`);
  zipDirectory(ROOT, path.join(safetyDir, 'pre_restore.zip'), false);

  const tempBackup = fs.mkdtempSync(path.join(os.tmpdir(), 'ashen_rp_keep_temp_'));
  const keepTemp = !flags['wipe-temp'] && fs.existsSync(path.join(ROOT, '_temp'));
  if (keepTemp) {
    fs.cpSync(path.join(ROOT, '_temp'), path.join(tempBackup, '_temp'), { recursive: true });
  }
  try {
    for (const entry of fs.readdirSync(ROOT)) {
      if (entry === '.git') continue;
      fs.rmSync(path.join(ROOT, entry), { recursive: true, force: true });
    }
    unzipToDirectory(zipPath, ROOT);
    if (keepTemp) {
      fs.rmSync(path.join(ROOT, '_temp'), { recursive: true, force: true });
      fs.cpSync(path.join(tempBackup, '_temp'), path.join(ROOT, '_temp'), { recursive: true });
    }
  } finally {
    fs.rmSync(tempBackup, { recursive: true, force: true });
  }
  console.log(JSON.stringify({ status: 'restored', id: rp.id, safetyBackup: path.join(safetyDir, 'pre_restore.zip') }, null, 2));
}

function cmdInitVersion(positional, flags) {
  const newVer = positional[0];
  if (!newVer) {
    console.error('Usage: recovery_point.mjs init-version <vX.Y.Z> [--note "..."]');
    process.exit(1);
  }
  const normVer = newVer.startsWith('v') ? newVer : `v${newVer}`;
  const verNum = normVer.replace(/^v/i, '');
  const destRoot = path.resolve(ROOT, '..', normVer);
  if (fs.existsSync(destRoot)) {
    console.error(`Destination already exists: ${destRoot}`);
    process.exit(1);
  }
  const files = walkFiles(ROOT, false);
  for (const f of files) {
    const dest = path.join(destRoot, f.rel);
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    fs.copyFileSync(f.full, dest);
  }
  for (const sub of ['cg_drafts', 'bg_drafts', 'scratch']) {
    fs.mkdirSync(path.join(destRoot, '_temp', sub), { recursive: true });
  }
  const biblePath = path.join(destRoot, 'settings', 'canon_bible.json');
  if (fs.existsSync(biblePath)) {
    const bible = JSON.parse(fs.readFileSync(biblePath, 'utf8'));
    bible.app_version = verNum;
    fs.writeFileSync(biblePath, JSON.stringify(bible, null, 2) + '\n', 'utf8');
  }
  const newRpDir = path.join(RP_ROOT, normVer);
  const dateStr = new Date().toISOString().slice(0, 10);
  const zipName = `RP00_${dateStr}_Initial_Baseline.zip`;
  const zipPath = path.join(newRpDir, zipName);
  zipDirectory(destRoot, zipPath, false);
  const hash = sha256File(zipPath);
  const stats = countNovelStats(destRoot);
  const newIdx = {
    version: normVer,
    recoveryPoints: [
      {
        id: 'RP00',
        file: zipName,
        tag: 'Initial_Baseline',
        note: String(flags.note || `Initialized from ${VERSION}`),
        sha256: hash,
        sizeBytes: fs.statSync(zipPath).size,
        chapterFiles: stats.chapterFiles,
        cjkChars: stats.cjkChars,
        includeTemp: false,
        createdAt: new Date().toISOString(),
      },
    ],
  };
  saveIndex(newIdx, newRpDir);
  updateReadme();
  console.log(JSON.stringify({ status: 'initialized', version: normVer, path: destRoot, baseline: zipPath }, null, 2));
}

const { cmd, flags, positional } = parseArgs(process.argv);
if (cmd === 'create') cmdCreate(flags);
else if (cmd === 'list') cmdList();
else if (cmd === 'verify') cmdVerify(positional);
else if (cmd === 'restore') cmdRestore(positional, flags);
else if (cmd === 'init-version') cmdInitVersion(positional, flags);
else {
  console.error(`Unknown subcommand: ${cmd}`);
  process.exit(1);
}
