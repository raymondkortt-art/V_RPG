#!/usr/bin/env python3
"""Canon Linter v2.0 for 《灰燼助教》 based on user-approved tools/canon_bible.json."""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIBLE_PATH = os.path.join(ROOT, "tools", "canon_bible.json")
CHAPTERS_DIR = os.path.join(ROOT, "data", "chapters")


def strip_html(html: str) -> str:
    return re.sub(r"<[^>]+>", "", html)


def lint_all():
    with open(BIBLE_PATH, encoding="utf-8") as fp:
        bible = json.load(fp)

    rules = bible["terminology_and_formatting_rules"]["forbidden_substitutions"]
    pre_reveal = set(bible["knowledge_boundaries"]["athrun_true_identity"].get("season1_pre_reveal_chapters", ["ch01.json","v1_ch02.json","v1_ch03.json","v1_ch04.json","v1_ch05.json","ch02.json","interlude_01.json","v2_ch02.json","v2_ch03.json","v2_ch04.json","v2_ch05.json","ch03.json"]))

    files = sorted(glob.glob(os.path.join(CHAPTERS_DIR, "*.json")))
    findings = []

    for fpath in files:
        fname = os.path.basename(fpath)
        with open(fpath, encoding="utf-8") as fp:
            data = json.load(fp)
        html = data.get("html", "")
        # Split into paragraphs with data-pid where available
        paras = re.findall(r'<p[^>]*data-pid="([^"]+)"[^>]*>(.*?)</p>', html, flags=re.S)
        if not paras:
            paras = [("full", html)]

        for pid, raw_p in paras:
            if "canon-exception" in raw_p:
                continue
            text = strip_html(raw_p)

            # 1. Forbidden terminology / formatting rules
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

            # 2. Pre-Vol.15 identity leak check for Celestine / Sylphia (Season 1 Vol.1-9 + Vol.10-14)
            if fname in pre_reveal:
                if re.search(r"(Celestine|Sylphia)[^。！？\n]{0,25}(二皇子|緋紅彗星|Athrun Zala|Athrun Aurelia)", text):
                    findings.append({
                        "file": fname,
                        "pid": pid,
                        "severity": "warning",
                        "rule": "Vol.1–14（含 Season 1 全九卷）Celestine / Sylphia 尚未得知 Athrun 真實身份（請人工確認是否為旁白視角）",
                        "match": "identity-boundary",
                        "snippet": text[:90],
                    })

            # 3. Clarissa glasses check (only during research/blueprints)
            if "Clarissa" in text and "眼鏡" in text:
                findings.append({
                    "file": fname,
                    "pid": pid,
                    "severity": "info",
                    "rule": "Clarissa 細銀眼鏡僅於研究／看圖紙時配戴（請確認場景）",
                    "match": "Clarissa+眼鏡",
                    "snippet": text[:90],
                })

    errors = [x for x in findings if x["severity"] == "error"]
    warnings = [x for x in findings if x["severity"] == "warning"]
    infos = [x for x in findings if x["severity"] == "info"]

    print(f"Scanned {len(files)} chapter files against canon_bible.json v{bible['schema_version']}.")
    print(f"Summary: {len(errors)} errors, {len(warnings)} warnings, {len(infos)} info checks.")
    for sev_name, items in [("ERRORS", errors), ("WARNINGS", warnings), ("INFO", infos)]:
        if items:
            print(f"\n--- {sev_name} ({len(items)}) ---")
            for it in items:
                print(f"[{it['file']}:{it['pid']}] ({it['match']}) {it['rule']}\n    -> {it['snippet']}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(lint_all())
