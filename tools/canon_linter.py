#!/usr/bin/env python3
"""
Deterministic Canon & Structural Linter for 《灰燼助教》 (Vol.1 - Vol.6, 26 chapters).
Reads tools/canon_bible.json as Single Source of Truth (SSOT).
Usage:
  python3 tools/canon_linter.py                # scan all 26 chapters
  python3 tools/canon_linter.py ch06.json ...  # scan specific chapters
"""
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIBLE_PATH = os.path.join(ROOT, "tools", "canon_bible.json")
CH_DIR = os.path.join(ROOT, "data", "chapters")


class TagChecker(HTMLParser):
    VOID = {"img", "br", "hr", "input", "meta", "link"}

    def __init__(self):
        super().__init__()
        self.stack = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"Mismatch </{tag}> vs {self.stack[-1] if self.stack else None}")
        else:
            self.stack.pop()


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def count_cjk(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s))


def mask_preserved(s, preserved):
    for i, phrase in enumerate(preserved):
        s = s.replace(phrase, f"___PRESERVED_{i}___")
    return s


def main():
    bible = json.load(open(BIBLE_PATH, "r", encoding="utf-8"))
    target_files = set(sys.argv[1:]) if len(sys.argv) > 1 else None

    max_p_cjk = bible["limits"]["max_paragraph_cjk"]
    stutter_min = bible["limits"]["stutter_min_cjk"]
    adj_min = bible["limits"]["adjacent_overlap_cjk"]
    preserved = bible["preserved_cjk_latin_spaces"]
    simp_chars = set(bible["simplified_only_chars"])

    BAD_PUNCT_RE = re.compile(r"。！|，！|。。|「。|；</p>|……」，|；」|「[^」]*「|，。|。，|！。|？。")
    EXTRA_SPACE_RE = re.compile(r"[\u4e00-\u9fff] [A-Za-z0-9]|[A-Za-z0-9] [\u4e00-\u9fff]")
    INLINE_TAG_SPACE_RE = re.compile(
        r"[\u4e00-\u9fff][ \t]+<(?:strong|em|b|i|span)[^>]*>[A-Za-z0-9]|"
        r"[A-Za-z0-9]+</(?:strong|em|b|i|span)>[ \t]+[\u4e00-\u9fff]"
    )

    findings = []
    totals = {"chapters": 0, "p": 0, "cjk": 0, "bricks": 0, "em_dash": 0}

    for ch in bible["chapters_ordered"]:
        fn = ch["file"]
        if target_files and fn not in target_files:
            continue
        fp = os.path.join(CH_DIR, fn)
        if not os.path.exists(fp):
            findings.append(("P0", fn, "FILE", "Missing chapter file"))
            continue

        totals["chapters"] += 1
        d = json.load(open(fp, "r", encoding="utf-8"))
        h = d["html"]

        # 1. HTML tag balance
        tc = TagChecker()
        tc.feed(h)
        if tc.errors or tc.stack:
            findings.append(("P0", fn, "HTML", f"Tag errors={tc.errors}, unclosed={tc.stack}"))

        # 2. Stray <div class="cd-line"></div> outside chapter-divider
        if re.search(r'</p>\s*<div class="cd-line"></div>', h):
            findings.append(("P1", fn, "HTML", "Stray <div class=\"cd-line\"></div> outside .chapter-divider"))

        # 3. CG figure structure & monotonic CG numbering
        cg_nums = []
        for fm in re.finditer(r'<figure\b[^>]*class="cg-figure"[^>]*>(.*?)</figure>', h, re.S):
            f_inner = fm.group(1)
            if "<figcaption" not in f_inner or "點擊全螢幕放大" not in f_inner:
                findings.append(("P1", fn, "CG_FIG", f"Missing figcaption or zoom span: {f_inner[:80]}"))
            nm = re.search(r"彩頁\s*CG\s*(\d+)", f_inner)
            if nm:
                cg_nums.append(int(nm.group(1)))
        if cg_nums and cg_nums != sorted(cg_nums):
            findings.append(("P1", fn, "CG_NUM", f"Non-monotonic CG numbering: {cg_nums}"))

        # 4. <h3>, <figcaption>, alt, data-lb-cap spacing & simplified chars
        for hm in re.finditer(r"<(h3|figcaption)\b[^>]*>(.*?)</\1>", h, re.S):
            htxt = strip_tags(hm.group(2))
            htmp = mask_preserved(htxt, preserved)
            if EXTRA_SPACE_RE.search(htmp):
                findings.append(("P2", fn, f"<{hm.group(1)}>", f"CJK-Latin space: {EXTRA_SPACE_RE.findall(htmp)} in {htxt[:60]}"))
            for rule in bible["global_forbidden_terms"]:
                if re.search(rule["pattern"], htxt):
                    findings.append(("P0", fn, f"<{hm.group(1)}>", f"Forbidden '{rule['pattern']}' in caption/heading: {rule['reason']}"))
        for am in re.finditer(r'(alt|data-lb-cap)="([^"]+)"', h):
            atxt = am.group(2)
            atmp = mask_preserved(atxt, preserved)
            if EXTRA_SPACE_RE.search(atmp):
                findings.append(("P2", fn, am.group(1), f"CJK-Latin space: {EXTRA_SPACE_RE.findall(atmp)} in {atxt[:60]}"))

        # 5. Inline tag-adjacent CJK-Latin spaces
        for tm in INLINE_TAG_SPACE_RE.finditer(h):
            seg = tm.group(0)
            if not re.search(r"Alex</(?:strong|em|b|i|span)>[ \t]+(?:助|閣|老)", seg):
                findings.append(("P2", fn, "INLINE_TAG", f"Tag-adjacent CJK-Latin space: {seg}"))

        # 6. Per-paragraph checks
        pids = set()
        prev_cjk_str = ""
        prev_pid = ""
        for m in re.finditer(r"<p\b([^>]*)>(.*?)</p>", h, re.S):
            totals["p"] += 1
            attrs, inner = m.group(1), m.group(2)
            pm = re.search(r'data-pid="([^"]+)"', attrs)
            if not pm:
                findings.append(("P0", fn, "NO_PID", f"Paragraph missing data-pid: {strip_tags(inner)[:40]}"))
                pid = "NO_PID"
            else:
                pid = pm.group(1)
                if pid in pids:
                    findings.append(("P0", fn, pid, "Duplicate data-pid"))
                pids.add(pid)

            txt = strip_tags(inner)
            cjk_n = count_cjk(txt)
            totals["cjk"] += cjk_n
            totals["em_dash"] += txt.count("——")

            if cjk_n > max_p_cjk:
                totals["bricks"] += 1
                findings.append(("P1", fn, pid, f"Brick paragraph ({cjk_n} CJK > {max_p_cjk})"))

            if BAD_PUNCT_RE.search(inner + "</p>"):
                findings.append(("P1", fn, pid, f"Bad punctuation: {BAD_PUNCT_RE.findall(inner + '</p>')}"))

            for lq, rq in [("「", "」"), ("『", "』"), ("（", "）"), ("《", "》")]:
                if txt.count(lq) != txt.count(rq):
                    findings.append(("P0", fn, pid, f"Unbalanced {lq}{rq}"))

            # Global forbidden terms
            for rule in bible["global_forbidden_terms"]:
                if re.search(rule["pattern"], txt):
                    findings.append(("P0", fn, pid, f"Forbidden '{rule['pattern']}': {rule['reason']}"))

            # Simplified-only Chinese leak check
            leaks = sorted({c for c in txt if c in simp_chars})
            if leaks:
                findings.append(("P1", fn, pid, f"Simplified-Chinese char leak: {''.join(leaks)}"))

            # Stutter check
            st = re.search(rf"([\u4e00-\u9fff]{{{stutter_min},}})\1", txt)
            if st:
                findings.append(("P1", fn, pid, f"Intra-paragraph stutter: {st.group(1)}"))

            # CJK-Latin spacing
            tmp = mask_preserved(txt, preserved)
            if re.search(r"Alex(助教|閣下|老師)", tmp):
                findings.append(("P1", fn, pid, "Missing required space after Alex before 助教/閣下/老師"))
            if EXTRA_SPACE_RE.search(tmp):
                findings.append(("P2", fn, pid, f"Extra CJK-Latin space: {EXTRA_SPACE_RE.findall(tmp)}"))

            # Entity-proximity canon rules
            for er in bible["entity_proximity_rules"]:
                if "max_idx_exclusive" in er and ch["idx"] >= er["max_idx_exclusive"]:
                    continue
                if any(ex in txt for ex in er.get("exclude_if_paragraph_has", [])):
                    continue
                for em in re.finditer(er["entity"], txt):
                    lo = max(0, em.start() - er["window"])
                    hi = min(len(txt), em.end() + er["window"])
                    win_txt = txt[lo:hi]
                    fm_bad = re.search(er["forbidden"], win_txt)
                    if fm_bad:
                        findings.append(("P0", fn, pid, f"[{er['id']}] '{fm_bad.group(0)}' near '{em.group(0)}': {er['reason']}"))
                        break

            # Knowledge boundary rules
            for kb in bible["knowledge_boundaries"]:
                if ch["idx"] < kb["max_idx_exclusive"]:
                    if any(ex in txt for ex in kb.get("exclude_if_paragraph_has", [])):
                        continue
                    if re.search(kb["entity"], txt) and re.search(kb["forbidden_in_same_paragraph"], txt):
                        findings.append(("P0", fn, pid, f"[{kb['id']}] {kb['reason']}"))

            # Adjacent paragraph 7-gram CJK overlap
            cjk_only = "".join(re.findall(r"[\u4e00-\u9fff]", txt))
            if prev_cjk_str and len(cjk_only) >= adj_min:
                for i in range(len(cjk_only) - adj_min + 1):
                    gram = cjk_only[i : i + adj_min]
                    if gram in prev_cjk_str:
                        findings.append(("P2", fn, f"{prev_pid}->{pid}", f"Adjacent {adj_min}-char overlap: '{gram}'"))
                        break
            prev_cjk_str = cjk_only
            prev_pid = pid

    by_sev = {"P0": 0, "P1": 0, "P2": 0}
    for sev, *_ in findings:
        by_sev[sev] = by_sev.get(sev, 0) + 1

    print(
        f"LINTER SUMMARY: {totals['chapters']} chapters | {totals['p']} <p> | {totals['cjk']:,} CJK | "
        f"bricks={totals['bricks']} | em_dash={totals['em_dash']} | "
        f"P0={by_sev['P0']} P1={by_sev['P1']} P2={by_sev['P2']}"
    )
    for sev, fn, loc, msg in findings:
        print(f"  [{sev}] {fn}:{loc} — {msg}")


if __name__ == "__main__":
    main()
