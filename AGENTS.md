# AGENTS.md — 《灰燼助教》 (`V_RPG`) 唯一入口規範與防遺漏檢查表

> **每次開啟新對話或進行任何美術／正文／網頁修改前，務必先讀本檔與 `tools/canon_bible.json`，嚴禁憑記憶假設現有資產或重複造輪子。**

## 1. 必讀單一事實來源（SSOT）
1. `tools/canon_bible.json`（v2.10.1）：全角色 Canon 設定、40 卷正史、世界觀五大模組（旅途通訊／貨幣財政／攝政法／地下勢力／魔族特使攔截真相）、七中小國＆金焰秘境、魔法詠唱與軍政魔獸體系（`world_and_magic_system`）、身高體重三圍罩杯、日系動漫比例鐵律（`R_ART_01`）、服裝與眼鏡開關。
2. `tools/season1_costume_ledger.json`：第一季服裝與登場紀錄。
3. `docs/WORLD_MAGIC_SYSTEM.md`：世界觀、幾何魔法陣視覺與《不正經》式詠唱分級／改寫詠唱總綱（與 `canon_bible.json` 同步）。
   - 審查追蹤：`docs/CANON_AUDIT_TRACKER.md`（全卷 Vol.1–Vol.4 問題清單與修正狀態總表）。
4. `docs/EVENT_PLANNING_MATRIX.md`、`docs/T0_T1_CHARACTER_PERSPECTIVES.md` & `docs/location_sheets/README.md`（26 張鎖定地點與大陸地圖）：40 卷大綱、戰力視角與空間連戲基準。
5. `tools/sync_web.py` & `tools/canon_linter.py`：網頁資產同步與正文 Canon 自動檢查器。
6. `docs/NEW_VOLUME_SOP.md`：新卷標準作業程序（固定次序：**Background → Contents → CG → Sync & QA → Release**）。

## 2. 動工前強制「全前綴資產盤點」閘門（STRICT MUST）
規劃或生成任何新圖前，必須先掃描 `assets/` **全部 5 類前綴**並檢視既有同系檔案格式，嚴禁只掃 `s_*`：
- `s_*.webp`：角色全身三視圖（正／側／背，純白背景，`1344×756`）。
- `expr_*.webp`：**9 位主角表情差分表**，全數統一為 **12 格（3 行 × 4 列）＋古典金色花紋邊框（`1344×756`）**：
  - `expr_athrun`、`expr_celestine`、`expr_clarissa`、`expr_elena`、`expr_livia`、`expr_luna`、`expr_olivia`、`expr_shin`、`expr_sylphia`。
  - **嚴禁**生成 6 格無框等不統一規格覆蓋既有 `expr_*.webp`。
- `cg_*.webp`：正文／番外／結局彩頁 CG（`1344×756`）；修改或新增前必須用 `view_file` 檢查前後相鄰 CG 確保連戲。
- `bg_*.webp` / `loc_*.webp`：場景背景、2D 平面圖與大陸地圖（`1344×756`，索引見 `docs/location_sheets/README.md`）；寫作 Vol.5–Vol.40 正文或生成 CG 前，必須先用 `view_file` 查閱對應地點圖／平面圖確保 1:1 空間連戲。
- `cover.webp`：封面主視覺。

## 3. 美術與身材比例鐵律（`R_ART_01`）
- **日本商業動漫／輕小說（Galgame / Re:Dive）視覺比例標準**：所有女性角色三圍與罩杯一律採日系動漫鮮明曲線與腰臀反差表現，嚴禁保守歐美寫實壓平（即使穿冬裝／大衣／長袍亦須透過剪裁與側面輪廓呈現階梯）。
- **七大女主階梯**：`Elena H-97 (161cm, 淡藍紫眸)` > `Luna G-92 (155cm, 藍紫眸)` > `Olivia F-92 (170cm)` / `Clarissa F-91 (166cm, 紫羅蘭藍眸，僅看圖紙戴細銀框眼鏡)` > `Celestine E-89 (167cm)` > `Sylphia D-86 (172cm)` / `Livia D-85 (158cm, 金琥珀眸)`。
- **Olivia 皇冠場合鐵律**：皇冠／冠冕**僅於皇族正式場合（如宮廷宴會／典禮）配戴**；書房長袍、私服與日常場景一律**不戴皇冠**。
- **Shin Freed (`C07`)**：深褐俐落短髮＋琥珀褐眸＋純白雙排金釦紅肩章實戰科首席制服（`s_shin`）／深藍毛領北境冬裝（`s_shin_winter`）。
- **泳裝設計基準**：參考《公主連結 Re:Dive》夏日 SSR 華麗度假規格（蕾絲荷葉邊、金飾、半透明薄紗帕雷奧／飄帶、花飾與涼鞋）。
- **CG 生成參考組合**：同場必附每個登場角色對應服裝的 `s_*`＋情緒對應的 `expr_*`（指定格位如 `Row 2 Col 3`）＋相鄰連戲 CG。

## 4. 修改與推送前必跑驗證
1. 先出對照預覽圖（`google:show_file`）獲使用者確認 OK 後再寫入正式資產與推送。
2. 必跑三檢：`python3 tools/sync_web.py` → `python3 tools/sync_web.py --check`（必須 Zero drift）→ `python3 tools/canon_linter.py`（必須 0 errors / 0 warnings）→ `node --check` 驗證 `index.html` 內嵌腳本。
3. 絕不將 GitHub PAT 寫入 repo 或對話回應（PAT 僅存於 Google Drive 私有文件 `GITHUB_PAT_PRIVATE`）。
