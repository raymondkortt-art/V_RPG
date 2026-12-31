#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SSOT Web Synchronizer v2.0 for 《灰燼助教》 (Ashen Instructor)
Synchronizes index.html, sw.js, and data/manifest.json from:
  - Single APP_VERSION + CANON_VERSION
  - Actual chapter JSON files under data/chapters/
  - Actual assets under assets/*.webp (falls back to manifest.json assets when assets/ is absent)

Usage:
  python3 tools/sync_web.py           # Sync all files in-place
  python3 tools/sync_web.py --check   # Verify zero drift (exit 1 on mismatch)
"""
import argparse
import glob
import html as html_lib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_version_ssot():
    bible_path = os.path.join(ROOT, "settings", "canon_bible.json")
    app_ver, canon_ver = "5.0.0", "3.0.0"
    if os.path.exists(bible_path):
        try:
            with open(bible_path, encoding="utf-8") as fp:
                bible = json.load(fp)
            app_ver = str(bible.get("app_version") or app_ver)
            canon_ver = str(bible.get("schema_version") or canon_ver)
        except Exception:
            pass
    return app_ver, canon_ver


APP_VERSION, CANON_VERSION = load_version_ssot()

VOLUME_DEFS = [
    {
        "vol": 1,
        "tab_label": "Vol.1 灰色商港",
        "spec_title": "灰色商港篇",
        "title": "蒼銀助教與灰色商港",
        "gal_cat": "vol1",
        "gal_label": "Vol.1・蒼銀助教與灰色商港",
        "chapters": [
            ("ch01", "第 1 章｜秋雨講堂與藍銀胸針", "v3精修"),
            ("v1_ch02", "第 2 章｜檔案室與夜雨運河橋", "v3精修"),
            ("v1_ch03", "第 3 章｜魔劍課堂與海岸啟程", "v3精修"),
            ("v1_ch04", "第 4 章｜港霧與銀葉精靈", "v3精修"),
            ("v1_ch05", "第 5 章｜天平茶室與月下狐影", "v3精修"),
            ("ch02", "第 6 章｜暴風碼頭與破曉霜龍", "v3精修"),
        ],
    },
    {
        "vol": 2,
        "tab_label": "Vol.2 白銀峽谷",
        "spec_title": "白銀峽谷篇",
        "title": "白銀峽谷與無署名舊信",
        "gal_cat": "vol2",
        "gal_label": "Vol.2・白銀峽谷與無署名舊信",
        "chapters": [
            ("interlude_01", "第 1 章｜霜龍新房客與溫室微光", "v3精修"),
            ("v2_ch02", "第 2 章｜北麓實訓與三線快陣", "v3精修"),
            ("v2_ch03", "第 3 章｜盤山石道與灰杉鎮夜襲", "v3精修"),
            ("v2_ch04", "第 4 章｜迎賓夜宴與二樓紅披風", "v3精修"),
            ("v2_ch05", "第 5 章｜引水古道與逆向停機閥", "v3精修"),
            ("ch03", "第 6 章｜議事廳攤牌與無聲拼圖", "v3精修"),
        ],
    },
    {
        "vol": 3,
        "tab_label": "Vol.3 諾爾蘭公國",
        "spec_title": "諾爾蘭公國篇",
        "title": "諾爾蘭自由騎士公國篇",
        "gal_cat": "vol3",
        "gal_label": "Vol.3・諾爾蘭自由騎士公國篇",
        "chapters": [
            ("v3_ch01", "第 1 章｜蒼銀評核與北境封蠟", "v3精修"),
            ("v3_ch02", "第 2 章｜鐵盾軍需與暗室調包", "v3精修"),
            ("v3_ch03", "第 3 章｜灰石界碑與雙線誘餌", "v3精修"),
            ("v3_ch04", "第 4 章｜血雪峽口與陣爐截擊", "v3精修"),
            ("v3_ch05", "第 5 章｜雙層封蠟與風雪法庭", "v3精修"),
            ("v3_ch06", "第 6 章｜雪後授獎與翠霧急信", "v3精修"),
        ],
    },
    {
        "vol": 4,
        "tab_label": "Vol.4 翠霧聖樹",
        "spec_title": "翠霧聖樹篇",
        "title": "翠霧聖樹篇",
        "gal_cat": "vol4",
        "gal_label": "Vol.4・翠霧聖樹篇",
        "chapters": [
            ("v4_ch01", "第 1 章｜翠霧林界的銀葉迎賓與古禮發難", "v3精修"),
            ("v4_ch02", "第 2 章｜聖樹下層的翠光殘卷與暗脈異音", "v3精修"),
            ("v4_ch03", "第 3 章｜禁魔古禮三試煉與銀葉決鬥", "v3精修"),
            ("v4_ch04", "第 4 章｜月下露台的百年之約與暗流突襲", "v3精修"),
            ("v4_ch05", "第 5 章｜紫蝕根窟、封魔寒傷與〈翠脈共鳴〉", "v3精修"),
            ("v4_ch06", "第 6 章｜翠葉新生、傲嬌認可與法塔密函", "v3精修"),
        ],
    },
    {
        "vol": 5,
        "tab_label": "Vol.5 阿爾卡迪亞",
        "spec_title": "阿爾卡迪亞法塔篇",
        "title": "阿爾卡迪亞法塔與索爾維亞篇",
        "gal_cat": "vol5",
        "gal_label": "Vol.5・阿爾卡迪亞法塔與索爾維亞篇",
        "chapters": [
            ("v5_ch01", "第 1 章｜水上星塔、舊日同窗與沉默的傳票", "v5完稿"),
            ("v5_ch02", "第 2 章｜三行粉筆、星軌反殺與南境急報", "v5完稿"),
            ("v5_ch03", "第 3 章｜赤岩關隘、明碼廣播與三色火漆", "v5完稿"),
            ("v5_ch04", "第 4 章｜截殺的血書、暗房收網與共犯的沉默", "v5完稿"),
            ("v5_ch05", "第 5 章｜五門長城、逆相寒痛與深淵之潮", "v5完稿"),
            ("v5_ch06", "第 6 章｜赤岩星夜、未說出口的心意與王宮紅蠟", "v5完稿"),
        ],
    },
    {
        "vol": 6,
        "tab_label": "Vol.6 王都危城・起",
        "spec_title": "王都危城政變篇・起",
        "title": "王都危城政變篇・起（入局與暗棋）",
        "gal_cat": "vol6",
        "gal_label": "Vol.6・王都危城政變篇・起",
        "chapters": [
            ("v6_ch01", "第 1 章｜紅蠟傳票、南西爾維亞門與四派棋盤", "v6連載"),
            ("v6_ch02", "第 2 章｜甜品街的午後、紅燭酒館與異常麥價", "v6連載"),
            ("v6_ch03", "第 3 章｜微服花廊、姊弟交鋒與十四日紅線", "v6連載"),
            ("v6_ch04", "第 4 章｜克勞德公爵家宴與冰冷的最優解", "v6連載"),
            ("v6_ch05", "第 5 章｜公爵千金的鋒芒與暗巷折影", "v6連載"),
            ("v6_ch06", "第 6 章｜黑市投餌、無聲的攝政詔書", "v6連載"),
        ],
    },
]

ROADMAP_ARCS = [
    {
        "arc": "Season 1 · Vol.1",
        "title": "艾斯特蘭商港篇（第 1–6 章｜已完結）",
        "status": "live",
        "spotlight": "Alex (Athrun) · Elena · Livia · Celestine · Sylphia · Shiro",
    },
    {
        "arc": "Season 1 · Vol.2",
        "title": "白銀峽谷會盟篇（第 1–6 章｜已完結）",
        "status": "live",
        "spotlight": "Alex (Athrun) · Celestine · Livia · Elena · Leonhart · Edwin · Olivia",
    },
    {
        "arc": "Season 1 · Vol.3",
        "title": "諾爾蘭邊防評核篇（第 1–6 章｜已完結）",
        "status": "live",
        "spotlight": "Alex (Athrun) · Clarissa · Celestine · Shin · Julian · Luna · Elena · Livia",
    },
    {
        "arc": "Season 1 · Vol.4",
        "title": "翠霧聖樹篇（第 1–6 章｜已完結）",
        "status": "live",
        "spotlight": "Sylphia 主場 · Clarissa · Elena〈翠脈共鳴〉· Livia · Celestine · Aerion",
    },
    {
        "arc": "Season 1 · Vol.5",
        "title": "阿爾卡迪亞法塔與索爾維亞篇（第 1–6 章｜已完結）",
        "status": "live",
        "spotlight": "Clarissa 主場 · Valen Ashbourne · 公開聽證反殺 · 索爾維亞明碼釣內鬼 · 五門長城",
    },
    {
        "arc": "Season 1 · Vol.6",
        "title": "王都危城政變篇・起（第 1 章連載中）",
        "status": "live",
        "spotlight": "Celestine × Olivia · Lucian · Theo 兄弟重逢 · 南西爾維亞門百人紅線 · 十四日攝政倒數",
    },
    {
        "arc": "Season 1 · Vol.7–9",
        "title": "王都危城政變篇・承轉合（第一季終章大事件｜規劃中）",
        "status": "planned",
        "spotlight": "假面夜宴 · Clarissa 懷疑階梯 3 · Alistair 敗局 · 王都圍城 · 北境奇兵",
    },
    {
        "arc": "Season 2 · Vol.10–20",
        "title": "卡爾德山脈、聖冠商邦、中段揭面與《Justice》歸位篇（規劃中）",
        "status": "planned",
        "spotlight": "Mira 強化外袍 · 聖冠商貿聯邦 · Sebastian · Leonhart 歸還《Justice》 · Celestine／Livia／Elena 揭面",
    },
    {
        "arc": "Season 3 · Vol.21–30",
        "title": "東南魔族守門線、大型魔獸潮與議庭總攻篇（規劃中）",
        "status": "planned",
        "spotlight": "東南五門魔族防線 · 索爾維亞協防 · Damian 終極對決 · Alistair 救贖線",
    },
    {
        "arc": "Season 4 · Vol.31–40",
        "title": "古龍心核真相、六族聯合決戰與新秩序終章（規劃中）",
        "status": "planned",
        "spotlight": "Shiro 古龍源流 · Clarissa 大法師突破 · 決戰《灰燼議庭》議主 · 全線終極回收",
    },
]

COVER_ITEMS = [
    ("cover", "全系列主視覺封面 · 《灰燼助教》典藏版", "Key Art"),
    ("cover_season1", "第一季主視覺海報 · 《蒼銀學園至王都風雲》（Vol.1–Vol.9）", "Season 1"),
    ("cover_vol1", "Vol.1 單卷封面 · 《灰色商港篇》", "Vol.1 Cover"),
    ("cover_vol2", "Vol.2 單卷封面 · 《白銀峽谷篇》", "Vol.2 Cover"),
    ("cover_vol3", "Vol.3 單卷封面 · 《諾爾蘭公國篇》", "Vol.3 Cover"),
    ("cover_vol4", "Vol.4 單卷封面 · 《翠霧聖樹篇》", "Vol.4 Cover"),
    ("cover_vol5", "Vol.5 單卷封面 · 《阿爾卡迪亞法塔與索爾維亞篇》", "Vol.5 Cover"),
    ("cover_vol6", "Vol.6 單卷封面 · 《王都危城政變篇・起》", "Vol.6 Cover"),
]

BONUS_ITEMS = [
    ("cg_summer_bonus", "COLLECTOR'S BONUS · 艾斯特蘭夏日時光（Elena × Livia × Celestine）", "Bonus", True),
    ("bg_archive", "舞台背景 · 雨後蒼銀學院東翼檔案室", "Scene", False),
]

ARMORY_ITEMS = [
    ("s_factions_crests", "紋章設定 01 · 大陸八大王室與核心陣營紋章資料集", "Heraldry"),
    ("s_royal_noble_seals", "紋章設定 02 · 薩拉王室個人印記＆最高爵位家徽資料集", "Royal Seals"),
    ("s_ashen_gear_magic", "裝備設定 01 · Athrun《蒼穹灰燼外袍》＆三大固有魔法設定表", "Gear"),
    ("s_equip_athrun_weapons", "裝備設定 02 · Athrun 武器演進（啞光影色短刃／銀樺木杖／《JUSTICE》）", "Armory"),
    ("s_equip_heroines_core", "裝備設定 03 · 核心女主專屬武裝（霜羽長劍／翠風弓刀／古代殘卷／星軌折疊儀）", "Armory"),
    ("s_equip_allies_academy", "裝備設定 04 · 學院與聖樹盟友武裝（蒼銀天秤權杖／誓盾王劍／水紋杖／聖樹杖）", "Armory"),
    ("s_equip_rivals_imperial", "裝備設定 05 · 帝國・王都勁敵與國寶神裝（銀槍蒼穹貫／黑曜三核／王冠聖盾大劍）", "Relics"),
]

WORLD_ITEMS = [
    ("bg_harbor_estelan", "舞台空鏡 01 · 艾斯特蘭邊境商港（雨夜石橋與蒸汽船塢）", "Vol.1"),
    ("loc_academy", "地點設定 01 · 蒼銀中立學院都市 × 東翼檔案室 × 運河石橋", "World"),
    ("loc_gorge_seal", "地點設定 02 · 艾斯特蘭商港 × 白銀峽谷要塞 × 王都地下古龍封印", "World"),
    ("s_pet_shiro", "夥伴設定 · Shiro（蒼銀霜幼龍三階段成長演化）", "Pet"),
]


def discover_assets(existing_manifest: dict, disk_only: bool = False):
    merged = {} if disk_only else dict(existing_manifest.get("assets") or {})
    disk_files = sorted(glob.glob(os.path.join(ROOT, "assets", "*.webp")))
    for p in disk_files:
        merged[os.path.splitext(os.path.basename(p))[0]] = f"assets/{os.path.basename(p)}"
    sorted_map = dict(sorted(merged.items()))
    if disk_only:
        source = "disk_only"
    elif disk_files and (existing_manifest.get("assets") or {}):
        source = "merged"
    elif disk_files:
        source = "disk"
    else:
        source = "manifest_fallback"
    return sorted_map, source


def resolve_chapter_file(vol_num: int, cid: str):
    vol_folder = f"vol{vol_num:02d}"
    nested_abs = os.path.join(ROOT, "data", "chapters", vol_folder, f"{cid}.json")
    if os.path.exists(nested_abs):
        return nested_abs, f"data/chapters/{vol_folder}/{cid}.json"
    flat_abs = os.path.join(ROOT, "data", "chapters", f"{cid}.json")
    if os.path.exists(flat_abs):
        return flat_abs, f"data/chapters/{cid}.json"
    return None, None


def load_active_volumes():
    active_vols = []
    all_chapters = []
    total_cjk = 0
    for vdef in VOLUME_DEFS:
        chs = []
        vol_cjk = 0
        for idx, (cid, short_label, badge) in enumerate(vdef["chapters"], 1):
            fpath, rel_file = resolve_chapter_file(vdef["vol"], cid)
            if not fpath:
                continue
            with open(fpath, encoding="utf-8") as f:
                data = json.load(f)
            ch_html = data.get("html", "")
            paras = re.findall(r"<p[^>]*>(.*?)</p>", ch_html, flags=re.S)
            cjk = sum(len(re.findall(r"[\u4e00-\u9fff]", p)) for p in paras)
            vol_cjk += cjk
            total_cjk += cjk

            cgs = []
            bgs = []
            for m in re.finditer(r'<figure[^>]*class="cg-figure"[^>]*>([\s\S]*?)</figure>', ch_html):
                fig = m.group(1)
                am = re.search(r'data-asset="([^"]+)"', fig)
                if not am:
                    continue
                asset_id = am.group(1)
                alt_m = re.search(r'alt="([^"]*)"', fig)
                cap_m = re.search(r'<figcaption[^>]*>\s*<span>(.*?)</span>', fig)
                caption = (cap_m.group(1) if cap_m else (alt_m.group(1) if alt_m else asset_id)).strip()
                caption = re.sub(r"^彩頁CG\s*[·・]\s*", "", caption)
                if asset_id.startswith("cg_"):
                    cgs.append({
                        "asset": asset_id,
                        "caption": caption,
                        "badge": f"Vol.{vdef['vol']} Ch.{idx}",
                    })
                elif asset_id.startswith("bg_") or asset_id.startswith("loc_"):
                    bgs.append(asset_id)

            ep_ids = re.findall(r'<div class="ep-header" id="([^"]+)"', ch_html)
            ch_info = {
                "id": cid,
                "vol": vdef["vol"],
                "ch_num": idx,
                "short_label": short_label,
                "badge": badge,
                "title": data.get("title", short_label),
                "file": rel_file,
                "episodes": ep_ids or data.get("episodes", []),
                "cjk": cjk,
                "cgs": cgs,
                "cg_count": len(cgs),
                "bg_count": len(bgs),
            }
            chs.append(ch_info)
            all_chapters.append(ch_info)
        if chs:
            active_vols.append({
                **vdef,
                "chapters_loaded": chs,
                "vol_cjk": vol_cjk,
            })
    return active_vols, all_chapters, total_cjk


def build_gallery_html(active_vols, assets_map: dict):
    groups = []

    cover_cards = []
    for asset_id, cap, badge in COVER_ITEMS:
        if asset_id not in assets_map:
            continue
        ecap = html_lib.escape(cap, quote=True)
        cover_cards.append(
            f'      <div class="gal-item tall" data-lightbox-asset="{asset_id}" data-lb-cat="單卷封面與主視覺">'
            f'<img data-asset="{asset_id}" alt="{ecap}" loading="lazy">'
            f'<div class="gal-cap"><span>{ecap}</span><span class="gal-badge">{badge}</span></div></div>'
        )
    if cover_cards:
        groups.append(("covers", "單卷封面", "單卷文庫封面與主視覺", cover_cards))

    bonus_cards = []
    for asset_id, cap, badge, is_banner in BONUS_ITEMS:
        if asset_id not in assets_map:
            continue
        ecap = html_lib.escape(cap, quote=True)
        if is_banner:
            bonus_cards.append(
                f'      <div class="bonus-banner" data-lightbox-asset="{asset_id}" data-lb-cat="特典與主視覺" data-lb-cap="{ecap}">\n'
                f'        <img data-asset="{asset_id}" alt="{ecap}">\n'
                f'        <div class="bonus-cap"><span>{ecap}</span><span>點擊全螢幕欣賞</span></div>\n'
                f'      </div>'
            )
        else:
            tall = " tall" if asset_id == "cover" else ""
            bonus_cards.append(
                f'      <div class="gal-item{tall}" data-lightbox-asset="{asset_id}" data-lb-cat="特典與主視覺">'
                f'<img data-asset="{asset_id}" alt="{ecap}" loading="lazy">'
                f'<div class="gal-cap"><span>{ecap}</span><span class="gal-badge">{badge}</span></div></div>'
            )
    groups.append(("bonus", "特典與主視覺", "典藏夏日特典與主視覺", bonus_cards))

    for v in active_vols:
        seen = set()
        cards = []
        lb_cat = f"Vol.{v['vol']} · {v['title']}"
        for ch in v["chapters_loaded"]:
            for cg in ch["cgs"]:
                if cg["asset"] in seen:
                    continue
                seen.add(cg["asset"])
                ecap = html_lib.escape(cg["caption"], quote=True)
                cards.append(
                    f'      <div class="gal-item" data-lightbox-asset="{cg["asset"]}" data-lb-cat="{html_lib.escape(lb_cat, quote=True)}">'
                    f'<img data-asset="{cg["asset"]}" alt="{ecap}" loading="lazy">'
                    f'<div class="gal-cap"><span>{ecap}</span><span class="gal-badge">{cg["badge"]}</span></div></div>'
                )
        if cards:
            groups.append((v["gal_cat"], v["gal_label"], f"Vol.{v['vol']}《{v['title']}》全彩插畫", cards))

    armory_cards = []
    for asset_id, cap, badge in ARMORY_ITEMS:
        if asset_id not in assets_map:
            continue
        ecap = html_lib.escape(cap, quote=True)
        armory_cards.append(
            f'      <div class="gal-item" data-lightbox-asset="{asset_id}" data-lb-cat="紋章與裝備設定">'
            f'<img data-asset="{asset_id}" alt="{ecap}" loading="lazy">'
            f'<div class="gal-cap"><span>{ecap}</span><span class="gal-badge">{badge}</span></div></div>'
        )
    if armory_cards:
        groups.append(("armory", "紋章與裝備", "王室陣營紋章與全陣營武器裝備設定資料集", armory_cards))

    world_cards = []
    for asset_id, cap, badge in WORLD_ITEMS:
        if asset_id not in assets_map:
            continue
        ecap = html_lib.escape(cap, quote=True)
        world_cards.append(
            f'      <div class="gal-item" data-lightbox-asset="{asset_id}" data-lb-cat="場景與夥伴設定">'
            f'<img data-asset="{asset_id}" alt="{ecap}" loading="lazy">'
            f'<div class="gal-cap"><span>{ecap}</span><span class="gal-badge">{badge}</span></div></div>'
        )
    groups.append(("world", "場景與夥伴設定", "主舞台空鏡、世界觀場景與夥伴設定", world_cards))

    total_items = sum(len(g[3]) for g in groups)
    pills = [
        f'      <button class="gal-pill active" data-gal-filter="all" onclick="filterGallery(\'all\')">全部典藏 <span class="gp-cnt" id="cnt-all">{total_items}</span></button>'
    ]
    pill_names = {
        "covers": "單卷封面",
        "bonus": "特典與空鏡",
        "armory": "紋章與裝備",
        "vol1": "Vol.1",
        "vol2": "Vol.2",
        "vol3": "Vol.3",
        "vol4": "Vol.4",
        "vol5": "Vol.5",
        "vol6": "Vol.6",
        "world": "場景與夥伴",
    }
    for cat, _, _, cards in groups:
        pname = pill_names.get(cat, cat)
        pills.append(
            f'      <button class="gal-pill" data-gal-filter="{cat}" onclick="filterGallery(\'{cat}\')" >{pname} <span class="gp-cnt" id="cnt-{cat}">{len(cards)}</span></button>'.replace('" >', '">')
        )

    out = [
        '<main class="view" id="view-gallery">',
        '  <div class="gal-toolbar">',
        '    <div class="gal-filter-bar" id="galFilterBar">',
        *pills,
        '    </div>',
        '    <div class="gal-status-bar">',
        f'      <span id="galCountLabel">目前顯示：全部典藏共 {total_items} 幅高畫質彩頁與設定圖（與正文章節 100% 同步）</span>',
        '      <span>點擊任意彩頁放大・支援鍵盤 ←/→ 與手機左右滑動翻頁</span>',
        '    </div>',
        '  </div>',
        '',
    ]

    for idx, (cat, label, heading, cards) in enumerate(groups):
        style = ' style="margin-top:4px"' if idx == 0 else ''
        out.append(f'  <div class="gal-group" data-gal-cat="{cat}" data-gal-label="{html_lib.escape(label, quote=True)}">')
        out.append(f'    <h3 class="section-subhead"{style}>{heading}<span>{len(cards)} 幅</span></h3>')
        out.append('    <div class="gallery-grid">')
        out.extend(cards)
        out.append('    </div>')
        out.append('  </div>')
        out.append('')

    out.append('</main>')
    return "\n".join(out), total_items


def sync_all(check_only=False):
    mf_path = os.path.join(ROOT, "data", "manifest.json")
    with open(mf_path, encoding="utf-8") as f:
        orig_mf_text = f.read()
        mf_obj = json.loads(orig_mf_text)

    active_vols, all_chapters, total_cjk = load_active_volumes()
    wan_str = f"{total_cjk / 10000:.1f}萬字"
    num_vols = len(active_vols)
    num_chs = len(all_chapters)

    assets_map, asset_source = discover_assets(mf_obj)
    gallery_html, total_gal = build_gallery_html(active_vols, assets_map)

    idx_path = os.path.join(ROOT, "index.html")
    with open(idx_path, encoding="utf-8") as f:
        orig_index = f.read()
    new_index = orig_index

    new_index = re.sub(
        r"<title>.*?</title>",
        f"<title>灰燼助教 — 單主線正史輕小說典藏版 (v{APP_VERSION})</title>",
        new_index,
        count=1,
    )
    new_index = re.sub(
        r'<span class="edition-pill">.*?</span>',
        f'<span class="edition-pill">HKD 188 單主線典藏版 · v{APP_VERSION}</span>',
        new_index,
        count=1,
    )
    new_index = re.sub(
        r'<div class="cover-spine-tag">.*?</div>',
        f'<div class="cover-spine-tag">V{APP_VERSION} · 單主線輕小說典藏版</div>',
        new_index,
        count=1,
    )
    new_index = re.sub(
        r'<div class="eyebrow">.*?</div>',
        f'<div class="eyebrow">Vol.1–{num_vols} · {num_chs} Chapters · {total_gal} Gallery CGs · 單主線正史版 · v{APP_VERSION}</div>',
        new_index,
        count=1,
    )
    latest_vol = active_vols[-1]
    latest_done = len(latest_vol["chapters_loaded"]) >= len(latest_vol["chapters"])
    latest_status = f"Vol.{latest_vol['vol']} 完結" if latest_done else f"Vol.{latest_vol['vol']} 連載中"
    latest_spec_title = latest_vol.get("spec_title", latest_vol["title"])
    latest_first_ep = latest_vol["chapters_loaded"][0]["episodes"][0]
    toc_note = (
        f"Vol.1–{num_vols}（共 {num_chs} 章）已全數完稿收錄（Canon v{CANON_VERSION}）"
        if latest_done
        else f"Vol.1–{num_vols - 1} 完稿＋Vol.{latest_vol['vol']} 連載中（共 {num_chs} 章 · Canon v{CANON_VERSION}）"
    )

    new_index = re.sub(
        r'<div class="collector-specs">[\s\S]*?</div>\s*<div class="cover-cta">',
        (
            f'<div class="collector-specs">\n'
            f'        <div><div class="spec-num">{num_vols} 卷 {num_chs} 章</div><div class="spec-lbl">約{wan_str}正史連載</div></div>\n'
            f'        <div><div class="spec-num">單主線</div><div class="spec-lbl">純粹正史輕小說</div></div>\n'
            f'        <div><div class="spec-num">{latest_status}</div><div class="spec-lbl">{latest_spec_title}</div></div>\n'
            f'        <div><div class="spec-num">{total_gal} 幅</div><div class="spec-lbl">彩頁・空鏡與設定</div></div>\n'
            f'      </div>\n'
            f'      <div class="cover-cta">'
        ),
        new_index,
        count=1,
    )
    new_index = re.sub(
        r'<button class="btn-primary" onclick="jumpEpisode\(\'[^\']+\'\)" style="background:var\(--gold\);border-color:var\(--gold\);">.*?</button>',
        f'<button class="btn-primary" onclick="jumpEpisode(\'{latest_first_ep}\')" style="background:var(--gold);border-color:var(--gold);">直達 Vol.{latest_vol["vol"]}《{latest_spec_title}》</button>',
        new_index,
        count=1,
    )
    new_index = re.sub(
        r'<div class="toc-coming-soon"[^>]*>.*?</div>',
        f'<div class="toc-coming-soon" style="padding:10px 14px;font-size:12px;color:#9aa3b2;border-top:1px dashed rgba(255,255,255,0.12);margin-top:6px;">{toc_note}</div>',
        new_index,
        count=1,
    )

    vol_tabs_html = "\n".join(
        f'      <button class="vol-tab-btn{" active" if v["vol"] == 1 else ""}" data-vol="{v["vol"]}" onclick="selectVolTab({v["vol"]}, true)">{v["tab_label"]}</button>'
        for v in active_vols
    )
    new_index = re.sub(
        r'<div class="vol-tabs-row" id="volTabsRow">[\s\S]*?</div>',
        f'<div class="vol-tabs-row" id="volTabsRow">\n{vol_tabs_html}\n    </div>',
        new_index,
        count=1,
    )

    new_index = re.sub(
        r'<main class="view" id="view-gallery">[\s\S]*?</main>',
        lambda _: gallery_html,
        new_index,
        count=1,
    )

    assets_js = "const ASSETS = " + json.dumps(assets_map, ensure_ascii=False) + ";"
    new_index = re.sub(
        r"const ASSETS = \{[\s\S]*?\};",
        lambda _: assets_js,
        new_index,
        count=1,
    )

    ep_to_ch = {}
    for ch in all_chapters:
        for ep in ch["episodes"]:
            ep_to_ch[ep] = ch["id"]
    ch_order = [ch["id"] for ch in all_chapters]
    ch_titles = {ch["id"]: ch["title"] for ch in all_chapters}
    ch_files = {ch["id"]: ch["file"] for ch in all_chapters}

    new_index = re.sub(
        r"const EP_TO_CH = \{.*?\};",
        lambda _: "const EP_TO_CH = " + json.dumps(ep_to_ch, ensure_ascii=False) + ";",
        new_index,
        count=1,
    )
    new_index = re.sub(
        r"const CH_ORDER = \[.*?\];",
        lambda _: "const CH_ORDER = " + json.dumps(ch_order, ensure_ascii=False) + ";",
        new_index,
        count=1,
    )
    new_index = re.sub(
        r"const CH_TITLES = \{.*?\};",
        lambda _: "const CH_TITLES = " + json.dumps(ch_titles, ensure_ascii=False) + ";",
        new_index,
        count=1,
    )
    ch_files_js = "const CH_FILES = " + json.dumps(ch_files, ensure_ascii=False) + ";"
    if re.search(r"const CH_FILES = \{.*?\};", new_index):
        new_index = re.sub(r"const CH_FILES = \{.*?\};", lambda _: ch_files_js, new_index, count=1)
    else:
        new_index = re.sub(r"(const CH_TITLES = \{.*?\};)", lambda m: m.group(1) + "\n" + ch_files_js, new_index, count=1)
    new_index = re.sub(
        r"const APP_VERSION = '[^']+';",
        f"const APP_VERSION = '{APP_VERSION}';",
        new_index,
        count=1,
    )

    vol_meta_lines = ["const VOL_META = {"]
    for v in active_vols:
        v_wan = f"{v['vol_cjk'] / 10000:.1f}"
        vol_meta_lines.append(
            f"  {v['vol']}: {{ label: 'VOLUME 0{v['vol']} · 商業文庫正史版（約 {v_wan} 萬字）', title: '{v['title']}', chapters: ["
        )
        for idx, ch in enumerate(v["chapters_loaded"]):
            comma = "," if idx < len(v["chapters_loaded"]) - 1 else ""
            vol_meta_lines.append(
                f"    {{ id: '{ch['id']}', label: '{ch['short_label']}', badge: '{ch['badge']}' }}{comma}"
            )
        vol_meta_lines.append("  ]},")
    vol_meta_lines.append("};")
    ch_to_vol = {ch["id"]: ch["vol"] for ch in all_chapters}
    vol_meta_js = "\n".join(vol_meta_lines) + "\nconst CH_TO_VOL = " + json.dumps(ch_to_vol, ensure_ascii=False) + ";"

    new_index = re.sub(
        r"const VOL_META = \{[\s\S]*?\};\s*const CH_TO_VOL = \{.*?\};",
        lambda _: vol_meta_js,
        new_index,
        count=1,
    )

    vcg_lines = ["const VOL_CHAPTER_GROUPS = ["]
    for v_idx, v in enumerate(active_vols):
        ch_items = ", ".join(
            f"{{ id: '{ch['id']}', label: 'Vol.{v['vol']} 第 {ch['ch_num']} 章' }}"
            for ch in v["chapters_loaded"]
        )
        v_comma = "," if v_idx < len(active_vols) - 1 else ""
        vcg_lines.append(f"  {{ vol: 'Vol.{v['vol']}', label: 'Vol.{v['vol']}', chs: [{ch_items}] }}{v_comma}")
    vcg_lines.append("];")
    new_index = re.sub(
        r"const VOL_CHAPTER_GROUPS = \[[\s\S]*?\];",
        lambda _: "\n".join(vcg_lines),
        new_index,
        count=1,
    )

    new_index = re.sub(
        r"const OFFLINE_CACHE_NAME = '[^']+';",
        f"const OFFLINE_CACHE_NAME = 'ashen-instructor-v{APP_VERSION}';",
        new_index,
        count=1,
    )
    new_index = re.sub(
        r"version: '[^']+', mode, total, failed, ts: Date\.now\(\)",
        "version: APP_VERSION, mode, total, failed, ts: Date.now()",
        new_index,
        count=1,
    )

    sw_path = os.path.join(ROOT, "sw.js")
    with open(sw_path, encoding="utf-8") as f:
        orig_sw = f.read()
    new_sw = re.sub(r"const APP_VERSION = '[^']+';", f"const APP_VERSION = '{APP_VERSION}';", orig_sw, count=1)
    new_sw = re.sub(r"const CACHE_NAME = '[^']+';", f"const CACHE_NAME = 'ashen-instructor-v{APP_VERSION}';", new_sw, count=1)

    mf_obj["version"] = APP_VERSION
    mf_obj["canon_version"] = CANON_VERSION
    mf_obj["edition"] = f"HKD 188 單主線典藏版 · Vol.1–{num_vols} ({num_chs} Chapters / {total_gal} Gallery CGs)"
    mf_obj["total_cjk"] = total_cjk
    mf_obj["total_cg"] = sum(ch["cg_count"] for ch in all_chapters)
    mf_obj["total_bg"] = sum(ch["bg_count"] for ch in all_chapters)
    mf_obj["gallery_count"] = total_gal
    mf_obj["chapters"] = [
        {
            "id": ch["id"],
            "vol": ch["vol"],
            "file": ch["file"],
            "title": ch["title"],
            "cjk": ch["cjk"],
            "cg_count": ch["cg_count"],
            "bg_count": ch["bg_count"],
        }
        for ch in all_chapters
    ]
    mf_obj["assets"] = assets_map
    mf_obj["roadmap_arcs"] = ROADMAP_ARCS
    new_mf_text = json.dumps(mf_obj, ensure_ascii=False, indent=2) + "\n"

    diffs = []
    if new_index != orig_index:
        diffs.append("index.html")
    if new_sw != orig_sw:
        diffs.append("sw.js")
    if new_mf_text != orig_mf_text:
        diffs.append("data/manifest.json")

    if check_only:
        if diffs:
            print(f"[DRIFT DETECTED] Out of sync: {', '.join(diffs)}")
            print("Run `python3 tools/sync_web.py` (or `node tools/v14_qa_sync.mjs --sync`) to synchronize.")
            return 1
        print(f"[OK] Zero drift! v{APP_VERSION} (Canon v{CANON_VERSION}) | {num_vols} vols, {num_chs} chapters, {total_cjk} CJK chars, {total_gal} gallery items ({asset_source}).")
        return 0

    with open(idx_path, "w", encoding="utf-8") as f:
        f.write(new_index)
    with open(sw_path, "w", encoding="utf-8") as f:
        f.write(new_sw)
    with open(mf_path, "w", encoding="utf-8") as f:
        f.write(new_mf_text)

    print(f"[SYNCED] v{APP_VERSION} (Canon v{CANON_VERSION}) | asset_source={asset_source}")
    print(f"  Volumes: {num_vols} | Chapters: {num_chs} | Total CJK: {total_cjk} ({wan_str})")
    print(f"  Chapter CGs: {mf_obj['total_cg']} | Stage BGs: {mf_obj['total_bg']} | Gallery items: {total_gal}")
    print(f"  ASSETS keys registered: {len(assets_map)}")
    print(f"  Updated files: {', '.join(diffs) if diffs else '(already up to date)'}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="SSOT Web Synchronizer v2.0 for 《灰燼助教》")
    ap.add_argument("--check", action="store_true", help="Verify files are in sync without modifying")
    args = ap.parse_args()
    sys.exit(sync_all(check_only=args.check))
