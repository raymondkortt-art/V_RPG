# 《灰燼助教》CG 服裝輪換與造型設計指南（v1.0｜Antigravity × Gemini App 共用）

> **設立目的**：專案 `assets/` 內已建置 **139 張 `s_*.webp` 立繪資產**（含 51 套定案私服與居家服），但過往 CG 容易慣性全部沿用基礎版 `s_<name>.webp`，導致跨場、跨時段與跨卷視覺過於單調。本指南自 **Vol.5 剩餘批次（`G-05-4`～`G-05-6`）與 Vol.6 起**強制啟用，供 **Antigravity（規劃／寫稿）** 與 **Gemini App Neon（CG 設計／繪製）** 雙向對齊。
> **檔案定位**：`handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md`（單一服裝規劃指引，所有文件名均已核對實倉 `data/manifest.json`，零幻覺檔名）。

---

## 一、五大核心服裝設計原則（解決「每張 CG 都穿同一套」）

1. **場合驅動選衣（Occasion-First，禁用無腦預設基礎版）**
   - 規劃或繪製任何 CG 前，必須依 **「劇情場合 × 季節氣候 × 時段（日／夜）× 室內／室外 × 社交層級」** 從下方實倉衣櫃矩陣挑選最合適的 `s_*.webp`，不可一概預設 `s_athrun.webp`、`s_livia.webp`、`s_clarissa.webp`。
2. **單章視覺輪換配額（Anti-Uniform Fatigue Rule）**
   - **跨時段／跨場合章節**：每章 3–4 張 CG 應至少呈現 **2 種以上不同服裝或明顯造型層次**（例如：日間公務／旅裝 → 午後城鎮私服 → 夜間居家／暗巷便裝／宴會禮服）。
   - **連續實戰／同場連戲章節**（如 Vol.5 Ch.5 連場血戰）：禁止為了換裝而破壞時間連戲；改透過**「造型微調＋`cond_*.webp` 風化狀態」**（脫披風、挽袖、染塵、滲血、風吹亂髮）區隔鏡頭張力。
3. **正文與 CG 雙向對齊（Prose ↔ CG Sync）**
   - **已定稿章節（如 Vol.5）**：優先遵守正文已明確寫死的服裝描寫（例如「深炭灰外袍」、「象牙白金線長袍」）；凡正文**未寫死衣著**的段落（如深夜準備就寢的 `Livia`、赤岩邊境偵察、白晝非正式談話），優先切換為對應的私服／旅服／守夜服。
   - **新開卷章節（Vol.6+ 起強制）**：在 **Gate 0 細綱** 階段即於每張預定 CG 標註角色衣櫃碼，並在 **Gate 2 撰寫正文** 時自然寫出換裝過場（如「回別館換下騎士裝，換上秋日開衫與貝雷帽」），讓文字與插畫 100% 同步。
4. **同場配角與群像「色系與輪廓錯位」**
   - 避免同畫面 3 位以上角色全穿同色深袍或同款制服；透過「深色外衣 × 淺色針織／洋裝」、「修身西裝 × 飄逸長裙／斗篷」拉開主焦點與角色辨識度。
5. **Canon 不可破紅線（為變化換裝時絕不可踩雷）**
   - **`Athrun / Alex`**：公開場合一律**炭黑中短分層髮、不戴眼鏡**；天然深藍髮僅限只有 `Olivia` / `Theo` / `Leonhart` 的絕對私密內室或 `s_athrun_crimson`；非 T0 全力戰《蒼穹灰燼外袍》不撕裂破損。
   - **`Clarissa`**：**細銀框眼鏡僅於研究／看圖紙／書房驗算時配戴**（如 `s_clarissa_home_lab_sweater.webp` 或書桌研究特寫）；其餘外出私服、聽證、宴會、實戰一律**不戴眼鏡**。
   - **`Olivia`**：**皇冠僅於正式王室國宴／朝政正場配戴**（`s_olivia.webp` / `s_olivia_banquet.webp`）；微服風衣、書房長袍、花園便裝、冬裝大衣與全部居家服**嚴禁戴皇冠**。
   - **唯一畫風硬鎖（純日本商業動漫／輕小說高階賽璐珞＋四級完稿標準）**：全系列所有 CG、立繪與設定圖一律採**純日本商業動漫／輕小說賽璐珞畫風**（銳利乾淨線稿、清晰賽璐珞明暗分界、高通透日系眼眸與膚色；**嚴禁奇幻寫實、半寫實厚塗、歐美油畫或 3D 質感**），並依用途強制分級套用光影與鏡頭張力：
     - **Tier S（季／單卷封面）**：對標 Cygames《公主連結☆Re:Dive》與一線人氣輕小說（《Re:Zero》《我想成為影之強者！》《精靈幻想記》）高預算劇場版 Key Visual——廣角縱深構圖、環境逆光輪廓光（Rim Light）、前景光塵／雨雪景深與精緻金屬絲綢高光。
     - **Tier A（高潮戰鬥／反殺／核爆 CG）**：動態鏡頭張力＋環境光自然融於角色髮絲與衣領邊緣（杜絕立繪硬貼背景的平光貼圖感）＋清透粒子特效。
     - **Tier B（日常／文戲／甜品街／茶室 CG）**：Cygames 劇情 CG 級清透柔光、自然窗光／日光景深與細膩微表情，避免過度史詩特效造成疲勞。
     - **Tier C（`s_*`／`expr_*`／`cond_*`／`loc_*` 設定表）**：維持乾淨均勻平光基準，確保色票與結構零偏差。
   - **`R_ART_01` 身材與比例階梯**：切換私服、居家服、禮服時，必須忠實維持日系輕小說／Galgame 鮮明曲線差（`Elena H-97 > Luna G-92 > Olivia F-92 / Clarissa F-91 > Celestine E-89 > Sylphia D-86 / Livia D-85`），不可因換寬鬆私服而壓平體型辨識度。
   - **氣候硬鎖**：索爾維亞乾燥赤岩＝**零雪景**；Vol.6 王都秋初＝**零雪景**（秋裝／私服為主）；Vol.7 秋末慶典＝**盛裝晚宴＋秋私服**；Vol.8–Vol.9 初冬飄雪＝**全面換上 `*_winter` / `*_cloak` 冬裝**。

---

## 二、實倉衣櫃速查矩陣（100% 核對 `assets/` 現有 `.webp` 檔）

> 以下檔名均位於 `assets/<檔名>.webp`，Gemini App 產圖時請直接附對應立繪檔＋`expr_*.webp`＋必要之 `cond_*.webp`。

| 角色 | 公務／學院／作戰 | 旅途／外勤／偵察 | 城鎮逛街／約會／商談 | 盛裝晚宴／外交 | 初冬／雪夜 | 居家／守夜／私室 | 造型紅線備忘 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`Athrun` / `Alex`** | `s_athrun`（助教外袍）<br>`s_athrun_crimson`（本色全力戰） | `s_athrun_elven_linen`（亞麻輕旅裝）<br>`s_athrun`（邊境作戰） | `s_athrun_smart_cardigan`（午後開衫）<br>`s_athrun_smart_blazer`（商談／酒館／家宴） | `s_athrun_banquet`（晚宴禮服） | `s_athrun_winter`（毛領大衣） | `s_athrun_home_linen_long`（夜談長袖）<br>`s_athrun_home_short_tee`（暖夜短袖）<br>`s_athrun_home_noble_robe`（貴族晨袍）<br>`s_athrun_indoor`（室內簡裝） | 公開場皆炭黑髮無眼鏡；左腕寒傷以長袖／繃帶自然呈現 |
| **`Livia`** | `s_livia`（日常斥候裝）<br>`s_livia_fox`（四尾解放） | `s_livia_forest_tunic`（林間／邊境旅服）<br>`s_livia_street_hoodie`（下城暗巷偵察） | `s_livia_autumn_beret`（秋日貝雷帽約會）<br>`s_livia_cafe_dress`（茶屋洋裝）<br>`s_livia_port_sailor`（商港觀光偽裝） | *(Vol.7 前待補入倉 `s_livia_banquet`；暫可用 `s_livia_cafe_dress` 替代半正式)* | `s_livia_winter`（冬裝）<br>`s_livia_cloak`（雪夜斗篷） | `s_livia_safehouse_hoodie`（安全屋帽衫守夜）<br>`s_livia_safehouse_sweater`（暖毛衣居家）<br>`s_livia_home_babydoll`（暖夜睡裙） | 左側暗紅緞帶《隱狐緋結》常駐；158cm/D 嬌小極細腰 |
| **`Elena`** | `s_elena`（治癒披肩裝） | `s_elena_elven_blouse`（輕盈旅裝）<br>`s_elena_clinic_apron`（義診／醫療棚圍裙） | `s_elena_town_sundress`（城鎮午後洋裝）<br>`s_elena_casual`（針織開衫碎花裙） | `s_elena_banquet`（露肩長禮服） | `s_elena_winter`（冬裝） | `s_elena_home_nightgown`（長款睡袍）<br>`s_elena_home_cami`（暖夜細肩帶）<br>`s_elena_home_babydoll`（輕紗睡裙） | 淺藍髮帶＋藍銀胸針常駐；161cm/H-97 溫潤豐滿反差 |
| **`Celestine`** | `s_celestine`（白藍騎士裝）<br>`s_celestine_uniform`（首席校服）<br>`s_celestine_practice`（劍術訓練服） | `s_celestine_travel`（深藍旅途斗篷）<br>`s_celestine_riding_casual`（貴族騎裝便服）<br>`s_celestine_elven_cape`（短斗篷旅服） | `s_celestine_casual_town`（城鎮便服）<br>`s_celestine_date`（約會洋裝） | `s_celestine_diplomatic`（外交／公爵家宴）<br>`s_celestine_banquet`（寶藍露肩晚禮服） | `s_celestine_winter_coat`（冬裝大衣） | `s_celestine_home_sweater`（毛衣居家）<br>`s_celestine_home_robe`（貴族晨袍）<br>`s_celestine_home_morning_silk`（晨間絲裙）<br>`s_celestine_home_cami` / `s_celestine_home_chemise` | 左側紅寶石銀翼髮夾常駐；167cm/E-89 修長腿線 |
| **`Sylphia`** | `s_silvia`（銀葉遊俠護衛裝） | `s_silvia_ranger_trench`（巡林長風衣）<br>`s_silvia_sanctuary_tunic`（聖域輕衫） | `s_silvia_town_blouse`（知性襯衫）<br>`s_silvia_casual_town`（城鎮便裝） | `s_silvia_ceremony`（精靈王庭禮服）<br>`s_silvia_banquet`（王都晚宴禮服） | `s_silvia_winter`（冬裝） | `s_silvia_home_silk_robe`（絲綢晨袍）<br>`s_silvia_home_oversized_tee`（寬鬆居家 T）<br>`s_silvia_home_cami` / `s_silvia_home_babydoll` | 左側翠綠細編髮、無呆毛、藍寶石墜飾；172cm/D-86 高挑冷豔 |
| **`Clarissa`** | `s_clarissa`（象牙白金線正教授長袍） | `s_clarissa_elven_dress`（亞麻中長洋裝）<br>`s_clarissa_town_trench`（短風衣外勤） | `s_clarissa_academy_blouse`（絲質領結襯衫＋窄裙）<br>`s_clarissa_town_trench`（書店／上城）<br>`s_clarissa_casual`（日常私服） | `s_clarissa_banquet`（銀紫深藍晚禮服） | `s_clarissa_winter`（冬裝） | `s_clarissa_home_lab_sweater`（**唯一戴細銀框眼鏡**書房毛衣）<br>`s_clarissa_home_noble_robe`（侯爵府晨袍）<br>`s_clarissa_home_cami`（暖夜居家） | 除書房／驗算外**嚴禁戴眼鏡**；166cm/F-91 纖腰豐滿 |
| **`Olivia`** | `s_olivia`（紅金攝政禮袍・正式場合） | `s_olivia_incognito_coat`（微服風衣・無皇冠） | `s_olivia_garden_dress`（離宮花園茶會・無皇冠）<br>`s_olivia_private`（私下茶敘便裝・無皇冠） | `s_olivia_banquet`（國宴正場・**僅此類可戴小皇冠**） | `s_olivia_winter_cloak`（酒紅冬裝大衣・無皇冠） | `s_olivia_study_robe`（書房長袍・無皇冠）<br>`s_olivia_home_queen_robe`（絲絨睡袍・無皇冠）<br>`s_olivia_home_silk_cami`（絲綢睡裙・無皇冠） | **皇冠開關鐵律**：除國宴／朝堂正場外一律零皇冠；170cm/F-92 |
| **`Luna`** | `s_luna`（白毛邊斗篷日常裝） | `s_luna_elven_travel`（輕盈旅裝洋裝） | `s_luna_date_cardigan`（約會開衫＋高腰裙）<br>`s_luna_library_dress`（圖書館背心裙）<br>`s_luna_casual`（休閒便裝） | `s_luna_banquet`（晚宴禮服） | `s_luna_winter`（冬裝） | `s_luna_home_knit_cardigan`（針織居家）<br>`s_luna_home_short_pajama`（短袖兩件睡衣） | 155cm/G-92 嬌小反差（脫斗篷時最明顯）；粉筆木護符常駐 |
| **`Shin` / `Alistair`** | `s_shin`（實戰科制服）<br>`s_alistair`（皇子深紅禮服） | — | `s_shin_casual`（休假便服） | `s_shin_banquet`（晚宴禮服）<br>`s_alistair_banquet`（攝政盛裝禮服） | `s_shin_winter`（北境冬裝） | — | `Shin` 維持深褐短髮＋琥珀眸；`Alistair` 維持貴族背頭＋單縷額髮 |

*(註：夏季／海濱專用之 `*_swimsuit` 與 `*_swimsuit_cover` 全數留待 Season 2 商邦／海濱篇再啟用，Season 1 嚴禁無故亂入。)*

---

## 三、造型微調技巧（同套服裝連戲時如何避免視覺審美疲勞）

當相鄰 2 張 CG 因時間連貫必須穿同一套服裝（例如連場戰役或同晚密談），Gemini App 應在 Prompt 中主動加入 **1–2 項合理造型變化**：

1. **層次穿脫（Layering）**：
   - 進入室內後將斗篷／風衣／外袍搭在椅背或肩上（如 `Celestine` 卸下外斗篷露出內襯騎裝、`Olivia` 室內將大衣搭於臂彎）。
   - 非正式工作／包紮時微捲袖口（如 `Alex` 捲起左袖半寸上藥、`Clarissa` 鬆解領結或披散外袍）。
2. **配件與道具焦點（Props & Gear）**：
   - 明確結合當場核心道具：`《霜羽長劍》`、`《星軌折疊儀》`、`《隔音結界懷錶》`、`《折影細劍・雙虛》`、紅藍綠三色火漆、黃銅密碼轉輪、草藥罐與繃帶、帳冊、茶杯，以及 `Shiro` 在口袋／肩頭／石台上的動態位置。
3. **氣候與狀態風化（Condition Overlays）**：
   - 必附對應角色的 `assets/cond_<name>.webp`，依場景呈現乾燥赤岩微塵、冷汗與喘息、繃帶與左袖滲血冰霧、雨濕髮絲、雪花沾肩或微醺紅暈，切忌所有角色永遠像剛熨好的靜態立繪貼圖。

---

## 四、Gemini App 產圖前強制「5 秒衣櫃聲明」（Pre-Flight Wardrobe Check）

自本指南發布起，Gemini App（Neon）每次在產出任何一批 CG 預覽圖**之前**（或連同預覽圖一起回報時），必須先列出精簡的 **`[Wardrobe Cast]`** 核對表，確保不重演全員套基礎版立繪：

```text
[Wardrobe Cast — 本批 3 張 CG 造型配置]
1. <cg_key_1>（場景／時段／氣候｜完稿分級：Tier A 高潮 / Tier B 日常）：
   - 角色A：<s_asset_name>（微調：例如無外套／捲袖／搭 cond_*）
   - 角色B：<s_asset_name>（微調：...）
   - 光影與鏡頭：例如低仰角廣角＋夕陽逆光 Rim Light＋前景光塵（杜絕平光貼圖感）
   - 紅線自檢：純日本商業動漫／輕小說高階賽璐珞（零寫實／厚塗／3D） / 無文字 / R_ART_01 比例 / 眼鏡與皇冠開關無誤
```

- **退件自檢門檻**：若同批 3 張 CG 涵蓋不同時段或場所（如「白天旅途 → 晚間私下會談」），卻全部使用同一組基礎版 `s_*` 且無合理劇情說明，Gemini App 應主動先換配對應的私服／旅服／居家服再出圖。

---

## 五、Season 1 剩餘各卷衣櫃輪換總控（Vol.5 尾段～Vol.9）

| 卷別 | 季節與主氛圍 | 主力輪換衣櫃組合（打破單一制服感） |
| :---: | :--- | :--- |
| **Vol.5 尾段（Ch.4–6）** | 仲秋乾燥赤岩（零雪景）→ 王宮夜書房 | 邊境偵察／暗房：`s_livia_forest_tunic`、`s_celestine_travel`；深夜「原本要睡」的 `Livia` 焚紙名場面改穿 **`s_livia_safehouse_hoodie`** 製造強烈反差；Ch.6 白日簽約 `Clarissa` 可換 **`s_clarissa_academy_blouse`**（無眼鏡），星夜露台依正文維持披長袍微調鬆弛感；王宮幕間嚴守 `s_olivia_study_robe`（無皇冠）＋`s_theo`。 |
| **Vol.6（王都・起）** | 秋意漸深（零雪景）｜日常 ~45% | **私服大爆發卷**：入城用旅服／學院裝 → 商會密談與家宴用 `s_athrun_smart_blazer`＋`s_celestine_diplomatic` → 甜品街與紅燭酒館全員換秋日私服（`s_athrun_smart_cardigan`、`s_livia_autumn_beret`、`s_elena_town_sundress`、`s_celestine_casual_town`、`s_clarissa_town_trench`）→ 下城暗巷換 `s_livia_street_hoodie` → `Olivia` 全卷輪換 `s_olivia_incognito_coat`／`s_olivia_private`／`s_olivia_study_robe`（**零皇冠**）。 |
| **Vol.7（王都・承）** | 深秋慶典｜假面夜宴 | 前半試裝與圖書館用便服／襯衫（`s_clarissa_academy_blouse`、`s_celestine_date`、`s_luna_date_cardigan`＋`s_shin_casual`）；Ch.3–4 慶典夜宴全員盛裝 `s_*_banquet`（**`Olivia` 僅國宴正場戴小皇冠**；`Alex` 保持炭黑偽裝髮配 `s_athrun_banquet`）；Vol.7 開工前須確認 `s_livia_banquet` 已入倉。 |
| **Vol.8（王都・轉）** | 初冬飄雪｜安全屋＋破門 | 室外全面換冬裝（`s_athrun_winter`、`s_celestine_winter_coat`、`s_clarissa_winter`、`s_elena_winter`、`s_livia_winter`／`s_livia_cloak`、`s_olivia_winter_cloak`）；下城義診 `Elena` 穿 `s_elena_clinic_apron`（或外披冬斗篷）；安全屋合宿全面啟用居家毛衣（`s_livia_safehouse_sweater`、`s_celestine_home_sweater`、`s_athrun_home_linen_long`）。 |
| **Vol.9（王都・合）** | 初冬封雪｜死戰→戰後療癒 | Ch.1–4 冬裝＋全面疊加 `cond_*.webp` 戰損雪霧、`Livia` 解放 `s_livia_fox`；Ch.5–6 劫後病房與王宮私室全面換回溫暖居家／私服（`s_athrun_home_noble_robe`、`s_olivia_private`／`s_olivia_home_queen_robe` 零皇冠、`s_elena_home_nightgown`、`s_celestine_home_robe`），視覺上徹底拉出「寒冬血戰 → 暖爐餘韻」的情緒對比。 |
