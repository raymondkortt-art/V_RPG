#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
prose_audit.py — 《灰燼助教》Automated Prose, Pacing & Screen-Time Audit (v1.0)
Exact Python parity mirror of tools/prose_audit.mjs for GitHub Actions / Gemini App environments.

Non-blocking editorial diagnostic tool (exit 0 by default; use --strict to exit 1 on RED alerts).

Usage:
  python3 tools/prose_audit.py                       # Audit all volumes
  python3 tools/prose_audit.py --vol 5               # Audit Vol.5
  python3 tools/prose_audit.py --chapter v5_ch04     # Audit single chapter
  python3 tools/prose_audit.py --vol 5 --top 8       # Show top 8 hotspot paragraphs
  python3 tools/prose_audit.py --vol 5 --json        # Structured JSON output
  python3 tools/prose_audit.py --vol 6 --strict      # Exit 1 if RED alerts exist
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTERS_DIR = os.path.join(ROOT, "data", "chapters")
MANIFEST_PATH = os.path.join(ROOT, "data", "manifest.json")

CLICHE_RULES = [
    {
        "id": "eye_tic",
        "label": "眼眸描寫",
        "regex": re.compile(r"(?:祖母綠|紫羅蘭|金琥珀|湛藍|碧綠|冰藍|淡藍紫|金紅)?(?:眼眸|雙眸|眸底|眸光|美眸)"),
        "yellow": 5,
        "red": 8,
        "tip": "改用視線落點、停頓或手部小動作取代反覆描寫瞳色。",
    },
    {
        "id": "lip_arc",
        "label": "唇角／弧度",
        "regex": re.compile(r"唇角|嘴角[^。！？\n]{0,8}(?:揚起|勾起|微揚|弧度)|弧度"),
        "yellow": 5,
        "red": 7,
        "tip": "改以語氣停頓、端杯或輕嘆呈現笑意，少用「唇角揚起弧度」。",
    },
    {
        "id": "yimo",
        "label": "「一抹」口癖",
        "regex": re.compile(r"一抹"),
        "yellow": 4,
        "red": 6,
        "tip": "「一抹」密度過高，建議直接寫出具體神態或光影變化。",
    },
    {
        "id": "subtle_tic",
        "label": "微不可察／不動聲色",
        "regex": re.compile(r"微不可察|不動聲色|不著痕跡|若有所思|意味深長"),
        "yellow": 4,
        "red": 6,
        "tip": "用具體動作細節讓讀者自己察覺，不必旁白宣告「微不可察」。",
    },
    {
        "id": "simile_tic",
        "label": "彷彿／宛如比喻",
        "regex": re.compile(r"彷彿|宛如|猶如|恍若|如同"),
        "yellow": 6,
        "red": 9,
        "tip": "減少抽象比喻，改用現場真實聲音、溫度或氣味描寫。",
    },
    {
        "id": "silent_tic",
        "label": "無聲／悄然／緩緩",
        "regex": re.compile(r"無聲地|無聲|悄然|靜靜地|緩緩地|緩緩"),
        "yellow": 8,
        "red": 12,
        "tip": "副詞修飾偏多，刪去多餘副詞可讓動作更俐落。",
    },
    {
        "id": "tell_tic",
        "label": "旁白直白解釋（Tell）",
        "regex": re.compile(r"心中瞬間|心底暗自|頓時明白|心中頓時|不由得|不禁|心頭一震|心頭猛震|心裡暗想"),
        "yellow": 5,
        "red": 8,
        "tip": "減少心理總結旁白，留白給對話潛台詞與肢體停頓。",
    },
]

CORE_HEROINES = [
    ("Livia", re.compile(r"\bLivia\b")),
    ("Elena", re.compile(r"\bElena\b")),
    ("Celestine", re.compile(r"\bCelestine\b")),
    ("Sylphia", re.compile(r"\bSylphia\b")),
    ("Clarissa", re.compile(r"\bClarissa\b")),
    ("Olivia", re.compile(r"\bOlivia\b")),
]

KEY_ALLIES = [
    ("Shiro", re.compile(r"\bShiro\b")),
    ("Shin", re.compile(r"\bShin\b")),
    ("Luna", re.compile(r"\bLuna\b")),
    ("Theo", re.compile(r"\bTheo\b")),
    ("Leonhart", re.compile(r"\bLeonhart\b")),
    ("Hermann", re.compile(r"\bHermann\b")),
]

KEY_ANTAGONISTS = [
    ("Victor", re.compile(r"\bVictor\b")),
    ("Alistair", re.compile(r"\bAlistair\b")),
    ("Valerius", re.compile(r"\bValerius\b")),
    ("Aldric", re.compile(r"\bAldric\b")),
    ("Lucian", re.compile(r"\bLucian\b")),
    ("Valen", re.compile(r"\bValen\b")),
    ("Aerion", re.compile(r"\bAerion\b")),
    ("Vesper", re.compile(r"\bVesper\b")),
    ("Cassian", re.compile(r"\bCassian\b")),
]

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
TAG_RE = re.compile(r"<[^>]+>")
PARA_RE = re.compile(r"<p([^>]*)>([\s\S]*?)</p>")
PID_RE = re.compile(r'data-pid="([^"]+)"')
QUOTE_RE = re.compile(r"「[^」]*」|『[^』]*』")


def strip_html(text: str) -> str:
    return TAG_RE.sub("", text)


def count_cjk(text: str) -> int:
    return len(CJK_RE.findall(text))


def load_chapter_list() -> list:
    items = []
    vol_seq = {}
    if os.path.exists(MANIFEST_PATH):
        with open(MANIFEST_PATH, encoding="utf-8") as fp:
            manifest = json.load(fp)
        for ch in manifest.get("chapters", []):
            rel = (ch.get("file") or "").replace("\\", "/")
            abs_p = os.path.join(ROOT, rel)
            if os.path.exists(abs_p):
                vol = int(ch.get("vol") or 0)
                vol_seq[vol] = vol_seq.get(vol, 0) + 1
                title = ch.get("title") or ch.get("short_label") or ch.get("id")
                tm = re.search(r"第\s*(\d+)\s*章", str(title))
                ch_num = int(ch.get("ch_num") or 0) or (int(tm.group(1)) if tm else vol_seq[vol])
                items.append({
                    "id": ch.get("id") or os.path.splitext(os.path.basename(rel))[0],
                    "vol": vol,
                    "chNum": ch_num,
                    "title": title,
                    "rel": rel,
                    "abs": abs_p,
                })

    seen_abs = {os.path.abspath(x["abs"]) for x in items}
    if os.path.exists(CHAPTERS_DIR):
        for dirpath, dirnames, filenames in os.walk(CHAPTERS_DIR):
            dirnames.sort()
            for fn in sorted(filenames):
                if not fn.endswith(".json"):
                    continue
                abs_p = os.path.abspath(os.path.join(dirpath, fn))
                if abs_p in seen_abs:
                    continue
                rel = os.path.relpath(abs_p, ROOT).replace("\\", "/")
                vm = re.search(r"vol(\d+)", rel, re.I)
                cm = re.search(r"ch(\d+)", fn, re.I)
                items.append({
                    "id": fn[:-5],
                    "vol": int(vm.group(1)) if vm else 0,
                    "chNum": int(cm.group(1)) if cm else 0,
                    "title": fn,
                    "rel": rel,
                    "abs": abs_p,
                })
    items.sort(key=lambda x: (x["vol"], x["chNum"], x["rel"]))
    return items


def audit_chapter(meta: dict, top_n: int) -> dict:
    with open(meta["abs"], encoding="utf-8") as fp:
        data = json.load(fp)
    html = data.get("html") or ""
    title = data.get("title") or meta["title"]

    paras = []
    for idx, pm in enumerate(PARA_RE.finditer(html), start=1):
        attrs = pm.group(1) or ""
        pid_m = PID_RE.search(attrs)
        pid = pid_m.group(1) if pid_m else f"p_{idx}"
        text = strip_html(pm.group(2)).strip()
        cjk = count_cjk(text)
        if cjk == 0 and not text:
            continue
        quote_matches = QUOTE_RE.findall(text)
        dialogue_cjk = sum(count_cjk(q) for q in quote_matches)
        has_dialogue = len(quote_matches) > 0
        outside_dialogue_cjk = max(0, cjk - dialogue_cjk)
        paras.append({
            "index": len(paras),
            "pid": pid,
            "text": text,
            "cjk": cjk,
            "dialogueCjk": dialogue_cjk,
            "outsideDialogueCjk": outside_dialogue_cjk,
            "hasDialogue": has_dialogue,
        })

    total_cjk = sum(p["cjk"] for p in paras)
    total_dialogue_cjk = sum(p["dialogueCjk"] for p in paras)
    para_count = len(paras)
    avg_para_cjk = round(total_cjk / para_count, 1) if para_count else 0.0
    dialogue_ratio = round((total_dialogue_cjk / total_cjk) * 100.0, 1) if total_cjk else 0.0

    heavy_paras = [
        {"pid": p["pid"], "cjk": p["cjk"], "snippet": p["text"][:42] + ("…" if len(p["text"]) > 42 else "")}
        for p in sorted([p for p in paras if p["cjk"] >= 135], key=lambda x: -x["cjk"])[:top_n]
    ]

    max_narr_run = 0
    curr_run = 0
    run_start_pid = None
    narrative_walls = []
    for i, p in enumerate(paras):
        if not p["hasDialogue"]:
            if curr_run == 0:
                run_start_pid = p["pid"]
            curr_run += 1
            if curr_run > max_narr_run:
                max_narr_run = curr_run
        else:
            if curr_run >= 6:
                narrative_walls.append({"startPid": run_start_pid, "endPid": paras[i - 1]["pid"], "length": curr_run})
            curr_run = 0
            run_start_pid = None
    if curr_run >= 6:
        narrative_walls.append({"startPid": run_start_pid, "endPid": paras[-1]["pid"], "length": curr_run})

    banter_streaks = 0
    curr_banter = 0
    for p in paras:
        if p["hasDialogue"] and p["outsideDialogueCjk"] <= 40:
            curr_banter += 1
        else:
            if curr_banter >= 3:
                banter_streaks += 1
            curr_banter = 0
    if curr_banter >= 3:
        banter_streaks += 1

    first3 = paras[:3]
    cold_open_slow = len(first3) == 3 and all((not p["hasDialogue"]) and p["cjk"] >= 85 for p in first3)

    cliche_results = {}
    clusters = []
    scale = max(1.0, total_cjk / 10500.0)
    for rule in CLICHE_RULES:
        count = 0
        hit_pids = []
        hit_indices = []
        for p in paras:
            c = len(rule["regex"].findall(p["text"]))
            if c > 0:
                count += c
                hit_pids.append(p["pid"])
                for _ in range(c):
                    hit_indices.append({"idx": p["index"], "pid": p["pid"]})
        y_thresh = int(round(rule["yellow"] * scale))
        r_thresh = int(round(rule["red"] * scale))
        level = "RED" if count >= r_thresh else ("YELLOW" if count >= y_thresh else "OK")
        cliche_results[rule["id"]] = {
            "label": rule["label"],
            "count": count,
            "per10k": round((count / total_cjk) * 10000.0, 1) if total_cjk else 0.0,
            "level": level,
            "yellow": y_thresh,
            "red": r_thresh,
            "tip": rule["tip"],
            "samplePids": hit_pids[:top_n],
        }
        i = 0
        while i <= len(hit_indices) - 3:
            if hit_indices[i + 2]["idx"] - hit_indices[i]["idx"] <= 4:
                clusters.append({
                    "rule": rule["label"],
                    "startPid": hit_indices[i]["pid"],
                    "endPid": hit_indices[i + 2]["pid"],
                })
                i += 3
            else:
                i += 1

    full_text = "\n".join(p["text"] for p in paras)
    cast = {
        "heroines": {name: len(rx.findall(full_text)) for name, rx in CORE_HEROINES},
        "allies": {name: len(rx.findall(full_text)) for name, rx in KEY_ALLIES},
        "antagonists": {name: len(rx.findall(full_text)) for name, rx in KEY_ANTAGONISTS},
    }

    alerts = []
    if avg_para_cjk > 95:
        alerts.append({"level": "RED", "code": "para-avg", "msg": f"均段字數 {avg_para_cjk} 字過重（建議 65–78 字）"})
    elif avg_para_cjk > 82:
        alerts.append({"level": "YELLOW", "code": "para-avg", "msg": f"均段字數 {avg_para_cjk} 字偏長（建議 65–78 字）"})

    if dialogue_ratio < 18:
        alerts.append({"level": "RED", "code": "dialogue-low", "msg": f"對話占比僅 {dialogue_ratio}%（過低，建議 ≥ 22%，日常章 ≥ 35%）"})
    elif dialogue_ratio < 22:
        alerts.append({"level": "YELLOW", "code": "dialogue-low", "msg": f"對話占比 {dialogue_ratio}% 略低於 22% 門檻"})

    if max_narr_run >= 8:
        alerts.append({"level": "RED", "code": "narr-wall", "msg": f"最長連續無對話段落達 {max_narr_run} 段（手機閱讀易疲乏）"})
    elif max_narr_run >= 6:
        alerts.append({"level": "YELLOW", "code": "narr-wall", "msg": f"存在 {len(narrative_walls)} 處連續 6+ 段無對話區間（最長 {max_narr_run} 段）"})

    if cold_open_slow:
        alerts.append({"level": "YELLOW", "code": "cold-open", "msg": "前 3 段皆為長段無對話旁白，建議改由現場衝突或對話冷開頭"})
    if len(heavy_paras) >= 4:
        alerts.append({"level": "YELLOW", "code": "heavy-paras", "msg": f"含 {len(heavy_paras)} 個超過 135 字的長段文字牆"})

    for cid, r in cliche_results.items():
        pid_hint = f" | 範例: {', '.join(r['samplePids'])}" if r["samplePids"] else ""
        if r["level"] == "RED":
            alerts.append({"level": "RED", "code": cid, "msg": f"{r['label']} 達 {r['count']} 次（門檻 < {r['red']}；{r['tip']}{pid_hint}）"})
        elif r["level"] == "YELLOW":
            alerts.append({"level": "YELLOW", "code": cid, "msg": f"{r['label']} {r['count']} 次（略高，建議壓在 {r['yellow'] - 1} 次以內{pid_hint}）"})

    red_count = sum(1 for a in alerts if a["level"] == "RED")
    yellow_count = sum(1 for a in alerts if a["level"] == "YELLOW")
    if red_count >= 3:
        grade = "C"
    elif red_count >= 1 or yellow_count >= 4:
        grade = "B"
    elif yellow_count >= 2:
        grade = "A"
    else:
        grade = "S"

    return {
        "id": meta["id"],
        "vol": meta["vol"],
        "chNum": meta["chNum"],
        "rel": meta["rel"],
        "title": title,
        "grade": grade,
        "metrics": {
            "totalCjk": total_cjk,
            "paraCount": para_count,
            "avgParaCjk": avg_para_cjk,
            "dialogueRatio": dialogue_ratio,
            "maxNarrRun": max_narr_run,
            "banterStreaks": banter_streaks,
            "coldOpenSlow": cold_open_slow,
        },
        "cliches": cliche_results,
        "clusters": clusters[:top_n],
        "heavyParas": heavy_paras,
        "narrativeWalls": narrative_walls[:top_n],
        "cast": cast,
        "alerts": alerts,
        "redCount": red_count,
        "yellowCount": yellow_count,
    }


def analyze_volumes(reports: list) -> dict:
    by_vol = {}
    for r in reports:
        by_vol.setdefault(r["vol"], []).append(r)

    vol_summaries = []
    for v in sorted(by_vol.keys()):
        chs = by_vol[v]
        total_cjk = sum(c["metrics"]["totalCjk"] for c in chs)
        avg_dialogue = round(sum(c["metrics"]["dialogueRatio"] for c in chs) / len(chs), 1)
        avg_para = round(sum(c["metrics"]["avgParaCjk"] for c in chs) / len(chs), 1)
        hero_totals = {name: sum(c["cast"]["heroines"].get(name, 0) for c in chs) for name, _ in CORE_HEROINES}
        ant_totals = {}
        parachute = []
        for name, _ in KEY_ANTAGONISTS:
            tot = sum(c["cast"]["antagonists"].get(name, 0) for c in chs)
            ant_totals[name] = tot
            if len(chs) >= 6:
                early = sum(c["cast"]["antagonists"].get(name, 0) for c in chs[:4])
                late = sum(c["cast"]["antagonists"].get(name, 0) for c in chs[4:])
                if early == 0 and late >= 6:
                    parachute.append({"name": name, "lateMentions": late})
        vol_summaries.append({
            "vol": v,
            "chapters": len(chs),
            "totalCjk": total_cjk,
            "avgPara": avg_para,
            "avgDialogue": avg_dialogue,
            "heroTotals": hero_totals,
            "antTotals": ant_totals,
            "zeroHeroines": [k for k, n in hero_totals.items() if n == 0],
            "parachuteAntagonists": parachute,
        })

    cooldown_alerts = []
    for i in range(1, len(vol_summaries)):
        prev = vol_summaries[i - 1]
        curr = vol_summaries[i]
        if curr["vol"] == prev["vol"] + 1:
            for name, _ in CORE_HEROINES:
                if prev["heroTotals"].get(name, 0) == 0 and curr["heroTotals"].get(name, 0) == 0:
                    cooldown_alerts.append({
                        "character": name,
                        "vols": [prev["vol"], curr["vol"]],
                        "msg": f"{name} 在 Vol.{prev['vol']} 與 Vol.{curr['vol']} 連續兩卷零提及（建議以短訊／書信自然保溫）",
                    })
    return {"volSummaries": vol_summaries, "cooldownAlerts": cooldown_alerts}


def print_text_report(reports: list, summary: dict) -> None:
    print("=" * 72)
    print(f" 《灰燼助教》自動化文風與節奏體檢報表 (prose_audit v1.0 | 共 {len(reports)} 章)")
    print("=" * 72 + "\n")
    for r in reports:
        m = r["metrics"]
        badge = f"[RED:{r['redCount']} YEL:{r['yellowCount']}]" if r["redCount"] else (f"[YEL:{r['yellowCount']}]" if r["yellowCount"] else "[CLEAN]")
        print(f"■ Vol.{r['vol']} Ch.{r['chNum']} ({r['id']}) | 評級 {r['grade']} {badge} | {r['title']}")
        print(f"  字數: {m['totalCjk']} CJK | 段落: {m['paraCount']} (均 {m['avgParaCjk']} 字) | 對話比: {m['dialogueRatio']}% | 最長無對話: {m['maxNarrRun']} 段 | 快打對話串: {m['banterStreaks']}")
        tic_line = " | ".join(
            f"{c['label']}:{c['count']}{'!' if c['level'] == 'RED' else ('*' if c['level'] == 'YELLOW' else '')}"
            for c in r["cliches"].values()
        )
        print(f"  口癖: {tic_line}")
        for a in r["alerts"]:
            print(f"  [{a['level']}] {a['msg']}")
        if r["clusters"]:
            print("  [密集叢集] " + ", ".join(f"{c['rule']}({c['startPid']}~{c['endPid']})" for c in r["clusters"]))
        if r["narrativeWalls"]:
            print("  [長旁白牆] " + ", ".join(f"{w['startPid']}~{w['endPid']}({w['length']}段)" for w in r["narrativeWalls"]))
        if r["heavyParas"]:
            print("  [超長段落] " + ", ".join(f"{h['pid']}({h['cjk']}字)" for h in r["heavyParas"]))
        print()

    print("-" * 72)
    print(" 分卷總覽與角色曝光冷卻掃描")
    print("-" * 72)
    for vs in summary["volSummaries"]:
        hero_str = " ".join(f"{k}:{n}" for k, n in vs["heroTotals"].items())
        print(f"Vol.{vs['vol']} ({vs['chapters']}章 | {vs['totalCjk']} CJK | 均段 {vs['avgPara']} | 對話 {vs['avgDialogue']}%)")
        print(f"  核心女主曝光: {hero_str}")
        if vs["zeroHeroines"]:
            print(f"  [本卷缺席] {', '.join(vs['zeroHeroines'])}")
        if vs["parachuteAntagonists"]:
            print("  [後段集中登場／請確認是否為下卷鉤子] " + ", ".join(f"{p['name']}(前4章0次→後2章{p['lateMentions']}次)" for p in vs["parachuteAntagonists"]))
    if summary["cooldownAlerts"]:
        print("\n[跨卷冷卻警報]")
        for c in summary["cooldownAlerts"]:
            print(f"  - {c['msg']}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Automated Prose & Pacing Audit for 《灰燼助教》")
    ap.add_argument("--vol", type=int, default=None, help="Filter by volume number")
    ap.add_argument("--chapter", type=str, default=None, help="Filter by chapter id/filename")
    ap.add_argument("--top", type=int, default=5, help="Max hotspot entries per chapter")
    ap.add_argument("--json", action="store_true", help="Output JSON report")
    ap.add_argument("--strict", action="store_true", help="Exit 1 if any RED alerts exist")
    args = ap.parse_args()

    chapters = load_chapter_list()
    if args.vol is not None:
        chapters = [c for c in chapters if c["vol"] == args.vol]
    if args.chapter:
        target = args.chapter.replace(".json", "").lower()
        chapters = [c for c in chapters if c["id"].lower() == target or os.path.splitext(os.path.basename(c["rel"]))[0].lower() == target]
    if not chapters:
        print("No matching chapters found.", file=sys.stderr)
        return 1

    reports = [audit_chapter(meta, max(1, args.top)) for meta in chapters]
    summary = analyze_volumes(reports)
    total_red = sum(r["redCount"] for r in reports)

    if args.json:
        print(json.dumps({
            "tool": "prose_audit",
            "version": "1.0",
            "totalChapters": len(reports),
            "totalRed": total_red,
            "reports": reports,
            "summary": summary,
        }, ensure_ascii=False, indent=2))
    else:
        print_text_report(reports, summary)

    return 1 if (args.strict and total_red > 0) else 0


if __name__ == "__main__":
    sys.exit(main())
