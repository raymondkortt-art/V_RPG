# 《灰燼助教》 (`V_RPG`) 新卷製作標準作業程序（NEW_VOLUME_SOP）

> **適用範圍**：Vol.5–Vol.40 每一卷的新增、撰寫、插畫製作與網頁整合。  
> **核心鐵律**：所有新卷一律遵守 **Background（地點圖／空鏡）→ Contents（正文）→ CG（彩頁插畫）→ Sync & QA（同步與自動化五檢）→ Release（確認後推送）** 的固定次序，嚴禁倒序施工以免造成空間穿幫與 CG 重工。

---

## 標準製作次序總覽

| 順序 | 階段 | 產出／動作 | 關鍵門檻 |
| :--- | :--- | :--- | :--- |
| **0** | **Gate 0：開卷前對齊** | 同步 repo、鎖定本卷五要素與伏筆／知情邊界 | 不提前破梗、不降智、確認 Olivia 出場節奏 |
| **1** | **Gate 1：Background** | 盤點並補齊鎖定 `loc_*.webp` 地點圖／平面圖／`bg_*.webp` 空鏡 | **動筆寫正文前**完成並登錄 `docs/location_sheets/README.md` |
| **2** | **Gate 2：Contents** | 依「一章一獨立對話」撰寫 `vX_ch01`–`vX_ch06` 定稿正文 | 強制先 `view_file` 看圖寫動線；預留 `cg_*` 插入清單 |
| **3** | **Gate 3：CG** | 依定稿正文一次性生成 `cg_*.webp` 並完成預覽核准 | 必附 `s_*`＋`expr_*` 格位＋`loc_*`/`bg_*`＋相鄰 CG 連戲 |
| **4** | **Gate 4：Sync & QA** | 更新 `sync_web.py` 並跑自動化五檢 | Zero drift、0 errors / 0 warnings、0 死連結、0 亂碼 |
| **5** | **Gate 5：Release** | 登錄 `CANON_AUDIT_TRACKER.md`，獲使用者說 `yes` 後推送 | `git status -s` 無暫存檔、無衝突標記、無憑證外洩 |

> **唯一例外（單卷主視覺封面規則）**：「該卷主視覺封面」可於 Gate 1（Background）完成後先製作定基調，但 **每一卷必須提供 3 張構圖與風格完全不同、對標日本暢銷輕小說文庫（角川／MF／電擊文庫等）語法的獨立候選圖供使用者挑選，嚴禁跨卷套用重複構圖模板**，且必須嚴守 `R_ART_01` 日系動漫身材比例與角色連戲（如 Shiro 右側口袋、Clarissa 戶外不戴眼鏡、炭黑偽裝髮等）。**所有劇情內頁 CG 則一律等對應章節正文定稿後再繪製。**

---

## Gate 0：開卷前對齊與鎖定（Pre-Flight）

1. **同步最新基準**：執行 `git pull --rebase`，確認位於最新 `main`，並先讀：
   - `AGENTS.md`
   - `tools/canon_bible.json`（現行 SSOT）
   - `docs/EVENT_PLANNING_MATRIX.md`
   - `docs/WORLD_MAGIC_SYSTEM.md`
   - `docs/T0_T1_CHARACTER_PERSPECTIVES.md`
2. **鎖定本卷五要素**：
   - **卷數／時間軸**：天數、季節、跨國移動距離與天數（符合 3,600 km 大陸里程與魔導中繼塔明碼廣播規則）。
   - **核心事件與伏筆邊界**：對齊 40 卷正史，嚴守 `knowledge_boundaries`（例如《Justice》於 Vol.15–16 歸還、Vol.23–24 覺醒，Vol.1–14 公開馬甲絕不提前揭破）。
   - **登場陣容與智力階層**：嚴禁為劇情推動而對 T0–T2 角色降智；核對 **Olivia 3 軌高頻出場節奏**（確認本卷為主戲或 0.5–1 章幕間）。
   - **服裝、配件與狀態連戲**：核對 `tools/season1_costume_ledger.json`（確認立繪是「`已有（assets/已入倉）`」或「`僅存Drive／未入倉`」）、Clarissa 眼鏡開關、Olivia 無正式場合不戴王冠、Athrun 外袍完好度與傷口左右側。
   - **全卷 6 章細綱矩陣**：列出每章的知情邊界、戰術／魔法表現（幾何術式陣、詠唱門檻、魔導具消耗、極限解放零必中）、以及預定 `cg_*` 清單。

---

## Gate 1：Background — 先鎖定空間與空鏡

1. 掃描 `docs/location_sheets/README.md` 與 `assets/` 既有 `bg_*.webp` / `loc_*.webp`，嚴禁重複造輪子。
2. 凡本卷首次登場的新城市、建築、樓層或戰場，**必須先產出鎖定版地點圖／2D 平面圖／空鏡**，確認門窗方位、高低差、動線與比例合理，並登錄於 `docs/location_sheets/README.md`。
3. 確認既有大陸地圖（`loc_continent_strategic_map.webp` / `loc_continent_novel_map.webp`）與本卷路線一致。

---

## Gate 2：Contents — 依圖定稿正文（`vX_ch01`–`vX_ch06`）

1. **獨立對話節奏**：多章寫作採「一章一獨立對話」，確保商業輕小說字數、細節與連戲品質。
2. **寫作前強制看圖**：動筆寫每一章前，必先用 `view_file` 檢視本卷對應的 `loc_*.webp` 平面圖／地點圖、`bg_*.webp` 空鏡與上一章結尾相鄰 CG，確保門位、樓層、傷口左右側與環境細節 1:1 一致。
3. **正文紅線**：
   - 禁止 `Tier 1`、`T0` 等設定表系統詞混入小說正文。
   - 嚴守統一譯名與名詞：`Athrun = 亞斯蘭`、`Hermann = 蒼銀最高議長`、`Victor = 第五執行官`、`《霜羽長劍》`、`《銀弧・迅霆》`、`奧瑞利亞`、`聖冠商貿聯邦`、`東南焦土荒原`、`老布拉姆『紅燭酒館』`。
4. **檔案格式規範**：
   - 寫入 `data/chapters/vX_ch0Y.json`。
   - 每個段落具唯一 `data-pid`；每個分節具唯一 `<div class="ep-header" id="vX_...">`。
   - 確認零亂碼（`U+FFFD`），並為後續 CG 在內文先記下精準場景描述（人物位置、服裝、時間光影、表情、武器與傷口）。

---

## Gate 3：CG — 正文定稿後一次到位製作

1. **動工前全前綴盤點**：掃描 `assets/` 全部 5 類前綴（`s_*`、`expr_*`、`cg_*`、`bg_*`/`loc_*`、`cover`），嚴禁覆蓋既有 12 格金框 `expr_*.webp`。
2. **強制參考組合**：每張 CG 生成必附：
   - 登場角色對應服裝的 **`s_*`**
   - 對應情緒的 **`expr_*`**（指定格位，如 `Row 2 Col 3`）
   - 對應鎖定地點圖／空鏡 **`loc_*.webp` / `bg_*.webp`**
   - 前後相鄰連戲 **CG**
3. **美術與比例鐵律（`R_ART_01`）**：嚴格對齊 `canon_bible.json` 日系商業動漫比例階梯：  
   `Elena H-97 (161cm) > Luna G-92 (155cm) > Olivia F-92 (170cm) / Clarissa F-91 (166cm) > Celestine E-89 (167cm) > Sylphia D-86 (172cm) / Livia D-85 (158cm)`。
4. **先預覽後入倉**：生成後先以 `google:show_file` 呈現預覽，獲使用者確認 OK 後再寫入 `assets/cg_*.webp`，並將正式 `<figure class="cg-figure">` 嵌回對應定稿章節 JSON。

---

## Gate 4：Sync & QA — 網頁整合與自動化五檢

每卷（或每章正式入倉）完成後，必跑以下五檢且**全數歸零**：

1. **網頁自動同步**：更新 `tools/sync_web.py` 的 `VOLUME_DEFS`（新增本卷與章節清單），執行 `python3 tools/sync_web.py`，同步 `index.html`（含 `VOL_CHAPTER_GROUPS` 快速導覽、封面直達按鈕、`ASSETS`）、`sw.js` 與 `data/manifest.json`。
2. **零漂移檢查**：`python3 tools/sync_web.py --check` → 必須輸出 **`[OK] Zero drift!`**。
3. **Canon Linter 檢查**：`python3 tools/canon_linter.py` → 必須 **`0 errors, 0 warnings`**（若本卷新增禁譯詞／紅線，同步補入 `tools/canon_bible.json` 的 `forbidden_substitutions`）。
4. **前端與資產完整性**：
   - `node --check sw.js` 與 `index.html` 內嵌 `<script>` 語法檢查通過。
   - 所有 `onclick` / 事件函式、`jumpEpisode(...)`、`data-asset`、`data-lightbox-asset` 與 `sw.js` `SHELL` 路徑 100% 存在、無重複 HTML `id`、無 `U+FFFD` 亂碼。
5. **SSOT 同步與無影檔**：若本卷新增或調整設定／地點／服裝，同步更新 `tools/canon_bible.json`、`docs/EVENT_PLANNING_MATRIX.md`、`docs/location_sheets/README.md` 與 `tools/season1_costume_ledger.json`，且嚴禁留下重複的舊版備份影檔。

---

## Gate 5：Release — 結案登記與確認後推送

1. 於 `docs/CANON_AUDIT_TRACKER.md` 記錄本卷 6 章審查狀態與結案結果。
2. 執行 `git status -s`，確認 **0 個 untracked 暫存檔**、無合併衝突標記、無任何憑證或 token 混入 repo。
3. 經使用者明確回覆 **`yes`** 後，執行 commit → `git pull --rebase` → `git push origin main`，並在推送完成後更新專案進度記憶與最新 commit hash。
