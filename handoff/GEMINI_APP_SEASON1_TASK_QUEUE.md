# Gemini App (Neon) Task 模式交接清單 — Season 1（Vol.5–Vol.9）CG、封面與常規任務排程

> **最後更新**：`2026-12-31`（**`v5.0.0` 已透過 `release-main.yml` 正式發佈至 `main`（`47a42b7`）**；Vol.5 全 6 章 18 張 CG `G-05-1`～`G-05-6` 與 Vol.6 開工前設定圖／使魔坐騎整合圖 `G-06-P1`～`G-06-P3` **全數完成入倉**！Queue A 已清空，正式解鎖 Vol.6 正文撰寫與 Vol.7 前置準備）
> **適用對象**：Gemini App（**Neon** / Task 模式，已啟用 `ashen-assistant-workflow` Skill）  
> **分工定位**：**Antigravity** 專注於 Season 1 宏觀架構、逐卷深寫高質感正文與 Gate 2.5 敘事審查；所有 **CG 繪製、單卷封面、L2 地點圖、舊圖 P1 翻新與輕量資料對帳**，一律透過本檔分批交給 **Gemini App (Neon)** 執行。  
> **絕對鐵律**：所有產出與修改一律對準 GitHub `raymondkortt-art/V_RPG` 的 **`staging` 分支**；嚴禁直推 `main`、嚴禁逐檔上傳覆蓋 Drive `current/`、嚴禁覆蓋既有 12 格金框 `expr_*.webp`；**全系列所有圖稿畫風一律鎖定為「純日本商業動漫／輕小說賽璐珞」（銳利線稿、清晰賽璐珞明暗分界；嚴禁奇幻寫實、半寫實厚塗、歐美油畫或 3D 質感）**；所有新圖／修圖必先出預覽獲使用者確認 OK 後再轉 `.webp` 寫入 `assets/`。

---

## 一、已完成項目（存檔備查）

- ✅ **`G-01` Vol.5 主視覺封面（`assets/cover_vol5.webp`）**：已由 Gemini App 完成並推送至 `staging`（`06a4426`），且已完成雙腳本同步入 `manifest.json` 與 `index.html`（`63d44a5`）。
- ✅ **`G-02` 舊 CG P1 翻新**：已完成入倉對齊。
- ✅ **`G-03.1` `ROADMAP_ARCS` 季末終點對齊**：已同步更新為 `Season 1 · Vol.6–9`／`Season 2 · Vol.10–20`，並同步更新 Vol.5 為「第 1–6 章｜已完結」。
- ✅ **`G-03.2` `season1_costume_ledger.json` 狀態對帳**：已完成清理對齊。
- ✅ **`G-05-1` ～ `G-05-6`（Vol.5 Ch.1–Ch.6 全 18 張 CG）**：已完成繪製、嵌回章節並隨 `v5.0.0` 正式發佈至 `main`（`47a42b7`）。
- ✅ **`G-06-P1` ～ `G-06-P3`（Vol.6 開工前設定圖與使魔／坐騎 6 合 1 整合圖）**：已定版轉 `.webp` 寫入 `settings/character_sheets/` 與 `settings/pet_sheets/` 並附 `README.md` 索引。
- ✅ **`G-06-1` Vol.6 克勞德公爵府室內 L2 地點圖（`settings/location_sheets/loc_v6_sub_claude_manor.webp`）**：已由 Antigravity 繪製預覽並獲使用者確認定版入倉。
- ✅ **`G-06-2` Vol.6 主視覺封面（`assets/cover_vol6.webp`）**：已完成入倉。
- ✅ **`Vol.7 Gate 1 地點圖與封面`**：`loc_v7_sub_palace_banquet_hall.webp`（宮殿尺度升級版）、`loc_v7_sub_royal_library.webp`（國家藏書殿堂尺度升級版）與 `assets/cover_vol7.webp`（Option B：夜宴舞池共舞 × 高台俯瞰）已完成定版入倉。

---

## 二、現在即可立即交給 Gemini App (Neon) 的高優先任務（Queue A）

### ✅ 任務組 `G-05`（已全數結案）：Vol.5 全 6 章 18 張劇情 CG 已於 `v5.0.0` 正式上線
- **完整逐張指令書**：`handoff/art_briefs/vol05_cg_brief.md` ＋ **`handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md`（★必讀！防全部穿同套基礎服）**。
- **剩餘分批清單**（`G-05-1`～`G-05-4` 已完成移除）：
  - **`G-05-5`（Vol.5 Ch.5｜3 張）**：`cg_v5_ch5_five_gates_vista`、`cg_v5_ch5_ridge_battle`、`cg_v5_ch5_crimson_resonance`（五門長城＋6 橘紅結界塔向外＋三段漸進 `cond_*` 戰損＋左袖滲血外袍完好）
  - **`G-05-6`（Vol.5 Ch.6｜3 張）**：`cg_v5_ch6_kaleith_pact`（`Clarissa` 改穿 `s_clarissa_academy_blouse` 無眼鏡）、`cg_v5_ch6_starry_balcony`（`Alex` 微捲左袖上藥）、`cg_v5_ch6_olivia_summons`（`Olivia` 書房長袍**嚴禁戴皇冠**＋`Theo`）
- **每批驗收流程**：先列出 **`[Wardrobe Cast]`** 造型配置並出 3 張預覽圖 → 等使用者逐張確認 OK → 轉 `.webp` 寫入 `assets/` → 替換該章 JSON 的 3 處 `<!-- CG_ANCHOR: ... -->` → 跑 `--sync` 與 `--check --lint` 確認該章 `cg-density` 歸零 → 推送至 `staging`。

### ✅ 任務組 `G-06-P`（已全數結案）：Vol.6 開工前設定圖與使魔／坐騎整合圖（`G-06-P1`～`G-06-P3` 已入倉）
- **`G-06-P1` 王都四大核心人物設定圖（4 格整合表，先出預覽）**：`C18 Valerius`、`C26 Aldric Dorn`、`C46 Magnus Veyron`、`C47 Beatrice Vermeer`。
- **`G-06-P2` 王都盟友／軍方／情報線設定圖（4 格整合表，先出預覽）**：`C41 Old Sergeant Bram`、`C14 Gareth Ironshield`、`C34 Harlan Mercer`、`C35 Isolde Rowan`。
- **`G-06-P3` 世界觀常見使魔／坐騎 6 合 1 整合圖（`settings/pet_sheets/s_world_familiars_sheet.webp`，先出預覽）**：水晶史萊姆、暗影貂、夜眼灰梟、星塵光蝶、銀羽傳信隼、鐵蹄戰馬（保留 `Shiro` 為唯一 EX 獨立寵物，不混入此表）。

---

## 三、Season 1（Vol.5–Vol.9）閘門進度總表（Queue B｜未達閘門勿搶跑）

> **SOP v2.0 紅線**：**所有劇情內頁 CG 一律等該卷正文通過 Gate 2.5 後才於 Gate 3 繪製**。

| 卷別 | Gate 1 地點圖狀態 | 單卷封面 | 正文（Gate 2.5） | Gate 3 劇情 CG 配額 | 本卷必守服裝與視覺紅線 |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **Vol.5** | ✅ 已完成（5/5） | ✅ `cover_vol5.webp` | ✅ **6/6 章已完稿** | ✅ **18/18 已全數完稿上線（`v5.0.0`）** | 索爾維亞乾燥赤岩**零雪景**；依 `CG_WARDROBE_AND_STYLING_GUIDE.md` 輪換造型（Ch.5 漸進 `cond_*`、Ch.6 簽約 `s_clarissa_academy_blouse`）；`Olivia` 書房袍**不戴皇冠** |
| **Vol.6** | ✅ 已完成（4/4，含 `loc_v6_sub_claude_manor`） | ✅ `cover_vol6.webp` | 🔥 **前置全數就位，可立即開寫（Gate 2）** | 🔒 待 Gate 2.5（18 張） | 秋初私服／制服；`Olivia` 微服風衣**嚴禁戴皇冠**；`Lucian` 用 `s_lucian.webp`；下城暗門嚴守 `loc_v6_royal_capital_lower_sewers.webp` |
| **Vol.7** | ✅ 已完成（2/2：`loc_v7_sub_palace_banquet_hall`、`loc_v7_sub_royal_library`） | ✅ `cover_vol7.webp` | 🔒 未開寫 | 🔒 待 Gate 2.5（18 張） | 全員 `s_*_banquet`；**`Olivia` 僅國宴正場可戴小皇冠**；`Alex` 保持**炭黑偽裝髮**；`Shin`/`Luna` 用 `s_shin_casual`＋`s_luna_date_cardigan` |
| **Vol.8** | 🔒 待補：下城安全屋＆義診廣場、煙霧酒館地窖密室 | 🔒 待啟動 | 🔒 未開寫 | 🔒 待 Gate 2.5（18–21 張） | 初冬飄雪，全員冬裝（`s_*_winter` / `s_livia_cloak`）；雪夜實戰必附 `cond_*.webp` |
| **Vol.9** | 🔒 待補：樞密院／冬至國會大殿、王宮密庫 | 🔒 待啟動 | 🔒 未開寫 | 🔒 待 Gate 2.5（21–24 張） | 冬裝戰損必附 `cond_*.webp`；`Livia` 四尾用 `s_livia_fox.webp`；Ch.5–6 病房私室 `Olivia` 不戴皇冠 |

---

## 四、給使用者的「一鍵複製貼給 Gemini App (Neon)」交辦指令範本

> **使用方式**：在 Gemini App 開新對話並切到 **Neon / Task 模式**（已啟用 `ashen-assistant-workflow` Skill），直接複製下面任一段貼上即可；每批確認 3 張預覽圖都滿意後再回「OK，請轉 `.webp` 寫入 `assets/`、嵌回 JSON、跑六檢並推送 `staging`」，接著再派下一批，最省 Token 且零衝突。

### 指令 A（最推薦優先執行）：逐批推進 Vol.5 剩餘 CG（`G-05-5` ～ `G-05-6`）
```text
請先讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 AGENTS.md、handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md 與 handoff/art_briefs/vol05_cg_brief.md，執行下一批任務【請填入 G-05-5 / G-05-6】。
嚴格遵守「純日本商業動漫／輕小說賽璐珞」畫風硬鎖（銳利線稿、清晰賽璐珞明暗分界；嚴禁奇幻寫實／厚塗／油畫／3D）、《CG 服裝輪換與造型設計指南》（先列出 [Wardrobe Cast] 造型配置，避免全員套用同一套基礎服，並善用 cond_*.webp 風化層次）、乾燥赤岩零雪景、Olivia 不戴皇冠（Ch.6-3）與無文字畫面鐵律。
先出 [Wardrobe Cast] 與 3 張預覽圖給我審核，等我回覆 OK 後再轉 .webp 寫入 assets/、替換對應章節 JSON 的 3 處 CG_ANCHOR、跑同步與六檢並推送至 staging（嚴禁碰 main）。
```

### 指令 B（平行或接續執行 Vol.6 開工前設定圖與使魔／坐騎整合圖：`G-06-P1`～`G-06-P3`）
```text
請先讀取 GitHub raymondkortt-art/V_RPG 的 staging 分支上的 AGENTS.md、handoff/GEMINI_APP_SEASON1_TASK_QUEUE.md 與 handoff/art_briefs/vol06_prep_brief.md，依序執行 G-06-P1（王都四大核心人物 2x2 設定圖）、G-06-P2（王都盟友／軍方／情報線 2x2 設定圖）與 G-06-P3（世界觀常見使魔／坐騎 6 合 1 整合圖，不含 Shiro 與文字）。全數嚴格鎖定「純日本商業動漫／輕小說賽璐珞」畫風（銳利線稿、清晰賽璐珞明暗分界；嚴禁奇幻寫實／厚塗／油畫／3D）。先出預覽給我確認，確認前不要寫入正式資產或推送。
```
