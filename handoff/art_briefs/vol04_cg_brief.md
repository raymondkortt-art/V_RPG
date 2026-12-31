# Vol.4《翠霧聖樹篇》劇情 CG 補完指令書（`G-04-EXP`｜新增 6 張核心人物 CG｜2 批）

> **設立目的**：依 2026-12-31 六角色交叉審核決議，Vol.4 總字數達 **75,684 中文字**（前五卷最厚），原僅配置每章 2 張人物 CG（共 12 張，平均每 **6,307 字**才出現 1 張人物 CG，且 `v4_ch05` 出現高達 **7,387 字**的無圖黑洞），與 Vol.1–3 及 Vol.5（18 張）形成明顯落差。本批次每章精準補齊 **1 張核心人物劇情 CG（共 6 張，Vol.4 人物 CG 升至 18 張）**，完整對齊 `NEW_VOLUME_SOP.md` 每章 3 張基準並切開全卷所有長空窗。
> **執行對象**：Gemini App（**Neon** / Task 模式，已啟用 `ashen-assistant-workflow` Skill）
> **排程順位**：**Queue A 當前最高優先**（`G-S1-COVER` 已於 `6cad01a` 完成定版入倉；本批可優先於 `G-07-P1` 執行，亦不影響 Antigravity 推進 Vol.6 正文）。
> **工作分支**：一律對準 GitHub `raymondkortt-art/V_RPG` 的 **`staging` 分支**（嚴禁直推 `main`、嚴禁逐檔上傳覆蓋 Drive `current/`、嚴禁覆蓋既有 12 格金框 `expr_*.webp`）。
> **產圖硬流程**：分 2 批（Batch A：Ch.1–3 共 3 張；Batch B：Ch.4–6 共 3 張）→ 每批先依 `handoff/art_briefs/CG_WARDROBE_AND_STYLING_GUIDE.md` 列出 **`[Wardrobe Cast]` 核對表** → 先出 3 張預覽圖獲使用者確認 OK → 轉 `.webp` 寫入 `assets/` → 將 `data/chapters/vol04/v4_ch01.json`～`v4_ch06.json` 內已預埋的 `<!-- CG_ANCHOR: ... -->` 整行替換為標準 `<figure class="cg-figure">` 標籤 → 執行雙腳本同步與六檢，單次 commit 推送至 `staging`。

---

## 一、Vol.4 既有 12 張正式 CG 存檔清單（勿重複繪製或覆蓋）

- **Ch.1**：`cg_v4_ch1_silverleaf_gate.webp`、`cg_v4_ch1_council_standoff.webp`
- **Ch.2**：`cg_v4_ch2_dew_scroll.webp`、`cg_v4_ch2_aqueduct_proof.webp`
- **Ch.3**：`cg_v4_ch3_trial_clarissa.webp`、`cg_v4_ch3_aerion_duel.webp`
- **Ch.4**：`cg_v4_ch4_ceremony_entrance.webp`、`cg_v4_ch4_moon_confession.webp`
- **Ch.5**：`cg_v4_ch5_bridge_duo.webp`、`cg_v4_ch5_emerald_awakening.webp`
- **Ch.6**：`cg_v4_ch6_wrist_frost.webp`、`cg_v4_ch6_tower_summons.webp`

---

## 二、全批共通美術紅線（每張必檢，違反即退件）

1. **唯一畫風硬鎖（純日本商業動漫／輕小說高階賽璐珞＋四級完稿標準）**：
   - 16:9 橫幅，**銳利乾淨的純日系動漫線稿、清晰賽璐珞明暗分界、通透寶石感眼眸與日系輕小說彩頁膚色**；**嚴禁奇幻寫實（Fantasy Realism）、半寫實厚塗、歐美油畫風或 3D 渲染質感**。
   - **Tier A 高潮名場面（`#4`、`#5`）**：對標 Cygames《公主連結☆Re:Dive》／一線輕小說（《Re:Zero》《我想成為影之強者！》《精靈幻想記》）85–90% Key Visual 規格——戲劇動態斜角鏡頭、冷暖雙色環境逆光輪廓光（Rim Light）自然包覆髮絲與衣領、杜絕立繪硬貼背景的平光貼圖感、清透魔力與枯葉／碎石景深粒子。
   - **Tier B 清透劇情／群像 CG（`#1`、`#2`、`#3`、`#6`）**：Cygames 清透劇情 CG 級自然天光／暖燈氛圍、淺景深光塵／木漏れ日（斑駁樹影晨光）與細膩微表情，避免過度史詩特效造成疲勞。
2. **`R_ART_01` 日系動漫身材與比例階梯**：
   - 嚴守鮮明身高與腰臀曲線反差：`Elena`（161cm / H-97 溫潤豐滿）> `Clarissa`（166cm / F-91 纖腰豐滿）> `Celestine`（167cm / E-89 修長端莊）> `Sylphia`（172cm / D-86 高挑冷豔） / `Livia`（158cm / D-85 嬌小極細腰），換裝精靈輕旅服或聖樹祭典服時皆不可壓平體型辨識度。
3. **Vol.4 角色外觀與開關硬鎖**：
   - **`Alex (Athrun)`**：公開偽裝態——**炭黑中短分層短髮＋碧綠（祖母綠）眼眸＋不戴眼鏡**，身著深炭灰《蒼穹灰燼外袍》（`assets/s_athrun.webp`，非 T0 戰鬥外袍完好無破損）。
   - **`Clarissa Valens` 眼鏡開關鎖**：淡銀紫直長髮＋深藍半盤髮緞帶＋紫羅蘭藍眸。**本批 6 張全數不戴眼鏡**（`#2` 客館剛擱下羽筆，細銀框眼鏡可放於桌面草圖旁；`#4`、`#5` 臨戰與轟飛刺客時按正文已摘下眼鏡收進懷中）。
   - **`Sylphia`**：銀白長髮、翡翠綠眸、**左側翠綠細編髮、無呆毛、胸前藍寶石墜飾**；`#4` 必須延續 `s_silvia_ceremony.webp` 象牙白聖樹祭典服並**俐落劃開長裙外襬露出戰靴長腿**。
   - **`Livia`**：蜜棕微捲短髮＋金琥珀眸＋**左側暗紅緞帶《隱狐緋結》常駐（不露狐耳）**；`#5` 右肩劃破染血滲淡紫毒煙。
   - **`Elena`**：棕金色長髮＋淡藍紫眸＋淺藍髮帶＋胸前**藍銀雲紋胸針**常駐。
   - **`Shiro`**：28cm 雪白小貓偽裝態、淡藍圓眼、頸戴無鈴舌雙層銀環《銀霧幻環》（`#4` 炸毛微展半透明冰藍小翼）。
   - **`Vesper`（`#5` 穹頂遠景）**：高挑灰黑鑲銀邊執法長袍、半面冰冷銀灰鐵具覆住上半張臉、左手托妖異暗紫六稜共鳴結晶。
   - **`Elder Thalion`（`#1` 背景議席）**：白鬚老狐狸氣質、墨綠金邊精靈長老袍、手執銀葉金繩古老羊皮捲軸。
4. **氣候與無文字紅線**：
   - 艾爾芙蘭聖樹內側受古樹地脈溫養，呈**溫潤翠霧、星夜琉璃燈與金綠晨光**，**嚴禁出現積雪**。
   - 律契、手繪草圖、羊皮律典與《古代血脈殘卷》竹簡僅可繪製純幾何星紋、水流脈絡或抽象精靈葉紋，**畫面嚴禁任何可讀中文／英文字母、數字或亂碼浮水印**。

---

## 三、2 批 6 張 CG 逐張規格表（100% 對齊 `v4_ch01`–`v4_ch06` 內文與 `CG_ANCHOR`）

### Batch A（`G-04-EXP-A`）：Vol.4 第 1–3 章補完（3 張）

| # | 章節與目標檔名（`assets/*.webp`） | 完稿分級與切開空窗 | `[Wardrobe Cast]` 實倉衣櫃與微調 | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Ch.1 第 4 節**（接 `v4c1_138` 後）<br>`cg_v4_ch1_jade_pact.webp` | **Tier B+**<br>切開 Ch.1 尾段 2,862 字空窗 | - `Alex`：`s_athrun.webp`（深炭灰外袍、炭黑髮、無眼鏡）<br>- `Aerion`：`s_aerion.webp`（象牙白森綠金葉禮裝、手按《翠嵐流影》）<br>- `Sylphia`：`s_silvia.webp`（銀葉遊俠護衛裝、無呆毛）<br>- 背景：`Elder Thalion`（墨綠金邊長老袍） | **白玉議庭反將一軍・翡翠律契成光**：中近景雙人對峙斜角構圖，背景鏤空白玉圓廳灑落薄暮金綠光柱。`Alex` 神情雲淡風輕，剛落筆於精靈近衛捧呈的無字翡翠律契卷軸上，卷軸古老銀葉符文隨即亮起清越碧光映照二人輪廓（Rim Light）；對面 `Aerion` 昂首冷峻、翡翠琥珀眼燃起傲然戰意、左手按緊《翠嵐流影》劍柄微拔半寸；側後方 `Sylphia` 緊咬下唇、攥緊彎刀眼神焦急而關切；遠處高席 `Elder Thalion` 臉色陰沉指節收緊。 | `assets/bg_white_jade_council.webp`、`settings/location_sheets/loc_v4_worldtree_tiers.webp`、`assets/cg_v4_ch1_council_standoff.webp`、`assets/s_athrun.webp`、`assets/s_aerion.webp`、`assets/s_silvia.webp`、`assets/expr_athrun.webp`、`assets/expr_sylphia.webp` |
| **2** | **Ch.2 第 6 節**（接 `v4c2_057_b` 後）<br>`cg_v4_ch2_guesthouse_briefing.webp` | **Tier B**<br>切開 Ch.2 中段 4,326 字空窗<br>**★衣櫃輪換亮點** | - `Alex`：`s_athrun.webp`（外袍微敞露內襯、夜間放鬆感）<br>- `Livia`：`s_livia_forest_tunic.webp`（林間輕旅服、暗紅緞帶）<br>- `Clarissa`：`s_clarissa_elven_dress.webp`（精靈篇亞麻中長洋裝＋深藍馬甲、**不戴眼鏡**，細銀框眼鏡收置桌面草圖旁）<br>- `Celestine`：`s_celestine_elven_cape.webp`（白藍外交短斗篷）<br>- `Elena`：`s_elena_elven_blouse.webp`<br>- `Sylphia`：`s_silvia_sanctuary_tunic.webp`<br>- `Shiro`：`s_pet_shiro.webp` | **東翼客館星夜分工・雙線微風銀幣**：古銀樺木閣二樓起居室暖黃燈火，半敞雕花木窗外是如星海般璀璨的翠綠苔蘚琉璃燈與夜霧。原木長桌鋪著純幾何引水渠草圖與野莓茶壺，前景 `Alex` 微笑將兩枚刻著極細風紋的銀白圓幣遞向兩人；`Livia` 身體前傾笑嘻嘻搭在 `Clarissa` 肩頭調侃，`Clarissa` 淡淡斜睨她一眼卻已伸手接過銀幣；旁側 `Celestine` 整理白藍外交披風與 `Sylphia` 準備出門拜訪中立長老；桌角小軟墊上白貓 `Shiro` 滿足蜷縮打呼嚕，`Elena` 在一旁端著溫茶微笑注視。 | `settings/location_sheets/loc_v4_worldtree_tiers.webp`、`assets/s_athrun.webp`、`assets/s_livia_forest_tunic.webp`、`assets/s_clarissa_elven_dress.webp`、`assets/s_celestine_elven_cape.webp`、`assets/s_elena_elven_blouse.webp`、`assets/s_silvia_sanctuary_tunic.webp`、`assets/s_pet_shiro.webp`、`assets/expr_livia.webp`、`assets/expr_clarissa.webp` |
| **3** | **Ch.3 第 9 節**（接 `v4c3_028` 後）<br>`cg_v4_ch3_elena_pulse.webp` | **Tier B+**<br>切開 Ch.3 前段 4,156 字空窗<br>**★補齊三試煉三連彩頁** | - `Elena`：`s_elena_elven_blouse.webp`（米白青綠治癒長裙＋藍銀雲紋胸針、**無斜背包**；161cm / H-97 溫潤曲線）<br>- `Lunaria`：`s_lunaria.webp`（白綠巫女長袍、銀月長髮）<br>- 遠景石欄：`Aerion`（`s_aerion.webp`） | **第一試煉〈林心辨脈〉・翡翠親和光塵**：辰時澄澈金色光柱穿透銀綠葉冠斜落白玉「銀葉試煉壇」。九條裹著素白封靈綢的銀白活木氣根自穹頂垂落，齊齊震鳴灑下如晨雨般夢幻璀璨的翡翠親和光塵，環繞著壇心的 `Elena` 盤旋起舞；`Elena` 神色純淨溫柔而堅定，纖細指尖隔空虛點病變氣根三寸、胸前藍銀胸針透出柔光；祭壇左側 `Lunaria` 震撼而欣喜地輕按襟口；北側白玉石欄旁 `Aerion` 雙臂環胸卻首次眉峰微震、眼底浮現驚異。 | `assets/bg_silverleaf_arena.webp`、`settings/location_sheets/loc_v4_worldtree_tiers.webp`、`assets/s_elena_elven_blouse.webp`、`assets/s_lunaria.webp`、`assets/s_aerion.webp`、`assets/expr_elena.webp` |

### Batch B（`G-04-EXP-B`）：Vol.4 第 4–6 章補完（3 張）

| # | 章節與目標檔名（`assets/*.webp`） | 完稿分級與切開空窗 | `[Wardrobe Cast]` 實倉衣櫃與微調 | 構圖、光影、動作與情緒規格 | 必附參考圖清單 |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **4** | **Ch.4 第 16 節**（接 `v4c4_147` 後）<br>`cg_v4_ch4_terrace_breach.webp` | **Tier A（高潮轉折）**<br>切開 Ch.4 尾段 4,210 字空窗<br>**★PV 級撕裙反差鏡頭** | - `Sylphia`：`s_silvia_ceremony.webp`（象牙白聖樹祭典服**外襬已俐落劃開露出修長戰靴長腿**＋斜背長弓＋橫握銀葉彎刀；`cond_sylphia.webp`）<br>- `Alex`：`s_athrun.webp`（深炭灰外袍狂風翻飛、冷峻目光；`cond_athrun.webp`）<br>- 後方戰陣：`s_celestine.webp`、`s_clarissa.webp`（**不戴眼鏡**）、`s_livia_forest_tunic.webp`、`s_elena_elven_blouse.webp`、`s_lunaria.webp`、`s_pet_shiro.webp`（展半透明冰藍雙翼） | **月影露台劇變・撕裙並肩迎紫蝕**：戲劇化低仰角廣角鏡頭。龜裂的白玉月影露台滿地碎裂翡翠露燈與飄落枯葉，遠方西側根谷一道直貫雲霄的妖異暗紫光柱撕開翡翠天空結界、紫電亂竄。前景 `Sylphia` 顧不得絕美象牙白祭典禮服，裙襬已利落劃開露修長戰靴長腿，彎刀橫握身前、回眸望向身側外袍獵獵翻飛的 `Alex` 綻出決絕燦爛戰意微笑；暗紫災光與翡翠碎光在兩人髮絲衣緣勾出強烈冷暖 Rim Light；後方 `Celestine` 拔出《霜羽長劍》、《星軌折疊儀》微光蓄勢的 `Clarissa`、`Livia` 與懷抱竹簡和展翼 `Shiro` 的 `Elena`、`Lunaria` 瞬間列陣就位。 | `assets/bg_moonshadow_terrace.webp`、`assets/cg_v4_ch4_ceremony_entrance.webp`、`assets/cg_v4_ch4_moon_confession.webp`、`assets/s_silvia_ceremony.webp`、`assets/s_athrun.webp`、`assets/cond_sylphia.webp`、`assets/cond_athrun.webp`、`assets/s_equip_heroines_core.webp`、`assets/expr_sylphia.webp`、`assets/expr_athrun.webp` |
| **5** | **Ch.5 第 18 節**（接 `v4c5_065_s2` 後）<br>`cg_v4_ch5_altar_shield.webp` | **Tier A（★最急迫）**<br>切開全書最長 **7,387 字**血戰空窗<br>**★雙女主生死相護名場面** | - `Livia`：`s_livia_forest_tunic.webp`（林間輕旅服＋深灰短披風**右肩劃破染血滲淡紫毒煙**；`cond_livia.webp` 戰損喘息）<br>- `Clarissa`：`s_clarissa.webp`（象牙白金線長袍**袖口沾上鮮血**、**已摘下眼鏡**；`cond_clarissa.webp` 汗塵與震怒）<br>- `Celestine`：`s_celestine.webp`（白藍騎士輕甲＋《霜羽長劍》；`cond_celestine.webp`）<br>- 遠景主根前：`s_elena_elven_blouse.webp`、`s_lunaria.webp`；穹頂：`Vesper`（半面銀灰鐵具＋灰黑執法袍） | **樹心祭壇血火相護・星銀折射破敵**：巨大地下穹頂石窟，直徑十丈千年主根大半被暗紫原液侵蝕翻湧毒霧。前景左下方，替教授擋下淬毒暗刃的 `Livia` 右肩鮮血與淡紫毒煙染透短披風、臉色蒼白卻倔強單膝半跪反握《緋影雙匕》死守不退；中央挺身護在她身前的 `Clarissa`（象牙白長袍袖口沾血、已摘眼鏡）罕見怒顏爆開凌厲寒芒，腳下展開三圈璀璨星銀色立體幾何魔法陣，一邊在 `Livia` 身前築起雙層銀白折射微幕、一邊反手轟出凝練銀白光束擊飛偷襲刺客；左側 `Celestine` 橫劍護住後方白玉台階上救治大法師的 `Elena` 與 `Lunaria`，穹頂暗紫霧影中 `Vesper` 托著六稜紫晶冷漠俯瞰。 | `assets/bg_blighted_root_cavern.webp`、`assets/cg_v4_ch5_bridge_duo.webp`、`assets/s_livia_forest_tunic.webp`、`assets/s_clarissa.webp`、`assets/s_celestine.webp`、`assets/cond_livia.webp`、`assets/cond_clarissa.webp`、`assets/cond_celestine.webp`、`assets/s_equip_heroines_core.webp`、`assets/expr_livia.webp`、`assets/expr_clarissa.webp` |
| **6** | **Ch.6 第 22 節**（接 `v4c6_060` 後）<br>`cg_v4_ch6_courtyard_salute.webp` | **Tier B（戰後療癒群像）**<br>切開 Ch.6 中段 4,119 字空窗<br>**★點題「傲嬌認可」** | - `Alex`：`s_athrun.webp`（深炭灰外套袖口扣好遮住左腕、溫和輕鬆微笑）<br>- `Aerion`：`s_aerion.webp`（象牙白森綠金葉禮裝、左肩微露潔白繃帶；`cond_aerion.webp` 微癒態）<br>- 二樓窗邊：`Sylphia`：`s_silvia_sanctuary_tunic.webp`（聖域輕衫、耳根泛紅）<br>- 外廊圍觀：`Livia`（`s_livia_forest_tunic.webp`）、`Celestine`（`s_celestine_elven_cape.webp`）；欄杆：`Shiro`（`s_pet_shiro.webp`） | **晨光活木庭院・銀葉貴公子的傲嬌認可與秘藥**：劫後重生灑滿斑駁金綠朝陽（木漏れ日）與飄落發光銀葉的東翼客館活木庭院。前景右側 `Aerion` 剛行完最高敬禮，此刻略顯彆扭別過俊美臉龐、耳根微紅冷哼，正轉身離去並隨手拋出一只雕著銀葉封絲的白玉藥瓶（翠嵐續脈膏）；前景左側 `Alex` 從容單手穩穩接住玉瓶，眼底帶笑目送；上方二樓半開雕花木窗邊，偷聽完託付宣言的 `Sylphia` 耳根紅透、輕按發燙臉頰露出百年來最安心幸福的柔笑（旁側欄杆軟墊上白貓 `Shiro` 曬太陽甩尾）；左後外廊轉角 `Livia` 叉腰忍俊不禁偷笑、`Celestine` 掩唇會心微笑。 | `settings/location_sheets/loc_v4_worldtree_tiers.webp`、`assets/s_athrun.webp`、`assets/s_aerion.webp`、`assets/s_silvia_sanctuary_tunic.webp`、`assets/s_livia_forest_tunic.webp`、`assets/s_celestine_elven_cape.webp`、`assets/s_pet_shiro.webp`、`assets/cond_aerion.webp`、`assets/expr_athrun.webp`、`assets/expr_sylphia.webp`、`assets/expr_livia.webp` |

---

## 四、定稿嵌回 JSON 的標準 `<figure>` 替換規範（Gemini App 執行用）

`data/chapters/vol04/v4_ch01.json`～`v4_ch06.json` 內已於精準段落處預埋以下 6 條 `<!-- CG_ANCHOR: ... -->` 標記（前端不可見，不影響正式站閱讀）：

1. `v4_ch01.json`：`<!-- CG_ANCHOR: cg_v4_ch1_jade_pact | 白玉議庭翡翠律契成光——反將一軍的對等條款與銀葉戰書 -->`
2. `v4_ch02.json`：`<!-- CG_ANCHOR: cg_v4_ch2_guesthouse_briefing | 東翼客館星夜分工——暖燈原木桌與雙線微風示警銀幣 -->`
3. `v4_ch03.json`：`<!-- CG_ANCHOR: cg_v4_ch3_elena_pulse | 第一試煉〈林心辨脈〉——九條氣根齊鳴灑落翡翠親和光塵 -->`
4. `v4_ch04.json`：`<!-- CG_ANCHOR: cg_v4_ch4_terrace_breach | 月影露台紫蝕劇變——Sylphia 劃開祭典長裙與蒼銀小隊緊急迎戰 -->`
5. `v4_ch05.json`：`<!-- CG_ANCHOR: cg_v4_ch5_altar_shield | 樹心祭壇血火相護——Livia 擋刃負傷與 Clarissa 震怒展開星銀折射陣 -->`
6. `v4_ch06.json`：`<!-- CG_ANCHOR: cg_v4_ch6_courtyard_salute | 東翼客館晨光庭院——Aerion 的傲嬌認可、翠嵐續脈膏與窗邊紅暈 -->`

當預覽圖獲使用者確認 OK 並轉存為 `assets/<cg_key>.webp` 後，將對應章節 JSON 內的該 `<!-- CG_ANCHOR: <cg_key> | <caption_text> -->` **整段替換**為：

```html
<figure class="cg-figure" data-lightbox-asset="<cg_key>"><img alt="彩頁CG · <caption_text>" data-asset="<cg_key>" loading="lazy" src="assets/<cg_key>.webp"/><figcaption class="cg-caption"><span>彩頁CG · <caption_text></span><span>點擊全螢幕放大</span></figcaption></figure>
```

嵌回後於 `staging` 執行同步與六檢，確認 **`Zero drift` / `0 errors`**（且 Vol.4 `total_cg` 準確增加）後再單次 commit 推送至 `staging`：
- Python：`python3 tools/sync_web.py --sync && python3 tools/sync_web.py --check && python3 tools/canon_linter.py`
- Node.js：`node tools/v14_qa_sync.mjs --sync` → `node tools/v14_qa_sync.mjs --check --lint`
