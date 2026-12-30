# 《灰燼助教》標準版本資料夾結構與還原點 SOP（v4.1.0+ / Canon v3.0.0）

> **目的**：為每一個版本（`v14.0.0`、`v15.0.0`、`v16.0.0`…）建立統一、低維護成本且可擴展至 Vol.40（240 章）的標準目錄架構，並配套「防呆、可驗證、一鍵建檔／還原」的 **還原點（Recovery Points）** 機制。

---

## 零、雙軌版本號標準（v4.1.0+ 正式啟用）

為避免未來大型架構或設定重構導致版本號與小說卷數脫節，全專案自 `v4.1.0 (Canon v3.0.0)` 起正式啟用 **雙軌版本號制度**：

1. **內容主版本 `v<Vol>.<Minor>.<Patch>`**（鎖定連載卷數，作為 GitHub／Drive／還原點目錄基準）：
   - `<Vol>` **嚴格對應目前最新連載卷數**（例如 Vol.4 階段固定為 `v4.x.x`，唯有正式開啟 Vol.5 開發時才升至 `v5.0.0`）。
   - `<Minor>` 對應同卷內的重大資產／CG／章節整合里程碑（例如 `v4.1.0`＝整合 Vol.4 完稿 11 幅 CG ＋ 全 27 位角色通用狀態參考圖 `cond_*.webp`）。
   - `<Patch>` 對應同卷內的文字校對、排版微調或修圖補丁（例如 `v4.1.1`）。
2. **架構／設定重構版 `Canon v<Major>.<Minor>.<Patch>`**（目前為 `Canon v3.0.0`）：
   - 獨立追蹤世界觀 SSOT（`settings/canon_bible.json`）、目錄架構與閱讀器工程規格升級，不影響內容主版本號的卷數對齊（例如 `v4.2.0 (Canon v4.0.0)`）。
3. **標準顯示格式**：`v4.1.0 (Canon v3.0.0)`（同步於 `index.html`、`sw.js`、`data/manifest.json` 與 `AGENTS.md`）。

---

## 一、標準單版本資料夾結構（每個版本統一模板）

```text
灰燼助教/
├── v14.0.0/                              # 當前工作版本（每個版本獨立資料夾）
│   ├── AGENTS.md                         # AI 唯一入口規範
│   ├── index.html                        # 主閱讀器（自動透過 CH_FILES 對應分卷路徑）
│   ├── manifest.json                     # PWA 設定
│   ├── sw.js                             # Service Worker
│   ├── settings/                         # 【1. 統一設定資料夾】全部 SSOT、世界觀、SOP、審查與地點圖
│   │   ├── canon_bible.json
│   │   ├── season1_costume_ledger.json
│   │   ├── NEW_VOLUME_SOP.md
│   │   ├── EVENT_PLANNING_MATRIX.md
│   │   ├── WORLD_MAGIC_SYSTEM.md
│   │   ├── CORE_CHARACTER_PERSPECTIVES_S_A.md
│   │   ├── SEASON1_CASUAL_WARDROBE_EXPANSION.md
│   │   ├── CANON_AUDIT_TRACKER.md
│   │   ├── GEMINI_APP_STORY_REVIEW_PROMPT.md
│   │   ├── PROJECT_STRUCTURE_AND_RECOVERY_SOP.md
│   │   └── location_sheets/
│   ├── data/                             # 【2. 正史資料區（一卷一資料夾）】
│   │   ├── manifest.json                 # 自動同步總表
│   │   ├── codex_meta.json
│   │   └── chapters/
│   │       ├── vol01/                    # Vol.1（ch01..ch02）
│   │       ├── vol02/                    # Vol.2（interlude_01..ch03）
│   │       ├── vol03/                    # Vol.3（v3_ch01..v3_ch06）
│   │       ├── vol04/                    # Vol.4（v4_ch01..v4_ch06）
│   │       └── vol05/                    # 未來新卷每卷獨立一個資料夾
│   ├── tools/                            # 【3. 純自動化腳本（不含設定 JSON）】
│   │   ├── v14_qa_sync.mjs               # Node.js 同步 + Linter v3 + 前端六檢
│   │   ├── sync_web.py                   # Python 同步器
│   │   ├── canon_linter.py               # Python Linter v3
│   │   └── recovery_point.mjs            # 還原點建立／查詢／校驗／還原／開新版本 CLI
│   └── _temp/                            # 【4. 單版本暫存區（不進還原點、不進網頁部署）】
│       ├── cg_drafts/                    # 候選 CG 圖
│       ├── bg_drafts/                    # 候選地點／背景圖
│       ├── scratch/                      # 臨時腳本、筆記與草稿
│       └── README.md
│
├── v15.0.0/                              # 未來開新版本時直接複製相同結構
│
└── Recovery_Points/                      # 【5. 外部還原點金庫（與版本平級，嚴禁嵌套進版本資料夾）】
    ├── README.md                         # 自動更新的總還原點清單與操作速查
    ├── v14.0.0/
    │   ├── index.json                    # 機器可讀還原點索引（含 SHA-256、章數、字數）
    │   ├── RP00_2026-12-30_Pre_Structure_Refactor.zip
    │   ├── RP01_2026-12-30_Structured_Baseline.zip
    │   └── _safety_pre_restore/          # 執行還原時自動產生的防呆保險備份
    └── v15.0.0/
        ├── index.json
        └── RP00_YYYY-MM-DD_Initial_Baseline.zip
```

### 為什麼這樣設計？
1. **所有設定集中到 `settings/`**：AI（Antigravity / Gemini Task）只要掃描 `settings/` 就能拿到全部 Canon、大綱、SOP 與地點圖，不再分散在 `docs/` 與 `tools/`。
2. **一卷一資料夾 `data/chapters/vol01/`…`vol40/`**：同時保留原本章節 ID（`ch01`、`ch02`、`interlude_01`、`ch03`），前端透過自動同步的 `CH_FILES` 載入，**100% 不破壞讀者書籤與離線快取**。
3. **每個版本內建 `_temp/`**：候選 CG、草稿腳本與實驗資料只留在該版本內，打包還原點時預設自動排除，不會把草稿混進乾淨版本。
4. **還原點獨立放在外部 `Recovery_Points/<version>/`**：避免「備份包住備份」造成檔案滾雪球暴漲，也讓每個版本都有自己的 `RP00`、`RP01`、`RP02` 時間軸。

---

## 二、還原點（Recovery Point）標準設置與必建時機

### 每個版本的黃金 4 個還原點時機
| 編號慣例 | 建議 Tag | 建立時機 | 說明 |
| :--- | :--- | :--- | :--- |
| **`RP00`** | `Initial_Baseline` / `Pre_Refactor` | 開啟新版本或大重構**之前** | 初始起跑點，隨時可退回零修改狀態 |
| **`RP01`** | `Gate2_Text_Locked` | 新卷 6 章正文寫完（Gate 2 完成） | 保留未動大改前的完整初稿 |
| **`RP02`** | `Gate2_5_QA_Passed` | 劇情評審＋Tier A/B 修補通過（Gate 2.5 完成） | 確認正文與 SSOT 零錯誤、無漏接 |
| **`RP03`** | `Gate5_Release_Final` | CG 嵌回＋六檢全過＋準備發版（Gate 5 封存） | 該版本最終黃金封存包（發佈後永久保留） |

> **黃金規則**：只要準備做「**跨多章大規模改稿**」、「**結構調整**」或「**讓 AI 自動修補劇情**」，動手前先跑一行 `create`，3 秒建立一個可驗證的還原點。

---

## 三、常用一鍵指令速查（在版本資料夾內執行）

請先在終端機切換到版本資料夾（例如 `v14.0.0/`），執行 `node tools/recovery_point.mjs <子指令>`：

### 1. 建立還原點（Create）
```powershell
node tools/recovery_point.mjs create --tag "Gate2_5_Story_Review" --note "完成 Vol.1-4 劇情審查與 Tier A/B/C 修補"
```
- 預設會**自動排除 `_temp/`**，計算 **SHA-256 校驗碼**，記錄章節數與中文字數，並更新 `Recovery_Points/<version>/index.json` 與 `Recovery_Points/README.md`。
- 如需連 `_temp/` 暫存檔一併打包，加上 `--include-temp`。

### 2. 查看本版本所有還原點（List）
```powershell
node tools/recovery_point.mjs list
```

### 3. 驗證還原點檔案完整性（Verify SHA-256）
```powershell
node tools/recovery_point.mjs verify
# 或指定單一還原點：
node tools/recovery_point.mjs verify RP01
```

### 4. 安全還原到指定還原點（Restore）
```powershell
# 第一步：先預覽（Dry-Run，不會改動任何檔案）
node tools/recovery_point.mjs restore RP01

# 第二步：確認無誤後加上 --yes 正式還原
node tools/recovery_point.mjs restore RP01 --yes
```
- **三重安全防呆**：
  1. 還原前先驗證目標 ZIP 的 **SHA-256**，檔案損毀直接中止。
  2. 還原前自動將當前工作區備份至 `Recovery_Points/<version>/_safety_pre_restore/`，就算後悔還原也能一秒反悔。
  3. 預設**保留你當前的 `_temp/` 暫存草稿**（除非加 `--wipe-temp`），不會誤刪你剛畫好的草稿圖。
- 還原完成後，請跑一次驗證確認零漂移：
  ```powershell
  node tools/v14_qa_sync.mjs --check --lint
  ```

### 5. 從目前版本開啟全新大版本（Init New Version，例如 `v15.0.0`）
當 `v14.0.0` 封存完成、準備開寫 Vol.5（`v15.0.0`）時，直接執行：
```powershell
node tools/recovery_point.mjs init-version v15.0.0 --note "從 v14.0.0 黃金基線開啟 v15.0.0（Vol.5 開發）"
```
此指令會自動完成：
1. 在與 `v14.0.0/` 平級處建立 `../v15.0.0/`，完整複製 `settings/`、`data/`、`tools/` 與前端檔案，但建立**全新空白 `_temp/`**（不帶舊草稿垃圾）。
2. 自動建立 `../v15.0.0/data/chapters/` 結構（之後寫 Vol.5 時建 `vol05/` 即可）。
3. 自動把 `v15.0.0` 內的 `APP_VERSION` 升版為 `15.0.0` 並跑同步。
4. 自動為 `v15.0.0` 建立 **`RP00_YYYY-MM-DD_Initial_Baseline.zip`** 初始還原點。

---

## 四、清理與空間保留策略
- **永久保留**：每個版本的 **`RP00`（初始基線）** 與 **最後封存版（Release Final）**。
- **可定期清理**：開發過程中的中繼還原點（例如超過 5 個以上的臨時草稿點），可在確認版本封存無誤後手動移至資源回收筒，並更新索引。
- **雲端同步優勢**：每個乾淨 ZIP 僅約 `0.9–1.5 MB`（不含大型未壓縮原圖），放在 Google Drive `Recovery_Points/` 幾乎不佔容量且自動享有雲端版本保護。
