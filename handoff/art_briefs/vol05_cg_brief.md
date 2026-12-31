# Vol.5《阿爾卡迪亞法塔與索爾維亞篇》Gate 3 劇情 CG 繪製指令書（18 張｜6 批）

> **狀態**：Vol.5 全 6 章正文（`v5_ch01.json`–`v5_ch06.json`，共 62,625 中文字）已通過 Gate 2.5 敘事品檢（`0 errors`、`0 info`），**正式解鎖 Gate 3 產圖**。  
> **執行對象**：Gemini App（**Neon** / Task 模式，已啟用 `ashen-assistant-workflow` Skill）  
> **工作分支**：一律對準 GitHub `raymondkortt-art/V_RPG` 的 **`staging` 分支**（嚴禁觸碰 `main`、嚴禁逐檔上傳覆蓋 Drive `current/`、嚴禁覆蓋既有 12 格金框 `expr_*.webp`）。  
> **產圖硬流程**：每批 3 張（1 章＝1 批）→ **先對照 `handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md` 列出 `[Wardrobe Cast]` 造型配置** → 先出 3 張預覽圖給使用者確認 OK → 獲核准後轉 `.webp` 寫入 `assets/` → 將對應章節 JSON 的 `<!-- CG_ANCHOR: ... -->` 替換為標準 `<figure class="cg-figure">` 標籤 → 執行同步與六檢並推送至 `staging`。

---

## 一、全卷共通美術紅線（每張必檢，違反即退件）

1. **畫風與比例（`R_ART_01`｜純日本商業動漫／輕小說賽璐珞硬鎖）**：**純日本商業動漫／輕小說賽璐珞精繪標準**（16:9 橫幅、銳利乾淨線稿、清晰賽璐珞明暗分界與日系輕小說／Galgame 彩頁通透光影；**嚴禁奇幻寫實、半寫實厚塗、歐美油畫或 3D 質感**），嚴守七大女主明確的身高與三圍階梯（`Elena` 161cm/H-97 豐滿肉感 > `Olivia` 170cm/F-92 / `Clarissa` 166cm/F-91 纖腰豐滿 > `Celestine` 167cm/E-89 修長端莊 > `Livia` 158cm/D-85 嬌小靈動），禁止千篇一律壓平曲線。
2. **`Athrun (Alex 助教)` 外觀鎖**：Vol.5 全程處於「Alex 助教」公開偽裝身分，**一律為炭黑中短分層短髮（中分微斜瀏海＋貼頰修長鬢角＋及領後髮尾）＋碧綠眼眸＋不戴眼鏡**；身著深炭灰《蒼穹灰燼外袍》（`assets/s_athrun.webp`，非 T0 全力戰外袍不破損，Ch.5 僅自左袖口內側滲血與淡藍冰霧）。
3. **`Clarissa Valens` 眼鏡開關鎖**：淡銀紫直長髮＋深海軍藍半盤髮緞帶＋紫羅蘭藍眸＋象牙白金線正教授長袍（`assets/s_clarissa.webp`）。**細銀框眼鏡僅於研究／核對算紙時配戴**——全卷 18 張中**僅 `cg_v5_ch1_midnight_chalk` 戴眼鏡**，其餘 17 張（含聽證台、實戰、星夜露台）皆**不戴眼鏡**。
4. **氣候與地貌鎖**：
   - **Ch.1–Ch.2（阿爾卡迪亞）**：秋末晴朗、象牙白大理石水上同心學城、鍍金星軌環與深藍鱗瓦圓頂（非哥德灰暗修道院）。
   - **Ch.3–Ch.6 前半（索爾維亞赤岩關＆斷層闊谷）**：**全年乾燥赤褐砂岩峽谷與紅土高原，嚴禁出現任何積雪、白雪或冰原！**
   - **Ch.6 後半（奧瑞利亞王宮書房）**：秋末夜燭私密書房；**`Olivia Zala` 身著深紅金邊書房長袍（`assets/s_olivia_study_robe.webp`），嚴禁配戴皇冠！**
5. **無文字畫面鐵律**：黑板公式、地形沙盤、羊皮紙地圖、蠟封密函、捲軸內僅繪製純幾何星軌圓、衰減波形、等高線與抽象花紋符號，**嚴禁出現可讀英文／中文字母或亂碼文字**。
6. **角色服裝與新配角外貌基準（無獨立立繪配角請嚴守下列描述）**：
   - `C48 Vesper`：約 32 歲男子，半面霧黑鐵具覆住上半張臉、灰黑長袍、護腕帶暗紫催化導管。
   - `C49 Aldous Meren`：54 歲瘦削陰鷙男子，梳理整齊灰白鬢髮、深藍鑲金評議員重袍、鷹勾鼻與雙層放大鏡片。
   - `C50 Marshal Roric Korr`：47 歲赤銅膚色硬漢統帥，平頭短鬚、左眉淺疤，披積滿赤褐砂塵的暗紅重鋼甲與粗呢披風。
   - `C51 Darian Falk`：34 歲瘦削精明副官，整潔深褐軍務副官制服，袖口備多色火漆與黃銅刻章。
   - `C52 Kaelith`：外貌約 25 歲魔族斥候，暗銀短髮、額側一對短而內彎的黑曜雙角、深灰焦痕戰旅斗篷、冷峻金紅眼眸。
   - `C06 Shiro`：28cm 雪白小貓偽裝態，淡定微垂淡藍圓眼，頸戴無鈴舌素雅雙層銀環《銀霧幻環》；常窩於 `Alex` 右側口袋或趴在石台旁。

---

## 二、6 批 18 張 CG 逐張規格表（對齊 `v5_ch01`–`v5_ch06` 內文錨點）

### Batch 1（`G-05-1`）：Vol.5 第 1 章（`data/chapters/vol05/v5_ch01.json`｜3 張）

| # | 目標檔名（`assets/*.webp`） | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :--- | :--- |
| 1 | `cg_v5_ch1_arcadia_canal.webp` | **象牙白水上學城抵達遠景**：秋末晴朗午後暖金陽光。中遠景同心圓象牙白大理石學城與三道懸浮鍍金星軌環高塔倒映於澄澈運河水面；前景白石碼頭／拱橋畔，蒼銀小隊五人（`Clarissa` 居前挺立、`Alex` 炭黑髮背微側望塔、`Celestine`／`Livia`／`Elena` 隨行）初抵學城。 | `settings/location_sheets/loc_v5_arcadia_spire.webp`、`assets/s_clarissa.webp`、`assets/s_athrun.webp`、`assets/s_celestine.webp`、`assets/s_livia.webp`、`assets/s_elena.webp` |
| 2 | `cg_v5_ch1_valen_bridge.webp` | **白石列柱橋理念交鋒**：斜陽灑落白石列柱橋。`Valen Ashbourne`（銀灰微捲短髮＋金絲單片眼鏡＋深紫紅白金長袍）優雅欠身遞出理論折頁、眼神自信克制；`Clarissa`（不戴眼鏡）冷豔對峙寸步不讓；後方數步 `Alex`（炭黑髮、無眼鏡）雙手抄袖平靜旁觀（`expr_clarissa` 冷峻、`expr_valen` 優雅矜持）。 | `settings/location_sheets/loc_v5_arcadia_spire.webp`、`assets/s_valen.webp`、`assets/s_clarissa.webp`、`assets/s_athrun.webp`、`assets/expr_clarissa.webp`、`assets/expr_athrun.webp` |
| 3 | `cg_v5_ch1_midnight_chalk.webp` | **深夜燭下核對衰減算紙（全卷唯一眼鏡特寫）**：客棧木桌暖黃油燈光影。`Clarissa` **配戴細銀框眼鏡**（可穿象牙白長袍或室內寬鬆毛衣 `s_clarissa_home_lab_sweater.webp`），俯身於攤滿純幾何衰減波形的草紙前神情專注；`Alex` 靠在桌側以炭筆輕點曲線缺口，兩人近距離肩並肩、氛圍靜謐知性。 | `assets/s_clarissa.webp`（或 `s_clarissa_home_lab_sweater.webp`）、`assets/s_athrun.webp`、`assets/expr_clarissa.webp`、`assets/expr_athrun.webp`、`assets/cond_clarissa.webp` |

### Batch 2（`G-05-2`）：Vol.5 第 2 章（`data/chapters/vol05/v5_ch02.json`｜3 張）

| # | 目標檔名（`assets/*.webp`） | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :--- | :--- |
| 4 | `cg_v5_ch2_three_lines.webp` | **證物台遞出三行修正算紙**：聽證廳側方證物交接桌近景。`Alex`（炭黑髮）神色從容遞過一張只畫有三行簡潔幾何修正符號的板岩草紙；`Clarissa`（不戴眼鏡）接過草紙瞬間紫羅蘭藍眸驟亮、唇角微揚，眼中迸發極致靈光與難以察覺的悸動特寫。 | `settings/location_sheets/loc_v5_sub_hearing_amphitheater.webp`、`assets/s_clarissa.webp`、`assets/s_athrun.webp`、`assets/expr_clarissa.webp`、`assets/expr_athrun.webp` |
| 5 | `cg_v5_ch2_hearing_clash.webp` | **圓形聽證大廳答辯反殺**：廣角仰拍挑高鍍金星軌玻璃穹頂與深藍絲絨半圓評議席。中央白石答辯台上，`Clarissa`（不戴眼鏡）手持白粉筆回眸直指滿座震驚的評議員與臉色鐵青的 `Aldous Meren`，身後巨型弧形板岩黑板繪滿璀璨純幾何星軌共振圓與雙條交錯衰減波形（零文字）。 | `settings/location_sheets/loc_v5_sub_hearing_amphitheater.webp`、`assets/s_clarissa.webp`、`assets/expr_clarissa.webp`、`assets/s_valen.webp` |
| 6 | `cg_v5_ch2_valen_concede.webp` | **Valen 摘鏡躬身認輸**：金色穹頂光柱灑落答辯席。`Valen Ashbourne` 緩緩摘下金絲單片眼鏡、右手撫胸朝 `Clarissa` 優雅而鄭重地躬身認輸，神情震服且保有貴族風度；四周評議員席一片譁然，`Aldous Meren` 在高席面色陰沉。 | `settings/location_sheets/loc_v5_sub_hearing_amphitheater.webp`、`assets/s_valen.webp`、`assets/s_clarissa.webp`、`assets/cond_valen.webp`、`assets/expr_clarissa.webp` |

### Batch 3（`G-05-3`）：Vol.5 第 3 章（`data/chapters/vol05/v5_ch03.json`｜3 張）

| # | 目標檔名（`assets/*.webp`） | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :--- | :--- |
| 7 | `cg_v5_ch3_solvia_gate.webp` | **乾燥赤岩關夕陽初抵（嚴禁雪景）**：橘紅夕陽染紅乾燥赤褐砂岩峽谷與雙層堡壘石拱門，滾燙熱風揚起微塵。蒼銀馬車停於塵土校場遮陽帳旁，`Alex` 與 `Celestine`／`Clarissa`／`Livia`／`Elena` 剛下馬車迎風仰望巍峨紅岩關城。 | `settings/location_sheets/loc_v5_solvia_frontier.webp`、`assets/s_athrun.webp`、`assets/s_celestine_travel.webp`、`assets/s_clarissa.webp`、`assets/s_livia.webp`、`assets/s_elena.webp` |
| 8 | `cg_v5_ch3_sandtable_brief.webp` | **指揮室赤岩沙盤推演**：赤褐砂岩主指揮室、高拱鐵柵窗斜射乾燥夕光。中央立體赤岩峽谷沙盤前，身披砂塵暗紅重甲的 `Marshal Roric Korr` 雙掌撐桌冷峻盯著沙盤；對面 `Alex` 持木指示棒平靜指向斷層谷中繼線，`Celestine` 與 `Clarissa` 立於兩側。 | `settings/location_sheets/loc_v5_sub_solvia_intel_room.webp`、`assets/s_athrun.webp`、`assets/s_celestine_travel.webp`、`assets/s_clarissa.webp`、`assets/expr_athrun.webp` |
| 9 | `cg_v5_ch3_wax_seals.webp` | **燭光情報暗房三色火漆佈局**：狹窄燭光情報暗房俯角中近景。橡木長桌攤著無字等高線地圖與紅、藍、綠三枚鮮明火漆封口密函，中央為精細黃銅三環密碼轉輪；`Alex` 單手盲撥轉輪齒環，身旁 `Livia` 撐頰微笑卻金琥珀眸微亮暗自留意他的手法。 | `settings/location_sheets/loc_v5_sub_solvia_intel_room.webp`、`assets/s_athrun.webp`、`assets/s_livia.webp`、`assets/expr_livia.webp`、`assets/expr_athrun.webp` |

### Batch 4（`G-05-4`）：Vol.5 第 4 章（`data/chapters/vol05/v5_ch04.json`｜3 張）

> **造型輪換提醒**：`#10–#11` 為夜間實戰與收網連戲（`Livia` 改穿邊境輕裝 `s_livia_forest_tunic.webp`，避免與日常基礎款重複）；`#12` 深夜暗房正文寫明 `Livia` 原本要去睡，**請改穿 `s_livia_safehouse_hoodie.webp`（輕便守夜帽衫）** 打造親密反差，`Alex` 依正文維持 `s_athrun.webp`（讓 `Shiro` 從深炭灰外袍右側口袋探爪）但放鬆領口與光影層次。

| # | 目標檔名（`assets/*.webp`） | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :--- | :--- |
| 10 | `cg_v5_ch4_ambush_rescue.webp` | **西岩脊舊哨道月夜搶救**：冷月照耀乾燥赤岩峭壁峽谷（零雪景）。前景 `Clarissa` 展開菱形淡紫羅蘭折光光壁彈飛暗紫毒弩箭；中景 `Alex`（外袍揚塵）捲起淡青無形風軌與 `Celestine`（深藍旅途斗篷翻飛）《霜羽長劍》寒白霜芒夾擊蒙面殺手；下方碎石地重傷的魔族密使 `Kaelith`（暗銀短髮＋短黑曜雙角＋焦痕斗篷）緊抱油布血書，由 `Elena`（乳白藍灰治癒披肩染紅塵）跪地施放柔和翠綠《翠脈共鳴》救治。 | `settings/location_sheets/loc_v5_solvia_frontier.webp`、`assets/s_athrun.webp`、`assets/s_celestine_travel.webp`、`assets/s_clarissa.webp`、`assets/s_elena.webp`、`assets/cond_athrun.webp`、`assets/s_equip_heroines_core.webp` |
| 11 | `cg_v5_ch4_intel_trap.webp` | **情報暗房對質抓內鬼**：暗房鐵門大開、火光劇烈搖曳。`Marshal Roric Korr` 怒拍紅藍綠三色火漆於長桌，`Celestine`（外斗篷微敞露內裡騎裝）以《霜羽長劍》寒白劍尖隔半寸點停驚恐失色的副官 `Darian Falk` 下顎防其咬毒；一旁 `Livia`（改穿邊境輕旅服 `s_livia_forest_tunic.webp`）拿著暗紫結晶包微笑亮證，負傷包紮好的 `Kaelith` 冷峻站於門側。 | `settings/location_sheets/loc_v5_sub_solvia_intel_room.webp`、`assets/s_celestine_travel.webp`、`assets/s_livia_forest_tunic.webp`、`assets/s_athrun.webp`、`assets/expr_celestine.webp`、`assets/expr_livia.webp` |
| 12 | `cg_v5_ch4_livia_ash.webp` | **懷疑階梯 1「共犯的沉默」焚紙名場面**：靜謐暗房暖橘燭火特寫。剛準備就寢的 `Livia`（**換穿輕便守夜帽衫 `s_livia_safehouse_hoodie.webp`**，展現卸防親密感）微微傾身跨過橡木桌，金琥珀眼眸帶著極為溫柔、狡黠且通透的笑意，纖手將一角燃起橘金火舌的暗碼草紙送進黃銅燭焰化作灰燼；對面 `Alex`（炭黑髮、深炭灰外袍領口放鬆，右側口袋探出 `Shiro` 半截小白爪）罕見卸下偽裝，祖母綠眼眸流露真切震動與柔軟暖意，兩人隔著火光無聲對視。 | `settings/location_sheets/loc_v5_sub_solvia_intel_room.webp`、`assets/s_livia_safehouse_hoodie.webp`、`assets/s_athrun.webp`、`assets/s_pet_shiro.webp`、`assets/expr_livia.webp`、`assets/expr_athrun.webp`、`assets/cond_livia.webp` |

### Batch 5（`G-05-5`）：Vol.5 第 5 章（`data/chapters/vol05/v5_ch05.json`｜3 張）

> **造型連戲與風化提醒**：本章 3 張為連續偵察崖血戰，嚴禁破壞連戲亂換裝；`Livia` 維持邊境輕旅裝 `s_livia_forest_tunic.webp`，並依「#13 戰前俯瞰潔淨 → #14 激戰揚塵與 `Celestine` 披風染血 → #15 戰後硝煙與 `Athrun` 左袖滲血冰霧（外袍完好）」三段漸進疊加 `cond_*.webp` 風化層次。

| # | 目標檔名（`assets/*.webp`） | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :--- | :--- |
| 13 | `cg_v5_ch5_five_gates_vista.webp` | **五門魔族長城破曉史詩全景**：嚴格對照 `loc_v5_sub_demon_gate_ridge.webp`。前景高聳乾燥赤岩偵察崖（零雪景），蒼銀小隊與 `Roric Korr`、`Kaelith` 震撼俯望背影；遠方寬闊斷層盆地橫貫長城級黑曜石防線（等距 5 座雙塔甕城巨門＋**6 座全部朝向外域焦土荒原張開的橘紅弧形結界尖塔**），外緣焦土翻湧漫天紫黑深淵魔獸潮。 | `settings/location_sheets/loc_v5_sub_demon_gate_ridge.webp`、`assets/s_athrun.webp`、`assets/s_clarissa.webp`、`assets/s_celestine_travel.webp`、`assets/s_elena.webp`、`assets/s_livia_forest_tunic.webp` |
| 14 | `cg_v5_ch5_ridge_battle.webp` | **偵察崖高壓合擊血戰**：乾燥紅岩崖壁揚起滾滾煙塵。兩丈高暗紫晶甲巨獸「蝕甲裂岩獸」張口凝聚紫黑逆相核心；`Celestine` 左肩披風染血仍舉《霜羽長劍》撐起碎裂寒白冰盾寸步不退，`Clarissa`（長袍獵獵翻飛、不戴眼鏡）撕開《星軌折疊儀》璀璨紫銀光鏡漏斗，中央 `Alex` 逆風躍入壓縮淡青風軌持啞光影色短刃直切核心。 | `settings/location_sheets/loc_v5_sub_demon_gate_ridge.webp`、`assets/s_athrun.webp`、`assets/s_celestine_travel.webp`、`assets/s_clarissa.webp`、`assets/cond_celestine.webp`、`assets/cond_athrun.webp`、`assets/s_equip_heroines_core.webp` |
| 15 | `cg_v5_ch5_crimson_resonance.webp` | **逆相寒痛滲血代價特寫**：大戰斬核後硝煙微散。`Athrun` 單膝觸地穩住身形，額角沁冷汗、深炭灰外袍**保持完好無撕裂**，僅自左袖口內側滲出殷紅血珠與刺骨淡藍冰霧滴落赤紅砂岩；`Elena` 心急跪身雙掌綻放翡翠《翠脈共鳴》覆腕急救，`Livia`（`s_livia_forest_tunic.webp` 沾塵）握《緋影雙匕》緊護身前警惕回望，遠處谷底四號警報尖塔騰起濃煙。 | `settings/location_sheets/loc_v5_sub_demon_gate_ridge.webp`、`assets/s_athrun.webp`、`assets/s_elena.webp`、`assets/s_livia_forest_tunic.webp`、`assets/cond_athrun.webp`、`assets/cond_elena.webp`、`assets/expr_elena.webp`、`assets/expr_livia.webp` |

### Batch 6（`G-05-6`）：Vol.5 第 6 章（`data/chapters/vol05/v5_ch06.json`｜3 張）

> **造型輪換提醒**：`#16` 白晝暗房建交改讓 `Clarissa` 穿俐落知性的 **`s_clarissa_academy_blouse.webp`**（無眼鏡）拉出戰後外交清新感；`#17` 星夜露台依正文維持披著象牙白金線長袍（微敞鬆弛、無眼鏡）與 `Alex` 捲起深炭灰左袖半寸上藥的特寫層次；`#18` 切至王宮夜書房換上深紅滾金邊書房長袍 `s_olivia_study_robe.webp`（**嚴禁戴皇冠**）＋`s_theo.webp`。

| # | 目標檔名（`assets/*.webp`） | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :--- | :--- |
| 16 | `cg_v5_ch6_kaleith_pact.webp` | **赤岩暗房重建百年信物**：明亮燭光情報暗房。長桌中央拼合完整的百年雙金屬古徽旁，`Marshal Roric Korr` 鄭重將新鑄赤鐵黑曜聯絡牌交到 `Kaelith`（暗銀短髮＋黑曜雙角＋包紮妥當的焦痕斗篷）雙掌之中；一旁 `Clarissa`（**改穿知性絲質領結襯衫＋深藍窄裙 `s_clarissa_academy_blouse.webp`**、不戴眼鏡）手持純幾何校正捲軸、`Alex`（`s_athrun.webp` 乾淨整潔態）靜立見證，氣氛肅穆熱血。 | `settings/location_sheets/loc_v5_sub_solvia_intel_room.webp`、`assets/s_athrun.webp`、`assets/s_clarissa_academy_blouse.webp`、`assets/expr_clarissa.webp` |
| 17 | `cg_v5_ch6_starry_balcony.webp` | **赤岩星夜露台心動定格**：澄澈無雲的乾燥高原滿天繁星與暖黃壁燈。赤褐砂岩露台石台邊，`Clarissa`（不戴眼鏡、卸下白天緊繃只隨性披著象牙白金線長袍、銀紫長直髮隨夜風輕揚）近距離低垂長睫替 `Alex`（**微捲起深炭灰左袖半寸**）細心紮好嶄新潔白亞麻繃帶，抬眸對視瞬間臉頰泛起極淡薄紅、紫羅蘭藍眸罕見柔和動人；石台上白瓷藥膏罐與茶杯旁窩著吃蜂蜜酥的小白貓 `Shiro`。 | `settings/location_sheets/loc_v5_solvia_frontier.webp`、`assets/s_clarissa.webp`、`assets/s_athrun.webp`、`assets/s_pet_shiro.webp`、`assets/expr_clarissa.webp`、`assets/expr_athrun.webp`、`assets/cond_clarissa.webp` |
| 18 | `cg_v5_ch6_olivia_summons.webp` | **王宮幕間・Olivia 親壓紅蠟傳票（嚴禁皇冠！）**：奧瑞利亞王宮深夜私密書房，暖橘燭光與緋紅絨簾。`Olivia Zala` 身著深紅滾金邊書房長袍（`s_olivia_study_robe.webp`）、深藍長髮僅以素雅銀簪鬆挽、**絕不戴皇冠**，冷冽碧綠眸子帶著危險又促狹的傾城微笑，親手將第一公主私印壓下融化的猩紅火漆，旁側放著折有「雙結折痕」的無字素箋；後方書案側立著戴金絲八角眼鏡、手捧帳冊微笑的么弟 `Theo Zala`。 | `assets/s_olivia_study_robe.webp`、`assets/s_theo.webp`、`assets/expr_olivia.webp`、`assets/cond_olivia.webp`、`assets/cond_theo.webp` |

---

## 三、定稿嵌回 JSON 的標準 `<figure>` 範本（Gemini App 執行用）

當該批 3 張預覽圖獲使用者確認 OK 並轉存 `assets/<cg_key>.webp` 後，將對應章節 JSON 內的 `<!-- CG_ANCHOR: <cg_key> | <caption_text> -->` **整行替換**為以下格式（保持 JSON 字串內雙引號轉義 `\"`）：

```html
<figure class="cg-figure" data-lightbox-asset="<cg_key>"><img alt="彩頁CG · <caption_text>" data-asset="<cg_key>" loading="lazy" src="assets/<cg_key>.webp"/><figcaption class="cg-caption"><span>彩頁CG · <caption_text></span><span>點擊全螢幕放大</span></figcaption></figure>
```

嵌回後於 `staging` 執行同步腳本並檢查：
- `python3 tools/sync_web.py --sync && python3 tools/sync_web.py --check`（或 Node：`node tools/v14_qa_sync.mjs --sync` + `--check --lint`）
- 確認該章 `cg-density` warning 消失且全倉 `Zero drift / 0 errors`，再單次 commit 推送至 `staging`。
