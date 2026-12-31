# AGENTS.md — 《灰燼助教》 (`Interactive LN Reader` / v4.1.1 · Canon v3.0.0) 唯一入口規範與防遺漏檢查表

> **每次開啟新對話或進行任何美術／正文／網頁修改前，務必先讀本檔與 `settings/canon_bible.json`（v3.0.0），嚴禁憑記憶假設現有資產或重複造輪子。**
> **單一真相來源（SSOT）與零 Allow 自動化鐵律**：一律以 GitHub `raymondkortt-art/V_RPG` 的 **`staging` 分支** 作為日常改稿與雙 AI／單 AI 共享工作區；正式網站綁定 `main`，唯有通過六檢並獲使用者核准後，才透過 GitHub Actions **`release-main.yml`** 一鍵 Squash 合併進 `main` 並自動建 Release 還原包。

## 0. 標準專案結構（方案 A：單一工作區 + GitHub `staging` / `main`）
```text
Ashen_assistant_Novel/
├── SUMMARY.md                        # 外層唯一狀態看板與低 Token Read Map
├── current/                          # 本機／Drive 單一工作區（對齊 GitHub staging/main）
│   ├── AGENTS.md                     # AI 唯一入口規範
│   ├── .gitignore                    # 排除 _temp/、*.zip、*.gdoc 與 Drive (1) 重複檔
│   ├── index.html / manifest.json / sw.js
│   ├── .github/workflows/
│   │   ├── staging-qa.yml            # 推送 staging 自動跑六檢（零 Drive Allow）
│   │   └── release-main.yml          # 一鍵 Squash staging → main + Tag + Release ZIP
│   ├── settings/                     # 【統一設定庫】全部 SSOT、世界觀、SOP、審查與地點圖
│   │   ├── canon_bible.json          # 單一版號來源（app_version + schema_version）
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
│   ├── data/
│   │   ├── manifest.json             # 自動同步總表（含各卷章節實際路徑與全部資產目錄）
│   │   ├── codex_meta.json
│   │   └── chapters/                 # 【一卷一資料夾】保留舊章節 ID 不破書籤
│   │       ├── vol01/                # Vol.1（ch01..ch02）
│   │       ├── vol02/                # Vol.2（interlude_01..ch03）
│   │       ├── vol03/                # Vol.3（v3_ch01..v3_ch06）
│   │       ├── vol04/                # Vol.4（v4_ch01..v4_ch06）
│   │       └── vol05/                # 未來新卷依此類推
│   ├── assets/                       # 正式 .webp 圖片資產（本機可僅留稀疏子集，完整 305+ 張在 GitHub）
│   ├── handoff/                      # 產圖簡報（art_briefs/）與發佈檢核（PUSH_CHECKLIST.md）
│   ├── .agents/skills/               # 專案專屬 Skill（ashen-ln-showrunner 暢銷輕小說總編流）
│   ├── tools/                        # 【純執行腳本】自動讀 canon_bible.json 版號
│   │   ├── v14_qa_sync.mjs           # Node.js 同步 + Linter v3 + 前端與髒檔六檢
│   │   ├── sync_web.py               # Python 同步器（自動合併本機與 manifest 資產）
│   │   ├── canon_linter.py           # Python Linter v3（含 (1)/.gdoc/.zip 髒檔檢查）
│   │   ├── prose_audit.mjs           # Node.js 文風／AI 口癖／節奏／曝光自動體檢
│   │   ├── prose_audit.py            # Python 文風自動體檢（CI / Gemini App 對等版）
│   │   ├── recovery_point.mjs        # 還原點建立／查詢／校驗／還原 CLI（Node）
│   │   └── recovery_point.py         # 還原點 CLI（Python 對等版）
│   └── _temp/                        # 【暫存區】不進 Git、不進還原點、不進網頁部署
│       ├── cg_drafts/
│       ├── bg_drafts/
│       ├── cond_drafts/
│       ├── scratch/
│       └── README.md
└── Recovery_Points/                  # 【外部離線還原點金庫】大節點 ZIP 與 SHA-256 索引
```

## 0.5 雙軌版本號與通用狀態圖資產標準
- **單一版號來源**：`settings/canon_bible.json` 的 `app_version`（現行 `4.1.1`）與 `schema_version`（現行 `3.0.0`）。`sync_web.py`、`v14_qa_sync.mjs` 與 `recovery_point.{mjs,py}` 均自動讀取該欄位，升版時只需改 `canon_bible.json` 再跑同步即可。
- **雙軌版本號**：採用 `v<Vol>.<Minor>.<Patch> (Canon v<Major>.<Minor>.<Patch>)`（現行 `v4.1.1 (Canon v3.0.0)`；唯有開寫 Vol.5 才升至 `v5.0.0`）。
- **全角色通用狀態與風化參考圖（`assets/cond_<name>.webp`，共 27 張）**：1344×756 3×4 格純白底單一外層復古金邊框（無內框、無文字），涵蓋雨濕／戰損灰煙／雪風凌亂與 OK 繃狀態，作為所有跨卷戰損與氣候 CG 的臉部與髮色鎖定基準。

## 1. 必讀單一事實來源（SSOT）
1. `settings/canon_bible.json`（**v3.0.0**）：全角色 Canon 設定、40 卷正史、**方案 B 全角色英文原名鐵律**、世界觀五大模組、七中小國＆金焰秘境、魔法詠唱與軍政魔獸體系（`world_and_magic_system`）、四階懷疑階梯（`suspicion_ladder`）、五大情敵差異化原型（`rival_archetypes`）、身高體重三圍罩杯、日系動漫比例鐵律（`R_ART_01`）、服裝與眼鏡開關。
2. `settings/season1_costume_ledger.json`：第一季服裝與登場紀錄。
3. `settings/WORLD_MAGIC_SYSTEM.md` 與 `settings/CANON_AUDIT_TRACKER.md`：世界觀總綱與全卷 Vol.1–Vol.4 Canon + SOP v2.0 審查追蹤。
4. `settings/EVENT_PLANNING_MATRIX.md`、`settings/SEASON1_MACRO_AND_CHAPTER_PLAN.md`、`settings/VOLXX_GATE0_PLAN.md`（單卷開卷細綱）、`settings/CORE_CHARACTER_PERSPECTIVES_S_A.md` & `settings/location_sheets/README.md`（27 張鎖定地點與大陸地圖）。
5. `tools/sync_web.py`、`tools/canon_linter.py`、`tools/v14_qa_sync.mjs`、`tools/prose_audit.{mjs,py}` & `tools/recovery_point.{mjs,py}`。
6. `settings/NEW_VOLUME_SOP.md`（**SOP v2.2 + Tier C 硬門禁 + Vol.6+ M1–M5 厚卷模組 + 六大世界觀系統防遺漏閘門**）、`.agents/skills/ashen-ln-showrunner/SKILL.md`（暢銷輕小說總編與監製流）與 `settings/PROJECT_STRUCTURE_AND_RECOVERY_SOP.md`。

## 2. 核心紅線（STRICT MUST）
1. **方案 B 命名鐵律**：全書正文、對白、旁白與文件內**所有具名角色一律採用英文原名**（`Athrun` / `Alex` / `Livia` / `Elena` / `Celestine` / `Sylphia` / `Clarissa` / `Shiro` / `Shin` / `Luna` / `Olivia` / `Victor` / `Leonhart` / `Hermann` / `Alistair` / `Valen` / `Lucian` / `Aerion` / `Magnus` / `Beatrice` 等）；嚴禁中文角色音譯回流正文。國名、組織、職稱、武器、術式與稱號一律採用繁體中文。
2. **術語去歧義**：戰鬥力階級固定為 `T0 / T1 / T2 / T3 / T4`（嚴禁出現在小說正文）；劇情戲份重要度固定為 `S / A / B`（已廢除舊稱「劇情 T0/T1」）。
3. **隱形設定原則**：Canon 細節融於自然動作，禁止為應付檢核而反覆報備「沒戴眼鏡」、「外袍完好無損」或制式長句「單環幾何術式魔法陣」。
4. **單卷資產配額紅線**：每卷限「1 張封面 + 必要跨場複用新地點圖 + 每章 3–4 張核心劇情 CG（單卷 18–24 張）+ 新增衍生私服 ≤ 4 張」，正文定稿前嚴禁超前囤積未來卷衣櫃。
5. **動工前全前綴資產盤點**：規劃或生成任何新圖前，必須先掃描 `assets/` 與 `data/manifest.json` 全部 6 類前綴（`s_*`、`expr_*`、`cond_*`、`cg_*`、`bg_*`/`loc_*`、`cover`），嚴禁覆蓋既有 12 格金框 `expr_*.webp`。
6. **嚴禁污染 Drive `current/`**：不得逐檔呼叫 `drive:create_file` 上傳同名檔至 `current/`（會產生 `* (1).*` 重複檔），亦不得將 `.zip` 或 `.gdoc` 留在 `current/` 內。

## 3. 美術與身材比例鐵律（`R_ART_01`｜純日本商業動漫／輕小說高階賽璐珞硬鎖）
- **唯一畫風硬鎖（純日本商業動漫／輕小說賽璐珞）**：全系列所有角色設定圖、使魔／坐騎整合表、封面、L2 地點圖與章節劇情 CG，一律嚴格鎖定為**純日本商業動漫／輕小說賽璐珞畫風**（銳利乾淨線稿、清晰賽璐珞明暗分界、高通透日系動漫眼眸與膚色）；**嚴禁奇幻寫實（Fantasy Realism）、半寫實厚塗、歐美油畫風或 3D 渲染質感**。
- **四級完稿與光影張力標準（對標 Cygames《公主連結☆Re:Dive》／一線人氣輕小說《Re:Zero》《我想成為影之強者！》《精靈幻想記》）**：
  1. **Tier S｜劇場版 Key Visual 級（季封面 `cover_season*`、單卷封面 `cover_vol*`）**：100% 電影級高預算日系動漫主視覺完稿——戲劇化廣角／仰俯鏡頭縱深、環境光與通透逆光輪廓光（Rim Light）融入髮絲衣領、多層前景景深粒子（雨絲／光塵／雪花／動態衣襬）、寶石般透光瞳孔與金屬絲綢局部高光；線稿與賽璐珞色塊仍保持銳利乾淨。
  2. **Tier A｜高潮名場面 CG（戰鬥高潮、智戰反殺、史詩轉折、情感核爆）**：80–90% Key Visual 規格——動態斜角構圖、環境光影包覆人物（杜絕立繪硬貼背景的平光貼圖感）、華麗清透的魔力／氣候粒子特效。
  3. **Tier B｜Cygames 清透劇情 CG（日常互動、甜品街、講堂、茶室、心動文戲）**：清透柔和的自然日光／窗光／暖燈氛圍、淺景深背景虛化、細膩微表情與清透膚色，避免過度史詩光效造成閱讀疲勞。
  4. **Tier C｜基準平光設定級（`s_*.webp`、`expr_*.webp`、`cond_*.webp`、`loc_*.webp`、使魔表）**：維持乾淨均勻平光、純白底或零濾鏡空間基準，確保服裝色票與建築比例精準不走鐘。
- **日本商業動漫／輕小說（Galgame / Re:Dive）視覺比例標準**：所有女性角色三圍與罩杯一律採日系動漫鮮明曲線與腰臀反差表現，嚴禁保守歐美寫實壓平。
- **七大女主階梯**：`Elena H-97 (161cm, 淡藍紫眸)` > `Luna G-92 (155cm, 藍紫眸)` > `Olivia F-92 (170cm)` / `Clarissa F-91 (166cm, 紫羅蘭藍眸，僅看圖紙戴細銀框眼鏡)` > `Celestine E-89 (167cm)` > `Sylphia D-86 (172cm)` / `Livia D-85 (158cm, 金琥珀眸)`。
- **Olivia 皇冠場合鐵律**：皇冠僅於皇族正式場合配戴；書房長袍、私服與日常場景一律不戴皇冠。
- **Shin Freed (`C07`)**：深褐俐落短髮＋琥珀褐眸＋純白雙排金釦紅肩章實戰科首席制服（`s_shin`）／深藍毛領北境冬裝（`s_shin_winter`）。
- **CG 生成參考組合與服裝輪換鐵律**：規劃與繪製任何 CG 前，必須依 **`handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md`** 進行場合選衣與單章輪換（嚴禁跨時段／跨場合一律預設基礎版 `s_<name>.webp`；產預覽前先列 `[Wardrobe Cast]` 核對表）。同場必附每個登場角色對應場合服裝的 `s_*`＋情緒對應的 `expr_*`（指定格位如 `Row 2 Col 3`）＋必要之 `cond_*`＋鎖定地點圖 `loc_*`/`bg_*`＋相鄰連戲 CG。

## 4. 單／雙 AI 通用工作流與自動化六檢（`staging` → 一鍵發佈 `main`）
1. **日常改稿／生圖（可連改 3–4 輪，0 次 Drive Allow，不動正式網站）**：
   - **基準分支**：無論只用 Gemini App、只用 Antigravity 或兩邊混用，開工一律以 GitHub `raymondkortt-art/V_RPG` 的 **`staging` 分支**為唯一最新基準（若 `staging` 落後 `main` 則先對齊 `main`）。
   - **美術預覽**：新圖／修圖先產預覽獲使用者確認 OK 後，再寫入 `assets/*.webp`。
   - **同步與六檢**（Python 或 Node.js 等價器擇一／並跑；寫稿或修稿後另跑 `prose_audit` 文風體檢）：
     - Python：`python3 tools/sync_web.py` → `python3 tools/sync_web.py --check` → `python3 tools/canon_linter.py` → `python3 tools/prose_audit.py --vol <N>`
     - Node.js：`node tools/v14_qa_sync.mjs --sync` → `node tools/v14_qa_sync.mjs --check --lint` → `node tools/prose_audit.mjs --vol <N>`
   - **推送到草稿分支**：六檢通過後推上 **`staging`**（不推 `main`）。GitHub Actions **`staging-qa.yml`** 會自動執行全套驗證，且**不會觸發正式 GitHub Pages 上線**。
2. **正式發佈上線（累積 3–4 輪後一次發佈 `main`）**：
   - **必須先獲使用者明確核准**，才可執行發佈。
   - 在 GitHub Actions（或透過 `gh workflow run release-main.yml`）觸發 **`release-main.yml`**，自動完成：
     1. 在 `staging` 上重跑完整六檢（Python + Node + `sw.js` 語法）。
     2. 將多次草稿提交 **Squash 壓成 1 個乾淨 commit** 合併至 `main`（正式站只更新 1 次）。
     3. 自動建立版號 Tag、產出乾淨快照 ZIP＋SHA-256 並上傳至 **GitHub Releases**（雲端永久還原點），同時讓 `staging` 重新對齊 `main`。
3. **本機／Drive 離線還原點快捷指令**（大改前或需要離線備份時選用）：
   - Node：`node tools/recovery_point.mjs create --tag "<Tag>" --note "說明"` / `list` / `verify` / `restore RP01 --yes`
   - Python：`python3 tools/recovery_point.py create --tag "<Tag>" --note "說明"` / `list` / `verify` / `restore RP01 --yes`
4. **資安紅線**：絕不將 GitHub PAT 寫入 repo 或對話回應（Gemini App 用 PAT 僅存於 Google Drive 私有文件 `GITHUB_PAT_PRIVATE`；Antigravity 使用官方 GitHub Plugin OAuth）。
