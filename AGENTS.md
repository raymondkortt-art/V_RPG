# AGENTS.md — 《灰燼助教》 (`Interactive LN Reader` / v4.1.0 · Canon v3.0.0) 唯一入口規範與防遺漏檢查表

> **每次開啟新對話或進行任何美術／正文／網頁修改前，務必先讀本檔與 `settings/canon_bible.json`（v3.0.0），嚴禁憑記憶假設現有資產或重複造輪子。**
> **Google Drive 讀取防衝突**：若 Antigravity 或新對話直接讀取 Drive `Ashen_Assistant_Novel/current/`，**一律優先以最新 `V_RPG_<Tag>_PENDING_PATCH.zip`（套用於 GitHub `main` 基準之上）或 `V_RPG_LATEST_FULL.zip` 為準**，嚴禁誤讀 `current/` 內可能落後的舊散檔或重複檔。

## 0. 標準單版本專案結構（v14.0.0+ 每個版本統一模板）
```text
v14.0.0/                              # 每個大版本獨立目錄（v14.0.0、v15.0.0…）
├── AGENTS.md                         # AI 唯一入口規範
├── index.html / manifest.json / sw.js
├── settings/                         # 【統一設定庫】全部 SSOT、世界觀、SOP、審查與地點圖
│   ├── canon_bible.json
│   ├── season1_costume_ledger.json
│   ├── NEW_VOLUME_SOP.md
│   ├── EVENT_PLANNING_MATRIX.md
│   ├── WORLD_MAGIC_SYSTEM.md
│   ├── CORE_CHARACTER_PERSPECTIVES_S_A.md
│   ├── SEASON1_CASUAL_WARDROBE_EXPANSION.md
│   ├── CANON_AUDIT_TRACKER.md
│   ├── GEMINI_APP_STORY_REVIEW_PROMPT.md
│   ├── PROJECT_STRUCTURE_AND_RECOVERY_SOP.md
│   └── location_sheets/
├── data/
│   ├── manifest.json                 # 自動同步總表（含各卷章節實際路徑）
│   ├── codex_meta.json
│   └── chapters/                     # 【一卷一資料夾】
│       ├── vol01/                    # Vol.1（ch01..ch02）
│       ├── vol02/                    # Vol.2（interlude_01..ch03）
│       ├── vol03/                    # Vol.3（v3_ch01..v3_ch06）
│       ├── vol04/                    # Vol.4（v4_ch01..v4_ch06）
│       └── vol05/                    # 未來新卷依此類推
├── tools/                            # 【純執行腳本】不包含設定 JSON
│   ├── v14_qa_sync.mjs               # Node.js 同步 + Linter v3 + 前端六檢
│   ├── sync_web.py                   # Python 同步器
│   ├── canon_linter.py               # Python Linter v3
│   └── recovery_point.mjs            # 還原點建立／查詢／校驗／還原 CLI
└── _temp/                            # 【單版本暫存區】不進還原點、不進網頁部署
    ├── cg_drafts/
    ├── bg_drafts/
    ├── scratch/
    └── README.md
```
> **還原點存放位置（與版本資料夾平級，嚴禁放進版本內）**：`../Recovery_Points/<version>/`（例如 `../Recovery_Points/v14.0.0/`），詳見 `settings/PROJECT_STRUCTURE_AND_RECOVERY_SOP.md`。

## 0.5 雙軌版本號與通用狀態圖資產標準
- **雙軌版本號**：採用 `v<Vol>.<Minor>.<Patch> (Canon v<Major>.<Minor>.<Patch>)`（現行 `v4.1.0 (Canon v3.0.0)`；唯有開寫 Vol.5 才升至 `v5.0.0`），詳見 `settings/PROJECT_STRUCTURE_AND_RECOVERY_SOP.md`。
- **全角色通用狀態與風化參考圖（`assets/cond_<name>.webp`，共 27 張）**：1344×756 3×4 格純白底單一外層復古金邊框（無內框、無文字），涵蓋雨濕／戰損灰煙／雪風凌亂與 OK 繃狀態，作為所有跨卷戰損與氣候 CG 的臉部與髮色鎖定基準。

## 1. 必讀單一事實來源（SSOT）
1. `settings/canon_bible.json`（**v3.0.0**）：全角色 Canon 設定、40 卷正史、**方案 B 全角色英文原名鐵律**、世界觀五大模組（旅途通訊／貨幣財政／攝政法／地下勢力／魔族特使攔截真相）、七中小國＆金焰秘境、魔法詠唱與軍政魔獸體系（`world_and_magic_system`）、四階懷疑階梯（`suspicion_ladder`）、五大情敵差異化原型（`rival_archetypes`）、身高體重三圍罩杯、日系動漫比例鐵律（`R_ART_01`）、服裝與眼鏡開關。
2. `settings/season1_costume_ledger.json`：第一季服裝與登場紀錄。
3. `settings/WORLD_MAGIC_SYSTEM.md`：世界觀、幾何魔法陣視覺與《不正經》式詠唱分級／改寫詠唱總綱（與 `settings/canon_bible.json` 同步）。
   - 審查追蹤：`settings/CANON_AUDIT_TRACKER.md`（全卷 Vol.1–Vol.4 Canon + SOP v2.0 審查紀錄與問題總表）。
4. `settings/EVENT_PLANNING_MATRIX.md`、`settings/CORE_CHARACTER_PERSPECTIVES_S_A.md` & `settings/location_sheets/README.md`（26 張鎖定地點與大陸地圖）：40 卷滾動三層大綱、S/A 級角色相互視點與空間連戲基準。
5. `tools/sync_web.py`（v2.0）、`tools/canon_linter.py`（v3.0）、`tools/v14_qa_sync.mjs`（Node.js 等價實跑驗證器）& `tools/recovery_point.mjs`（還原點 CLI）：網頁資產同步、Linter v3、全檢自動化與版本還原點工具。
6. `settings/NEW_VOLUME_SOP.md`（**SOP v2.0**）：新卷 7 道閘門標準作業程序（**Gate 0 → Background → Contents → Gate 2.5 Narrative QA → CG → Sync & QA → Release**）。
7. `settings/PROJECT_STRUCTURE_AND_RECOVERY_SOP.md`：單版本資料夾規範、開新版本（`v15.0.0` 等）流程與還原點（Recovery Points）標準作業程序。

## 2. v14.0.0 核心紅線（STRICT MUST）
1. **方案 B 命名鐵律**：全書正文、對白、旁白與文件內**所有具名角色一律採用英文原名**（`Athrun` / `Alex` / `Livia` / `Elena` / `Celestine` / `Sylphia` / `Clarissa` / `Shiro` / `Shin` / `Luna` / `Olivia` / `Victor` / `Leonhart` / `Hermann` / `Alistair` / `Valen` / `Lucian` / `Aerion` / `Magnus` / `Beatrice` 等）；嚴禁中文角色音譯回流正文。國名、組織、職稱、武器、術式與稱號一律採用繁體中文。
2. **術語去歧義**：戰鬥力階級固定為 `T0 / T1 / T2 / T3 / T4`（嚴禁出現在小說正文）；劇情戲份重要度固定為 `S / A / B`（已廢除舊稱「劇情 T0/T1」）。
3. **隱形設定原則**：Canon 細節融於自然動作，禁止為應付檢核而反覆報備「沒戴眼鏡」、「外袍完好無損」或制式長句「單環幾何術式魔法陣」。
4. **單卷資產配額紅線**：每卷限「1 張封面 + 必要跨場複用新地點圖 + 每章 3–4 張核心劇情 CG（單卷 18–24 張）+ 新增衍生私服 ≤ 4 張」，正文定稿前嚴禁超前囤積未來卷衣櫃。
5. **動工前全前綴資產盤點**：規劃或生成任何新圖前，必須先掃描 `assets/` 全部 5 類前綴（`s_*`、`expr_*`、`cg_*`、`bg_*`/`loc_*`、`cover`），嚴禁覆蓋既有 12 格金框 `expr_*.webp`。
6. **動大改前必建還原點**：進行整卷重寫、全書潤飾、結構重構或大版本封存前，先執行 `node tools/recovery_point.mjs create --tag "<Tag>" --note "<Note>"`。

## 3. 美術與身材比例鐵律（`R_ART_01`）
- **日本商業動漫／輕小說（Galgame / Re:Dive）視覺比例標準**：所有女性角色三圍與罩杯一律採日系動漫鮮明曲線與腰臀反差表現，嚴禁保守歐美寫實壓平。
- **七大女主階梯**：`Elena H-97 (161cm, 淡藍紫眸)` > `Luna G-92 (155cm, 藍紫眸)` > `Olivia F-92 (170cm)` / `Clarissa F-91 (166cm, 紫羅蘭藍眸，僅看圖紙戴細銀框眼鏡)` > `Celestine E-89 (167cm)` > `Sylphia D-86 (172cm)` / `Livia D-85 (158cm, 金琥珀眸)`。
- **Olivia 皇冠場合鐵律**：皇冠僅於皇族正式場合配戴；書房長袍、私服與日常場景一律不戴皇冠。
- **Shin Freed (`C07`)**：深褐俐落短髮＋琥珀褐眸＋純白雙排金釦紅肩章實戰科首席制服（`s_shin`）／深藍毛領北境冬裝（`s_shin_winter`）。
- **CG 生成參考組合**：同場必附每個登場角色對應服裝的 `s_*`＋情緒對應的 `expr_*`（指定格位如 `Row 2 Col 3`）＋鎖定地點圖 `loc_*`/`bg_*`＋相鄰連戲 CG。

## 4. 修改與推送前必跑驗證（自動化六檢）
1. 先出對照預覽圖（`google:show_file`）獲使用者確認 OK 後再寫入正式資產與推送。
2. 必跑六檢（Python 或 Node.js 等價器擇一／並跑）：
   - Python：`python3 tools/sync_web.py` → `python3 tools/sync_web.py --check`（必須 Zero drift）→ `python3 tools/canon_linter.py`（必須 0 errors / 0 warnings）
   - Node.js（無 Python 環境）：`node tools/v14_qa_sync.mjs --sync` → `node tools/v14_qa_sync.mjs --check --lint`（含 Linter v3、分卷 `CH_FILES` 完整性、零重複 ID、前端 `<script>` 語法與資產完整度檢查）
3. **還原點快捷指令**：
   - 建立還原點：`node tools/recovery_point.mjs create --tag "Gate4_PreRelease" --note "說明"`
   - 查看清單：`node tools/recovery_point.mjs list`
   - 校驗完整性：`node tools/recovery_point.mjs verify`
   - 安全還原：`node tools/recovery_point.mjs restore RP01`（還原前自動備份當前狀態，絕不直接覆蓋遺失資料）
4. 絕不將 GitHub PAT 寫入 repo 或對話回應（PAT 僅存於 Google Drive 私有文件 `GITHUB_PAT_PRIVATE`）。
5. **純雲端對齊與防衝突鐵律（GitHub `main` × Google Drive `current/` 單一快照包制）**：
   - **唯一真相來源（SSOT）分工**：
     - **GitHub `main`**：正式版唯一散檔基準（不含任何重複副本）。
     - **Google Drive `Ashen_Assistant_Novel/current/`**：跨對話與 Antigravity 純雲端對齊區（Drive 不會自動解壓，且 API 上傳同名檔會產生重複副本而非覆蓋）。
   - **讀取優先順序（Antigravity／所有新對話必守）**：
     1. 若 `current/` 內有 **`V_RPG_LATEST_FULL.zip`** → 以該完整快照包為唯一最新基準。
     2. 若同時存在尚未推送 GitHub 的 **`V_RPG_<Tag>_PENDING_PATCH.zip`** → 套用該補丁包於基準之上。
     3. **禁止直接採信** `current/` 資料夾內與 ZIP 時間戳不一致的舊散檔（如 `current/assets/*.webp` 或同名重複檔）。
   - **寫入與推送 SOP（零重複檔、單次 Allow 授權）**：
     - 凡異動檔案達 2 個以上，嚴禁逐檔呼叫 `drive:create_file` 上傳至 `current/`（避免大量 Allow 彈窗與 Drive 同名重複檔衝突）。
     - 每次修改通過六檢後、**推送 GitHub `main` 之前**，打包單一輕量補丁包 **`V_RPG_<Tag>_PENDING_PATCH.zip`**（保留相對路徑，僅含異動檔；避免 >50 MB 完整包觸發 Drive API 上傳逾時）一次上傳至 `current/`。
     - 完成 `current/` 同步與六檢全綠後，**必須先回報異動清單並等待使用者明確核准**，才可執行 `git push origin main`。
     - GitHub `main` 推送完成後，將 `current/` 內已併入的 `*_PENDING_PATCH.zip` 移至 `current/_temp/` 歸檔，維持 `current/` 乾淨且與 GitHub 一致。
