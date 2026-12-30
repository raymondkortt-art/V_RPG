# 《灰燼助教》專案結構、GitHub Staging 自動化與還原點 SOP（v4.1.1+ / Canon v3.0.0）

> **目的**：以最低維護成本與近乎零 Google Drive Allow 彈窗的方式，支援「**只用 Gemini App**」、「**只用 Antigravity**」與「**雙 AI 穿插協作**」，實現「連改 3–4 輪草稿、一次乾淨發佈正式站」且自動保留雲端＋離線雙重還原點。

---

## 零、雙軌版本號與單一版號來源

1. **內容主版本 `v<Vol>.<Minor>.<Patch>`**：
   - `<Vol>` 嚴格對齊目前最新連載卷數（Vol.4 階段固定 `v4.x.x`，開寫 Vol.5 才升 `v5.0.0`）。
   - `<Minor>` 對應同卷重大資產／CG／章節整合里程碑（如 `v4.1.0`）。
   - `<Patch>` 對應同卷文字校對、修圖或工具補丁（如 `v4.1.1`）。
2. **Canon 架構版 `Canon v<Major>.<Minor>.<Patch>`**：獨立追蹤世界觀 SSOT 與工程規範（現行 `Canon v3.0.0`）。
3. **單一版號來源**：`settings/canon_bible.json` 中的 `app_version` 與 `schema_version`。`tools/sync_web.py`、`tools/v14_qa_sync.mjs` 與 `tools/recovery_point.{mjs,py}` 皆自動讀取，不再多處寫死。

---

## 一、方案 A 單一工作區與雲端架構

```text
GitHub: raymondkortt-art/V_RPG（唯一正式／草稿程式碼與 305+ 張完整資產庫）
├── branch: staging                  # 【日常工作區】單／雙 AI 改 3–4 輪皆推此處（不動正式站）
│   └── Actions: staging-qa.yml      # 每次 push 自動跑 Python + Node 全套六檢
├── branch: main                     # 【正式上線版】綁定 GitHub Pages，僅透過 release-main.yml 更新
└── Releases                         # 【雲端還原金庫】每次發佈自動附完整快照 ZIP + SHA-256

Google Drive: Ashen_assistant_Novel/（本機同步檢視、預覽圖與離線備份）
├── SUMMARY.md                       # 唯一低 Token 狀態總覽與 Read Map
├── current/                         # 單一原地工作區（不再複製 v14/v15 資料夾）
│   ├── .github/workflows/           # staging-qa.yml + release-main.yml
│   ├── AGENTS.md / .gitignore / index.html / manifest.json / sw.js
│   ├── settings/                    # 全部 SSOT、大綱、SOP、審查紀錄與 location_sheets/
│   ├── data/chapters/vol01..vol40/  # 一卷一資料夾，保留舊章節 ID（ch01/ch02/interlude_01/ch03）
│   ├── assets/                      # 可存完整或稀疏 .webp（sync 工具自動與 manifest.json 合併）
│   ├── handoff/                     # art_briefs/ 產圖簡報與 PUSH_CHECKLIST.md
│   ├── tools/                       # sync_web.py / canon_linter.py / v14_qa_sync.mjs / recovery_point.{mjs,py}
│   └── _temp/                       # 暫存草稿（不進 Git、不進還原點）
└── Recovery_Points/                 # 外部離線還原點金庫（依版號分資料夾，如 v4.1.1/）
```

---

## 二、單／雙 AI 協作標準流程（0 次 Drive Allow）

### 情境 1：只用 Gemini App（最常態）
1. 雲端沙盒拉取 `staging` 分支（而非 `main`）。
2. 進行改稿、生圖、跑 `python3 tools/sync_web.py` 與 `python3 tools/canon_linter.py`。
3. 推上 **`staging`**（可連改 3–4 輪，正式讀者網頁完全不受影響，且 **0 次 Drive Allow**）；GitHub Actions `staging-qa.yml` 會自動把關。
4. 累積滿意、獲使用者確認發佈後，觸發 **`release-main.yml`**，自動 Squash 成 1 個 commit 進 `main` 並建立 GitHub Release 還原包。

### 情境 2：只用 Antigravity 或雙 AI 混用
1. Antigravity 透過官方 GitHub Plugin 直接讀取／提交到 `staging`，與 Gemini App 共用同一條分支，徹底消滅 Drive `(1)` 重複檔與散落補丁包。
2. 若需在本機 `current/` 編輯，完成後同樣送進 `staging`，並由 `staging-qa.yml` 驗證。
3. **禁止事項**：嚴禁對 Drive `current/` 逐檔呼叫 `drive:create_file` 覆蓋同名檔，嚴禁在 `current/` 留存 `* (1).*`、`*.gdoc` 或 `*.zip`（Linter 會直接報錯攔截）。

---

## 三、一鍵發佈與 GitHub Actions 操作速查

### 1. 手動或由 AI 觸發正式發佈（Squash `staging` → `main`）
- **GitHub 網頁**：`Actions` → `Release Staging to Main (Squash & Tag)` → `Run workflow`。
- **CLI（Antigravity `gh`）**：
  ```powershell
  gh workflow run release-main.yml -R raymondkortt-art/V_RPG -f release_tag=v4.1.2 -f commit_summary="摘要說明" -f create_release=true
  ```
- 若留空 `release_tag`，workflow 會自動讀取 `settings/canon_bible.json` 的 `app_version`。

### 2. 若 `staging` 需要自動跑一次同步
- `Actions` → `Staging QA (Sync & Canon Linter)` → `Run workflow` → 勾選 `auto_sync = true`。

---

## 四、離線還原點 CLI（Node / Python 完全對等）

除了每次發佈自動生成的 **GitHub Release ZIP**，大改前也可在 `current/` 內建立離線還原點（自動以 `canon_bible.json` 的版號建立 `../Recovery_Points/vX.Y.Z/`，預設排除 `_temp/`、`*.zip`、`*.gdoc` 與 `(1)` 重複檔）：

| 功能 | Node.js（本機無 Python） | Python（Gemini App／Linux） |
| :--- | :--- | :--- |
| 建立還原點 | `node tools/recovery_point.mjs create --tag "Gate2_5" --note "說明"` | `python3 tools/recovery_point.py create --tag "Gate2_5" --note "說明"` |
| 查詢清單 | `node tools/recovery_point.mjs list` | `python3 tools/recovery_point.py list` |
| 校驗 SHA-256 | `node tools/recovery_point.mjs verify` | `python3 tools/recovery_point.py verify` |
| 安全還原（預覽→執行） | `node tools/recovery_point.mjs restore RP01` → 加 `--yes` | `python3 tools/recovery_point.py restore RP01` → 加 `--yes` |

### 還原三重安全防呆
1. 先比對目標 ZIP 的 **SHA-256**，損毀直接中止。
2. 覆蓋前自動備份當前工作區至 `../Recovery_Points/<version>/_safety_pre_restore/`。
3. 預設保留 `_temp/` 草稿夾（除非加 `--wipe-temp`）。
