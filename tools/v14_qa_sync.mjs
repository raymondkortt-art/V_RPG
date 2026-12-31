#!/usr/bin/env node
/**
 * v14_qa_sync.mjs — All-in-One Node.js SSOT Sync v2.0 + Canon Linter v3.0 + Frontend Integrity Checker
 * Mirror of tools/sync_web.py (v2.0) and tools/canon_linter.py (v3.0) for zero-Python Windows environments.
 *
 * Usage:
 *   node tools/v14_qa_sync.mjs --sync
 *   node tools/v14_qa_sync.mjs --check
 *   node tools/v14_qa_sync.mjs --lint
 *   node tools/v14_qa_sync.mjs --check --lint
 */
import fs from 'fs';
import path from 'path';
import vm from 'vm';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.dirname(__dirname);

function loadVersionSsot() {
  const biblePath = path.join(ROOT, 'settings', 'canon_bible.json');
  let appVer = '5.0.0';
  let canonVer = '3.0.0';
  if (fs.existsSync(biblePath)) {
    try {
      const bible = JSON.parse(fs.readFileSync(biblePath, 'utf8'));
      if (bible.app_version) appVer = String(bible.app_version);
      if (bible.schema_version) canonVer = String(bible.schema_version);
    } catch {}
  }
  return { appVer, canonVer };
}

const { appVer: APP_VERSION, canonVer: CANON_VERSION } = loadVersionSsot();

const VOLUME_DEFS = [
  {
    vol: 1,
    tab_label: 'Vol.1 灰色商港',
    spec_title: '灰色商港篇',
    title: '蒼銀助教與灰色商港',
    gal_cat: 'vol1',
    gal_label: 'Vol.1・蒼銀助教與灰色商港',
    chapters: [
      ['ch01', '第 1 章｜秋雨講堂與藍銀胸針', 'v3精修'],
      ['v1_ch02', '第 2 章｜檔案室與夜雨運河橋', 'v3精修'],
      ['v1_ch03', '第 3 章｜魔劍課堂與海岸啟程', 'v3精修'],
      ['v1_ch04', '第 4 章｜港霧與銀葉精靈', 'v3精修'],
      ['v1_ch05', '第 5 章｜天平茶室與月下狐影', 'v3精修'],
      ['ch02', '第 6 章｜暴風碼頭與破曉霜龍', 'v3精修'],
    ],
  },
  {
    vol: 2,
    tab_label: 'Vol.2 白銀峽谷',
    spec_title: '白銀峽谷篇',
    title: '白銀峽谷與無署名舊信',
    gal_cat: 'vol2',
    gal_label: 'Vol.2・白銀峽谷與無署名舊信',
    chapters: [
      ['interlude_01', '第 1 章｜霜龍新房客與溫室微光', 'v3精修'],
      ['v2_ch02', '第 2 章｜北麓實訓與三線快陣', 'v3精修'],
      ['v2_ch03', '第 3 章｜盤山石道與灰杉鎮夜襲', 'v3精修'],
      ['v2_ch04', '第 4 章｜迎賓夜宴與二樓紅披風', 'v3精修'],
      ['v2_ch05', '第 5 章｜引水古道與逆向停機閥', 'v3精修'],
      ['ch03', '第 6 章｜議事廳攤牌與無聲拼圖', 'v3精修'],
    ],
  },
  {
    vol: 3,
    tab_label: 'Vol.3 諾爾蘭公國',
    spec_title: '諾爾蘭公國篇',
    title: '諾爾蘭自由騎士公國篇',
    gal_cat: 'vol3',
    gal_label: 'Vol.3・諾爾蘭自由騎士公國篇',
    chapters: [
      ['v3_ch01', '第 1 章｜蒼銀評核與北境封蠟', 'v3精修'],
      ['v3_ch02', '第 2 章｜鐵盾軍需與暗室調包', 'v3精修'],
      ['v3_ch03', '第 3 章｜灰石界碑與雙線誘餌', 'v3精修'],
      ['v3_ch04', '第 4 章｜血雪峽口與陣爐截擊', 'v3精修'],
      ['v3_ch05', '第 5 章｜雙層封蠟與風雪法庭', 'v3精修'],
      ['v3_ch06', '第 6 章｜雪後授獎與翠霧急信', 'v3精修'],
    ],
  },
  {
    vol: 4,
    tab_label: 'Vol.4 翠霧聖樹',
    spec_title: '翠霧聖樹篇',
    title: '翠霧聖樹篇',
    gal_cat: 'vol4',
    gal_label: 'Vol.4・翠霧聖樹篇',
    chapters: [
      ['v4_ch01', '第 1 章｜翠霧林界的銀葉迎賓與古禮發難', 'v3精修'],
      ['v4_ch02', '第 2 章｜聖樹下層的翠光殘卷與暗脈異音', 'v3精修'],
      ['v4_ch03', '第 3 章｜禁魔古禮三試煉與銀葉決鬥', 'v3精修'],
      ['v4_ch04', '第 4 章｜月下露台的百年之約與暗流突襲', 'v3精修'],
      ['v4_ch05', '第 5 章｜紫蝕根窟、封魔寒傷與〈翠脈共鳴〉', 'v3精修'],
      ['v4_ch06', '第 6 章｜翠葉新生、傲嬌認可與法塔密函', 'v3精修'],
    ],
  },
  {
    vol: 5,
    tab_label: 'Vol.5 阿爾卡迪亞',
    spec_title: '阿爾卡迪亞法塔篇',
    title: '阿爾卡迪亞法塔與索爾維亞篇',
    gal_cat: 'vol5',
    gal_label: 'Vol.5・阿爾卡迪亞法塔與索爾維亞篇',
    chapters: [
      ['v5_ch01', '第 1 章｜水上星塔、舊日同窗與沉默的傳票', 'v5完稿'],
      ['v5_ch02', '第 2 章｜三行粉筆、星軌反殺與南境急報', 'v5完稿'],
      ['v5_ch03', '第 3 章｜赤岩關隘、明碼廣播與三色火漆', 'v5完稿'],
      ['v5_ch04', '第 4 章｜截殺的血書、暗房收網與共犯的沉默', 'v5完稿'],
      ['v5_ch05', '第 5 章｜五門長城、逆相寒痛與深淵之潮', 'v5完稿'],
      ['v5_ch06', '第 6 章｜赤岩星夜、未說出口的心意與王宮紅蠟', 'v5完稿'],
    ],
  },
  {
    vol: 6,
    tab_label: 'Vol.6 王都危城・起',
    spec_title: '王都危城政變篇・起',
    title: '王都危城政變篇・起（入局與暗棋）',
    gal_cat: 'vol6',
    gal_label: 'Vol.6・王都危城政變篇・起',
    chapters: [
      ['v6_ch01', '第 1 章｜紅蠟傳票、南西爾維亞門與四派棋盤', 'v6連載'],
      ['v6_ch02', '第 2 章｜甜品街的午後、紅燭酒館與異常麥價', 'v6連載'],
      ['v6_ch03', '第 3 章｜微服花廊、姊弟交鋒與十四日紅線', 'v6連載'],
      ['v6_ch04', '第 4 章｜克勞德公爵家宴與冰冷的最優解', 'v6連載'],
      ['v6_ch05', '第 5 章｜公爵千金的鋒芒與暗巷折影', 'v6連載'],
      ['v6_ch06', '第 6 章｜黑市投餌、無聲的攝政詔書', 'v6連載'],
    ],
  },
];

const ROADMAP_ARCS = [
  {
    arc: 'Season 1 · Vol.1',
    title: '艾斯特蘭商港篇（第 1–6 章｜已完結）',
    status: 'live',
    spotlight: 'Alex (Athrun) · Elena · Livia · Celestine · Sylphia · Shiro',
  },
  {
    arc: 'Season 1 · Vol.2',
    title: '白銀峽谷會盟篇（第 1–6 章｜已完結）',
    status: 'live',
    spotlight: 'Alex (Athrun) · Celestine · Livia · Elena · Leonhart · Edwin · Olivia',
  },
  {
    arc: 'Season 1 · Vol.3',
    title: '諾爾蘭邊防評核篇（第 1–6 章｜已完結）',
    status: 'live',
    spotlight: 'Alex (Athrun) · Clarissa · Celestine · Shin · Julian · Luna · Elena · Livia',
  },
  {
    arc: 'Season 1 · Vol.4',
    title: '翠霧聖樹篇（第 1–6 章｜已完結）',
    status: 'live',
    spotlight: 'Sylphia 主場 · Clarissa · Elena〈翠脈共鳴〉· Livia · Celestine · Aerion',
  },
  {
    arc: 'Season 1 · Vol.5',
    title: '阿爾卡迪亞法塔與索爾維亞篇（第 1–6 章｜已完結）',
    status: 'live',
    spotlight: 'Clarissa 主場 · Valen Ashbourne · 公開聽證反殺 · 索爾維亞明碼釣內鬼 · 五門長城',
  },
  {
    arc: 'Season 1 · Vol.6',
    title: '王都危城政變篇・起（第 1 章連載中）',
    status: 'live',
    spotlight: 'Celestine × Olivia · Lucian · Theo 兄弟重逢 · 南西爾維亞門百人紅線 · 十四日攝政倒數',
  },
  {
    arc: 'Season 1 · Vol.7–9',
    title: '王都危城政變篇・承轉合（第一季終章大事件｜規劃中）',
    status: 'planned',
    spotlight: '假面夜宴 · Clarissa 懷疑階梯 3 · Alistair 敗局 · 王都圍城 · 北境奇兵',
  },
  {
    arc: 'Season 2 · Vol.10–20',
    title: '卡爾德山脈、聖冠商邦、中段揭面與《Justice》歸位篇（規劃中）',
    status: 'planned',
    spotlight: 'Mira 強化外袍 · 聖冠商貿聯邦 · Sebastian · Leonhart 歸還《Justice》 · Celestine／Livia／Elena 揭面',
  },
  {
    arc: 'Season 3 · Vol.21–30',
    title: '東南魔族守門線、大型魔獸潮與議庭總攻篇（規劃中）',
    status: 'planned',
    spotlight: '東南五門魔族防線 · 索爾維亞協防 · Damian 終極對決 · Alistair 救贖線',
  },
  {
    arc: 'Season 4 · Vol.31–40',
    title: '古龍心核真相、六族聯合決戰與新秩序終章（規劃中）',
    status: 'planned',
    spotlight: 'Shiro 古龍源流 · Clarissa 大法師突破 · 決戰《灰燼議庭》議主 · 全線終極回收',
  },
];

const COVER_ITEMS = [
  ['cover', '全系列主視覺封面 · 《灰燼助教》典藏版', 'Key Art'],
  ['cover_season1', '第一季主視覺海報 · 《蒼銀學園至王都風雲》（Vol.1–Vol.9）', 'Season 1'],
  ['cover_vol1', 'Vol.1 單卷封面 · 《灰色商港篇》', 'Vol.1 Cover'],
  ['cover_vol2', 'Vol.2 單卷封面 · 《白銀峽谷篇》', 'Vol.2 Cover'],
  ['cover_vol3', 'Vol.3 單卷封面 · 《諾爾蘭公國篇》', 'Vol.3 Cover'],
  ['cover_vol4', 'Vol.4 單卷封面 · 《翠霧聖樹篇》', 'Vol.4 Cover'],
  ['cover_vol5', 'Vol.5 單卷封面 · 《阿爾卡迪亞法塔與索爾維亞篇》', 'Vol.5 Cover'],
  ['cover_vol6', 'Vol.6 單卷封面 · 《王都危城政變篇・起》', 'Vol.6 Cover'],
];

const BONUS_ITEMS = [
  ['cg_summer_bonus', "COLLECTOR'S BONUS · 艾斯特蘭夏日時光（Elena × Livia × Celestine）", 'Bonus', true],
  ['bg_archive', '舞台背景 · 雨後蒼銀學院東翼檔案室', 'Scene', false],
];

const ARMORY_ITEMS = [
  ['s_factions_crests', '紋章設定 01 · 大陸八大王室與核心陣營紋章資料集', 'Heraldry'],
  ['s_royal_noble_seals', '紋章設定 02 · 薩拉王室個人印記＆最高爵位家徽資料集', 'Royal Seals'],
  ['s_ashen_gear_magic', '裝備設定 01 · Athrun《蒼穹灰燼外袍》＆三大固有魔法設定表', 'Gear'],
  ['s_equip_athrun_weapons', '裝備設定 02 · Athrun 武器演進（啞光影色短刃／銀樺木杖／《JUSTICE》）', 'Armory'],
  ['s_equip_heroines_core', '裝備設定 03 · 核心女主專屬武裝（霜羽長劍／翠風弓刀／古代殘卷／星軌折疊儀）', 'Armory'],
  ['s_equip_allies_academy', '裝備設定 04 · 學院與聖樹盟友武裝（蒼銀天秤權杖／誓盾王劍／水紋杖／聖樹杖）', 'Armory'],
  ['s_equip_rivals_imperial', '裝備設定 05 · 帝國・王都勁敵與國寶神裝（銀槍蒼穹貫／黑曜三核／王冠聖盾大劍）', 'Relics'],
];

const WORLD_ITEMS = [
  ['bg_harbor_estelan', '舞台空鏡 01 · 艾斯特蘭邊境商港（雨夜石橋與蒸汽船塢）', 'Vol.1'],
  ['loc_academy', '地點設定 01 · 蒼銀中立學院都市 × 東翼檔案室 × 運河石橋', 'World'],
  ['loc_gorge_seal', '地點設定 02 · 艾斯特蘭商港 × 白銀峽谷要塞 × 王都地下古龍封印', 'World'],
  ['s_pet_shiro', '夥伴設定 · Shiro（蒼銀霜幼龍三階段成長演化）', 'Pet'],
];

function htmlEscape(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#x27;');
}

function pyJsonCompact(obj) {
  if (Array.isArray(obj)) {
    return '[' + obj.map(pyJsonCompact).join(', ') + ']';
  }
  if (obj && typeof obj === 'object') {
    return '{' + Object.entries(obj).map(([k, v]) => JSON.stringify(k) + ': ' + pyJsonCompact(v)).join(', ') + '}';
  }
  return JSON.stringify(obj);
}

function discoverAssets(existingManifest, diskOnly = false) {
  const raw = existingManifest.assets || {};
  const merged = diskOnly ? {} : { ...raw };
  const assetsDir = path.join(ROOT, 'assets');
  let diskCount = 0;
  if (fs.existsSync(assetsDir)) {
    const webps = fs.readdirSync(assetsDir).filter(f => f.endsWith('.webp')).sort();
    diskCount = webps.length;
    for (const f of webps) merged[f.replace(/\.webp$/, '')] = `assets/${f}`;
  }
  const sorted = {};
  for (const k of Object.keys(merged).sort()) sorted[k] = merged[k];
  const source = diskOnly
    ? 'disk_only'
    : (diskCount > 0 && Object.keys(raw).length > 0 ? 'merged' : (diskCount > 0 ? 'disk' : 'manifest_fallback'));
  return { assetsMap: sorted, source };
}

function resolveChapterFile(volNum, cid) {
  const volFolder = `vol${String(volNum).padStart(2, '0')}`;
  const nestedAbs = path.join(ROOT, 'data', 'chapters', volFolder, `${cid}.json`);
  if (fs.existsSync(nestedAbs)) {
    return { absPath: nestedAbs, relPath: `data/chapters/${volFolder}/${cid}.json` };
  }
  const flatAbs = path.join(ROOT, 'data', 'chapters', `${cid}.json`);
  if (fs.existsSync(flatAbs)) {
    return { absPath: flatAbs, relPath: `data/chapters/${cid}.json` };
  }
  return null;
}

function listAllChapterFiles(baseDir) {
  const results = [];
  function walk(dir, relPrefix) {
    if (!fs.existsSync(dir)) return;
    const entries = fs.readdirSync(dir, { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name));
    for (const ent of entries) {
      const abs = path.join(dir, ent.name);
      const rel = relPrefix ? `${relPrefix}/${ent.name}` : ent.name;
      if (ent.isDirectory()) walk(abs, rel);
      else if (ent.isFile() && ent.name.endsWith('.json')) results.push({ abs, rel, base: ent.name });
    }
  }
  walk(baseDir, '');
  return results;
}

function loadActiveVolumes() {
  const activeVols = [];
  const allChapters = [];
  let totalCjk = 0;
  for (const vdef of VOLUME_DEFS) {
    const chs = [];
    let volCjk = 0;
    vdef.chapters.forEach(([cid, shortLabel, badge], i) => {
      const idx = i + 1;
      const resolved = resolveChapterFile(vdef.vol, cid);
      if (!resolved) return;
      const data = JSON.parse(fs.readFileSync(resolved.absPath, 'utf8'));
      const chHtml = data.html || '';
      let cjk = 0;
      const pRe = /<p[^>]*>([\s\S]*?)<\/p>/g;
      let pm;
      while ((pm = pRe.exec(chHtml)) !== null) {
        const m = pm[1].match(/[\u4e00-\u9fff]/g);
        if (m) cjk += m.length;
      }
      volCjk += cjk;
      totalCjk += cjk;

      const cgs = [];
      const bgs = [];
      const figRe = /<figure[^>]*class="cg-figure"[^>]*>([\s\S]*?)<\/figure>/g;
      let fm;
      while ((fm = figRe.exec(chHtml)) !== null) {
        const fig = fm[1];
        const am = fig.match(/data-asset="([^"]+)"/);
        if (!am) continue;
        const assetId = am[1];
        const altM = fig.match(/alt="([^"]*)"/);
        const capM = fig.match(/<figcaption[^>]*>\s*<span>([\s\S]*?)<\/span>/);
        let caption = (capM ? capM[1] : (altM ? altM[1] : assetId)).trim();
        caption = caption.replace(/^彩頁CG\s*[·・]\s*/, '');
        if (assetId.startsWith('cg_')) {
          cgs.push({ asset: assetId, caption, badge: `Vol.${vdef.vol} Ch.${idx}` });
        } else if (assetId.startsWith('bg_') || assetId.startsWith('loc_')) {
          bgs.push(assetId);
        }
      }
      const epIds = [...chHtml.matchAll(/<div class="ep-header" id="([^"]+)"/g)].map(m => m[1]);
      const chInfo = {
        id: cid,
        vol: vdef.vol,
        ch_num: idx,
        short_label: shortLabel,
        badge,
        title: data.title || shortLabel,
        file: resolved.relPath,
        episodes: epIds.length ? epIds : (data.episodes || []),
        cjk,
        cgs,
        cg_count: cgs.length,
        bg_count: bgs.length,
      };
      chs.push(chInfo);
      allChapters.push(chInfo);
    });
    if (chs.length) activeVols.push({ ...vdef, chapters_loaded: chs, vol_cjk: volCjk });
  }
  return { activeVols, allChapters, totalCjk };
}

function buildGalleryHtml(activeVols, assetsMap) {
  const groups = [];

  const coverCards = [];
  for (const [aid, cap, badge] of COVER_ITEMS) {
    if (!(aid in assetsMap)) continue;
    const ecap = htmlEscape(cap);
    coverCards.push(
      `      <div class="gal-item tall" data-lightbox-asset="${aid}" data-lb-cat="單卷封面與主視覺"><img data-asset="${aid}" alt="${ecap}" loading="lazy"><div class="gal-cap"><span>${ecap}</span><span class="gal-badge">${badge}</span></div></div>`
    );
  }
  if (coverCards.length) groups.push(['covers', '單卷封面', '單卷文庫封面與主視覺', coverCards]);

  const bonusCards = [];
  for (const [aid, cap, badge, isBanner] of BONUS_ITEMS) {
    if (!(aid in assetsMap)) continue;
    const ecap = htmlEscape(cap);
    if (isBanner) {
      bonusCards.push(
        `      <div class="bonus-banner" data-lightbox-asset="${aid}" data-lb-cat="特典與主視覺" data-lb-cap="${ecap}">\n        <img data-asset="${aid}" alt="${ecap}">\n        <div class="bonus-cap"><span>${ecap}</span><span>點擊全螢幕欣賞</span></div>\n      </div>`
      );
    } else {
      const tall = aid === 'cover' ? ' tall' : '';
      bonusCards.push(
        `      <div class="gal-item${tall}" data-lightbox-asset="${aid}" data-lb-cat="特典與主視覺"><img data-asset="${aid}" alt="${ecap}" loading="lazy"><div class="gal-cap"><span>${ecap}</span><span class="gal-badge">${badge}</span></div></div>`
      );
    }
  }
  groups.push(['bonus', '特典與主視覺', '典藏夏日特典與主視覺', bonusCards]);

  for (const v of activeVols) {
    const seen = new Set();
    const cards = [];
    const lbCat = `Vol.${v.vol} · ${v.title}`;
    for (const ch of v.chapters_loaded) {
      for (const cg of ch.cgs) {
        if (seen.has(cg.asset)) continue;
        seen.add(cg.asset);
        const ecap = htmlEscape(cg.caption);
        cards.push(
          `      <div class="gal-item" data-lightbox-asset="${cg.asset}" data-lb-cat="${htmlEscape(lbCat)}"><img data-asset="${cg.asset}" alt="${ecap}" loading="lazy"><div class="gal-cap"><span>${ecap}</span><span class="gal-badge">${cg.badge}</span></div></div>`
        );
      }
    }
    if (cards.length) groups.push([v.gal_cat, v.gal_label, `Vol.${v.vol}《${v.title}》全彩插畫`, cards]);
  }

  const armoryCards = [];
  for (const [aid, cap, badge] of ARMORY_ITEMS) {
    if (!(aid in assetsMap)) continue;
    const ecap = htmlEscape(cap);
    armoryCards.push(
      `      <div class="gal-item" data-lightbox-asset="${aid}" data-lb-cat="紋章與裝備設定"><img data-asset="${aid}" alt="${ecap}" loading="lazy"><div class="gal-cap"><span>${ecap}</span><span class="gal-badge">${badge}</span></div></div>`
    );
  }
  if (armoryCards.length) groups.push(['armory', '紋章與裝備', '王室陣營紋章與全陣營武器裝備設定資料集', armoryCards]);

  const worldCards = [];
  for (const [aid, cap, badge] of WORLD_ITEMS) {
    if (!(aid in assetsMap)) continue;
    const ecap = htmlEscape(cap);
    worldCards.push(
      `      <div class="gal-item" data-lightbox-asset="${aid}" data-lb-cat="場景與夥伴設定"><img data-asset="${aid}" alt="${ecap}" loading="lazy"><div class="gal-cap"><span>${ecap}</span><span class="gal-badge">${badge}</span></div></div>`
    );
  }
  groups.push(['world', '場景與夥伴設定', '主舞台空鏡、世界觀場景與夥伴設定', worldCards]);

  const totalItems = groups.reduce((s, g) => s + g[3].length, 0);
  const pillNames = {
    covers: '單卷封面', bonus: '特典與空鏡', armory: '紋章與裝備',
    vol1: 'Vol.1', vol2: 'Vol.2', vol3: 'Vol.3', vol4: 'Vol.4', vol5: 'Vol.5', vol6: 'Vol.6', world: '場景與夥伴',
  };
  const pills = [
    `      <button class="gal-pill active" data-gal-filter="all" onclick="filterGallery('all')">全部典藏 <span class="gp-cnt" id="cnt-all">${totalItems}</span></button>`,
  ];
  for (const [cat, , , cards] of groups) {
    pills.push(
      `      <button class="gal-pill" data-gal-filter="${cat}" onclick="filterGallery('${cat}')">${pillNames[cat] || cat} <span class="gp-cnt" id="cnt-${cat}">${cards.length}</span></button>`
    );
  }

  const out = [
    '<main class="view" id="view-gallery">',
    '  <div class="gal-toolbar">',
    '    <div class="gal-filter-bar" id="galFilterBar">',
    ...pills,
    '    </div>',
    '    <div class="gal-status-bar">',
    `      <span id="galCountLabel">目前顯示：全部典藏共 ${totalItems} 幅高畫質彩頁與設定圖（與正文章節 100% 同步）</span>`,
    '      <span>點擊任意彩頁放大・支援鍵盤 ←/→ 與手機左右滑動翻頁</span>',
    '    </div>',
    '  </div>',
    '',
  ];

  groups.forEach(([cat, label, heading, cards], idx) => {
    const style = idx === 0 ? ' style="margin-top:4px"' : '';
    out.push(`  <div class="gal-group" data-gal-cat="${cat}" data-gal-label="${htmlEscape(label)}">`);
    out.push(`    <h3 class="section-subhead"${style}>${heading}<span>${cards.length} 幅</span></h3>`);
    out.push('    <div class="gallery-grid">');
    out.push(...cards);
    out.push('    </div>');
    out.push('  </div>');
    out.push('');
  });
  out.push('</main>');
  return { galleryHtml: out.join('\n'), totalItems };
}

function runSync(checkOnly) {
  const mfPath = path.join(ROOT, 'data', 'manifest.json');
  const origMfText = fs.readFileSync(mfPath, 'utf8');
  const mfObj = JSON.parse(origMfText);

  const { activeVols, allChapters, totalCjk } = loadActiveVolumes();
  const wanStr = `${(totalCjk / 10000).toFixed(1)}萬字`;
  const numVols = activeVols.length;
  const numChs = allChapters.length;

  const { assetsMap, source: assetSource } = discoverAssets(mfObj);
  const { galleryHtml, totalItems: totalGal } = buildGalleryHtml(activeVols, assetsMap);

  const idxPath = path.join(ROOT, 'index.html');
  const origIndex = fs.readFileSync(idxPath, 'utf8');
  let newIndex = origIndex;

  newIndex = newIndex.replace(/<title>.*?<\/title>/, `<title>灰燼助教 — 單主線正史輕小說典藏版 (v${APP_VERSION})</title>`);
  newIndex = newIndex.replace(/<span class="edition-pill">.*?<\/span>/, `<span class="edition-pill">HKD 188 單主線典藏版 · v${APP_VERSION}</span>`);
  newIndex = newIndex.replace(/<div class="cover-spine-tag">.*?<\/div>/, `<div class="cover-spine-tag">V${APP_VERSION} · 單主線輕小說典藏版</div>`);
  newIndex = newIndex.replace(/<div class="eyebrow">.*?<\/div>/, `<div class="eyebrow">Vol.1–${numVols} · ${numChs} Chapters · ${totalGal} Gallery CGs · 單主線正史版 · v${APP_VERSION}</div>`);
  const latestVol = activeVols[activeVols.length - 1];
  const latestDone = latestVol.chapters_loaded.length >= latestVol.chapters.length;
  const latestStatus = latestDone ? `Vol.${latestVol.vol} 完結` : `Vol.${latestVol.vol} 連載中`;
  const latestSpecTitle = latestVol.spec_title || latestVol.title;
  const latestFirstEp = latestVol.chapters_loaded[0].episodes[0];
  const tocNote = latestDone
    ? `Vol.1–${numVols}（共 ${numChs} 章）已全數完稿收錄（Canon v${CANON_VERSION}）`
    : `Vol.1–${numVols - 1} 完稿＋Vol.${latestVol.vol} 連載中（共 ${numChs} 章 · Canon v${CANON_VERSION}）`;

  newIndex = newIndex.replace(
    /<div class="collector-specs">[\s\S]*?<\/div>\s*<div class="cover-cta">/,
    `<div class="collector-specs">\n        <div><div class="spec-num">${numVols} 卷 ${numChs} 章</div><div class="spec-lbl">約${wanStr}正史連載</div></div>\n        <div><div class="spec-num">單主線</div><div class="spec-lbl">純粹正史輕小說</div></div>\n        <div><div class="spec-num">${latestStatus}</div><div class="spec-lbl">${latestSpecTitle}</div></div>\n        <div><div class="spec-num">${totalGal} 幅</div><div class="spec-lbl">彩頁・空鏡與設定</div></div>\n      </div>\n      <div class="cover-cta">`
  );
  newIndex = newIndex.replace(
    /<button class="btn-primary" onclick="jumpEpisode\('[^']+'\)" style="background:var\(--gold\);border-color:var\(--gold\);">.*?<\/button>/,
    `<button class="btn-primary" onclick="jumpEpisode('${latestFirstEp}')" style="background:var(--gold);border-color:var(--gold);">直達 Vol.${latestVol.vol}《${latestSpecTitle}》</button>`
  );
  newIndex = newIndex.replace(
    /<div class="toc-coming-soon"[^>]*>.*?<\/div>/,
    `<div class="toc-coming-soon" style="padding:10px 14px;font-size:12px;color:#9aa3b2;border-top:1px dashed rgba(255,255,255,0.12);margin-top:6px;">${tocNote}</div>`
  );

  const volTabsHtml = activeVols
    .map(v => `      <button class="vol-tab-btn${v.vol === 1 ? ' active' : ''}" data-vol="${v.vol}" onclick="selectVolTab(${v.vol}, true)">${v.tab_label}</button>`)
    .join('\n');
  newIndex = newIndex.replace(/<div class="vol-tabs-row" id="volTabsRow">[\s\S]*?<\/div>/, `<div class="vol-tabs-row" id="volTabsRow">\n${volTabsHtml}\n    </div>`);
  newIndex = newIndex.replace(/<main class="view" id="view-gallery">[\s\S]*?<\/main>/, () => galleryHtml);
  newIndex = newIndex.replace(/const ASSETS = \{[\s\S]*?\};/, () => `const ASSETS = ${pyJsonCompact(assetsMap)};`);

  const epToCh = {};
  for (const ch of allChapters) for (const ep of ch.episodes) epToCh[ep] = ch.id;
  const chOrder = allChapters.map(c => c.id);
  const chTitles = Object.fromEntries(allChapters.map(c => [c.id, c.title]));
  const chFiles = Object.fromEntries(allChapters.map(c => [c.id, c.file]));

  newIndex = newIndex.replace(/const EP_TO_CH = \{.*?\};/, () => `const EP_TO_CH = ${pyJsonCompact(epToCh)};`);
  newIndex = newIndex.replace(/const CH_ORDER = \[.*?\];/, () => `const CH_ORDER = ${pyJsonCompact(chOrder)};`);
  newIndex = newIndex.replace(/const CH_TITLES = \{.*?\};/, () => `const CH_TITLES = ${pyJsonCompact(chTitles)};`);
  if (/const CH_FILES = \{.*?\};/.test(newIndex)) {
    newIndex = newIndex.replace(/const CH_FILES = \{.*?\};/, () => `const CH_FILES = ${pyJsonCompact(chFiles)};`);
  } else {
    newIndex = newIndex.replace(/(const CH_TITLES = \{.*?\};)/, `$1\nconst CH_FILES = ${pyJsonCompact(chFiles)};`);
  }
  newIndex = newIndex.replace(/const APP_VERSION = '[^']+';/, `const APP_VERSION = '${APP_VERSION}';`);

  const volMetaLines = ['const VOL_META = {'];
  for (const v of activeVols) {
    const vWan = (v.vol_cjk / 10000).toFixed(1);
    volMetaLines.push(`  ${v.vol}: { label: 'VOLUME 0${v.vol} · 商業文庫正史版（約 ${vWan} 萬字）', title: '${v.title}', chapters: [`);
    v.chapters_loaded.forEach((ch, idx) => {
      const comma = idx < v.chapters_loaded.length - 1 ? ',' : '';
      volMetaLines.push(`    { id: '${ch.id}', label: '${ch.short_label}', badge: '${ch.badge}' }${comma}`);
    });
    volMetaLines.push('  ]},');
  }
  volMetaLines.push('};');
  const chToVol = Object.fromEntries(allChapters.map(c => [c.id, c.vol]));
  const volMetaJs = volMetaLines.join('\n') + `\nconst CH_TO_VOL = ${pyJsonCompact(chToVol)};`;
  newIndex = newIndex.replace(/const VOL_META = \{[\s\S]*?\};\s*const CH_TO_VOL = \{.*?\};/, () => volMetaJs);

  const vcgLines = ['const VOL_CHAPTER_GROUPS = ['];
  activeVols.forEach((v, vIdx) => {
    const items = v.chapters_loaded.map(ch => `{ id: '${ch.id}', label: 'Vol.${v.vol} 第 ${ch.ch_num} 章' }`).join(', ');
    const comma = vIdx < activeVols.length - 1 ? ',' : '';
    vcgLines.push(`  { vol: 'Vol.${v.vol}', label: 'Vol.${v.vol}', chs: [${items}] }${comma}`);
  });
  vcgLines.push('];');
  newIndex = newIndex.replace(/const VOL_CHAPTER_GROUPS = \[[\s\S]*?\];/, () => vcgLines.join('\n'));
  newIndex = newIndex.replace(/const OFFLINE_CACHE_NAME = '[^']+';/, `const OFFLINE_CACHE_NAME = 'ashen-instructor-v${APP_VERSION}';`);
  newIndex = newIndex.replace(/version: '[^']+', mode, total, failed, ts: Date\.now\(\)/, 'version: APP_VERSION, mode, total, failed, ts: Date.now()');

  const swPath = path.join(ROOT, 'sw.js');
  const origSw = fs.readFileSync(swPath, 'utf8');
  let newSw = origSw.replace(/const APP_VERSION = '[^']+';/, `const APP_VERSION = '${APP_VERSION}';`);
  newSw = newSw.replace(/const CACHE_NAME = '[^']+';/, `const CACHE_NAME = 'ashen-instructor-v${APP_VERSION}';`);

  mfObj.version = APP_VERSION;
  mfObj.canon_version = CANON_VERSION;
  mfObj.edition = `HKD 188 單主線典藏版 · Vol.1–${numVols} (${numChs} Chapters / ${totalGal} Gallery CGs)`;
  mfObj.total_cjk = totalCjk;
  mfObj.total_cg = allChapters.reduce((s, c) => s + c.cg_count, 0);
  mfObj.total_bg = allChapters.reduce((s, c) => s + c.bg_count, 0);
  mfObj.gallery_count = totalGal;
  mfObj.chapters = allChapters.map(c => ({
    id: c.id, vol: c.vol, file: c.file, title: c.title, cjk: c.cjk, cg_count: c.cg_count, bg_count: c.bg_count,
  }));
  mfObj.assets = assetsMap;
  mfObj.roadmap_arcs = ROADMAP_ARCS;
  const newMfText = JSON.stringify(mfObj, null, 2) + '\n';

  const diffs = [];
  if (newIndex !== origIndex) diffs.push('index.html');
  if (newSw !== origSw) diffs.push('sw.js');
  if (newMfText !== origMfText) diffs.push('data/manifest.json');

  if (checkOnly) {
    if (diffs.length) {
      console.log(`[DRIFT DETECTED] Out of sync: ${diffs.join(', ')}`);
      return 1;
    }
    console.log(`[OK] Zero drift! v${APP_VERSION} (Canon v${CANON_VERSION}) | ${numVols} vols, ${numChs} chapters, ${totalCjk} CJK chars, ${totalGal} gallery items (${assetSource}).`);
    return 0;
  }

  fs.writeFileSync(idxPath, newIndex, 'utf8');
  fs.writeFileSync(swPath, newSw, 'utf8');
  fs.writeFileSync(mfPath, newMfText, 'utf8');
  console.log(`[SYNCED] v${APP_VERSION} (Canon v${CANON_VERSION}) | asset_source=${assetSource}`);
  console.log(`  Volumes: ${numVols} | Chapters: ${numChs} | Total CJK: ${totalCjk} (${wanStr})`);
  console.log(`  Chapter CGs: ${mfObj.total_cg} | Stage BGs: ${mfObj.total_bg} | Gallery items: ${totalGal}`);
  console.log(`  ASSETS keys registered: ${Object.keys(assetsMap).length}`);
  console.log(`  Updated files: ${diffs.length ? diffs.join(', ') : '(already up to date)'}`);
  return 0;
}

function runLint() {
  const settingsBible = path.join(ROOT, 'settings', 'canon_bible.json');
  const legacyBible = path.join(ROOT, 'tools', 'canon_bible.json');
  const biblePath = fs.existsSync(settingsBible) ? settingsBible : legacyBible;
  const bible = JSON.parse(fs.readFileSync(biblePath, 'utf8'));
  const mfPath = path.join(ROOT, 'data', 'manifest.json');
  const manifest = fs.existsSync(mfPath) ? JSON.parse(fs.readFileSync(mfPath, 'utf8')) : {};
  const { assetsMap } = discoverAssets(manifest);
  const availableAssets = new Set(Object.keys(assetsMap));

  const chVolMap = {};
  for (const ch of manifest.chapters || []) {
    chVolMap[path.basename(ch.file)] = ch.vol;
    chVolMap[ch.file.replace(/^data\/chapters\//, '')] = ch.vol;
  }

  const rules = bible.terminology_and_formatting_rules.forbidden_substitutions.map(r => ({
    ...r,
    re: new RegExp(r.pattern, 'g'),
  }));
  const negGlassRe = /Clarissa[^。！？\n]{0,35}(?:未戴|沒有戴|並未配戴|無鏡片|沒戴[^。！？\n]{0,8}眼鏡)|(?:未戴|沒有戴|並未配戴|沒戴)[^。！？\n]{0,12}(?:細銀框|銀框|銀邊)?眼鏡/;
  const robePatchRe = /(?:外袍|蒼穹灰燼外袍)[^。！？\n]{0,20}(?:完好無損|毫髮無傷|沒有破損|未破損|絲毫未損|依舊完好)/;
  const longCircleRe = /(?:單環|雙環|三環|雙層|三層)[^。！？\n]{0,10}幾何術式魔法陣/;
  const idBoundaryRe = /(Celestine|Sylphia)[^。！？\n]{0,25}(二皇子|緋紅彗星|Athrun Zala|Athrun Aurelia)/;

  const chDir = path.join(ROOT, 'data', 'chapters');
  const files = listAllChapterFiles(chDir);
  const findings = [];

  // Workspace hygiene check: detect Drive (1) duplicates, .gdoc shortcuts, or stray .zip archives
  (function scanHygiene(dir, relPrefix) {
    if (!fs.existsSync(dir)) return;
    for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
      if (ent.name === '_temp' || ent.name === '.git' || ent.name === 'node_modules') continue;
      const abs = path.join(dir, ent.name);
      const rel = relPrefix ? `${relPrefix}/${ent.name}` : ent.name;
      if (ent.isDirectory()) {
        scanHygiene(abs, rel);
      } else if (ent.isFile()) {
        if (/ \(\d+\)\.[^.]+$/.test(ent.name)) {
          findings.push({ file: rel, pid: 'hygiene', severity: 'error', match: ent.name, rule: '偵測到 Google Drive 重複副本檔 (* (1).*)，請移除並以單一基準同步', snippet: rel });
        } else if (ent.name.endsWith('.gdoc')) {
          findings.push({ file: rel, pid: 'hygiene', severity: 'error', match: ent.name, rule: '偵測到殘留 Google Docs 捷徑檔 (*.gdoc)，請移除', snippet: rel });
        } else if (ent.name.endsWith('.zip')) {
          findings.push({ file: rel, pid: 'hygiene', severity: 'error', match: ent.name, rule: '偵測到工作區內散落 ZIP 壓縮檔（應歸檔至 ../Recovery_Points/ 或 _temp/）', snippet: rel });
        }
      }
    }
  })(ROOT, '');

  for (const fobj of files) {
    const fname = fobj.rel;
    const raw = fs.readFileSync(fobj.abs, 'utf8');
    const data = JSON.parse(raw);
    const html = data.html || '';
    const volNum = chVolMap[fname] ?? chVolMap[fobj.base];

    if (raw.includes('\ufffd')) {
      findings.push({ file: fname, pid: 'file', severity: 'error', match: 'U+FFFD', rule: 'U+FFFD 亂碼字元', snippet: fname });
    }
    const seenPids = new Set();
    for (const m of html.matchAll(/data-pid="([^"]+)"/g)) {
      if (seenPids.has(m[1])) findings.push({ file: fname, pid: m[1], severity: 'error', match: m[1], rule: '重複 data-pid', snippet: m[0] });
      seenPids.add(m[1]);
    }
    const seenIds = new Set();
    for (const m of html.matchAll(/\bid="([^"]+)"/g)) {
      if (seenIds.has(m[1])) findings.push({ file: fname, pid: m[1], severity: 'error', match: m[1], rule: '重複 HTML id', snippet: m[0] });
      seenIds.add(m[1]);
    }
    const cgSet = new Set();
    const bgSet = new Set();
    for (const m of html.matchAll(/data-(?:lightbox-)?asset="([^"]+)"/g)) {
      const aid = m[1];
      if (availableAssets.size && !availableAssets.has(aid)) {
        findings.push({ file: fname, pid: 'asset', severity: 'error', match: aid, rule: '不存在的圖檔資源', snippet: m[0] });
      }
      if (aid.startsWith('cg_')) cgSet.add(aid);
      else if (aid.startsWith('bg_') || aid.startsWith('loc_')) bgSet.add(aid);
    }
    if (cgSet.size < 2) {
      findings.push({
        file: fname, pid: 'cg-density', severity: 'warning', match: `cg=${cgSet.size},bg=${bgSet.size}`,
        rule: `本章彩頁 CG 不足 2 幅（cg_*=${cgSet.size}，bg_*/loc_*=${bgSet.size}）`, snippet: data.title || fname,
      });
    }

    let glassesCount = 0;
    const pRe = /<p[^>]*data-pid="([^"]+)"[^>]*>([\s\S]*?)<\/p>/g;
    let pm;
    while ((pm = pRe.exec(html)) !== null) {
      const [, pid, rawP] = pm;
      if (rawP.includes('canon-exception')) continue;
      const text = rawP.replace(/<[^>]+>/g, '');
      for (const r of rules) {
        r.re.lastIndex = 0;
        let hit;
        while ((hit = r.re.exec(text)) !== null) {
          findings.push({
            file: fname, pid, severity: r.severity, match: hit[0], rule: r.reason,
            snippet: text.slice(Math.max(0, hit.index - 20), hit.index + hit[0].length + 25),
          });
        }
      }
      if (volNum !== undefined && volNum <= 14 && idBoundaryRe.test(text)) {
        findings.push({ file: fname, pid, severity: 'warning', match: 'identity-boundary', rule: 'Vol.1-14 身份邊界提醒', snippet: text.slice(0, 90) });
      }
      if (text.includes('眼鏡') && (text.includes('Clarissa') || text.includes('細銀框') || text.includes('銀邊眼鏡'))) glassesCount++;
      if (negGlassRe.test(text)) findings.push({ file: fname, pid, severity: 'info', match: 'negative-glasses', rule: 'Gate 2.5 否定式眼鏡報幕', snippet: text.slice(0, 90) });
      if (robePatchRe.test(text)) findings.push({ file: fname, pid, severity: 'info', match: 'robotic-robe', rule: 'Gate 2.5 機械式外袍報幕', snippet: text.slice(0, 90) });
      if (longCircleRe.test(text)) findings.push({ file: fname, pid, severity: 'info', match: 'long-circle-phrase', rule: 'Gate 2.5 公式化魔法陣長詞', snippet: text.slice(0, 90) });
    }
    if (glassesCount >= 4) {
      findings.push({ file: fname, pid: 'glasses-freq', severity: 'info', match: `glasses=${glassesCount}`, rule: `Clarissa 眼鏡提及達 ${glassesCount} 次`, snippet: data.title || fname });
    }
  }

  // Frontend integrity checks on index.html & sw.js
  const idxHtml = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
  const swJs = fs.readFileSync(path.join(ROOT, 'sw.js'), 'utf8');
  if (idxHtml.includes('endings.json')) {
    findings.push({ file: 'index.html', pid: 'legacy', severity: 'error', match: 'endings.json', rule: '殘留已移除的 endings.json 請求', snippet: 'endings.json' });
  }
  if (idxHtml.includes('id="endingPanel"')) {
    findings.push({ file: 'index.html', pid: 'legacy', severity: 'error', match: 'endingPanel', rule: '殘留舊多結局區塊 #endingPanel', snippet: 'id="endingPanel"' });
  }
  if (idxHtml.includes('./data/meta.json')) {
    findings.push({ file: 'index.html', pid: 'offline', severity: 'error', match: './data/meta.json', rule: '離線下載引用不存在的 ./data/meta.json', snippet: './data/meta.json' });
  }
  const chFilesMatch = idxHtml.match(/const CH_FILES = (\{.*?\});/);
  if (!chFilesMatch) {
    findings.push({ file: 'index.html', pid: 'ch-files', severity: 'error', match: 'CH_FILES', rule: 'index.html 缺少分卷路徑映射表 CH_FILES', snippet: 'const CH_FILES = ...' });
  } else {
    try {
      const parsedMap = JSON.parse(chFilesMatch[1]);
      for (const [cid, relPath] of Object.entries(parsedMap)) {
        const absTarget = path.join(ROOT, ...relPath.split('/'));
        if (!fs.existsSync(absTarget)) {
          findings.push({ file: 'index.html', pid: 'ch-files', severity: 'error', match: cid, rule: `CH_FILES 指向不存在的章節檔: ${relPath}`, snippet: `${cid} -> ${relPath}` });
        }
      }
    } catch (err) {
      findings.push({ file: 'index.html', pid: 'ch-files', severity: 'error', match: 'CH_FILES', rule: `CH_FILES JSON 解析失敗: ${err.message}`, snippet: 'CH_FILES' });
    }
  }
  for (const m of idxHtml.matchAll(/data-(?:lightbox-)?asset="([^"]+)"/g)) {
    const aid = m[1];
    if (availableAssets.size && !availableAssets.has(aid)) {
      findings.push({ file: 'index.html', pid: 'asset', severity: 'error', match: aid, rule: 'index.html 引用不存在的圖檔資源', snippet: m[0] });
    }
  }
  let scriptIdx = 0;
  for (const m of idxHtml.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi)) {
    scriptIdx++;
    const code = m[1].trim();
    if (!code) continue;
    try {
      new vm.Script(code, { filename: `index.html#script-${scriptIdx}` });
    } catch (err) {
      findings.push({ file: 'index.html', pid: `script-${scriptIdx}`, severity: 'error', match: 'JS-SYNTAX', rule: `JS 語法錯誤: ${err.message}`, snippet: err.stack.split('\n')[0] });
    }
  }
  try {
    new vm.Script(swJs, { filename: 'sw.js' });
  } catch (err) {
    findings.push({ file: 'sw.js', pid: 'syntax', severity: 'error', match: 'JS-SYNTAX', rule: `sw.js 語法錯誤: ${err.message}`, snippet: err.message });
  }

  const errors = findings.filter(x => x.severity === 'error');
  const warnings = findings.filter(x => x.severity === 'warning');
  const infos = findings.filter(x => x.severity === 'info');
  console.log(`Canon Linter v3.0 (Node) | Scanned ${files.length} chapters + index.html (${scriptIdx} script blocks) + sw.js against Bible v${bible.schema_version}.`);
  console.log(`Summary: ${errors.length} errors, ${warnings.length} warnings, ${infos.length} info checks.`);
  for (const [label, arr] of [['ERRORS', errors], ['WARNINGS', warnings], ['INFO', infos]]) {
    if (arr.length) {
      console.log(`\n--- ${label} (${arr.length}) ---`);
      for (const it of arr) console.log(`[${it.file}:${it.pid}] (${it.match}) ${it.rule}\n    -> ${it.snippet}`);
    }
  }
  return errors.length ? 1 : 0;
}

const args = new Set(process.argv.slice(2));
let exitCode = 0;
if (args.has('--sync')) exitCode |= runSync(false);
else if (args.has('--check')) exitCode |= runSync(true);
if (args.has('--lint')) exitCode |= runLint();
if (!args.has('--sync') && !args.has('--check') && !args.has('--lint')) {
  exitCode |= runSync(true);
  exitCode |= runLint();
}
process.exit(exitCode);
