# Vol.6《王都危城政變篇・起（入局與暗棋）》Gate 3 劇情 CG 繪製指令書（18 張｜6 批）

> **狀態**：Vol.6 全 6 章正文（`v6_ch01.json`–`v6_ch06.json`，共 **87,793 純中文字**）已通過 **Gate 2.5 多角色深度交叉評審＋`prose_audit --vol 6 --strict` 6/6 評級 S `[CLEAN]`（0 RED / 0 YEL）**，**正式解鎖 Gate 3 產圖！**
> **執行對象**：Gemini App（**Neon** / Task 模式，已啟用 `ashen-assistant-workflow` Skill）
> **工作分支**：一律對準 GitHub `raymondkortt-art/V_RPG` 的 **`staging` 分支**（嚴禁觸碰 `main`、嚴禁逐檔上傳覆蓋 Drive `current/`、嚴禁覆蓋既有 12 格金框 `expr_*.webp`）。
> **產圖硬流程**：分 6 批（每批 3 張＝1 章）→ **先對照 `handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md` 列出 `[Wardrobe Cast]` 核對表** → 先輸出 3 張預覽圖獲使用者確認 OK → 轉 `.webp` 寫入 `assets/` → 將對應 `data/chapters/vol06/v6_ch0X.json` 內已預埋之 `<!-- CG_ANCHOR: ... -->` 整行替換為標準 `<figure class="cg-figure">` 標籤 → 執行同步與六檢，單次 commit 推送 `staging`。

---

## 一、全卷共通美術紅線（每張必檢，違反即退件）

1. **唯一畫風硬鎖（純日本商業動漫／輕小說高階賽璐珞＋四級完稿標準）**：
   - 16:9 橫幅，**銳利乾淨的純日系商業動漫線稿、清晰賽璐珞明暗分界、高通透寶石感眼眸與日系輕小說彩頁膚色**；**嚴禁奇幻寫實（Fantasy Realism）、半寫實厚塗、歐美油畫風或 3D 渲染質感**。
   - **Tier A 高潮名場面（`#13`、`#14`、`#15`、`#17`、`#18`）**：對標 Cygames《公主連結☆Re:Dive》／一線輕小說（《Re:Zero》《我想成為影之強者！》《精靈幻想記》）85–90% Key Visual 規格——動態斜角或史詩仰俯鏡頭、環境光影與逆光輪廓光（Rim Light）自然包覆髮絲與衣領（杜絕立繪硬貼背景的平光貼圖感）、清透魔力／霧氣／秋葉粒子景深。
   - **Tier B 清透劇情／日常／權謀 CG（`#1`–`#12`、`#16`）**：Cygames 劇情 CG 級清透柔光、自然秋日日光／暖黃油燈／窗光景深與細膩微表情，切忌過度史詩特效造成疲勞。
2. **`R_ART_01` 日系動漫身材與比例階梯**：
   - 嚴守鮮明身高與腰臀曲線反差：`Elena`（161cm / H-97 溫潤豐滿）> `Olivia`（170cm / F-92） / `Clarissa`（166cm / F-91 纖腰豐滿）> `Celestine`（167cm / E-89 修長腿線）> `Livia`（158cm / D-85 嬌小極細腰）。切換秋日私服、茶屋洋裝或騎裝便服時皆不可壓平體型辨識度。
3. **Vol.6 角色外觀、眼鏡與皇冠開關硬鎖**：
   - **`Alex (Athrun)`**：全卷 18 張皆保持公開偽裝態——**炭黑中短分層短髮（中分微斜瀏海＋貼頰修長鬢角＋及領後髮尾）＋碧綠（祖母綠）眼眸＋不戴眼鏡**；非 T0 戰鬥《蒼穹灰燼外袍》完好無破損（`#14`、`#15` 僅染夜霧微塵與左袖口內側微滲寒氣）。
   - **`Olivia Zala` 皇冠硬鎖**：**全卷 18 張嚴禁配戴任何皇冠或王冠頭飾！**（`#7` 穿 `s_olivia_incognito_coat.webp`、`#8`/`#9` 穿 `s_olivia_private.webp`、`#17` 穿 `s_olivia_study_robe.webp` 素銀簪鬆挽深藍長髮）。
   - **`Clarissa Valens` 眼鏡硬鎖**：**本卷 18 張 CG 全數不戴眼鏡**（入城、甜品街與家宴皆屬外出與社交場合，書庫驗算不入本卷 18 張鏡頭）。
   - **`Livia`**：蜜棕微捲短髮＋金琥珀眸＋**左側暗紅緞帶《隱狐緋結》常駐（不露狐耳）**。
   - **`Elena`**：軟捲玫瑰栗色長髮＋淡藍紫眸＋淺藍髮帶＋胸前**藍銀雲紋胸針**常駐。
   - **`Celestine`**：鉑金長髮＋湛藍眼眸＋左側**紅寶石銀翼髮夾**常駐。
   - **`Shiro`**：28cm 雪白小貓偽裝態、淡藍圓眼、頸戴素雅無鈴舌銀環《銀霧幻環》；常窩於 `Alex` 右側口袋或桌角（嚴禁暴露霜龍真身）。
   - **已定版群像配角基準**（必附對應設定表）：
     - `settings/character_sheets/s_v6_capital_core_cast.webp`：`C18 Arch-Pontiff Valerius`、`C26 Count Aldric Dorn`、`C46 Magnus Veyron`、`C47 Beatrice Vermeer`。
     - `settings/character_sheets/s_v6_capital_allies_sheet.webp`：`C41 Old Sergeant Bram`、`C14 Gareth Ironshield`、`C34 Lord Harlan Mercer`、`C35 Lady Isolde Rowan`。
     - `settings/pet_sheets/s_world_familiars_sheet.webp`：結晶史萊姆、暗影雪貂、夜眸灰梟（僅作背景／道具點綴，絕不搶 `Shiro` 焦點）。
4. **氣候與無文字紅線**：
   - **全卷深秋晴涼多風、絕對零降雪**（初雪留待 Vol.8 才降臨；王都為暖灰石灰岩哥德建築、秋日暖陽、落葉與河霧）。
   - 傳票、匯票、帳簿、王都地圖與攝政詔書皆僅繪製純幾何星紋、等高線與抽象紋章，**畫面嚴禁出現任何可讀中文／英文字母、數字或亂碼浮水印**。

---

## 二、6 批 18 張 CG 逐張規格表（100% 對齊 `v6_ch01`–`v6_ch06` 正文與 `CG_ANCHOR`）

### Batch 1（`G-06-CG1`）：Vol.6 第 1 章（`data/chapters/vol06/v6_ch01.json`｜3 張）

| # | 目標檔名（`assets/*.webp`） | 完稿分級 | `[Wardrobe Cast]` 實倉衣櫃與微調 | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :---: | :--- | :--- | :--- |
| **1** | `cg_v6_ch1_capital_arrival.webp` | **Tier B+** | - `Alex`：`s_athrun.webp`（深炭灰外袍、炭黑髮碧綠眸、口袋微露 `Shiro` 耳尖）<br>- `Celestine`：`s_celestine_travel.webp`（深藍旅途斗篷）<br>- `Clarissa`：`s_clarissa_town_trench.webp`（**不戴眼鏡**）<br>- `Livia`：`s_livia_forest_tunic.webp`<br>- `Elena`：`s_elena_elven_blouse.webp` | **南西爾維亞門初入王都全景**：秋初澄澈藍天與乾燥金陽，宏偉的奧瑞利亞南西爾維亞門灰岩巨拱與鐵柵門剛開啟。前景 `Celestine` 昂首出示蓋有猩紅火漆的王室特召令，身側蒼銀小隊五人迎著秋風踏入巨城；中遠景展開直徑 4.5 km 氣勢恢宏的王都階梯天際線，高地中央王宮與**正東翼高聳象牙白塔**遙遙壓迫。 | `settings/location_sheets/loc_v6_royal_capital_overview.webp`、`assets/s_athrun.webp`、`assets/s_celestine_travel.webp`、`assets/s_clarissa_town_trench.webp`、`assets/s_livia_forest_tunic.webp`、`assets/s_elena_elven_blouse.webp`、`assets/s_pet_shiro.webp` |
| **2** | `cg_v6_ch1_theo_reunion.webp` | **Tier B** | - `Alex`：`s_athrun_smart_blazer.webp`（灰藍商談西裝外套、炭黑髮無眼鏡）<br>- `Theo`：`s_theo.webp`（蓬鬆深藍短髮呆毛、金絲八角眼鏡、捲袖白襯衫＋炭灰馬甲＋單肩短披肩） | **中城「琥珀鐘」茶室隔音結界兄弟重逢**：暖黃斜陽灑進雅緻胡桃木茶室二樓東廂，桌角《隔音結界懷錶》泛起極淡銀暈。`Theo` 狡黠笑著一手轉動羽毛筆、一手輕點帶防偽雙結折痕的無字密報頁角；對面 `Alex` 罕見卸下外人面具、單手無奈按額輕嘆，兩兄弟相隔茶氣流露又好氣又好笑的久別默契。 | `assets/s_athrun_smart_blazer.webp`、`assets/s_theo.webp`、`assets/expr_athrun.webp`、`assets/cond_theo.webp` |
| **3** | `cg_v6_ch1_white_tower_watch.webp` | **Tier B+** | - `Valerius`：`s_v6_capital_core_cast.webp`（金白教廷重袍）<br>- `Aldric Dorn`：`s_v6_capital_core_cast.webp`（深黑暗金主戰派伯爵軍禮服、鐵灰背頭） | **黃昏白塔高窗壓迫剪影**：高對比戲劇性橘紅落日斜穿東翼白塔哥德窄高尖拱窗，將兩人身影拉長覆蓋桌上無字王都地形圖。`Arch-Pontiff Valerius` 背光微垂眼簾將一紙無字素箋送進銀盤燭火燃成灰燼；側旁 `Count Aldric Dorn` 鷹視狼顧冷笑俯視窗外暮色王都，壓迫感十足。 | `settings/location_sheets/loc_v6_royal_capital_overview.webp`、`settings/character_sheets/s_v6_capital_core_cast.webp` |

### Batch 2（`G-06-CG2`）：Vol.6 第 2 章（`data/chapters/vol06/v6_ch02.json`｜3 張）

| # | 目標檔名（`assets/*.webp`） | 完稿分級 | `[Wardrobe Cast]` 實倉衣櫃與微調 | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :---: | :--- | :--- | :--- |
| **4** | `cg_v6_ch2_dessert_street.webp` | **Tier B** | - `Alex`：`s_athrun_smart_cardigan.webp`（午後開衫）<br>- `Livia`：`s_livia_autumn_beret.webp`（秋日貝雷帽約會裝）<br>- `Celestine`：`s_celestine_casual_town.webp`<br>- `Elena`：`s_elena_town_sundress.webp`<br>- `Clarissa`：`s_clarissa_town_trench.webp`（**不戴眼鏡**）<br>- `Shiro`：`s_pet_shiro.webp` | **秋日暖陽中城甜品街高甜修羅場**：Cygames 清透暖陽與飄舞紅黃秋收彩旗、石砌騎樓藤編小圓桌。前景 `Livia` 得意壓低貝雷帽把剛出爐的糖漬核桃酥塞進 `Alex` 懷裡，白貓 `Shiro` 從開衫口袋探頭偷嗅焦糖栗子；後方轉角「巧遇」的三位女主——端著禮儀卻微鼓臉頰的 `Celestine`、抱著藥草袋溫柔掩笑的 `Elena`、與抱臂假裝路過書店的 `Clarissa`——形成明快生動的日系輕小說酸甜群像。 | `assets/s_athrun_smart_cardigan.webp`、`assets/s_livia_autumn_beret.webp`、`assets/s_celestine_casual_town.webp`、`assets/s_elena_town_sundress.webp`、`assets/s_clarissa_town_trench.webp`、`assets/s_pet_shiro.webp`、`assets/expr_livia.webp`、`assets/expr_celestine.webp` |
| **5** | `cg_v6_ch2_red_candle_tavern.webp` | **Tier B** | - `Alex`：`s_athrun_smart_cardigan.webp`（**微解開衫前釦**）<br>- `Livia`：`s_livia_autumn_beret.webp`（**摘下貝雷帽置於木桌**）<br>- `Bram` 老爹＆`Gareth`：`s_v6_capital_allies_sheet.webp` | **下城「紅燭酒館」暖黃油燈暢談**：厚重橡木吧台與燃著紅蠟燭的復古壁架，暖橘燈火烘托煙火氣。斷耳微跛的 `Old Sergeant Bram` 繫粗布圍裙爽朗舉起泡沫麥酒杯，`Gareth Ironshield` 粗獷大笑展開一角無字排水工兵草圖；對面 `Alex` 含笑舉杯以北境軍語交心，身旁摘帽的 `Livia` 撐頰微笑喝果酒，氣氛溫暖可靠。 | `settings/location_sheets/loc_v6_royal_capital_lower_sewers.webp`、`settings/character_sheets/s_v6_capital_allies_sheet.webp`、`assets/s_athrun_smart_cardigan.webp`、`assets/s_livia_autumn_beret.webp`、`assets/expr_athrun.webp`、`assets/expr_livia.webp` |
| **6** | `cg_v6_ch2_sewer_hatch.webp` | **Tier B+** | - `Alex`：`s_athrun_smart_blazer.webp`（入夜換裝、**微捲右袖持提燈**，左袖扣好護腕）<br>- `Livia`：`s_livia_street_hoodie.webp`（下城暗巷連帽便服） | **酒窖燭影勘察黑鐵暗門（`S1 → S3`）**：嚴格對照 `loc_v6_royal_capital_lower_sewers.webp` 下層結構。低矮潮濕的酒窖橡木酒桶後方，厚重黑鐵暗門半啟，露出後方巨型哥德石砌地下排水主幹道與架高乾石步道。`Alex` 單手持暖黃風燈照亮拱券承重石與水閘齒輪，身旁拉起半帽的 `Livia` 蹲身輕觸門軸檢查鏽跡，冷暖燈影對比深邃懸疑。 | `settings/location_sheets/loc_v6_royal_capital_lower_sewers.webp`、`assets/s_athrun_smart_blazer.webp`、`assets/s_livia_street_hoodie.webp`、`assets/expr_athrun.webp`、`assets/expr_livia.webp` |

### Batch 3（`G-06-CG3`）：Vol.6 第 3 章（`data/chapters/vol06/v6_ch03.json`｜3 張）

| # | 目標檔名（`assets/*.webp`） | 完稿分級 | `[Wardrobe Cast]` 實倉衣櫃與微調 | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :---: | :--- | :--- | :--- |
| **7** | `cg_v6_ch3_gallery_reunion.webp` | **Tier B+** | - `Olivia`：`s_olivia_incognito_coat.webp`（微服風衣、**嚴禁戴皇冠**）<br>- `Alex`：`s_athrun_smart_blazer.webp`（炭黑偽裝髮、提點心盒） | **秋葉飄落離宮花廊・姊弟毒舌重逢**：晴朗秋風吹落漫天金黃梧桐葉，斜陽拉長哥德石柱拱廊光影。前景 `Olivia` 倚欄背對微側回眸、碧綠眸子透著慵懶戲謔的傾城笑意，深藍長髮隨風飛揚；幾步外提著甜品街點心盒的 `Alex` 無奈挑眉回嘴，既有王室重壓下的秘密距離，又洋溢親姊弟專屬的快打活氣。 | `assets/s_olivia_incognito_coat.webp`、`assets/s_athrun_smart_blazer.webp`、`assets/expr_olivia.webp`、`assets/expr_athrun.webp` |
| **8** | `cg_v6_ch3_regency_chess.webp` | **Tier B** | - `Olivia`：`s_olivia_private.webp`（**卸下風衣換私下茶敘裝、嚴禁戴皇冠**）<br>- `Alex`：`s_athrun_smart_blazer.webp`（**領口微鬆**）<br>- `Harlan` / `Isolde`：`s_v6_capital_allies_sheet.webp`<br>- 桌角：`s_world_familiars_sheet.webp`（結晶史萊姆驗藥殘渣） | **密室王都地圖推演十四日紅線**：微暗石砌離宮密室，暖黃燭火映照鋪著無字王都六區沙盤地圖的長桌。`Olivia` 落下一枚純白王宮木棋、`Alex` 指尖點在拱衛正殿的兩枚銀灰雙壁重棋上，兩人眼神冷靜同頻；左側 `Lord Harlan Mercer` 皺眉攤開卷宗、右側 `Lady Isolde Rowan` 按劍焦灼俯身，銀盤上透明結晶史萊姆泛起一絲病態灰紫紋理。 | `settings/location_sheets/loc_v6_royal_capital_map.webp`、`settings/character_sheets/s_v6_capital_allies_sheet.webp`、`settings/pet_sheets/s_world_familiars_sheet.webp`、`assets/s_olivia_private.webp`、`assets/s_athrun_smart_blazer.webp`、`assets/expr_olivia.webp` |
| **9** | `cg_v6_ch3_siblings_quiet.webp` | **Tier B+（情感 PV）** | - `Olivia`：`s_olivia_private.webp`（**嚴禁戴皇冠**）<br>- `Alex`：`s_athrun_smart_blazer.webp`（微鬆領口、袖口微露白繃帶邊緣；可維持炭黑髮） | **散會微光姊弟溫情（全卷情感必殺 1）**：密使退去後的靜謐微光壁爐室，淺景深暖橘餘燼映亮兩人側臉。`Alex` 不經意輕按左腕袖底微冷繃帶，對面剛才還滿口調侃的 `Olivia` 所有玩笑瞬間收光——碧綠眸子凝滿真切的心疼與溫柔平靜，微傾身輕按住弟弟手背（定格於「別又一個人扛到連劍都握不住，Athrun」的留白瞬間）。 | `assets/s_olivia_private.webp`、`assets/s_athrun_smart_blazer.webp`、`assets/expr_olivia.webp`、`assets/expr_athrun.webp`、`assets/cond_olivia.webp` |

### Batch 4（`G-06-CG4`）：Vol.6 第 4 章（`data/chapters/vol06/v6_ch04.json`｜3 張）

| # | 目標檔名（`assets/*.webp`） | 完稿分級 | `[Wardrobe Cast]` 實倉衣櫃與微調 | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :---: | :--- | :--- | :--- |
| **10** | `cg_v6_ch4_claude_manor.webp` | **Tier B** | - `Duke Roland`：`s_roland.webp`<br>- `Celestine`：`s_celestine_diplomatic.webp`<br>- `Alex`：`s_athrun_smart_blazer.webp`<br>- `Clarissa`：`s_clarissa_academy_blouse.webp`（**不戴眼鏡**）<br>- `Elena`：`s_elena_casual.webp`<br>- `Livia`：`s_livia_cafe_dress.webp` | **克勞德公爵府燭光宴會廳**：嚴格對照 `loc_v6_sub_claude_manor.webp` 左中宴會長桌廳（深藍銀藍垂簾、銀製燭台吊燈、無字五葉公爵冠掛毯）。主位上威嚴雄壯的 `Duke Roland` 舉杯審視，`Celestine` 著深藍外交禮裙端莊迎客，蒼銀小隊四人換上優雅半正式便裝分坐長桌兩側，華麗燭光與群像色系錯位明艷清爽。 | `settings/location_sheets/loc_v6_sub_claude_manor.webp`、`assets/s_roland.webp`、`assets/s_celestine_diplomatic.webp`、`assets/s_athrun_smart_blazer.webp`、`assets/s_clarissa_academy_blouse.webp`、`assets/s_elena_casual.webp`、`assets/s_livia_cafe_dress.webp` |
| **11** | `cg_v6_ch4_lucian_proposal.webp` | **Tier B+** | - `Lucian`：`s_lucian.webp`（象牙白配酒紅金線宮廷禮服、香檳金分髮）<br>- `Celestine`：`s_celestine_diplomatic.webp` | **原型 4 優雅施壓・冰冷的最優解**：燭光長桌雙人對峙斜角中近景。`Viscount Lucian Sterling` 單手優雅舉起高腳酒杯、另一手按在帶火漆的無字九萬金幣過橋核准書上，神色禮貌從容卻透出不容拒絕的現實壓迫；對面 `Celestine` 指尖暗暗收緊白瓷餐巾、湛藍眼眸凝冷克制，冷暖光影拉開無形窒息感。 | `settings/location_sheets/loc_v6_sub_claude_manor.webp`、`assets/s_lucian.webp`、`assets/s_celestine_diplomatic.webp`、`assets/expr_celestine.webp`、`assets/cond_lucian.webp` |
| **12** | `cg_v6_ch4_balcony_ledger.webp` | **Tier B+（情感 PV）** | - `Alex`：`s_athrun_smart_blazer.webp`（**夜風微揚衣襟**）<br>- `Celestine`：`s_celestine_diplomatic.webp`（夜風揚起鉑金長髮與裙襬） | **公爵府暮色露台交接底牌（全卷情感必殺 2）**：嚴格對照 `loc_v6_sub_claude_manor.webp` 左側石欄暮色露台，遠景暮藍天色下燈火閃爍的王都與東翼白塔。晚風吹拂落葉，`Alex` 隔著微涼無字防偽匯票帳冊、一手極穩地覆在 `Celestine` 手背將底牌按進她掌心，眼神溫和篤定；少女抬眼迎視，昔日猶豫散盡、眼底綻放耀眼銳氣與心動微紅，背後廳內暖光與藍暮夜色在兩人髮絲勾出細膩 Rim Light。 | `settings/location_sheets/loc_v6_sub_claude_manor.webp`、`assets/s_athrun_smart_blazer.webp`、`assets/s_celestine_diplomatic.webp`、`assets/expr_athrun.webp`、`assets/expr_celestine.webp` |

### Batch 5（`G-06-CG5`）：Vol.6 第 5 章（`data/chapters/vol06/v6_ch05.json`｜3 張）

> **造型輪換與連戲提醒**：`#13` 日間議事廳 `Celestine` 特意換下禮裙改穿俐落騎裝 **`s_celestine_riding_casual.webp`** 宣告獨立反殺；`#14–#15` 轉入夜間西翼濃霧石巷，`Alex` 換回 `s_athrun.webp` 並連戲疊加 `cond_*.webp` 微塵煙霧。

| # | 目標檔名（`assets/*.webp`） | 完稿分級 | `[Wardrobe Cast]` 實倉衣櫃與微調 | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :---: | :--- | :--- | :--- |
| **13** | `cg_v6_ch5_celestine_rebuttal.webp` | **Tier A（文戲 PV）** | - `Celestine`：`s_celestine_riding_casual.webp`（深藍銀邊貴族騎裝＋黑皮長靴、高束鉑金馬尾）<br>- `Lucian`：`s_lucian.webp`<br>- `Duke Roland`：`s_roland.webp`<br>- 旁側失態老官僚：`Baron Oswald Grey`（鷹鉤鼻黑金禮袍、象牙禮杖落旁） | **議事長桌三回合反殺・克勞德家主的鋒芒**：乾燥金陽斜穿尖拱玻璃落地門，光塵躍動。低仰角焦點鎖定站立長桌右側前傾拍案的 `Celestine`——她單手將九萬金幣提親書推回對面、另一手按在泛著微弱銀紋的無字匯票卷宗上，眼神清亮如劍；主位 `Duke Roland` 雙手交疊滿臉激賞，對面 `Lucian` 罕見收起算計流露真誠審慎，旁側 `Oswald` 面如土色額冒冷汗。 | `settings/location_sheets/loc_v6_sub_claude_manor.webp`、`assets/s_celestine_riding_casual.webp`、`assets/s_lucian.webp`、`assets/s_roland.webp`、`assets/expr_celestine.webp` |
| **14** | `cg_v6_ch5_alley_clash.webp` | **Tier A（武戲 PV）** | - `Alex`：`s_athrun.webp`（深炭灰外袍完好無破、持啞光影色短刃、`cond_athrun.webp`）<br>- `Celestine`：`s_celestine_riding_casual.webp`（持《霜羽長劍》、《cond_celestine.webp`）<br>- `Lucian`：`s_lucian.webp`（持《折影細劍・雙虛》現 15cm 雙殘影、`cond_lucian.webp`） | **濃霧石巷高燃短打・《靜默斷弧》破毒刃**：強烈動態斜角廣角構圖！昏黃煤氣路燈穿透濃白河霧與暗紫毒煙。畫面中央 `Alex` 搶入半步死角，右手影色短刃前淡青銀初階風陣極限塌縮成一道銳利如新月的《靜默斷弧》銀青風刃，精準切飛矮瘦灰袍頭目（戴暗紅血珀指環）的淬毒雙刃；左側 `Celestine` 揮舞寒白霜光《霜羽長劍》護身，右側 `Lucian` 揮出折射兩道銀白虛影的《折影細劍・雙虛》，青銀、冰藍與昏黃路燈交織出極致賽璐珞光影張力！ | `assets/s_athrun.webp`、`assets/s_celestine_riding_casual.webp`、`assets/s_lucian.webp`、`assets/cond_athrun.webp`、`assets/cond_celestine.webp`、`assets/cond_lucian.webp`、`assets/s_equip_athrun_weapons.webp`、`assets/s_equip_heroines_core.webp` |
| **15** | `cg_v6_ch5_lucian_realize.webp` | **Tier A（連戲收束）** | - 嚴格連戲 `#14`：`s_athrun.webp`（收刃歸袖、`cond_athrun.webp` 沾微塵）、`s_lucian.webp`（收劍、`cond_lucian.webp`）、`s_celestine_riding_casual.webp`（`cond_celestine.webp`） | **硝煙散去後的背影凝視・認知翻轉**：深秋冷霧與散去的淡紫毒煙在昏黃路燈下緩緩漂浮，石板散落斷刃與碎血珀。前景 `Lucian` 手按銀薔薇劍鞘停駐霧中，藍灰雙眼徹底收起貴族傲慢，帶著深沉忌憚與敬意凝視五步外正在替口袋探頭的白貓 `Shiro` 順毛、背影沉靜如山的 `Alex`；一旁 `Celestine` 沾塵卻目光明亮望著青年背影。 | `assets/cg_v6_ch5_alley_clash.webp`、`assets/s_athrun.webp`、`assets/s_lucian.webp`、`assets/s_celestine_riding_casual.webp`、`assets/s_pet_shiro.webp`、`assets/cond_athrun.webp`、`assets/cond_lucian.webp` |

### Batch 6（`G-06-CG6`）：Vol.6 第 6 章（`data/chapters/vol06/v6_ch06.json`｜3 張）

| # | 目標檔名（`assets/*.webp`） | 完稿分級 | `[Wardrobe Cast]` 實倉衣櫃與微調 | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :---: | :--- | :--- | :--- |
| **16** | `cg_v6_ch6_blackmarket_bait.webp` | **Tier B** | - `Alex`：`s_athrun_smart_blazer.webp`<br>- `Theo`：`s_theo.webp`（金絲八角眼鏡）<br>- `Livia`：`s_livia_street_hoodie.webp`（拉下連帽）<br>- `Bram` 老爹：`s_v6_capital_allies_sheet.webp` | **紅燭酒館地下密室交接黑市假帳**：暖黃油燈映照灰岩拱頂與整排橡木酒桶。橡木長桌前，`Alex` 沉靜將三只無字油布封袋推向滿臉豪毅的 `Old Sergeant Bram`；側旁 `Theo` 扶鏡遞出火漆印章、`Livia` 撐桌壞笑注視，桌角白貓 `Shiro` 正探爪勾一片蜂蜜蘋果乾，高壓謀劃中帶著鮮活團隊默契。 | `settings/location_sheets/loc_v6_royal_capital_lower_sewers.webp`、`settings/character_sheets/s_v6_capital_allies_sheet.webp`、`assets/s_athrun_smart_blazer.webp`、`assets/s_theo.webp`、`assets/s_livia_street_hoodie.webp`、`assets/s_pet_shiro.webp` |
| **17** | `cg_v6_ch6_regency_decree.webp` | **Tier A（卷末大場面）** | - `Alistair`：`s_alistair.webp`（金銀刺繡深紅王儲禮服、貴族背頭、手持鍍金白銀攝政短杖）<br>- `Magnus`＆`Beatrice`：`s_v6_capital_core_cast.webp`（白金重鎧按《王冠聖盾大劍》＋深藍首席法袍持《王都星圖權杖》）<br>- 二樓西廊遠景：`Olivia`：`s_olivia_study_robe.webp`（素銀簪挽髮、**嚴禁戴皇冠**） | **白塔十二聲巨鐘下・王宮高階攝政詔書**：史詩級仰視廣角構圖！清冷深秋晨光下，王宮正殿四丈巨門洞開，遠方正東翼象牙白塔頂端飛起驚鳥。白玉高階頂端，`Alistair` 昂首緊握攝政短杖接受教會與主戰派行禮，兩側鎮國雙壁 `Magnus` 老元帥與 `Beatrice` 大魔導師如鋼鐵山峰肅立無言；畫面左上方二樓哥德石廊陰影下，身著深紅書房長袍、零皇冠的 `Olivia` 倚欄冷冽俯瞰，冷暖強對比張力拉滿。 | `settings/location_sheets/loc_v6_royal_capital_overview.webp`、`settings/character_sheets/s_v6_capital_core_cast.webp`、`assets/s_alistair.webp`、`assets/s_olivia_study_robe.webp`、`assets/expr_olivia.webp` |
| **18** | `cg_v6_ch6_victor_ledger.webp` | **Tier A（卷末炸彈）** | - `Victor Ashford`：`s_victor.webp`（炭灰燕尾長袍、鬢角銀霜、灰藍冷眼、銀懷錶鍊＋窗台／掌心《隔音結界懷錶》） | **昏暗銅鐘茶室・棋盤上的第三隻手**：高質感電影級明暗光影（百葉窗切出暮色血紅夕陽斜條光柵）。幽暗雅間裡，`Victor Ashford` 優雅端坐高背扶手椅，一手輕按攤開的無字做舊牛皮假帳抄本、一手拇指正「咔嗒」扣合泛著微弱銀暈的《隔音結界懷錶》錶冠；嘴邊浮起令人脊背發寒的紳士冷笑，窗外剪影是掛滿秋收彩旗的王宮與白塔，為 Vol.7《假面夜宴》拉滿懸念。 | `assets/s_victor.webp`、`assets/cond_victor.webp` |

---

## 三、定稿嵌回 JSON 的標準 `<figure>` 替換規範（Gemini App 執行用）

`data/chapters/vol06/v6_ch01.json`～`v6_ch06.json` 內皆已於精準段落處預埋對應之 `<!-- CG_ANCHOR: <cg_key> | <caption_text> -->`（共 18 處，每章 3 處）。

每批 3 張預覽圖獲使用者確認 OK 並轉存為 `assets/<cg_key>.webp` 後，將對應章節 JSON 內的整條錨點註解替換為：

```html
<figure class="cg-figure" data-lightbox-asset="<cg_key>"><img alt="彩頁CG · <caption_text>" data-asset="<cg_key>" loading="lazy" src="assets/<cg_key>.webp"/><figcaption class="cg-caption"><span>彩頁CG · <caption_text></span><span>點擊全螢幕放大</span></figcaption></figure>
```

嵌回後於 `staging` 執行同步與六檢，確認 **`Zero drift` / `0 errors`**（且該章 `cg-density` warning 歸零）再單次 commit 推送至 `staging`：
- Python：`python3 tools/sync_web.py --sync && python3 tools/sync_web.py --check && python3 tools/canon_linter.py`
- Node.js：`node tools/v14_qa_sync.mjs --sync` → `node tools/v14_qa_sync.mjs --check --lint`
