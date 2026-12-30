# 《灰燼助教》 (`Interactive LN Reader` / v14.0.0) 新卷製作標準作業程序（NEW_VOLUME_SOP v2.0）

> **適用範圍**：Vol.5–Vol.40 每一卷的新增、撰寫、審查、插畫製作與網頁整合。  
> **核心鐵律**：所有新卷一律遵守 **Gate 0（對齊）→ Gate 1（Background）→ Gate 2（Contents）→ Gate 2.5（Narrative QA）→ Gate 3（CG）→ Gate 4（Sync & QA）→ Gate 5（Release）** 的 7 道閘門次序，嚴禁倒序施工，亦嚴禁略過敘事體檢直接畫圖或發版。

---

## 一、標準製作次序總覽（7 道閘門）

| 順序 | 階段 | 產出／動作 | 關鍵門檻 |
| :---: | :--- | :--- | :--- |
| **0** | **Gate 0：開卷前對齊** | 同步 SSOT、鎖定本卷五要素、情敵／衝突差異化、懷疑階梯與資產配額 | 不提前破梗、不降智、不重複打臉模板、確認 Olivia 出場節奏 |
| **1** | **Gate 1：Background** | 盤點並補齊鎖定 `loc_*.webp` 地點圖／平面圖／`bg_*.webp` 空鏡 | **動筆寫正文前**完成並登錄 `settings/location_sheets/README.md` |
| **2** | **Gate 2：Contents** | 依「一章一獨立對話」撰寫 `vX_ch01`–`vX_ch06` 定稿正文 | 看圖寫動線、全角色名採方案 B 英文原名、預留 3–4 張 `cg_*` 錨點 |
| **2.5** | **Gate 2.5：Narrative QA（★v2.0 新增）** | 逐章執行**敘事品質五維審查**（去模板／去補丁／痛感／呼吸感／章末鉤子） | 無說教式設定報備、無重複套路、痛感與反派壓迫達標、零系統詞外洩 |
| **3** | **Gate 3：CG** | 依定稿正文一次性生成 `cg_*.webp`、預覽核准並**立即嵌回 JSON** | 每章 3–4 張（單卷 18–24 張）；必附 `s_*`＋`expr_*`＋`loc_*`＋連戲 CG；嚴禁留存暫存夾結案 |
| **4** | **Gate 4：Sync & QA** | 更新 `sync_web.py` 並跑自動化六檢（Python／Node 等價器） | Zero drift、Linter v3 0 errors/0 warnings、0 重複 ID、單章 CG 達標、roadmap 同步 |
| **5** | **Gate 5：Release** | 登錄 `CANON_AUDIT_TRACKER.md`，獲使用者明確確認後推送／封包 | 無暫存檔、無衝突標記、無憑證外洩 |

> **單卷主視覺封面規則**：主視覺封面可於 Gate 1 完成後先製作定基調，但每卷須提供 3 張構圖與風格完全不同、對標日本暢銷輕小說文庫語法的獨立候選圖供挑選，嚴禁跨卷套用重複模板，並嚴守 `R_ART_01`。**所有劇情內頁 CG 一律等 Gate 2.5 敘事審查通過後再繪製。**

---

## 二、v2.0 四大強制新規

### 1. 方案 B 命名統一鐵律
- **所有具名角色一律使用英文原名**：`Athrun`、`Alex`、`Livia`、`Elena`、`Celestine`、`Sylphia`、`Clarissa`、`Shiro`、`Shin`、`Luna`、`Olivia`、`Victor`、`Leonhart`、`Hermann`、`Alistair`、`Valen`、`Lucian`、`Aerion`、`Magnus`、`Beatrice`、`Seraphina`、`Theo` 等；正文嚴禁出現角色中文音譯（`亞斯蘭`、`賽蕾絲汀`、`克萊麗莎`、`小白` 單獨作人名等）。
- **世界觀名詞一律使用繁體中文**：國名、地標、組織、爵位職稱、兵器、術式與稱號（如 `奧瑞利亞`、`西爾維亞`、`蒼銀最高議長`、`第五執行官`、`《霜羽長劍》`、`《銀弧・迅霆》`、`聖冠商貿聯邦`、`東南焦土荒原`、`紅燭酒館`）。
- **家族姓氏慣稱**：指稱家族／領地可用中文慣稱（`克勞德公爵家`、`瓦倫斯侯爵府`、`薩拉王室`），指稱個人名一律英文。
- **旁白稱呼分層規範**：對外日常、戰鬥群戲與他人視角統一使用 `Alex 助教`；唯有主角獨處內心獨白、動用本命冰系、或 `Olivia`／`Leonhart`／`Victor` 等知情者提及真身時切回 `Athrun`，兼顧馬甲沉浸感與面具下的真實重量。

### 2. 「隱形設定原則」（去補丁化寫作規範）
- **紅線級（必寫且零容錯）**：傷口左右側、門窗樓層動線、知情邊界、高階詠唱門檻、魔導具預存格消耗、《Justice》歸還時間線。
- **背景級（內參不硬報）**：
  - `Clarissa` 眼鏡僅在具戲劇張力的狀態切換點描寫（摘下揉眉、上台前收起等），**禁止**在單章內反覆報備「她此刻沒戴眼鏡」。
  - `《蒼穹灰燼外袍》` 僅在實戰承傷或反噬滲血特寫時自然呈現材質強韌，不需每場打戲申報「衣料完好無損」。
  - 幾何術式陣以靈活動詞與光影變化呈現（如「紫銀折射環展開」、「劍鍔寒紋一閃」），避免機械複製長詞「單環幾何術式魔法陣」。
  - 正文嚴禁出現 `Tier 1`、`T0`、`S 級`、`Day 40` 等系統規劃用語。

### 3. 單卷資產配額紅線（防止資產通膨）
- 每卷封頂：**1 張單卷封面 + 僅跨場複用之必要新地點圖 + 每章 3–4 張核心劇情 CG（單卷 18–24 張）+ 新增衍生私服立繪 ≤ 4 套**。
- 嚴禁在當前卷正文未定稿前超前量產未來卷私服／居家服立繪。

### 4. 術語去歧義
- **戰鬥力分級**：`T0 / T1 / T2 / T3 / T4`（僅限設定檔，禁用於正文）。
- **劇情戲份分級**：`S 級 / A 級 / B 級`（已全面取代舊版「劇情 T0/T1」）。

---

## 三、Gate 0–5 執行檢核明細

### Gate 0：開卷前對齊與鎖定（Pre-Flight）
1. 先讀 `AGENTS.md`、`settings/canon_bible.json`（v3.0.0）、`settings/EVENT_PLANNING_MATRIX.md`、`settings/WORLD_MAGIC_SYSTEM.md`、`settings/CORE_CHARACTER_PERSPECTIVES_S_A.md`。
2. 鎖定五要素：卷數時間軸（對齊 3,600 km 行軍與中繼塔明碼規則）、伏筆與懷疑階梯進度、情敵／反派去模板化設計、Olivia 三軌出場節奏、全卷 6 章細綱與每章 3–4 張預定 `cg_*` 鏡頭表。

### Gate 1：Background — 先鎖定空間與空鏡
1. 掃描 `settings/location_sheets/README.md` 與既有 `assets/bg_*.webp`，嚴禁重複造輪子。
2. 僅為本卷首次登場且跨場次複用的主要建築／樓層／戰場產出鎖定版地點圖並登錄索引。

### Gate 2：Contents — 依圖定稿正文（`vX_ch01`–`vX_ch06`）
1. 採「一章一獨立對話」，動筆前必先看對應 `loc_*.webp` 與相鄰結尾 CG。
2. 寫入 `data/chapters/volXX/vX_ch0Y.json`（一卷一資料夾，如 `vol05/v5_ch01.json`）；確保每個 `<p>` 具**全章唯一 `data-pid`**、每個分節具唯一 `ep-header` `id`、零 `U+FFFD` 亂碼。

### Gate 2.5：Narrative QA — 敘事品質五維審查（★必過）
1. **反套路與反六章模板**：是否避免重複「傲慢情敵輕視助教 → 三招打臉」？是否打破 Vol.3–Vol.4 的固定六章骨架（禁止連續複製「Ch.2 夜間偷聽封蠟 → Ch.3 三回合折服 → Ch.5 執行官放煙瘴奪樣本逃跑 → Ch.6 返程馬車收急信」）？
2. **痛感與張力**：反派是否具備實質威脅與得分？主角團是否承擔代價、避免全知神明感？
3. **呼吸感**：高壓智戰中是否自然嵌入「日常即伏筆」與角色成長？
4. **去補丁味**：是否有生硬報備眼鏡／外袍／術式陣的句子？若有立即潤飾。
5. **章末鉤子與知情閉環**：最後兩段是否留下明確懸念或情感餘韻？關鍵底牌（如 `Shiro` 太古霜龍幼裔保密默契、`Livia` 無聲拼圖暗線）是否於跨章維持連戲？

### Gate 3：CG — 正文定稿後一次到位製作與嵌回
1. 動工前全前綴掃描 `assets/`，嚴守 `R_ART_01` 日系比例階梯。
2. 每張 CG 必附對應服裝 `s_*`＋表情格位 `expr_*`＋鎖定地點圖 `loc_*`/`bg_*`＋相鄰連戲 CG。
3. 預覽核准後立即寫入正式 `assets/cg_*.webp` 並嵌回章節 JSON，嚴禁留於暫存夾。

### Gate 4：Sync & QA — 自動化六檢（全數歸零）
1. 執行 `python3 tools/sync_web.py` 或 `node tools/v14_qa_sync.mjs --sync`。
2. 零漂移檢查：`--check` 必須輸出 **`[OK] Zero drift!`**。
3. Linter v3 檢查：`canon_linter.py` / `v14_qa_sync.mjs` 必須 **`0 errors, 0 warnings`**（含方案 B 英文人名檢查、系統詞攔截、Vol.1–14 知情邊界、重複 `id`/`data-pid` 歸零）。
4. CG 覆蓋率與死連結檢查：全部 `data-asset` / `data-lightbox-asset` 100% 存在；新卷每章 `cg_*` ≥ 3。
5. 前端腳本檢查：`node --check sw.js` 與 `index.html` 內嵌 `<script>` 語法零錯誤。
6. SSOT 同步：`canon_bible.json`、`EVENT_PLANNING_MATRIX.md`、`location_sheets/README.md` 與 `roadmap_arcs` 100% 一致。

### Gate 5：Release — 結案登記與確認後推送
1. 於 `settings/CANON_AUDIT_TRACKER.md` 登記本卷 6 章 Canon + Narrative QA 結案狀態。
2. 清理 `_temp/` 草稿、執行 `node tools/recovery_point.mjs create --tag "VolX_Release" --note "Vol.X 結案封存"` 建立驗證還原點，確認零衝突標記與零憑證外洩後推送。
