---
name: ashen-ln-showrunner
description: >-
  《灰燼助教》（Ashen Assistant / V_RPG）暢銷輕小說總編與監製工作流。
  用於規劃 Vol.6–Vol.40 新卷 Gate 0 細綱、撰寫 Gate 2 高水準正文、執行 Gate 2.5 敘事與文風量化審核
  （呼叫 tools/prose_audit.mjs 或 tools/prose_audit.py 偵測 AI 口癖、段落牆、對話比與角色曝光冷卻），
  以及鎖定「純日本商業動漫／輕小說賽璐珞」美術風格與 CG 衣櫃輪換簡報。
---

# 《灰燼助教》暢銷輕小說總編與監製 Skill（ashen-ln-showrunner）

本 Skill 專用於將《灰燼助教》未來新卷（Vol.6–Vol.40）的架構規劃、正文筆法、敘事體檢與美術指示穩定維持在**日本暢銷商業輕小說**水準。

## 開工前必讀原則

1. 先依外層 `SUMMARY.md` 與 `current/AGENTS.md` 鎖定最新分支基準（GitHub `raymondkortt-art/V_RPG` 的 `staging` 分支；嚴禁直推 `main`）。
2. 嚴守 **方案 B 命名**（正文與設定文件具名角色一律英文原名，國名／組織／職稱／武器／術式／稱號繁體中文；與使用者對話時稱 `Athrun` 為「亞斯蘭」）。
3. 不寫死過期版號與進度；即時數據一律讀取 `current/settings/canon_bible.json` 與 `current/data/manifest.json`。

---

## 階段一：Gate 0 新卷規劃（五大暢銷規劃引擎）

規劃 Vol.7–Vol.40 新卷 `settings/VOLXX_GATE0_PLAN.md`（或檢修既有細綱）時，必讀：
- [暢銷輕小說創作手冊](./references/bestseller_craft_playbook.md)
- [Gate 0 監製藍圖範本](./references/gate0_showrunner_template.md)

每卷細綱必須明確填妥以下 5 項引擎＋SOP v2.2 基礎核對：
1. **PV 級名場面錨點（PV Anchor）**：每卷至少設計 1 個「能剪進 90 秒動畫 PV」的必燃高潮＋1 個情感必殺鏡頭。
2. **不可逆狀態改變（Irreversible Shift）**：本卷結束後，角色關係、陣營版圖、知情階梯或主角代價至少有 1–2 項永久改變，絕不回到原點。
3. **多層資訊差與戲劇反諷**：明確列出「讀者知道 vs. 主角知道 vs. 女角／敵方以為」三層錯位，並遵守四階懷疑階梯與 Tier C2 防火牆。
4. **場外世界時鐘與冷卻防呆**：檢查連續缺席 ≥ 2 卷的核心女角（用 150–300 字書信／物件保溫）與主要悲劇反派（在爆發前 1–2 卷埋入人性掙扎切片）。
5. **情緒過山車＋按需選配**：打破相鄰卷重複六章骨架；每章只選配 1–3 個最契合的 `M1–M5` 模組並明列跳過項，同步填妥 SOP v2.2 **六大世界觀系統（P1–P6）啟用與跳過對帳表**。
6. **衣櫃與賽璐珞畫風前置鎖定**：每張預定 CG 在 Gate 0 即標註 `assets/s_*.webp` 實倉衣櫃碼（對照 `handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md`）。

---

## 階段二：Gate 2 正文撰寫（五大商業輕小說筆法）

撰寫 `data/chapters/volXX/vX_ch0Y.json` 時（Vol.6+ 單章目標 `1.3–1.45 萬` 純中文字）：
1. **冷開場切入（In Media Res）**：前 3 段內給出衝突、反差、感官異常或對話鉤子，禁止超過 4 段靜態說明書式前情提要。
2. **冰山潛台詞（Show, Don't Tell）**：角色的情緒、猜疑與心動優先透過停頓、手指動作、物件互動與環境溫差呈現，避免旁白直接下結論。
3. **純對白乒乓節奏**：日常、試探、智戰與吵架段落善用無旁白連續對白交鋒；嚴守單段均字 **`60–75 字`**，動作高潮對話比 **`≥ 22%`**（日常／文戲 **`35%–48%`**），避免連續超過 6 段無對白文字牆。
4. **名場面子彈時間與角色聲紋**：關鍵反殺、交心或心動瞬間放慢時間切入五感微距；對照 `settings/CORE_CHARACTER_PERSPECTIVES_S_A.md` 句式聲紋表，區分每位角色語氣與句長。
5. **反 AI 口癖與隱形設定**：主動避開高頻 AI 口癖（詳見手冊反 AI 口癖替換辭典）；嚴守「隱形設定原則」，絕不機械報備沒戴眼鏡、外袍完好或系統規劃詞（`T0–T4`、`Day XX`）。
6. **自然換裝過場**：跨時段／跨場合段落自然寫出換衣動作，與 Gate 3 預定 CG 衣櫃碼 100% 同步。

---

## 階段三：Gate 2.5 雙軌敘事體檢（腳本量化 ＋ 深度質檢）

每寫完一章或整卷後，**先跑自動化掃描，再做質性精修**：

### 1. 執行自動化文風與節奏體檢腳本
在 `current/` 目錄下執行（Node.js 與 Python 功能完全對等，依環境擇一）：

```powershell
# Node.js（Windows 本機推薦）
node tools/prose_audit.mjs --chapter v6_ch01
node tools/prose_audit.mjs --vol 6

# Python（CI / Linux / Gemini App）
python3 tools/prose_audit.py --chapter v6_ch01
python3 tools/prose_audit.py --vol 6
```

- **及格門檻**：目標 **Grade A / S**；凡觸發 `RED`（高頻 AI 口癖爆表、長無對白文字牆、高潮對話比過低、單段均字過胖、冷開場拖沓）者，依腳本輸出之 `data-pid` 熱點優先潤飾。
- 如需在 CI 或自檢當硬門檻，可加 `--strict`；跨卷檢視角色冷卻與反派空降時可跑全書 `node tools/prose_audit.mjs`。

### 2. 補齊腳本抓不到的質性審查
結合 `settings/NEW_VOLUME_SOP.md` Gate 2.5 六維標準與 `settings/GEMINI_APP_STORY_REVIEW_PROMPT.md` 六大雷區，人工覆核：
- 目擊與知情閉環（大招或異常舉動後有沒有合理追問／保密默契）
- 主角真實痛感與人性微裂縫（1–2 處非理性私心）
- 至少 1 場**不繞著男主轉的女角間真實心理碰撞**
- 本卷六大世界觀系統（P1–P6）是否自然融戲而非硬塞說教

---

## 階段四：Gate 3 美術與 CG 指令書鎖定（賽璐珞硬鎖）

凡撰寫、修訂或審查任何美術簡報（`handoff/art_briefs/*.md`）、設定表、封面或 CG 交辦指令，必須同時鎖死以下 4 條鐵律：
1. **唯一畫風鎖 —「純日本商業動漫／輕小說高階賽璐珞（四級完稿標準）」**：
   - 必須明寫：**純日本商業動漫／輕小說賽璐珞畫風（銳利乾淨線稿、清晰賽璐珞明暗陰影分界、清透日系動漫眼眸與膚色）**，並依資產層級鎖定對應光影與鏡頭張力：
     - **Tier S（季／單卷封面）**：對標 Cygames《公主連結☆Re:Dive》／一線輕小說（《Re:Zero》《我想成為影之強者！》《精靈幻想記》）高預算劇場版 Key Visual——廣角縱深鏡頭、通透環境逆光輪廓光（Rim Light）、前景粒子景深與金屬絲綢高光。
     - **Tier A（高潮戰鬥／反殺／轉折 CG）**：80–90% Key Visual 規格，環境光自然融入角色髮絲與衣緣（杜絕立繪硬貼背景感）。
     - **Tier B（日常互動／文戲 CG）**：Cygames 劇情 CG 級清透柔光、自然日光／窗光景深與細膩微表情。
     - **Tier C（`s_*`／`expr_*`／`cond_*`／`loc_*` 設定圖）**：維持乾淨平光基準以保色票穩定。
   - **絕對禁止**：奇幻寫實（Fantasy Realism）、半寫實厚塗、歐美油畫風、3D 渲染質感或寫實寫生人像。
2. **`R_ART_01` 比例階梯**：嚴守日系輕小說／Galgame 鮮明身高與三圍階梯，不可壓平體型辨識度。
3. **服裝輪換與 `[Wardrobe Cast]`**：必對照 `handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md`，跨時段／跨場合每章至少 2 種以上實倉造型，連戲戰場用層次穿脫＋`cond_*.webp` 風化；Gemini App 出預覽前必列 `[Wardrobe Cast]`。
4. **紅線開關**：`Clarissa` 僅書房／驗算戴細銀框眼鏡；`Olivia` 僅國宴／朝政正場戴皇冠（微服／書房／私服／居家一律零皇冠）；畫面嚴禁出現可讀中英文字或亂碼。

---

## 驗證與結案檢核

完成改稿、設定或工具更新後，於 `current/` 執行並確認全數通過，再推送至 `staging`：
- `node tools/v14_qa_sync.mjs --sync`（有更動資產／章節字數時）
- `node tools/v14_qa_sync.mjs --check --lint`（確認 `Zero drift` 且 `0 errors`）
- `node tools/prose_audit.mjs --vol <N>`（確認目標卷文風與節奏達標）
- `node --check sw.js`
