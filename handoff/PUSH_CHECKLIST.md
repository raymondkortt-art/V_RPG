# Release & Staging Push Checklist (`raymondkortt-art/V_RPG`)

## A. 日常推送至草稿分支 `staging`（可連改 3–4 輪，不動正式網站）
1. 確認核准的 `.webp` 資產已放進 `assets/`，未定稿草稿僅留在 `_temp/`（不提交）。
2. 若需升版，只改 `settings/canon_bible.json` 的 `app_version`（單一版號來源）。
3. 執行同步與六檢（Python 或 Node 擇一／並跑）：
   - Python：`python3 tools/sync_web.py && python3 tools/sync_web.py --check && python3 tools/canon_linter.py`
   - Node.js：`node tools/v14_qa_sync.mjs --sync && node tools/v14_qa_sync.mjs --check --lint`
   - 確認 **Zero drift**、**0 errors**、無 `(1)` 重複檔／`.gdoc`／雜散 `.zip`。
4. 確認無任何 GitHub PAT 或密鑰寫入 repo。
5. 推送至 **`staging`** 分支，等待 GitHub Actions **`Staging QA`** 綠燈。

## B. 正式發佈上線 `main`（必須先獲使用者明確核准）
1. 確認 `staging` 最新一次 **`Staging QA`** 為綠燈。
2. 向使用者回報本批次（累積 3–4 輪）異動清單與預計版號 Tag，取得明確核准。
3. 觸發 GitHub Actions **`release-main.yml`**（網頁 `Run workflow` 或 `gh workflow run release-main.yml`）：
   - 自動重跑全套六檢 → Squash 壓成 1 個 commit 併進 `main` → 自動打 Tag 與建立 GitHub Release 快照 ZIP。
4. 更新外層 `SUMMARY.md` 最新版本與進度。
