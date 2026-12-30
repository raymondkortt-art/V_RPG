#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Canon Linter v3.0 for 《灰燼助教》 (Ashen Instructor)
Aligned with Canon SSOT v3.0.0 (Option B Naming Standard) & NEW_VOLUME_SOP v2.0.

Checks:
  [ERROR]   Forbidden substitutions from tools/canon_bible.json (CN character names,
            system/tier terms, Arthur/Silvia misspellings, title spacing, weapon/nation locks)
  [ERROR]   Duplicate data-pid or HTML id within a chapter
  [ERROR]   U+FFFD replacement characters
  [ERROR]   Missing asset references (checked against assets/*.webp or manifest.json assets)
  [WARNING] Dynamic Vol.1-14 knowledge-boundary leaks for Celestine / Sylphia
  [WARNING] Chapter CG density < 2 (cg_* counted separately from bg_* stage backgrounds)
  [INFO]    Gate 2.5 Invisible Canon alerts:
              - Negative Clarissa glasses narration
              - High Clarissa glasses frequency (>= 4 mentions/chapter)
              - Robotic robe durability reports
              - Formulaic long magic-circle phrases
"""
import argparse
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SETTINGS_BIBLE_PATH = os.path.join(ROOT, "settings", "canon_bible.json")
BIBLE_PATH = SETTINGS_BIBLE_PATH if os.path.exists(SETTINGS_BIBLE_PATH) else os.path.join(ROOT, "tools", "canon_bible.json")
MANIFEST_PATH = os.path.join(ROOT, "data", "manifest.json")
CHAPTERS_DIR = os.path.join(ROOT, "data", "chapters")
ASSETS_DIR = os.path.join(ROOT, "assets")


def strip_html(html: str) -> str:
    return re.sub(r"<[^>]+>", "", html)


def load_available_assets(manifest: dict) -> set:
    assets = set((manifest.get("assets") or {}).keys())
    disk_webp = glob.glob(os.path.join(ASSETS_DIR, "*.webp"))
    assets.update(os.path.splitext(os.path.basename(p))[0] for p in disk_webp)
    return assets


def scan_workspace_hygiene() -> list:
    issues = []
    skip_dirs = {"_temp", ".git", "node_modules", "__pycache__"}
    dup_re = re.compile(r" \(\d+\)\.[^.]+$")
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in skip_dirs)
        for fn in sorted(filenames):
            rel = os.path.relpath(os.path.join(dirpath, fn), ROOT).replace("\\", "/")
            if dup_re.search(fn):
                issues.append({
                    "file": rel,
                    "pid": "hygiene",
                    "severity": "error",
                    "rule": "偵測到 Google Drive 重複副本檔 (* (1).*)，請移除並以單一基準同步",
                    "match": fn,
                    "snippet": rel,
                })
            elif fn.endswith(".gdoc"):
                issues.append({
                    "file": rel,
                    "pid": "hygiene",
                    "severity": "error",
                    "rule": "偵測到殘留 Google Docs 捷徑檔 (*.gdoc)，請移除",
                    "match": fn,
                    "snippet": rel,
                })
            elif fn.endswith(".zip"):
                issues.append({
                    "file": rel,
                    "pid": "hygiene",
                    "severity": "error",
                    "rule": "偵測到工作區內散落 ZIP 壓縮檔（應歸檔至 ../Recovery_Points/ 或 _temp/）",
                    "match": fn,
                    "snippet": rel,
                })
    return issues


def build_chapter_vol_map(manifest: dict, bible: dict) -> dict:
    vol_map = {}
    for ch in manifest.get("chapters", []):
        rel = ch.get("file", "").replace("\\", "/")
        fname = os.path.basename(rel)
        if ch.get("vol") is not None:
            if fname:
                vol_map[fname] = int(ch["vol"])
            if rel:
                vol_map[rel.replace("data/chapters/", "")] = int(ch["vol"])
    pre_list = bible.get("knowledge_boundaries", {}).get("athrun_true_identity", {}).get("season1_pre_reveal_chapters", [])
    for fname in pre_list:
        vol_map.setdefault(fname, 1)
    return vol_map


def collect_chapter_files() -> list:
    found = []
    for dirpath, dirnames, filenames in os.walk(CHAPTERS_DIR):
        dirnames.sort()
        for fn in sorted(filenames):
            if fn.endswith(".json"):
                abs_p = os.path.join(dirpath, fn)
                rel_p = os.path.relpath(abs_p, CHAPTERS_DIR).replace("\\", "/")
                found.append((rel_p, fn, abs_p))
    return sorted(found, key=lambda x: x[0])


def lint_all(json_out: bool = False) -> int:
    with open(BIBLE_PATH, encoding="utf-8") as fp:
        bible = json.load(fp)
    manifest = {}
    if os.path.exists(MANIFEST_PATH):
        with open(MANIFEST_PATH, encoding="utf-8") as fp:
            manifest = json.load(fp)

    rules = bible["terminology_and_formatting_rules"]["forbidden_substitutions"]
    available_assets = load_available_assets(manifest)
    ch_vol_map = build_chapter_vol_map(manifest, bible)

    neg_glass_re = re.compile(
        r"Clarissa[^。！？\n]{0,35}(?:未戴|沒有戴|並未配戴|無鏡片|摘下[^。！？\n]{0,12}眼鏡[^。！？\n]{0,12}不戴|沒戴[^。！？\n]{0,8}眼鏡)"
        r"|(?:未戴|沒有戴|並未配戴|沒戴)[^。！？\n]{0,12}(?:細銀框|銀框|銀邊)?眼鏡"
    )
    robe_patch_re = re.compile(
        r"(?:外袍|蒼穹灰燼外袍)[^。！？\n]{0,20}(?:完好無損|毫髮無傷|沒有破損|未破損|絲毫未損|依舊完好)"
    )
    long_circle_re = re.compile(
        r"(?:單環|雙環|三環|雙層|三層)[^。！？\n]{0,10}幾何術式魔法陣"
    )

    files = collect_chapter_files()
    findings = scan_workspace_hygiene()

    for rel_name, base_name, fpath in files:
        fname = rel_name
        with open(fpath, encoding="utf-8") as fp:
            raw_text = fp.read()
        data = json.loads(raw_text)
        html = data.get("html", "")
        vol_num = ch_vol_map.get(fname, ch_vol_map.get(base_name))

        if "\ufffd" in raw_text:
            findings.append({
                "file": fname,
                "pid": "file",
                "severity": "error",
                "rule": "檔案含 U+FFFD 亂碼替代字元，請立即修復編碼",
                "match": "U+FFFD",
                "snippet": fname,
            })

        seen_pids = set()
        for m in re.finditer(r'data-pid="([^"]+)"', html):
            pid_val = m.group(1)
            if pid_val in seen_pids:
                findings.append({
                    "file": fname,
                    "pid": pid_val,
                    "severity": "error",
                    "rule": "重複的 data-pid 屬性（會破壞書籤定位與段落錨點）",
                    "match": pid_val,
                    "snippet": f'data-pid="{pid_val}"',
                })
            seen_pids.add(pid_val)

        seen_ids = set()
        for m in re.finditer(r'\bid="([^"]+)"', html):
            id_val = m.group(1)
            if id_val in seen_ids:
                findings.append({
                    "file": fname,
                    "pid": id_val,
                    "severity": "error",
                    "rule": "重複的 HTML id 屬性（會破壞節次跳轉與 DOM 查詢）",
                    "match": id_val,
                    "snippet": f'id="{id_val}"',
                })
            seen_ids.add(id_val)

        cg_assets = set()
        bg_assets = set()
        for m in re.finditer(r'data-(?:lightbox-)?asset="([^"]+)"', html):
            aid = m.group(1)
            if available_assets and aid not in available_assets:
                findings.append({
                    "file": fname,
                    "pid": "asset",
                    "severity": "error",
                    "rule": "引用不存在的圖檔資源（未見於 assets/ 或 manifest.json）",
                    "match": aid,
                    "snippet": f'data-asset="{aid}"',
                })
            if aid.startswith("cg_"):
                cg_assets.add(aid)
            elif aid.startswith("bg_") or aid.startswith("loc_"):
                bg_assets.add(aid)

        if len(cg_assets) < 2:
            findings.append({
                "file": fname,
                "pid": "cg-density",
                "severity": "warning",
                "rule": f"本章彩頁 CG 數不足 2 幅（目前 cg_* 共 {len(cg_assets)} 幅、舞台空鏡 bg_*/loc_* 共 {len(bg_assets)} 幅；空鏡不計入 CG 指標）",
                "match": f"cg={len(cg_assets)},bg={len(bg_assets)}",
                "snippet": data.get("title", fname),
            })

        paras = re.findall(r'<p[^>]*data-pid="([^"]+)"[^>]*>(.*?)</p>', html, flags=re.S)
        if not paras:
            paras = [("full", html)]

        glasses_count = 0

        for pid, raw_p in paras:
            if "canon-exception" in raw_p:
                continue
            text = strip_html(raw_p)

            for r in rules:
                for m in re.finditer(r["pattern"], text):
                    snippet = text[max(0, m.start() - 20):min(len(text), m.end() + 25)]
                    findings.append({
                        "file": fname,
                        "pid": pid,
                        "severity": r["severity"],
                        "rule": r["reason"],
                        "match": m.group(0),
                        "snippet": snippet,
                    })

            if vol_num is not None and vol_num <= 14:
                if re.search(r"(Celestine|Sylphia)[^。！？\n]{0,25}(二皇子|緋紅彗星|Athrun Zala|Athrun Aurelia)", text):
                    findings.append({
                        "file": fname,
                        "pid": pid,
                        "severity": "warning",
                        "rule": "Vol.1–14 Celestine / Sylphia 尚未得知 Athrun 真實身份（請人工確認是否為旁白視角）",
                        "match": "identity-boundary",
                        "snippet": text[:90],
                    })

            if "眼鏡" in text and ("Clarissa" in text or "細銀框" in text or "銀邊眼鏡" in text):
                glasses_count += 1
            if neg_glass_re.search(text):
                findings.append({
                    "file": fname,
                    "pid": pid,
                    "severity": "info",
                    "rule": "Gate 2.5 無痕設定：偵測到否定式眼鏡報幕（非研究場合不需刻意交代『未戴眼鏡』）",
                    "match": "negative-glasses",
                    "snippet": text[:90],
                })
            if robe_patch_re.search(text):
                findings.append({
                    "file": fname,
                    "pid": pid,
                    "severity": "info",
                    "rule": "Gate 2.5 無痕設定：偵測到機械式外袍完好報幕，建議改以視覺細節自然帶出",
                    "match": "robotic-robe",
                    "snippet": text[:90],
                })
            if long_circle_re.search(text):
                findings.append({
                    "file": fname,
                    "pid": pid,
                    "severity": "info",
                    "rule": "Gate 2.5 敘事潤飾：偵測到公式化長詞『幾何術式魔法陣』，建議依語境精簡為自然魔導光影描寫",
                    "match": "long-circle-phrase",
                    "snippet": text[:90],
                })

        if glasses_count >= 4:
            findings.append({
                "file": fname,
                "pid": "glasses-freq",
                "severity": "info",
                "rule": f"Gate 2.5 節奏提示：本章 Clarissa 眼鏡提及達 {glasses_count} 次（>= 4），請確認未出現過度重複動作",
                "match": f"glasses={glasses_count}",
                "snippet": data.get("title", fname),
            })

    errors = [x for x in findings if x["severity"] == "error"]
    warnings = [x for x in findings if x["severity"] == "warning"]
    infos = [x for x in findings if x["severity"] == "info"]

    if json_out:
        print(json.dumps({
            "schema_version": bible["schema_version"],
            "chapters_scanned": len(files),
            "errors": errors,
            "warnings": warnings,
            "infos": infos,
        }, ensure_ascii=False, indent=2))
    else:
        print(f"Canon Linter v3.0 | Scanned {len(files)} chapter files against canon_bible.json v{bible['schema_version']}.")
        print(f"Summary: {len(errors)} errors, {len(warnings)} warnings, {len(infos)} info checks.")
        for sev_name, items in [("ERRORS", errors), ("WARNINGS", warnings), ("INFO", infos)]:
            if items:
                print(f"\n--- {sev_name} ({len(items)}) ---")
                for it in items:
                    print(f"[{it['file']}:{it['pid']}] ({it['match']}) {it['rule']}\n    -> {it['snippet']}")
    return 1 if errors else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Canon Linter v3.0 for 《灰燼助教》")
    ap.add_argument("--json", action="store_true", help="Output structured JSON report")
    args = ap.parse_args()
    sys.exit(lint_all(json_out=args.json))
