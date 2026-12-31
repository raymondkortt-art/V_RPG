#!/usr/bin/env node
/**
 * prose_audit.mjs — 《灰燼助教》Automated Prose, Pacing & Screen-Time Audit (v1.0)
 * Mirror of tools/prose_audit.py for Windows / Node.js environments.
 *
 * Non-blocking editorial diagnostic tool (exit 0 by default; use --strict to exit 1 on RED alerts).
 *
 * Usage:
 *   node tools/prose_audit.mjs                       # Audit all volumes
 *   node tools/prose_audit.mjs --vol 5               # Audit Vol.5
 *   node tools/prose_audit.mjs --chapter v5_ch04     # Audit single chapter
 *   node tools/prose_audit.mjs --vol 5 --top 8       # Show top 8 hotspot paragraphs
 *   node tools/prose_audit.mjs --vol 5 --json        # Structured JSON output
 *   node tools/prose_audit.mjs --vol 6 --strict      # Exit 1 if RED alerts exist
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.dirname(__dirname);
const CHAPTERS_DIR = path.join(ROOT, 'data', 'chapters');
const MANIFEST_PATH = path.join(ROOT, 'data', 'manifest.json');

// Cliché & high-frequency tic families (calibrated for ~10k-14.5k CJK chapters)
const CLICHE_RULES = [
  {
    id: 'eye_tic',
    label: '眼眸描寫',
    regex: /(?:祖母綠|紫羅蘭|金琥珀|湛藍|碧綠|冰藍|淡藍紫|金紅)?(?:眼眸|雙眸|眸底|眸光|美眸)/g,
    yellow: 5,
    red: 8,
    tip: '改用視線落點、停頓或手部小動作取代反覆描寫瞳色。',
  },
  {
    id: 'lip_arc',
    label: '唇角／弧度',
    regex: /唇角|嘴角[^。！？\n]{0,8}(?:揚起|勾起|微揚|弧度)|弧度/g,
    yellow: 5,
    red: 7,
    tip: '改以語氣停頓、端杯或輕嘆呈現笑意，少用「唇角揚起弧度」。',
  },
  {
    id: 'yimo',
    label: '「一抹」口癖',
    regex: /一抹/g,
    yellow: 4,
    red: 6,
    tip: '「一抹」密度過高，建議直接寫出具體神態或光影變化。',
  },
  {
    id: 'subtle_tic',
    label: '微不可察／不動聲色',
    regex: /微不可察|不動聲色|不著痕跡|若有所思|意味深長/g,
    yellow: 4,
    red: 6,
    tip: '用具體動作細節讓讀者自己察覺，不必旁白宣告「微不可察」。',
  },
  {
    id: 'simile_tic',
    label: '彷彿／宛如比喻',
    regex: /彷彿|宛如|猶如|恍若|如同/g,
    yellow: 6,
    red: 9,
    tip: '減少抽象比喻，改用現場真實聲音、溫度或氣味描寫。',
  },
  {
    id: 'silent_tic',
    label: '無聲／悄然／緩緩',
    regex: /無聲地|無聲|悄然|靜靜地|緩緩地|緩緩/g,
    yellow: 8,
    red: 12,
    tip: '副詞修飾偏多，刪去多餘副詞可讓動作更俐落。',
  },
  {
    id: 'tell_tic',
    label: '旁白直白解釋（Tell）',
    regex: /心中瞬間|心底暗自|頓時明白|心中頓時|不由得|不禁|心頭一震|心頭猛震|心裡暗想/g,
    yellow: 5,
    red: 8,
    tip: '減少心理總結旁白，留白給對話潛台詞與肢體停頓。',
  },
];

const CORE_HEROINES = [
  ['Livia', /\bLivia\b/g],
  ['Elena', /\bElena\b/g],
  ['Celestine', /\bCelestine\b/g],
  ['Sylphia', /\bSylphia\b/g],
  ['Clarissa', /\bClarissa\b/g],
  ['Olivia', /\bOlivia\b/g],
];

const KEY_ALLIES = [
  ['Shiro', /\bShiro\b/g],
  ['Shin', /\bShin\b/g],
  ['Luna', /\bLuna\b/g],
  ['Theo', /\bTheo\b/g],
  ['Leonhart', /\bLeonhart\b/g],
  ['Hermann', /\bHermann\b/g],
];

const KEY_ANTAGONISTS = [
  ['Victor', /\bVictor\b/g],
  ['Alistair', /\bAlistair\b/g],
  ['Valerius', /\bValerius\b/g],
  ['Aldric', /\bAldric\b/g],
  ['Lucian', /\bLucian\b/g],
  ['Valen', /\bValen\b/g],
  ['Aerion', /\bAerion\b/g],
  ['Vesper', /\bVesper\b/g],
  ['Cassian', /\bCassian\b/g],
];

function parseArgs(argv) {
  const opts = { vol: null, chapter: null, json: false, top: 5, strict: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--vol' && argv[i + 1]) opts.vol = parseInt(argv[++i], 10);
    else if (a === '--chapter' && argv[i + 1]) opts.chapter = argv[++i];
    else if (a === '--top' && argv[i + 1]) opts.top = Math.max(1, parseInt(argv[++i], 10) || 5);
    else if (a === '--json') opts.json = true;
    else if (a === '--strict') opts.strict = true;
    else if (a === '--help' || a === '-h') {
      console.log('Usage: node tools/prose_audit.mjs [--vol N] [--chapter ID] [--top N] [--json] [--strict]');
      process.exit(0);
    }
  }
  return opts;
}

function stripHtml(str) {
  return str.replace(/<[^>]+>/g, '');
}

function countCjk(str) {
  const m = str.match(/[\u4e00-\u9fff]/g);
  return m ? m.length : 0;
}

function loadChapterList() {
  const items = [];
  const volSeq = new Map();
  if (fs.existsSync(MANIFEST_PATH)) {
    const manifest = JSON.parse(fs.readFileSync(MANIFEST_PATH, 'utf8'));
    for (const ch of manifest.chapters || []) {
      const rel = (ch.file || '').replace(/\\/g, '/');
      const abs = path.join(ROOT, rel);
      if (fs.existsSync(abs)) {
        const vol = Number(ch.vol || 0);
        const seq = (volSeq.get(vol) || 0) + 1;
        volSeq.set(vol, seq);
        const title = ch.title || ch.short_label || ch.id;
        const tm = String(title).match(/第\s*(\d+)\s*章/);
        const chNum = Number(ch.ch_num || 0) || (tm ? parseInt(tm[1], 10) : seq);
        items.push({
          id: ch.id || path.basename(rel, '.json'),
          vol,
          chNum,
          title,
          rel,
          abs,
        });
      }
    }
  }
  // Also pick up any chapter JSONs not yet synced into manifest.json (e.g. brand-new drafts)
  const seenAbs = new Set(items.map(x => path.resolve(x.abs)));
  if (fs.existsSync(CHAPTERS_DIR)) {
    const walk = (dir) => {
      for (const ent of fs.readdirSync(dir, { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name))) {
        const abs = path.join(dir, ent.name);
        if (ent.isDirectory()) walk(abs);
        else if (ent.isFile() && ent.name.endsWith('.json') && !seenAbs.has(path.resolve(abs))) {
          const rel = path.relative(ROOT, abs).replace(/\\/g, '/');
          const vm = rel.match(/vol(\d+)/i);
          const cm = ent.name.match(/ch(\d+)/i);
          items.push({
            id: ent.name.replace(/\.json$/, ''),
            vol: vm ? parseInt(vm[1], 10) : 0,
            chNum: cm ? parseInt(cm[1], 10) : 0,
            title: ent.name,
            rel,
            abs,
          });
        }
      }
    };
    walk(CHAPTERS_DIR);
  }
  items.sort((a, b) => (a.vol - b.vol) || (a.chNum - b.chNum) || a.rel.localeCompare(b.rel));
  return items;
}

function countMatches(text, regex) {
  const m = text.match(regex);
  return m ? m.length : 0;
}

function auditChapter(meta, topN) {
  const data = JSON.parse(fs.readFileSync(meta.abs, 'utf8'));
  const html = data.html || '';
  const title = data.title || meta.title;

  const paras = [];
  const pRe = /<p([^>]*)>([\s\S]*?)<\/p>/g;
  let pm;
  let idx = 0;
  while ((pm = pRe.exec(html)) !== null) {
    idx++;
    const attrs = pm[1] || '';
    const pidM = attrs.match(/data-pid="([^"]+)"/);
    const pid = pidM ? pidM[1] : `p_${idx}`;
    const text = stripHtml(pm[2]).trim();
    const cjk = countCjk(text);
    if (cjk === 0 && !text) continue;
    const quoteMatches = text.match(/「[^」]*」|『[^』]*』/g) || [];
    const dialogueCjk = quoteMatches.reduce((acc, q) => acc + countCjk(q), 0);
    const hasDialogue = quoteMatches.length > 0;
    const outsideDialogueCjk = Math.max(0, cjk - dialogueCjk);
    paras.push({
      index: paras.length,
      pid,
      text,
      cjk,
      dialogueCjk,
      outsideDialogueCjk,
      hasDialogue,
    });
  }

  const totalCjk = paras.reduce((s, p) => s + p.cjk, 0);
  const totalDialogueCjk = paras.reduce((s, p) => s + p.dialogueCjk, 0);
  const paraCount = paras.length;
  const avgParaCjk = paraCount ? +(totalCjk / paraCount).toFixed(1) : 0;
  const dialogueRatio = totalCjk ? +((totalDialogueCjk / totalCjk) * 100).toFixed(1) : 0;

  // Longest paragraphs & consecutive narrative walls
  const heavyParas = paras
    .filter(p => p.cjk >= 135)
    .sort((a, b) => b.cjk - a.cjk)
    .slice(0, topN)
    .map(p => ({ pid: p.pid, cjk: p.cjk, snippet: p.text.slice(0, 42) + (p.text.length > 42 ? '…' : '') }));

  let maxNarrRun = 0;
  let currRun = 0;
  let runStartPid = null;
  const narrativeWalls = [];
  for (let i = 0; i < paras.length; i++) {
    const p = paras[i];
    if (!p.hasDialogue) {
      if (currRun === 0) runStartPid = p.pid;
      currRun++;
      if (currRun > maxNarrRun) maxNarrRun = currRun;
    } else {
      if (currRun >= 6) {
        narrativeWalls.push({ startPid: runStartPid, endPid: paras[i - 1].pid, length: currRun });
      }
      currRun = 0;
      runStartPid = null;
    }
  }
  if (currRun >= 6) {
    narrativeWalls.push({ startPid: runStartPid, endPid: paras[paras.length - 1].pid, length: currRun });
  }

  // Fast banter streaks (>=3 consecutive dialogue paragraphs with light narration <= 40 CJK outside quotes)
  let banterStreaks = 0;
  let currBanter = 0;
  for (const p of paras) {
    if (p.hasDialogue && p.outsideDialogueCjk <= 40) {
      currBanter++;
    } else {
      if (currBanter >= 3) banterStreaks++;
      currBanter = 0;
    }
  }
  if (currBanter >= 3) banterStreaks++;

  // Cold open check (first 3 paragraphs)
  const first3 = paras.slice(0, 3);
  const coldOpenSlow = first3.length === 3 && first3.every(p => !p.hasDialogue && p.cjk >= 85);

  // Cliché counts & clustering
  const clicheResults = {};
  const clusters = [];
  for (const rule of CLICHE_RULES) {
    let count = 0;
    const hitPids = [];
    const hitIndices = [];
    for (const p of paras) {
      const c = countMatches(p.text, rule.regex);
      if (c > 0) {
        count += c;
        hitPids.push(p.pid);
        for (let k = 0; k < c; k++) hitIndices.push({ idx: p.index, pid: p.pid });
      }
    }
    // Scale thresholds proportionally for thicker chapters (Vol.6+ 13k-14.5k CJK)
    const scale = Math.max(1.0, totalCjk / 10500);
    const yThresh = Math.round(rule.yellow * scale);
    const rThresh = Math.round(rule.red * scale);
    const level = count >= rThresh ? 'RED' : (count >= yThresh ? 'YELLOW' : 'OK');
    clicheResults[rule.id] = {
      label: rule.label,
      count,
      per10k: totalCjk ? +((count / totalCjk) * 10000).toFixed(1) : 0,
      level,
      yellow: yThresh,
      red: rThresh,
      tip: rule.tip,
      samplePids: hitPids.slice(0, topN),
    };

    // Detect tight clusters (3+ hits within any 5-paragraph window)
    for (let i = 0; i <= hitIndices.length - 3; i++) {
      if (hitIndices[i + 2].idx - hitIndices[i].idx <= 4) {
        clusters.push({
          rule: rule.label,
          startPid: hitIndices[i].pid,
          endPid: hitIndices[i + 2].pid,
        });
        // Skip ahead past this cluster
        i += 2;
      }
    }
  }

  // Character mentions
  const fullText = paras.map(p => p.text).join('\n');
  const cast = { heroines: {}, allies: {}, antagonists: {} };
  for (const [name, re] of CORE_HEROINES) cast.heroines[name] = countMatches(fullText, re);
  for (const [name, re] of KEY_ALLIES) cast.allies[name] = countMatches(fullText, re);
  for (const [name, re] of KEY_ANTAGONISTS) cast.antagonists[name] = countMatches(fullText, re);

  // Alerts & scoring
  const alerts = [];
  if (avgParaCjk > 95) alerts.push({ level: 'RED', code: 'para-avg', msg: `均段字數 ${avgParaCjk} 字過重（建議 65–78 字）` });
  else if (avgParaCjk > 82) alerts.push({ level: 'YELLOW', code: 'para-avg', msg: `均段字數 ${avgParaCjk} 字偏長（建議 65–78 字）` });

  if (dialogueRatio < 18) alerts.push({ level: 'RED', code: 'dialogue-low', msg: `對話占比僅 ${dialogueRatio}%（過低，建議 ≥ 22%，日常章 ≥ 35%）` });
  else if (dialogueRatio < 22) alerts.push({ level: 'YELLOW', code: 'dialogue-low', msg: `對話占比 ${dialogueRatio}% 略低於 22% 門檻` });

  if (maxNarrRun >= 8) alerts.push({ level: 'RED', code: 'narr-wall', msg: `最長連續無對話段落達 ${maxNarrRun} 段（手機閱讀易疲乏）` });
  else if (maxNarrRun >= 6) alerts.push({ level: 'YELLOW', code: 'narr-wall', msg: `存在 ${narrativeWalls.length} 處連續 6+ 段無對話區間（最長 ${maxNarrRun} 段）` });

  if (coldOpenSlow) alerts.push({ level: 'YELLOW', code: 'cold-open', msg: '前 3 段皆為長段無對話旁白，建議改由現場衝突或對話冷開頭' });
  if (heavyParas.length >= 4) alerts.push({ level: 'YELLOW', code: 'heavy-paras', msg: `含 ${heavyParas.length} 個超過 135 字的長段文字牆` });

  for (const [id, r] of Object.entries(clicheResults)) {
    const pidHint = r.samplePids.length ? ` | 範例: ${r.samplePids.join(', ')}` : '';
    if (r.level === 'RED') alerts.push({ level: 'RED', code: id, msg: `${r.label} 達 ${r.count} 次（門檻 < ${r.red}；${r.tip}${pidHint}）` });
    else if (r.level === 'YELLOW') alerts.push({ level: 'YELLOW', code: id, msg: `${r.label} ${r.count} 次（略高，建議壓在 ${r.yellow - 1} 次以內${pidHint}）` });
  }

  const redCount = alerts.filter(a => a.level === 'RED').length;
  const yellowCount = alerts.filter(a => a.level === 'YELLOW').length;
  let grade = 'S';
  if (redCount >= 3) grade = 'C';
  else if (redCount >= 1 || yellowCount >= 4) grade = 'B';
  else if (yellowCount >= 2) grade = 'A';

  return {
    id: meta.id,
    vol: meta.vol,
    chNum: meta.chNum,
    rel: meta.rel,
    title,
    grade,
    metrics: {
      totalCjk,
      paraCount,
      avgParaCjk,
      dialogueRatio,
      maxNarrRun,
      banterStreaks,
      coldOpenSlow,
    },
    cliches: clicheResults,
    clusters: clusters.slice(0, topN),
    heavyParas,
    narrativeWalls: narrativeWalls.slice(0, topN),
    cast,
    alerts,
    redCount,
    yellowCount,
  };
}

function analyzeVolumeAndCrossVol(reports) {
  const byVol = new Map();
  for (const r of reports) {
    if (!byVol.has(r.vol)) byVol.set(r.vol, []);
    byVol.get(r.vol).push(r);
  }
  const volSummaries = [];
  const sortedVols = [...byVol.keys()].sort((a, b) => a - b);

  for (const v of sortedVols) {
    const chs = byVol.get(v);
    const totalCjk = chs.reduce((s, c) => s + c.metrics.totalCjk, 0);
    const avgDialogue = +(chs.reduce((s, c) => s + c.metrics.dialogueRatio, 0) / chs.length).toFixed(1);
    const avgPara = +(chs.reduce((s, c) => s + c.metrics.avgParaCjk, 0) / chs.length).toFixed(1);

    const heroTotals = {};
    for (const [name] of CORE_HEROINES) {
      heroTotals[name] = chs.reduce((s, c) => s + (c.cast.heroines[name] || 0), 0);
    }
    const antTotals = {};
    const parachuteAntagonists = [];
    for (const [name] of KEY_ANTAGONISTS) {
      const tot = chs.reduce((s, c) => s + (c.cast.antagonists[name] || 0), 0);
      antTotals[name] = tot;
      if (chs.length >= 6) {
        const early = chs.slice(0, 4).reduce((s, c) => s + (c.cast.antagonists[name] || 0), 0);
        const late = chs.slice(4).reduce((s, c) => s + (c.cast.antagonists[name] || 0), 0);
        if (early === 0 && late >= 6) {
          parachuteAntagonists.push({ name, lateMentions: late });
        }
      }
    }

    volSummaries.push({
      vol: v,
      chapters: chs.length,
      totalCjk,
      avgPara,
      avgDialogue,
      heroTotals,
      antTotals,
      zeroHeroines: Object.entries(heroTotals).filter(([, n]) => n === 0).map(([k]) => k),
      parachuteAntagonists,
    });
  }

  // 2-volume consecutive cooldown alerts for core heroines
  const cooldownAlerts = [];
  for (let i = 1; i < volSummaries.length; i++) {
    const prev = volSummaries[i - 1];
    const curr = volSummaries[i];
    if (curr.vol === prev.vol + 1) {
      for (const [name] of CORE_HEROINES) {
        if ((prev.heroTotals[name] || 0) === 0 && (curr.heroTotals[name] || 0) === 0) {
          cooldownAlerts.push({
            character: name,
            vols: [prev.vol, curr.vol],
            msg: `${name} 在 Vol.${prev.vol} 與 Vol.${curr.vol} 連續兩卷零提及（建議以短訊／書信自然保溫）`,
          });
        }
      }
    }
  }

  return { volSummaries, cooldownAlerts };
}

function printTextReport(reports, summary) {
  console.log('========================================================================');
  console.log(` 《灰燼助教》自動化文風與節奏體檢報表 (prose_audit v1.0 | 共 ${reports.length} 章)`);
  console.log('========================================================================\n');

  for (const r of reports) {
    const m = r.metrics;
    const badge = r.redCount > 0 ? `[RED:${r.redCount} YEL:${r.yellowCount}]` : (r.yellowCount > 0 ? `[YEL:${r.yellowCount}]` : '[CLEAN]');
    console.log(`■ Vol.${r.vol} Ch.${r.chNum} (${r.id}) | 評級 ${r.grade} ${badge} | ${r.title}`);
    console.log(`  字數: ${m.totalCjk} CJK | 段落: ${m.paraCount} (均 ${m.avgParaCjk} 字) | 對話比: ${m.dialogueRatio}% | 最長無對話: ${m.maxNarrRun} 段 | 快打對話串: ${m.banterStreaks}`);
    const ticLine = Object.values(r.cliches)
      .map(c => `${c.label}:${c.count}${c.level === 'RED' ? '!' : (c.level === 'YELLOW' ? '*' : '')}`)
      .join(' | ');
    console.log(`  口癖: ${ticLine}`);

    if (r.alerts.length) {
      for (const a of r.alerts) {
        console.log(`  [${a.level}] ${a.msg}`);
      }
    }
    if (r.clusters.length) {
      console.log(`  [密集叢集] ${r.clusters.map(c => `${c.rule}(${c.startPid}~${c.endPid})`).join(', ')}`);
    }
    if (r.narrativeWalls.length) {
      console.log(`  [長旁白牆] ${r.narrativeWalls.map(w => `${w.startPid}~${w.endPid}(${w.length}段)`).join(', ')}`);
    }
    if (r.heavyParas.length) {
      console.log(`  [超長段落] ${r.heavyParas.map(h => `${h.pid}(${h.cjk}字)`).join(', ')}`);
    }
    console.log('');
  }

  console.log('------------------------------------------------------------------------');
  console.log(' 分卷總覽與角色曝光冷卻掃描');
  console.log('------------------------------------------------------------------------');
  for (const vs of summary.volSummaries) {
    const heroStr = Object.entries(vs.heroTotals).map(([k, n]) => `${k}:${n}`).join(' ');
    console.log(`Vol.${vs.vol} (${vs.chapters}章 | ${vs.totalCjk} CJK | 均段 ${vs.avgPara} | 對話 ${vs.avgDialogue}%)`);
    console.log(`  核心女主曝光: ${heroStr}`);
    if (vs.zeroHeroines.length) console.log(`  [本卷缺席] ${vs.zeroHeroines.join(', ')}`);
    if (vs.parachuteAntagonists.length) {
      console.log(`  [後段集中登場／請確認是否為下卷鉤子] ${vs.parachuteAntagonists.map(p => `${p.name}(前4章0次→後2章${p.lateMentions}次)`).join(', ')}`);
    }
  }
  if (summary.cooldownAlerts.length) {
    console.log('\n[跨卷冷卻警報]');
    for (const c of summary.cooldownAlerts) console.log(`  - ${c.msg}`);
  }
}

function main() {
  const opts = parseArgs(process.argv.slice(2));
  let chapters = loadChapterList();
  if (opts.vol !== null) chapters = chapters.filter(c => c.vol === opts.vol);
  if (opts.chapter) {
    const target = opts.chapter.replace(/\.json$/, '').toLowerCase();
    chapters = chapters.filter(c => c.id.toLowerCase() === target || path.basename(c.rel, '.json').toLowerCase() === target);
  }
  if (!chapters.length) {
    console.error('No matching chapters found.');
    process.exit(1);
  }

  const reports = chapters.map(meta => auditChapter(meta, opts.top));
  const summary = analyzeVolumeAndCrossVol(reports);
  const totalRed = reports.reduce((s, r) => s + r.redCount, 0);

  if (opts.json) {
    console.log(JSON.stringify({ tool: 'prose_audit', version: '1.0', totalChapters: reports.length, totalRed, reports, summary }, null, 2));
  } else {
    printTextReport(reports, summary);
  }

  if (opts.strict && totalRed > 0) process.exit(1);
}

main();
