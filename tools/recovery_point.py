#!/usr/bin/env python3
"""Python parity CLI for recovery_point.mjs (Plan A: current/ + SSOT version detection)."""
import argparse
import hashlib
import json
import os
import re
import shutil
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DUP_RE = re.compile(r" \(\d+\)\.[^.]+$")


def detect_version() -> str:
    for rel, key in (("settings/canon_bible.json", "app_version"), ("data/manifest.json", "version")):
        p = ROOT / rel
        if p.exists():
            try:
                obj = json.loads(p.read_text(encoding="utf-8"))
                if obj.get(key):
                    v = str(obj[key]).strip()
                    return v if v.startswith("v") else f"v{v}"
            except Exception:
                pass
    return ROOT.name


VERSION = detect_version()
RP_ROOT = ROOT.parent / "Recovery_Points"
RP_DIR = RP_ROOT / VERSION
README_PATH = RP_ROOT / "README.md"

EXCLUDE_DIRS = {"_temp", "node_modules", ".git", "__pycache__", ".pytest_cache"}
EXCLUDE_EXTS = {".tmp", ".bak", ".orig", ".log", ".pyc", ".pyo", ".zip", ".gdoc"}
EXCLUDE_NAMES = {"desktop.ini", "Thumbs.db", ".DS_Store"}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def should_exclude(rel_parts: tuple[str, ...], is_dir: bool, include_temp: bool) -> bool:
    if not rel_parts:
        return False
    base = rel_parts[-1]
    if base in EXCLUDE_NAMES or DUP_RE.search(base):
        return True
    if not include_temp and any(p in EXCLUDE_DIRS for p in rel_parts):
        return True
    if include_temp and any(p in {"node_modules", ".git"} for p in rel_parts):
        return True
    if not is_dir and Path(base).suffix.lower() in EXCLUDE_EXTS:
        return True
    return False


def count_novel_stats(root: Path = ROOT) -> dict:
    chap_root = root / "data" / "chapters"
    chapter_files = 0
    cjk_chars = 0
    if chap_root.exists():
        for p in chap_root.rglob("*.json"):
            if p.is_file() and not DUP_RE.search(p.name):
                chapter_files += 1
                txt = p.read_text(encoding="utf-8", errors="ignore")
                cjk_chars += len(re.findall(r"[\u4e00-\u9fff]", txt))
    return {"chapterFiles": chapter_files, "cjkChars": cjk_chars}


def load_index(rp_dir: Path = RP_DIR, version: str = VERSION) -> dict:
    idx_path = rp_dir / "index.json"
    if not idx_path.exists():
        return {"version": version, "recoveryPoints": []}
    return json.loads(idx_path.read_text(encoding="utf-8"))


def save_index(idx: dict, rp_dir: Path = RP_DIR) -> None:
    rp_dir.mkdir(parents=True, exist_ok=True)
    (rp_dir / "index.json").write_text(json.dumps(idx, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def update_readme() -> None:
    RP_ROOT.mkdir(parents=True, exist_ok=True)
    lines = ["# Recovery Points Index", ""]
    dirs = sorted(
        [d.name for d in RP_ROOT.iterdir() if d.is_dir() and (d / "index.json").exists()],
        reverse=True,
    )
    for ver in dirs:
        idx = load_index(RP_ROOT / ver, ver)
        lines.extend([
            f"## {idx.get('version', ver)}",
            "",
            "| ID | File | Tag | Note | SHA-256 | Chapters | CJK Chars | Created |",
            "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
        ])
        for rp in idx.get("recoveryPoints", []):
            h = rp.get("sha256", "")
            short_h = (h[:12] + "…") if h else "-"
            lines.append(
                f"| {rp.get('id')} | {rp.get('file')} | {rp.get('tag', '-')} | {rp.get('note', '-')} | `{short_h}` | "
                f"{rp.get('chapterFiles', '-')} | {rp.get('cjkChars', '-')} | {rp.get('createdAt', '-')} |"
            )
        lines.append("")
    README_PATH.write_text("\n".join(lines), encoding="utf-8")


def zip_dir(source_dir: Path, out_zip: Path, include_temp: bool) -> None:
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    if out_zip.exists():
        out_zip.unlink()
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(source_dir):
            root_p = Path(root)
            rel_root = root_p.relative_to(source_dir)
            dirs[:] = [
                d for d in sorted(dirs)
                if not should_exclude((*rel_root.parts, d) if str(rel_root) != "." else (d,), True, include_temp)
            ]
            for fn in sorted(files):
                fp = root_p / fn
                rel = fp.relative_to(source_dir)
                if should_exclude(rel.parts, False, include_temp):
                    continue
                zf.write(fp, rel.as_posix())


def next_id(idx: dict) -> str:
    nums = []
    for r in idx.get("recoveryPoints", []):
        m = re.match(r"^RP(\d+)", str(r.get("id", "")), re.IGNORECASE)
        if m:
            nums.append(int(m.group(1)))
    return f"RP{(max(nums) + 1 if nums else 1):02d}"


def cmd_create(args) -> None:
    idx = load_index()
    rp_id = args.id.upper() if args.id else next_id(idx)
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    tag = re.sub(r"[^A-Za-z0-9_-]", "_", args.tag or "Snapshot")
    file_name = f"{rp_id}_{date_str}_{tag}.zip"
    out_zip = RP_DIR / file_name
    zip_dir(ROOT, out_zip, args.include_temp)
    digest = sha256_file(out_zip)
    stats = count_novel_stats(ROOT)
    entry = {
        "id": rp_id,
        "file": file_name,
        "tag": tag,
        "note": args.note or "",
        "sha256": digest,
        "sizeBytes": out_zip.stat().st_size,
        "chapterFiles": stats["chapterFiles"],
        "cjkChars": stats["cjkChars"],
        "includeTemp": bool(args.include_temp),
        "createdAt": datetime.now(timezone.utc).isoformat(),
    }
    idx["recoveryPoints"] = [r for r in idx.get("recoveryPoints", []) if str(r.get("id", "")).upper() != rp_id]
    idx["recoveryPoints"].append(entry)
    idx["recoveryPoints"].sort(key=lambda r: str(r.get("id", "")))
    save_index(idx)
    update_readme()
    print(json.dumps({"status": "ok", "version": VERSION, "recoveryPoint": entry}, indent=2, ensure_ascii=False))


def cmd_list(_args) -> None:
    idx = load_index()
    print(json.dumps({"version": VERSION, "rpDir": str(RP_DIR), "recoveryPoints": idx.get("recoveryPoints", [])}, indent=2, ensure_ascii=False))


def cmd_verify(args) -> None:
    idx = load_index()
    rps = idx.get("recoveryPoints", [])
    if args.rp_id:
        rps = [r for r in rps if str(r.get("id", "")).upper() == args.rp_id.upper()]
    if not rps:
        raise SystemExit(f"No recovery point found{f' for {args.rp_id}' if args.rp_id else ''} in {VERSION}.")
    results = []
    all_ok = True
    for rp in rps:
        p = RP_DIR / rp["file"]
        if not p.exists():
            all_ok = False
            results.append({"id": rp["id"], "file": rp["file"], "ok": False, "reason": "missing_file"})
            continue
        actual = sha256_file(p)
        ok = actual == rp.get("sha256")
        if not ok:
            all_ok = False
        results.append({"id": rp["id"], "file": rp["file"], "ok": ok, "expected": rp.get("sha256"), "actual": actual})
    print(json.dumps({"version": VERSION, "ok": all_ok, "results": results}, indent=2, ensure_ascii=False))
    if not all_ok:
        raise SystemExit(1)


def cmd_restore(args) -> None:
    idx = load_index()
    rp = next((r for r in idx.get("recoveryPoints", []) if str(r.get("id", "")).upper() == args.rp_id.upper()), None)
    if not rp:
        raise SystemExit(f"Recovery point not found: {args.rp_id}")
    zip_path = RP_DIR / rp["file"]
    if not zip_path.exists():
        raise SystemExit(f"Archive missing: {zip_path}")
    actual = sha256_file(zip_path)
    if actual != rp.get("sha256"):
        raise SystemExit(f"SHA-256 mismatch for {rp['id']}")
    if not args.yes:
        print(json.dumps({"dryRun": True, "version": VERSION, "target": rp, "sha256Verified": True, "hint": "Pass --yes to apply restore."}, indent=2, ensure_ascii=False))
        return
    safety_zip = RP_DIR / "_safety_pre_restore" / f"{rp['id']}_{int(datetime.now(timezone.utc).timestamp())}" / "pre_restore.zip"
    zip_dir(ROOT, safety_zip, False)
    keep_temp = (not args.wipe_temp) and (ROOT / "_temp").exists()
    temp_backup = Path(tempfile.mkdtemp(prefix="ashen_rp_keep_temp_"))
    if keep_temp:
        shutil.copytree(ROOT / "_temp", temp_backup / "_temp")
    try:
        for entry in list(ROOT.iterdir()):
            if entry.name == ".git":
                continue
            if entry.is_dir():
                shutil.rmtree(entry)
            else:
                entry.unlink()
        with zipfile.ZipFile(zip_path, "r") as zf:
            zf.extractall(ROOT)
        if keep_temp:
            if (ROOT / "_temp").exists():
                shutil.rmtree(ROOT / "_temp")
            shutil.copytree(temp_backup / "_temp", ROOT / "_temp")
    finally:
        if temp_backup.exists():
            shutil.rmtree(temp_backup)
    print(json.dumps({"status": "restored", "id": rp["id"], "safetyBackup": str(safety_zip)}, indent=2, ensure_ascii=False))


def cmd_init_version(args) -> None:
    raw_ver = args.new_version
    norm_ver = raw_ver if raw_ver.startswith("v") else f"v{raw_ver}"
    ver_num = re.sub(r"^v", "", norm_ver, flags=re.IGNORECASE)
    dest_root = ROOT.parent / norm_ver
    if dest_root.exists():
        raise SystemExit(f"Destination already exists: {dest_root}")
    for root, dirs, files in os.walk(ROOT):
        root_p = Path(root)
        rel_root = root_p.relative_to(ROOT)
        dirs[:] = [d for d in dirs if not should_exclude((*rel_root.parts, d) if str(rel_root) != "." else (d,), True, False)]
        for fn in files:
            fp = root_p / fn
            rel = fp.relative_to(ROOT)
            if should_exclude(rel.parts, False, False):
                continue
            target = dest_root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(fp, target)
    for sub in ("cg_drafts", "bg_drafts", "scratch"):
        (dest_root / "_temp" / sub).mkdir(parents=True, exist_ok=True)
    bible_p = dest_root / "settings" / "canon_bible.json"
    if bible_p.exists():
        bible = json.loads(bible_p.read_text(encoding="utf-8"))
        bible["app_version"] = ver_num
        bible_p.write_text(json.dumps(bible, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    new_rp_dir = RP_ROOT / norm_ver
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    zip_name = f"RP00_{date_str}_Initial_Baseline.zip"
    zip_path = new_rp_dir / zip_name
    zip_dir(dest_root, zip_path, False)
    digest = sha256_file(zip_path)
    stats = count_novel_stats(dest_root)
    new_idx = {
        "version": norm_ver,
        "recoveryPoints": [
            {
                "id": "RP00",
                "file": zip_name,
                "tag": "Initial_Baseline",
                "note": args.note or f"Initialized from {VERSION}",
                "sha256": digest,
                "sizeBytes": zip_path.stat().st_size,
                "chapterFiles": stats["chapterFiles"],
                "cjkChars": stats["cjkChars"],
                "includeTemp": False,
                "createdAt": datetime.now(timezone.utc).isoformat(),
            }
        ],
    }
    save_index(new_idx, new_rp_dir)
    update_readme()
    print(json.dumps({"status": "initialized", "version": norm_ver, "path": str(dest_root), "baseline": str(zip_path)}, indent=2, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser(description="Recovery point CLI (Python parity)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_create = sub.add_parser("create")
    p_create.add_argument("--id", default="")
    p_create.add_argument("--tag", default="Snapshot")
    p_create.add_argument("--note", default="")
    p_create.add_argument("--include-temp", action="store_true")

    sub.add_parser("list")

    p_verify = sub.add_parser("verify")
    p_verify.add_argument("rp_id", nargs="?")

    p_restore = sub.add_parser("restore")
    p_restore.add_argument("rp_id")
    p_restore.add_argument("--yes", action="store_true")
    p_restore.add_argument("--wipe-temp", action="store_true")

    p_init = sub.add_parser("init-version")
    p_init.add_argument("new_version")
    p_init.add_argument("--note", default="")

    args = parser.parse_args()
    {
        "create": cmd_create,
        "list": cmd_list,
        "verify": cmd_verify,
        "restore": cmd_restore,
        "init-version": cmd_init_version,
    }[args.cmd](args)


if __name__ == "__main__":
    main()
