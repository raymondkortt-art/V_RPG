# Gemini App (Neon) Task 模式交接清單 — Season 1（Vol.4 補完＋Vol.5–Vol.9）CG、封面與常規任務排程

> **最後更新**：`2027-01-01`（**Vol.6 全 6 章 87,793 字 6/6 Grade S `[CLEAN]` 完稿並正式通過 Gate 2.5 多角色深度交叉審查！** 現已正式解鎖 **Vol.6 Gate 3（18 張劇情 CG，分 6 批 `G-06-CG1`–`G-06-CG6`）** 與 **Vol.7 前置必備立繪 `s_livia_banquet.webp`**；`Vol.7 Gate 0` 細綱亦已草擬完成待使用者審核拍板！）
> **適用對象**：Gemini App（**Neon** / Task 模式，已啟用 `ashen-assistant-workflow` Skill）  
> **分工定位**：**Antigravity** 專注於 Season 1 宏觀架構、逐卷深寫高質感正文與 Gate 2.5 敘事審查；所有 **CG 繪製、單卷封面、L2 地點圖、設定表與輕量資料對帳**，一律透過本檔分批交給 **Gemini App (Neon)** 執行。  
> **絕對鐵律**：所有產出與修改一律對準 GitHub `raymondkortt-art/V_RPG` 的 **`staging` 分支**；嚴禁直推 `main`、嚴禁逐檔上傳覆蓋 Drive `current/`、嚴禁覆蓋既有 12 格金框 `expr_*.webp`；**全系列所有圖稿畫風一律鎖定為「純日本商業動漫／輕小說高階賽璐珞」（銳利線稿、清晰賽璐珞分色；嚴禁奇幻寫實、半寫實厚塗、歐美油畫或 3D 質感），並依四級完稿標準執行：封面採 Tier S（Cygames《公主連結☆Re:Dive》／一線輕小說劇場版 Key Visual 級光影與鏡頭張力）、高潮 CG 採 Tier A、日常 CG 採 Tier B、設定表／地點圖採 Tier C 平光基準**；所有新圖／修圖必先出預覽獲使用者確認 OK 後再轉 `.webp` 寫入 `assets/` 或 `settings/`。

---

## 一、已完成項目（存檔備查）

- ✅ **`G-01` Vol.5 主視覺封面（`assets/cover_vol5.webp`）**：已由 Gemini App 完成並推送至 `staging`（`06a4426`），且已完成雙腳本同步入 `manifest.json` 與 `index.html`（`63d44a5`）。
- ✅ **`G-02` 舊 CG P1 翻新**：已完成入倉對齊。
- ✅ **`G-03.1` `ROADMAP_ARCS` 季末終點對齊**：已同步更新為 `Season 1 · Vol.6`／`Season 1 · Vol.7–9`／`Season 2 · Vol.10–20`。
- ✅ **`G-03.2` `season1_costume_ledger.json` 狀態對帳**：已完成清理對齊。
- ✅ **`G-05-1` ～ `G-05-6`（Vol.5 Ch.1–Ch.6 全 18 張 CG）**：已完成繪製、嵌回章節並隨 `v5.0.0` 正式發佈至 `main`。
- ✅ **`Vol.1–Vol.5 全書 30 章總精修`**：全數升級為 `prose_audit` 30/30 評級 S `[CLEAN]`（0 RED / 0 YEL），並已隨 `bec621a` 正式發佈至 `main`。
- ✅ **`Vol.6 全 6 章正文＋Gate 2.5 多角色深度審查`**：`v6_ch01.json`–`v6_ch06.json`（共 **87,793 純中文字**）全數達成 `prose_audit --strict` **6/6 Grade S `[CLEAN]`**（0 RED / 0 YEL），完成四角色交叉評審與 Tier A+B 微創修補，正式解鎖 Vol.6 Gate 3（18 張 CG）。
- ✅ **`G-06-P1` ～ `G-06-P3`（Vol.6 開工前設定圖與使魔／坐騎 6 合 1 整合圖）**：已定版轉 `.webp` 寫入 `settings/character_sheets/` 與 `settings/pet_sheets/` 並附 `README.md` 索引。
- ✅ **`G-06-1` Vol.6 克勞德公爵府室內 L2 地點圖（`settings/location_sheets/loc_v6_sub_claude_manor.webp`）**：已定版入倉。
- ✅ **`G-06-2` Vol.6 主視覺封面（`assets/cover_vol6.webp`）**：已完成入倉並納入畫廊封面列。
- ✅ **`Vol.7 Gate 1 地點圖與封面`**：`loc_v7_sub_palace_banquet_hall.webp`、`loc_v7_sub_royal_library.webp` 與 `assets/cover_vol7.webp` 已完成定版並發佈至 `main`（`bec621a`）。
- ✅ **`Vol.8 Gate 1 地點圖與封面`**：`loc_v8_sub_safehouse_clinic.webp`、`loc_v8_sub_smoke_tavern_cellar.webp` 與 `assets/cover_vol8.webp` 已由 Gemini App 完成定版並推送至 `staging`（`a0bbb95`）。
- ✅ **Vol.9 Gate 1 地點圖與封面（`loc_v9_sub_privy_council_hall.webp`、`loc_v9_sub_palace_vault.webp`、`assets/cover_vol9.webp`）**：已定版入倉，至此 **Season 1（Vol.5–Vol.9）全部 Gate 1 地點設定圖與單卷主視覺封面 100% 就位**。
- ✅ **`G-S1-COVER` Season 1（Vol.1–9）16:9 橫幅主視覺海報（`assets/cover_season1.webp`）**：已完成 Tier S 劇場版 Key Visual 定版並推送至 `staging`（`6cad01a`）。

---

## 二、現在即可立即交給 Gemini App (Neon) 的高優先任務（Queue A）

### 🔥 任務組 `G-06-CG1` ～ `G-06-CG6`（新解鎖・主線優先）：Vol.6《王都危城政變篇・起》Gate 3 全 18 張劇情 CG（6 批）
- **完整規格書**：[`handoff/art_briefs/vol06_cg_brief.md`](./art_briefs/vol06_cg_brief.md)（100% 核對實倉衣櫃與 18 處預埋 `CG_ANCHOR`）
- **批次總覽**（每批 3 張＝1 章，採純日本商業動漫／輕小說高階賽璐珞 Tier A/B＋秋日無雪私服輪換）：
  - **`G-06-CG1`（Ch.1）**：`cg_v6_ch1_capital_arrival.webp`（Tier B+）、`cg_v6_ch1_theo_reunion.webp`（Tier B）、`cg_v6_ch1_white_tower_watch.webp`（Tier B+）
  - **`G-06-CG2`（Ch.2）**：`cg_v6_ch2_dessert_street.webp`（Tier B）、`cg_v6_ch2_red_candle_tavern.webp`（Tier B）、`cg_v6_ch2_sewer_hatch.webp`（Tier B+）
  - **`G-06-CG3`（Ch.3）**：`cg_v6_ch3_gallery_reunion.webp`（Tier B+）、`cg_v6_ch3_regency_chess.webp`（Tier B）、`cg_v6_ch3_siblings_quiet.webp`（Tier B+ 情感 PV｜**Olivia 零皇冠**）
  - **`G-06-CG4`（Ch.4）**：`cg_v6_ch4_claude_manor.webp`（Tier B）、`cg_v6_ch4_lucian_proposal.webp`（Tier B+）、`cg_v6_ch4_balcony_ledger.webp`（Tier B+ 情感 PV）
  - **`G-06-CG5`（Ch.5）**：`cg_v6_ch5_celestine_rebuttal.webp`（Tier A 文戲 PV）、`cg_v6_ch5_alley_clash.webp`（Tier A 武戲 PV）、`cg_v6_ch5_lucian_realize.webp`（Tier A 連戲）
  - **`G-06-CG6`（Ch.6）**：`cg_v6_ch6_blackmarket_bait.webp`（Tier B）、`cg_v6_ch6_regency_decree.webp`（Tier A 卷末大場面｜**Olivia 零皇冠**）、`cg_v6_ch6_victor_ledger.webp`（Tier A 卷末炸彈）
- **驗收流程**：每批先列 `[Wardrobe Cast]` 並出 3 張預覽圖獲使用者確認 OK ➔ 轉 `.webp` 寫入 `assets/` ➔ 替換對應 `vol06/v6_ch0X.json` 內之 `<!-- CG_ANCHOR: ... -->` ➔ 跑 `sync_web.py --sync` / `--check` + `canon_linter.py` 歸零後推送 `staging`。

### 🎀 任務組 `G-07-WARDROBE`（Vol.7 開工前必備・1 張立繪）：補齊 `assets/s_livia_banquet.webp`
- **目的**：目前七大女主中僅剩 `Livia` 尚未入倉正式晚宴禮服立繪（`s_athrun_banquet`、`s_celestine_banquet`、`s_clarissa_banquet`、`s_elena_banquet`、`s_olivia_banquet`、`s_luna_banquet`、`s_shin_banquet`、`s_alistair_banquet` 均已在倉）。Vol.7《假面夜宴》Ch.3–4 需全員盛裝赴宴，故須於 Vol.7 Gate 3 前入倉。
- **規格**：Tier C 純白底平光全身立繪（純日本商業動漫／輕小說賽璐珞、158cm / D-85 嬌小極細腰、`R_ART_01` 比例），蜜棕微捲及肩短髮＋金琥珀眸＋**左側暗紅緞帶《隱狐緋結》常駐（不露狐耳）**；俐落又帶靈動俏皮感的酒紅／深緋金邊短款不對稱晚宴禮裙（便於暗處行動，配黑色緞帶細跟鞋與大腿隱藏式暗袋飾帶，絕不厚重拖地）。

### 🔥 任務組 `G-04-EXP`（補完舊卷）：Vol.4《翠霧聖樹篇》精準補完 6 張核心人物 CG（2 批）
- **完整規格書**：[`handoff/art_briefs/vol04_cg_brief.md`](./art_briefs/vol04_cg_brief.md)（已核對實倉衣櫃與預埋 6 個 `CG_ANCHOR`）
  - **Batch A（`G-04-EXP-A`｜Ch.1–3）**：`cg_v4_ch1_jade_pact.webp`、`cg_v4_ch2_guesthouse_briefing.webp`、`cg_v4_ch3_elena_pulse.webp`。
  - **Batch B（`G-04-EXP-B`｜Ch.4–6）**：`cg_v4_ch4_terrace_breach.webp`、`cg_v4_ch5_altar_shield.webp`、`cg_v4_ch6_courtyard_salute.webp`。

### 📌 任務組 `G-07-P1`（Vol.7–9 配角設定表）：王都中後期關鍵配角 2×2 設定圖
- **檔案路徑**：`settings/character_sheets/s_vol7_9_capital_cast_sheet.webp`（同步更新 `settings/character_sheets/README.md`）。
- **4 格人物清單**（Tier C 平光賽璐珞、白底無文字浮水印）：
  1. **`C37 Captain Renaud Hale`**（Athrun 派少壯軍官｜王都衛戍參謀上尉）
  2. **`C27 Major Kaelen`**（多恩伯爵麾下邊防輜重營少校）
  3. **`C38 Viscount Gregor Malcor`**（Alistair 派貪官核心｜王室軍需庫總管）
  4. **`C29 Cassian`**（《灰燼議庭》第五執行官麾下精銳外勤隊長）

---

## 三、Season 1（Vol.5–Vol.9）閘門進度總表（Queue B｜未達閘門勿搶跑）

> **SOP v2.2 紅線**：**所有劇情內頁 CG 一律等該卷正文通過 Gate 2.5 後才於 Gate 3 繪製**（避免邊寫邊畫造成造型或場景翻修）。

| 卷別 | Gate 1 地點圖狀態 | 單卷封面 | 正文（Gate 2.5） | Gate 3 劇情 CG 配額 | 本卷必守服裝與視覺紅線 |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **Vol.5** | ✅ 已完成（5/5） | ✅ `cover_vol5.webp` | ✅ **6/6 章 Grade S** | ✅ **18/18 已全數上線（`v5.0.0`）** | 索爾維亞乾燥赤岩**零雪景**；依 `CG_WARDROBE_AND_STYLING_GUIDE.md` 輪換造型；`Olivia` 書房袍**不戴皇冠** |
| **Vol.6** | ✅ 已完成（4/4，含 `loc_v6_sub_claude_manor`） | ✅ `cover_vol6.webp` | ✅ **6/6 章 Grade S（87,793 字｜Gate 2.5 PASSED）** | 🔓 **已解鎖（18 張｜`G-06-CG1`–`CG6`，見 `vol06_cg_brief.md`）** | 秋初私服／制服**零雪景**；`Olivia` 全卷**嚴禁戴皇冠**；`Clarissa` 18 張**全不戴眼鏡**；下城暗門嚴守 `loc_v6_royal_capital_lower_sewers.webp` |
| **Vol.7** | ✅ 已完成（2/2：`loc_v7_sub_palace_banquet_hall`、`loc_v7_sub_royal_library`） | ✅ `cover_vol7.webp` | 📋 **Gate 0 細綱已草擬（待使用者核准開寫）** | 🔒 待 Gate 2.5（18 張；可先補 `s_livia_banquet.webp` 與 `G-07-P1`） | 全員 `s_*_banquet`；**`Olivia` 僅國宴正場可戴小皇冠**；`Alex` 保持**炭黑偽裝髮**；`Shin`/`Luna` 用 `s_shin_casual`＋`s_luna_date_cardigan`；全卷深秋**零雪景** |
| **Vol.8** | ✅ 已完成（2/2：`loc_v8_sub_safehouse_clinic`、`loc_v8_sub_smoke_tavern_cellar`） | ✅ `cover_vol8.webp` | 🔒 未開寫 | 🔒 待 Gate 2.5（18–21 張） | 初冬飄雪，全員冬裝（`s_*_winter` / `s_livia_cloak`）；雪夜實戰必附 `cond_*.webp` |
| **Vol.9** | ✅ 已完成（2/2：`loc_v9_sub_privy_council_hall`、`loc_v9_sub_palace_vault`） | ✅ `cover_vol9.webp` | 🔒 未開寫 | 🔒 待 Gate 2.5（21–24 張） | 冬裝戰損必附 `cond_*.webp`；`Livia` 四尾用 `s_livia_fox.webp`；Ch.5–6 病房私室 `Olivia` 不戴皇冠 |

---

## 四、給使用者的「一鍵複製貼給 Gemini App (Neon)」交辦指令範本

> **使用方式**：在 Gemini App 開新對話並切到 **Neon / Task 模式**（已啟用 `ashen-assistant-workflow` Skill），直接複製下面任一段貼上即可；確認預覽圖都滿意後再回「OK，請轉 `.webp` 寫入對應目錄、更新索引並推送 `staging`」。

### 指令 V6-1（Vol.6 Gate 3 Batch 1｜Ch.1 共 3 張）：`G-06-CG1`
```text
請先讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 AGENTS.md、handoff/art_briefs/vol06_cg_brief.md、handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md 與 settings/canon_bible.json，執行已解鎖之 Vol.6 Gate 3 Batch 1（G-06-CG1｜Ch.1 共 3 張 16:9 橫幅劇情 CG）：
1. assets/cg_v6_ch1_capital_arrival.webp（Tier B+｜南西爾維亞門初入王都全景）
2. assets/cg_v6_ch1_theo_reunion.webp（Tier B｜中城琥珀鐘茶室隔音結界兄弟重逢）
3. assets/cg_v6_ch1_white_tower_watch.webp（Tier B+｜黃昏白塔高窗 Valerius 與 Aldric Dorn 壓迫剪影）
嚴守純日本商業動漫／輕小說高階賽璐珞畫風（銳利乾淨線稿、清晰賽璐珞分色、通透光影與 Rim Light、嚴禁寫實／厚塗／油畫／3D、畫面零文字、秋日零積雪）、R_ART_01 比例階梯，以及 Alex 炭黑髮碧綠眸無眼鏡、Clarissa 本批不戴眼鏡之紅線。
請先列出本批 [Wardrobe Cast] 核對表並輸出 3 張預覽圖供我確認；獲我確認 OK 後，再轉 .webp 寫入 assets/、替換 data/chapters/vol06/v6_ch01.json 內對應的 <!-- CG_ANCHOR: ... --> 標記、跑完 sync_web.py --sync / --check 與 canon_linter.py 驗證歸零並推送 staging（嚴禁碰 main）。
```

### 指令 V6-2（Vol.6 Gate 3 Batch 2｜Ch.2 共 3 張）：`G-06-CG2`
```text
請讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 handoff/art_briefs/vol06_cg_brief.md 與 CG_WARDROBE_AND_STYLING_GUIDE.md，執行 Vol.6 Gate 3 Batch 2（G-06-CG2｜Ch.2 共 3 張 16:9 橫幅劇情 CG）：
4. assets/cg_v6_ch2_dessert_street.webp（Tier B｜秋日暖陽中城甜品街五人修羅場，全員秋日私服）
5. assets/cg_v6_ch2_red_candle_tavern.webp（Tier B｜紅燭酒館暖黃油燈與 Bram 老爹、Gareth 暢談）
6. assets/cg_v6_ch2_sewer_hatch.webp（Tier B+｜酒窖燭影勘察 S1→S3 黑鐵暗門，對照 loc_v6_royal_capital_lower_sewers.webp）
嚴守純日本商業動漫／輕小說高階賽璐珞畫風（零寫實／厚塗／油畫／3D、零文字、零積雪）、R_ART_01 比例與 Clarissa 不戴眼鏡紅線。先列 [Wardrobe Cast] 並出 3 張預覽圖供我確認，OK 後再轉 .webp 寫入、替換 v6_ch02.json 錨點、同步六檢並推 staging。
```

### 指令 V6-3（Vol.6 Gate 3 Batch 3｜Ch.3 共 3 張）：`G-06-CG3`
```text
請讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 handoff/art_briefs/vol06_cg_brief.md 與 CG_WARDROBE_AND_STYLING_GUIDE.md，執行 Vol.6 Gate 3 Batch 3（G-06-CG3｜Ch.3 共 3 張 16:9 橫幅劇情 CG）：
7. assets/cg_v6_ch3_gallery_reunion.webp（Tier B+｜秋葉飄落離宮花廊，Olivia 微服風衣 s_olivia_incognito_coat 零皇冠）
8. assets/cg_v6_ch3_regency_chess.webp（Tier B｜密室王都地圖推演十四日紅線，s_olivia_private 零皇冠＋Harlan/Isolde＋結晶史萊姆）
9. assets/cg_v6_ch3_siblings_quiet.webp（Tier B+ 情感 PV｜散會微光壁爐室姊弟溫情，s_olivia_private 零皇冠）
特別注意：本批 3 張 Olivia 皆嚴禁配戴任何皇冠或王冠頭飾！嚴守純日本商業動漫／輕小說高階賽璐珞畫風（零寫實／厚塗／油畫／3D、零文字、零積雪）。先列 [Wardrobe Cast] 出 3 張預覽圖確認，OK 後寫入、替換 v6_ch03.json 錨點並推 staging。
```

### 指令 V6-4（Vol.6 Gate 3 Batch 4｜Ch.4 共 3 張）：`G-06-CG4`
```text
請讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 handoff/art_briefs/vol06_cg_brief.md 與 CG_WARDROBE_AND_STYLING_GUIDE.md，執行 Vol.6 Gate 3 Batch 4（G-06-CG4｜Ch.4 共 3 張 16:9 橫幅劇情 CG，空間對照 loc_v6_sub_claude_manor.webp）：
10. assets/cg_v6_ch4_claude_manor.webp（Tier B｜克勞德公爵府燭光宴會廳六人群像，Clarissa 不戴眼鏡）
11. assets/cg_v6_ch4_lucian_proposal.webp（Tier B+｜Lucian 優雅舉杯以九萬金幣過橋書施壓 Celestine）
12. assets/cg_v6_ch4_balcony_ledger.webp（Tier B+ 情感 PV｜公爵府暮色露台晚風交接帳冊，Celestine 蛻變定格）
嚴守純日本商業動漫／輕小說高階賽璐珞畫風（零寫實／厚塗／油畫／3D、零文字、零積雪）與 R_ART_01 比例。先列 [Wardrobe Cast] 出 3 張預覽圖確認，OK 後寫入、替換 v6_ch04.json 錨點並推 staging。
```

### 指令 V6-5（Vol.6 Gate 3 Batch 5｜Ch.5 高潮雙 PV 共 3 張）：`G-06-CG5`
```text
請讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 handoff/art_briefs/vol06_cg_brief.md 與 CG_WARDROBE_AND_STYLING_GUIDE.md，執行 Vol.6 Gate 3 Batch 5（G-06-CG5｜Ch.5 共 3 張 Tier A 高潮 16:9 橫幅劇情 CG）：
13. assets/cg_v6_ch5_celestine_rebuttal.webp（Tier A 文戲 PV｜議事長桌前 Celestine 換穿騎裝 s_celestine_riding_casual 拍案亮證反殺）
14. assets/cg_v6_ch5_alley_clash.webp（Tier A 武戲 PV｜濃霧石巷 Alex 動態改寫《靜默斷弧》破毒刃 × Celestine《霜羽長劍》× Lucian《折影細劍・雙虛》）
15. assets/cg_v6_ch5_lucian_realize.webp（Tier A 連戲｜硝煙微散後 Lucian 收起傲慢凝視 Alex 與 Shiro 背影）
嚴守 Tier A 85–90% Key Visual 純日本商業動漫／輕小說高階賽璐珞光影與動態張力（杜絕立繪硬貼背景感、必附 cond_*.webp 風化、Alex 外袍完好無破、零文字、零積雪）。先列 [Wardrobe Cast] 出 3 張預覽圖確認，OK 後寫入、替換 v6_ch05.json 錨點並推 staging。
```

### 指令 V6-6（Vol.6 Gate 3 Batch 6｜Ch.6 卷末收官共 3 張）：`G-06-CG6`
```text
請讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 handoff/art_briefs/vol06_cg_brief.md 與 CG_WARDROBE_AND_STYLING_GUIDE.md，執行 Vol.6 Gate 3 Batch 6（G-06-CG6｜Ch.6 共 3 張 16:9 橫幅劇情 CG）：
16. assets/cg_v6_ch6_blackmarket_bait.webp（Tier B｜紅燭酒館密室 Alex、Theo、Livia 與 Bram 老爹交接假帳封袋）
17. assets/cg_v6_ch6_regency_decree.webp（Tier A 史詩大場面｜白塔十二響巨鐘下王宮高階 Alistair 執攝政短杖，Magnus 與 Beatrice 鎮國雙壁肅立，二樓西廊 Olivia 著 s_olivia_study_robe 零皇冠冷視）
18. assets/cg_v6_ch6_victor_ledger.webp（Tier A 卷末炸彈｜昏暗銅鐘茶室 Victor Ashford 審視假帳並扣合《隔音結界懷錶》）
嚴守純日本商業動漫／輕小說高階賽璐珞畫風（零寫實／厚塗／油畫／3D、零文字、零積雪）與 Olivia 嚴禁戴皇冠紅線。先列 [Wardrobe Cast] 出 3 張預覽圖確認，OK 後寫入、替換 v6_ch06.json 錨點並推 staging。
```

### 指令 V7-PREP（Vol.7 前置立繪＋配角設定表）：`G-07-WARDROBE` ＋ `G-07-P1`
```text
請先讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 AGENTS.md、handoff/GEMINI_APP_SEASON1_TASK_QUEUE.md、handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md 與 settings/canon_bible.json，執行以下兩項 Vol.7 前置美術任務（全數採 Tier C 純白底平光・純日本商業動漫／輕小說賽璐珞畫風，嚴禁寫實／厚塗／油畫／3D，畫面零文字浮水印）：
1. G-07-WARDROBE：繪製 Livia 正式晚宴禮服立繪 assets/s_livia_banquet.webp（158cm/D-85 嬌小極細腰、蜜棕微捲及肩短髮、金琥珀眸、左側暗紅緞帶《隱狐緋結》常駐且不露狐耳；酒紅深緋金邊俐落不對稱短款晚宴禮裙，兼顧華麗與機動性）。
2. G-07-P1：繪製 Vol.7–9 王都中後期關鍵配角 2x2 整合設定表 settings/character_sheets/s_vol7_9_capital_cast_sheet.webp（C37 Captain Renaud Hale、C27 Major Kaelen、C38 Viscount Gregor Malcor、C29 Cassian 四位角色）。
請先輸出預覽圖供我確認，確認 OK 後再轉 .webp 寫入對應路徑、更新 README/manifest 索引並推 staging。
```

### 指令 A-1（補完舊卷 Batch A｜Vol.4 第 1–3 章）：`G-04-EXP-A`
```text
請先讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 AGENTS.md、handoff/art_briefs/vol04_cg_brief.md、handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md 與 settings/canon_bible.json，執行任務組 G-04-EXP 的 Batch A（Vol.4 第 1–3 章補完，共 3 張 16:9 橫幅劇情 CG）：
1. assets/cg_v4_ch1_jade_pact.webp（Tier B+｜白玉議庭翡翠律契成光）
2. assets/cg_v4_ch2_guesthouse_briefing.webp（Tier B｜東翼客館星夜分工＋精靈篇衣櫃輪換）
3. assets/cg_v4_ch3_elena_pulse.webp（Tier B+｜第一試煉林心辨脈翡翠親和光塵）
嚴守純日本商業動漫／輕小說高階賽璐珞畫風（銳利乾淨線稿、清晰賽璐珞分色、通透光影與 Rim Light、嚴禁寫實／厚塗／油畫／3D、畫面零文字、零積雪）、R_ART_01 比例階梯，以及 Clarissa 本批 3 張皆不戴眼鏡之紅線。
請先列出本批 [Wardrobe Cast] 核對表並輸出 3 張預覽圖供我確認；獲我確認 OK 後，再轉 .webp 寫入 assets/、替換 data/chapters/vol04/v4_ch01.json～v4_ch03.json 內對應的 <!-- CG_ANCHOR: ... --> 標記、執行 sync_web.py --sync / --check 與 canon_linter.py 驗證歸零並推送 staging（嚴禁碰 main）。
```

### 指令 A-2（補完舊卷 Batch B｜Vol.4 第 4–6 章）：`G-04-EXP-B`
```text
請讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 handoff/art_briefs/vol04_cg_brief.md 與 CG_WARDROBE_AND_STYLING_GUIDE.md，執行任務組 G-04-EXP 的 Batch B（Vol.4 第 4–6 章補完，共 3 張 16:9 橫幅劇情 CG）：
4. assets/cg_v4_ch4_terrace_breach.webp（Tier A 高潮｜月影露台紫蝕劇變，Sylphia 劃開祭典長裙露戰靴長腿迎戰）
5. assets/cg_v4_ch5_altar_shield.webp（Tier A 高潮｜樹心祭壇 Livia 右肩擋刃負傷 × Clarissa 摘鏡震怒展開星銀折射陣）
6. assets/cg_v4_ch6_courtyard_salute.webp（Tier B 療癒群像｜晨光活木庭院 Aerion 傲嬌拋出翠嵐續脈膏、二樓窗邊 Sylphia 紅暈微笑）
嚴守純日本商業動漫／輕小說高階賽璐珞畫風（Tier A 需具備 85–90% Key Visual 環境光包覆與動態張力，杜絕立繪硬貼背景感；畫面零文字、零積雪；Clarissa 皆不戴眼鏡；必附 cond_*.webp 疊加戰損汗塵）。
請先列出本批 [Wardrobe Cast] 並輸出 3 張預覽圖供我確認，確認 OK 後再轉 .webp 寫入 assets/、替換 data/chapters/vol04/v4_ch04.json～v4_ch06.json 內對應的 <!-- CG_ANCHOR: ... --> 標記、跑完同步與六檢並推送 staging（嚴禁碰 main）。
```
