# Gemini App (Neon) Task 模式交接清單 — Season 1（Vol.4 補完＋Vol.5–Vol.9）CG、封面與常規任務排程

> **最後更新**：`2026-12-31`（準備發佈 **`v5.1.0`**；`staging` 已完成 **Season 1 主視覺橫幅海報（`cover_season1.webp`，`6cad01a`）、全九卷單卷封面（`cover_vol1`～`cover_vol9`）與 Vol.5–Vol.9 全部 Gate 1 地點圖**，閱讀器已升級為「四季橫切 ➔ 單卷封面書架 ➔ 單卷專頁」架構，Queue A 下一步為 **🔥 最高優先 `G-04-EXP`（Vol.4 精準補完 6 張核心人物 CG，分 2 批）**，接續 **`G-07-P1` 配角設定表**！）
> **適用對象**：Gemini App（**Neon** / Task 模式，已啟用 `ashen-assistant-workflow` Skill）  
> **分工定位**：**Antigravity** 專注於 Season 1 宏觀架構、逐卷深寫高質感正文與 Gate 2.5 敘事審查；所有 **CG 繪製、單卷封面、L2 地點圖、設定表與輕量資料對帳**，一律透過本檔分批交給 **Gemini App (Neon)** 執行。  
> **絕對鐵律**：所有產出與修改一律對準 GitHub `raymondkortt-art/V_RPG` 的 **`staging` 分支**；嚴禁直推 `main`、嚴禁逐檔上傳覆蓋 Drive `current/`、嚴禁覆蓋既有 12 格金框 `expr_*.webp`；**全系列所有圖稿畫風一律鎖定為「純日本商業動漫／輕小說高階賽璐珞」（銳利線稿、清晰賽璐珞分色；嚴禁奇幻寫實、半寫實厚塗、歐美油畫或 3D 質感），並依四級完稿標準執行：封面採 Tier S（Cygames《公主連結☆Re:Dive》／一線輕小說劇場版 Key Visual 級光影與鏡頭張力）、高潮 CG 採 Tier A、日常 CG 採 Tier B、設定表／地點圖採 Tier C 平光基準**；所有新圖／修圖必先出預覽獲使用者確認 OK 後再轉 `.webp` 寫入 `assets/` 或 `settings/`。

---

## 一、已完成項目（存檔備查）

- ✅ **`G-01` Vol.5 主視覺封面（`assets/cover_vol5.webp`）**：已由 Gemini App 完成並推送至 `staging`（`06a4426`），且已完成雙腳本同步入 `manifest.json` 與 `index.html`（`63d44a5`）。
- ✅ **`G-02` 舊 CG P1 翻新**：已完成入倉對齊。
- ✅ **`G-03.1` `ROADMAP_ARCS` 季末終點對齊**：已同步更新為 `Season 1 · Vol.6`（連載中）／`Season 1 · Vol.7–9`／`Season 2 · Vol.10–20`。
- ✅ **`G-03.2` `season1_costume_ledger.json` 狀態對帳**：已完成清理對齊。
- ✅ **`G-05-1` ～ `G-05-6`（Vol.5 Ch.1–Ch.6 全 18 張 CG）**：已完成繪製、嵌回章節並隨 `v5.0.0` 正式發佈至 `main`。
- ✅ **`Vol.1–Vol.5 全書 30 章總精修`**：全數升級為 `prose_audit` 30/30 評級 S `[CLEAN]`（0 RED / 0 YEL），並已隨 `bec621a` 正式發佈至 `main`。
- ✅ **`G-06-P1` ～ `G-06-P3`（Vol.6 開工前設定圖與使魔／坐騎 6 合 1 整合圖）**：已定版轉 `.webp` 寫入 `settings/character_sheets/` 與 `settings/pet_sheets/` 並附 `README.md` 索引。
- ✅ **`G-06-1` Vol.6 克勞德公爵府室內 L2 地點圖（`settings/location_sheets/loc_v6_sub_claude_manor.webp`）**：已定版入倉。
- ✅ **`G-06-2` Vol.6 主視覺封面（`assets/cover_vol6.webp`）**：已完成入倉並納入畫廊封面列。
- ✅ **`Vol.7 Gate 1 地點圖與封面`**：`loc_v7_sub_palace_banquet_hall.webp`（宮殿尺度升級版）、`loc_v7_sub_royal_library.webp`（國家藏書殿堂尺度升級版）與 `assets/cover_vol7.webp`（Option B：夜宴舞池共舞 × 高台俯瞰）已完成定版並發佈至 `main`（`bec621a`）。
- ✅ **`Vol.8 Gate 1 地點圖與封面`**：`loc_v8_sub_safehouse_clinic.webp`（藏身診所安全屋）、`loc_v8_sub_smoke_tavern_cellar.webp`（煙霧酒館地下密室）與 `assets/cover_vol8.webp`（Option A）已由 Gemini App 完成定版並推送至 `staging`（`a0bbb95`）。
- ✅ **Vol.9 Gate 1 地點圖與封面（`loc_v9_sub_privy_council_hall.webp`、`loc_v9_sub_palace_vault.webp`、`assets/cover_vol9.webp` Option E）**：已定版入倉，至此 **Season 1（Vol.5–Vol.9）全部 Gate 1 地點設定圖與單卷主視覺封面 100% 就位**。
- ✅ **`G-S1-COVER` Season 1（Vol.1–9）16:9 橫幅主視覺海報（`assets/cover_season1.webp`）**：已完成 Tier S 劇場版 Key Visual 定版並推送至 `staging`（`6cad01a`），已同步註冊至 `data/manifest.json`、`tools/sync_web.py` / `tools/v14_qa_sync.mjs` 與 `index.html` 畫廊（149 項）。

---

## 二、現在即可立即交給 Gemini App (Neon) 的高優先任務（Queue A）

### 🔥 任務組 `G-04-EXP`（最高優先）：Vol.4《翠霧聖樹篇》精準補完 6 張核心人物 CG（2 批）
- **完整規格書**：[`handoff/art_briefs/vol04_cg_brief.md`](./art_briefs/vol04_cg_brief.md)（已核對實倉衣櫃與預埋 6 個 `CG_ANCHOR`）
- **背景與目標**：Vol.4 達 7.57 萬字卻僅 12 張人物 CG（`v4_ch05` 更出現 7,387 字無圖黑洞）；每章精準補 1 張人物 CG（12 ➔ **18 張**，對齊 Vol.5 與 SOP v2.2 基準），全程採純日系高階賽璐珞（Tier A 高潮＋Tier B 清透劇情）與精靈篇專屬衣櫃輪換。
  - **Batch A（`G-04-EXP-A`｜Ch.1–3）**：`cg_v4_ch1_jade_pact.webp`（Tier B+ 白玉議庭翡翠律契成光）、`cg_v4_ch2_guesthouse_briefing.webp`（Tier B 東翼客館星夜分工＋衣櫃輪換）、`cg_v4_ch3_elena_pulse.webp`（Tier B+ 第一試煉林心辨脈翡翠光塵）。
  - **Batch B（`G-04-EXP-B`｜Ch.4–6）**：`cg_v4_ch4_terrace_breach.webp`（Tier A 月影露台紫蝕劇變＋Sylphia 劃開祭典長裙）、`cg_v4_ch5_altar_shield.webp`（Tier A 樹心祭壇 Livia 擋刃負傷 × Clarissa 震怒星銀折射陣）、`cg_v4_ch6_courtyard_salute.webp`（Tier B 東翼客館晨光庭院 Aerion 傲嬌認可與秘藥）。
- **驗收流程**：分兩批（每批 3 張），每批先列 `[Wardrobe Cast]` 並出 3 張預覽圖獲使用者確認 OK ➔ 轉 `.webp` 寫入 `assets/` ➔ 替換對應 `vol04/v4_ch0*.json` 內之 `<!-- CG_ANCHOR: ... -->` ➔ 跑 `sync_web.py --sync` / `--check` + `canon_linter.py` 歸零後推送 `staging`。

### 📌 任務組 `G-07-P1`（可選接續）：Vol.7–9 王都中後期關鍵配角 2×2 設定圖
- **檔案路徑**：`settings/character_sheets/s_vol7_9_capital_cast_sheet.webp`（同步更新 `settings/character_sheets/README.md`）。
- **4 格人物清單**（依 `settings/canon_bible.json` 設定，每格全身立繪＋表情特寫，純日本商業動漫／輕小說賽璐珞畫風、白底乾淨排版、無文字浮水印）：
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
| **Vol.6** | ✅ 已完成（4/4，含 `loc_v6_sub_claude_manor`） | ✅ `cover_vol6.webp` | 🔥 **連載中（Ch.1 已完稿 Grade S；Ch.2–6 進行中）** | 🔒 待 Gate 2.5（18 張） | 秋初私服／制服；`Olivia` 微服風衣**嚴禁戴皇冠**；`Lucian` 用 `s_lucian.webp`；下城暗門嚴守 `loc_v6_royal_capital_lower_sewers.webp` |
| **Vol.7** | ✅ 已完成（2/2：`loc_v7_sub_palace_banquet_hall`、`loc_v7_sub_royal_library`） | ✅ `cover_vol7.webp` | 🔒 待 Vol.6 結案後開寫 | 🔒 待 Gate 2.5（18 張） | 全員 `s_*_banquet`；**`Olivia` 僅國宴正場可戴小皇冠**；`Alex` 保持**炭黑偽裝髮**；`Shin`/`Luna` 用 `s_shin_casual`＋`s_luna_date_cardigan` |
| **Vol.8** | ✅ 已完成（2/2：`loc_v8_sub_safehouse_clinic`、`loc_v8_sub_smoke_tavern_cellar`） | ✅ `cover_vol8.webp` | 🔒 未開寫 | 🔒 待 Gate 2.5（18–21 張） | 初冬飄雪，全員冬裝（`s_*_winter` / `s_livia_cloak`）；雪夜實戰必附 `cond_*.webp` |
| **Vol.9** | ✅ 已完成（2/2：`loc_v9_sub_privy_council_hall`、`loc_v9_sub_palace_vault`） | ✅ `cover_vol9.webp` | 🔒 未開寫 | 🔒 待 Gate 2.5（21–24 張） | 冬裝戰損必附 `cond_*.webp`；`Livia` 四尾用 `s_livia_fox.webp`；Ch.5–6 病房私室 `Olivia` 不戴皇冠 |

---

## 四、給使用者的「一鍵複製貼給 Gemini App (Neon)」交辦指令範本

> **使用方式**：在 Gemini App 開新對話並切到 **Neon / Task 模式**（已啟用 `ashen-assistant-workflow` Skill），直接複製下面任一段貼上即可；確認預覽圖都滿意後再回「OK，請轉 `.webp` 寫入對應目錄、更新索引並推送 `staging`」。

### 指令 A-1（最高優先｜Vol.4 精準補完 Batch A：Ch.1–3）：`G-04-EXP-A`
```text
請先讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 AGENTS.md、handoff/art_briefs/vol04_cg_brief.md、handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md 與 settings/canon_bible.json，執行任務組 G-04-EXP 的 Batch A（Vol.4 第 1–3 章補完，共 3 張 16:9 橫幅劇情 CG）：
1. assets/cg_v4_ch1_jade_pact.webp（Tier B+｜白玉議庭翡翠律契成光）
2. assets/cg_v4_ch2_guesthouse_briefing.webp（Tier B｜東翼客館星夜分工＋精靈篇衣櫃輪換）
3. assets/cg_v4_ch3_elena_pulse.webp（Tier B+｜第一試煉林心辨脈翡翠親和光塵）
嚴守純日本商業動漫／輕小說高階賽璐珞畫風（銳利乾淨線稿、清晰賽璐珞分色、通透光影與 Rim Light、嚴禁寫實／厚塗／油畫／3D、畫面零文字、零積雪）、R_ART_01 比例階梯，以及 Clarissa 本批 3 張皆不戴眼鏡之紅線。
請先列出本批 [Wardrobe Cast] 核對表並輸出 3 張預覽圖供我確認；獲我確認 OK 後，再轉 .webp 寫入 assets/、替換 data/chapters/vol04/v4_ch01.json～v4_ch03.json 內對應的 <!-- CG_ANCHOR: ... --> 標記、執行 sync_web.py --sync / --check 與 canon_linter.py 驗證歸零並推送 staging（嚴禁碰 main）。
```

### 指令 A-2（Batch A 確認入倉後接續｜Vol.4 精準補完 Batch B：Ch.4–6）：`G-04-EXP-B`
```text
請讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 handoff/art_briefs/vol04_cg_brief.md 與 CG_WARDROBE_AND_STYLING_GUIDE.md，執行任務組 G-04-EXP 的 Batch B（Vol.4 第 4–6 章補完，共 3 張 16:9 橫幅劇情 CG）：
4. assets/cg_v4_ch4_terrace_breach.webp（Tier A 高潮｜月影露台紫蝕劇變，Sylphia 劃開祭典長裙露戰靴長腿迎戰）
5. assets/cg_v4_ch5_altar_shield.webp（Tier A 高潮｜樹心祭壇 Livia 右肩擋刃負傷 × Clarissa 摘鏡震怒展開星銀折射陣）
6. assets/cg_v4_ch6_courtyard_salute.webp（Tier B 療癒群像｜晨光活木庭院 Aerion 傲嬌拋出翠嵐續脈膏、二樓窗邊 Sylphia 紅暈微笑）
嚴守純日本商業動漫／輕小說高階賽璐珞畫風（Tier A 需具備 85–90% Key Visual 環境光包覆與動態張力，杜絕立繪硬貼背景感；畫面零文字、零積雪；Clarissa 皆不戴眼鏡；必附 cond_*.webp 疊加戰損汗塵）。
請先列出本批 [Wardrobe Cast] 並輸出 3 張預覽圖供我確認，確認 OK 後再轉 .webp 寫入 assets/、替換 data/chapters/vol04/v4_ch04.json～v4_ch06.json 內對應的 <!-- CG_ANCHOR: ... --> 標記、跑完同步與六檢並推送 staging（嚴禁碰 main）。
```

### 指令 B（接續或平行）：`G-07-P1` 王都中後期關鍵配角 2×2 設定圖
```text
請先讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 AGENTS.md、handoff/GEMINI_APP_SEASON1_TASK_QUEUE.md 與 settings/canon_bible.json，執行任務組 G-07-P1：繪製 Vol.7–9 王都中後期關鍵配角 2x2 整合設定表（s_vol7_9_capital_cast_sheet.webp），包含 C37 Captain Renaud Hale、C27 Major Kaelen、C38 Viscount Gregor Malcor、C29 Cassian 四位角色。
全數嚴格鎖定「純日本商業動漫／輕小說賽璐珞」畫風（銳利線稿、清晰賽璐珞明暗分界；嚴禁奇幻寫實／厚塗／油畫／3D，畫面零文字浮水印）。先出預覽圖給我確認，確認前不要寫入正式資產或推送。
```
