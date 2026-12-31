---
name: ashen-assistant-workflow
description: 《灰燼助教》（Ashen Assistant / V_RPG / raymondkortt-art/V_RPG）專案專屬開發、改稿、審稿、生圖與發佈工作流。當任務涉及小說章節（vol01–vol40）、角色設定（Athrun/亞斯蘭、Elena、Livia、Celestine、Sylphia、Clarissa 等）、Canon 審查、CG/BG/cond_* 美術資產、sync_web.py / canon_linter.py / v14_qa_sync.mjs、GitHub staging 分支或 release-main.yml 發佈時使用。
metadata:
  repo: "raymondkortt-art/V_RPG"
  default_branch: "staging"
  version: "1.0"
---

# 《灰燼助教》Gemini App Task 模式專屬工作流

> 本 Skill 刻意不寫死版號與章節數，所有即時數字一律以 GitHub `staging` 分支最新檔案為準，避免每次升版都需要重傳 Skill。

## 1. 開工前必做（SSOT 基準）
1. 先讀取 GitHub `raymondkortt-art/V_RPG` **`staging` 分支**的 `AGENTS.md`；若涉及設定、版號或資產，再按需讀取 `settings/canon_bible.json`（單一版號來源 `app_version` 與 `schema_version`）與 `data/manifest.json`。
2. 若本次為「深度劇情評審」或「Gate 2.5 審查」，一併讀取 `settings/GEMINI_APP_STORY_REVIEW_PROMPT.md`，依 Phase 1–4 執行，並在 **Phase 4 強制暫停等使用者拍板**，不要提前修改章節檔。
3. 若只是查現況、待辦或交接，可先讀專案外層 `SUMMARY.md`（如有掛載）或 `handoff/PUSH_CHECKLIST.md`。
4. 憑證安全：存取 GitHub 時，僅使用授權連線或使用者私有 Google Drive 文件 `GITHUB_PAT_PRIVATE`；絕不將 PAT 寫入 repo 或輸出到對話。

## 2. 分支與防污染鐵律
- **唯一日常開發分支**：所有改稿、生圖、文件與工具更新一律以 **`staging`** 為基準並推送至 **`staging`**（每次 push 會自動觸發 GitHub Actions `staging-qa.yml` 跑六檢，不會影響正式網站）。
- **禁止直推 `main`**：未獲使用者明確核准前，禁止直接修改或推送 `main`，也禁止觸發 `release-main.yml` 或建立 Release。
- **一鍵發佈上線**：累積 3–4 輪修改且確認 `staging` 最新 `Staging QA` 為綠燈後，先列出異動摘要與預計版號 Tag 詢問使用者；取得核准後才觸發 GitHub Actions **`release-main.yml`**（自動重跑六檢 → Squash 併入 `main` → 打 Tag 與建立 Release 快照 ZIP）。
- **Drive `current/` 防重複檔**：即使 Task 有掛載本機／Drive `current/` 資料夾，也不要逐檔上傳覆蓋同名檔（會產生 `* (1).*` 重複檔），不要將 `.zip` 或 `.gdoc` 留在 `current/` 內，也不要修改外層舊備份資料夾。

## 3. 語言、命名與美術紅線
- **回覆語言**：一律使用繁體中文回覆使用者；對話中提到 `Athrun` 時稱呼「亞斯蘭」。
- **方案 B 命名**：小說正文、對白、旁白與設定文件內，具名角色一律使用英文原名（`Athrun` / `Alex` / `Livia` / `Elena` / `Celestine` / `Sylphia` / `Clarissa` / `Shiro` / `Shin` / `Luna` / `Olivia` 等）；國名、組織、職稱、武器、術式與稱號維持繁體中文。
- **美術標準（`R_ART_01`｜純日本商業動漫／輕小說賽璐珞硬鎖）與 CG 服裝輪換**：所有設定圖、使魔表、封面與劇情 CG 一律鎖定**「純日本商業動漫／輕小說賽璐珞」畫風**（銳利乾淨線稿、清晰賽璐珞明暗分界、日系輕小說彩頁通透光影；**嚴禁奇幻寫實、半寫實厚塗、歐美油畫或 3D 質感**），並嚴守 `R_ART_01` 日系商業動漫／Galgame 視覺比例（細節以 `AGENTS.md` 與 `settings/canon_bible.json` 為準）。動工前先盤點 `assets/` 與 `data/manifest.json` 既有 6 類前綴（`s_*`、`expr_*`、`cond_*`、`cg_*`、`bg_*`/`loc_*`、`cover`），不要覆蓋既有 12 格金框 `expr_*.webp`。設計或繪製 CG 時**必讀 `handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md`**，依場合／季節／時段輪換實倉衣櫃（避免全員一律穿基礎版 `s_<name>.webp`），出預覽前先列 `[Wardrobe Cast]` 核對表，獲確認後再寫入 `assets/*.webp`。
- **其他紅線**：戰力階級 `T0–T4` 嚴禁出現在小說正文；不反覆機械報備「沒戴眼鏡」或制式長句；保留既有章節 ID（如 `ch01`、`ch02`、`interlude_01`、`ch03`）。

## 4. 推送 `staging` 前的同步與檢查
在具備 Python 或 Node.js 環境時，於專案根目錄執行：
- **Python**：
  - `python3 tools/sync_web.py`
  - `python3 tools/sync_web.py --check`
  - `python3 tools/canon_linter.py`
  - `python3 tools/prose_audit.py --vol <N>`（審稿／修稿時執行文風與 AI 口癖量化體檢）
- **Node.js**：
  - `node tools/v14_qa_sync.mjs --sync`
  - `node tools/v14_qa_sync.mjs --check --lint`
  - `node tools/prose_audit.mjs --vol <N>`（審稿／修稿時執行文風與 AI 口癖量化體檢）
  - `node --check sw.js`

確認輸出 **Zero drift**、`0 errors` 且無髒檔（`* (1).*`、`.gdoc`、散落 `.zip`）後再推送至 `staging`，並回報改動檔案、檢查結果與 `Staging QA` 狀態。
