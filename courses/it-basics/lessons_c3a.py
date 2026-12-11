# Lessons 95–106 of the Italian course: Canto III lines 1–36, one terzina each.
# Exec'd after lessons_c2d.py, so Q and L are in scope.
_T3 = json.loads((pathlib.Path(__file__).resolve().parents[2] / "books/inferno/text/c3.json").read_text(encoding="utf8"))
_U3 = [s for sec in _T3 for s in sec["s"]]


def V3(n):
    u = _U3[n - 1]
    return "".join(f"<p>[[{ln.strip()}]]</p>" for ln in u["de"].split("//")) + f"<p>{u['zh']}</p>"


TAIL3 = lambda a, b: f"<h4>背诵</h4><p>回到这一课开头的三行，跟着朗读读三遍，再合上屏幕背一遍，连上第三歌前面学过的诗行。</p><p>读一读：去《地狱篇》第三歌，读第 {a}–{b} 行，把“语法”和“注解”都点开。</p>"

# ---------------------------------------------------------------- 95
L.append({"id": "t95", "t": "第三歌第 1–3 行：经由我", "de": "Per me si va ne la città dolente", "min": 45, "html": V3(1) + """
<p>地狱之门上的铭文，全诗最有名的九行。说话的是门本身。学无人称 si va、排比、和 per me。</p>
<h4>一、per me：经由我</h4>
<p>[[Per me si va ne la città dolente]]：经由我，进入痛苦之城。per me：经过我、通过我。说话的“我”是门。</p>
{{quiz:s1}}
<h4>二、si va：无人称</h4>
<p>si va：人们走、有人走。无人称 si + 第三人称单数动词，不说是谁（第 42 课的 si vegna）。铭文不对任何具体的人说话，对所有人说。</p>
<h4>三、三次排比</h4>
<p>三行都以 Per me si va 开头：città dolente（痛苦之城）、etterno dolore（永恒的痛苦）、perduta gente（沉沦的人群）。从地点，到感受，到人。</p>
<ul><li>dolente：痛苦的（第 39 课的 dolenti）。</li><li>etterno：永恒的（第 38 课）。</li><li>perduta：失落的，perdere 的分词。</li></ul>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(1, 3), "quiz": [
 Q("w1r", "s1", "说“我”的是谁？", "<<Per me>> si va", ["地狱之门", "但丁", "维吉尔"], "铭文刻在门上。"),
 Q("w2r", "s1", "per me 是什么意思？", "<<Per me>>", ["经由我", "为了我", "对我来说"], "通过这扇门。"),
 Q("w3r", "s2", "si va 是什么结构？", "Per me <<si va>>", ["无人称：人们走", "反身：自己走", "被动"], "不指定谁。"),
 Q("w4r", "s2", "perduta 是什么形式？", "la <<perduta>> gente", ["过去分词作形容词", "名词", "动词现在时"], "perdere 的分词。"),
 Q("w5r", "s3", "三行的共同开头是？", "Per me si va", ["Per me si va", "Lasciate", "Giustizia"], "排比。"),
 Q("w6r", "s3", "città dolente 指什么？", "la <<città dolente>>", ["地狱", "佛罗伦萨", "罗马"], "痛苦之城。"),
]})

# ---------------------------------------------------------------- 96
L.append({"id": "t96", "t": "第三歌第 4–6 行：神圣的权能、至高的智慧、原初的爱", "de": "Giustizia mosse il mio alto fattore", "min": 40, "html": V3(2) + """
<p>学 fecemi、podestate、和三位一体。</p>
<h4>一、Giustizia mosse il mio alto fattore</h4>
<p>[[Giustizia mosse il mio alto fattore]]：正义推动了我崇高的创造者。又是 mosse（第 14、70 课）：推动创造的是正义。fattore：造物者（第 34 歌也有 contra 'l suo fattore）。</p>
{{quiz:s1}}
<h4>二、fecemi</h4>
<p>[[fecemi la divina podestate]]：神圣的权能造了我。fecemi = mi fece，远过去时贴 mi（第 23 课的 rispuosemi）。podestate = podestà，权能。</p>
<h4>三、la somma sapïenza e 'l primo amore</h4>
<p>[[la somma sapïenza e 'l primo amore]]：至高的智慧和原初的爱。权能、智慧、爱：圣父、圣子、圣灵。地狱也是爱造的：这是全诗最难也最深的一句。</p>
<p>somma：至高的。sapïenza：分音符（第 35 课）。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(4, 6), "quiz": [
 Q("x1r", "s1", "fattore 指谁？", "il mio alto <<fattore>>", ["上帝（创造者）", "因素", "农夫"], "造物者。"),
 Q("x2r", "s1", "推动创造的是什么？", "<<Giustizia>> mosse", ["正义", "愤怒", "爱"], "第 4 行。"),
 Q("x3r", "s2", "fecemi 拆开是？", "<<fecemi>>", ["mi fece", "mi fa", "fare + mi"], "远过去时贴 mi。"),
 Q("x4r", "s2", "podestate 今天怎么写？", "la divina <<podestate>>", ["podestà", "podere", "potenza"], "权能。"),
 Q("x5r", "s3", "三个词对应什么？", "podestate … sapïenza … amore", ["三位一体", "三只野兽", "三位女士"], "圣父、圣子、圣灵。"),
 Q("x6r", "s3", "somma 是什么意思？", "la <<somma>> sapïenza", ["至高的", "总和", "加法"], "最高的。"),
]})

# ---------------------------------------------------------------- 97
L.append({"id": "t97", "t": "第三歌第 7–9 行：放弃一切希望", "de": "Lasciate ogne speranza, voi ch'intrate", "min": 45, "html": V3(3) + """
<p>铭文的最后一句。学 se non、duro、和 voi 的命令式。</p>
<h4>一、non fuor cose create se non etterne</h4>
<p>[[Dinanzi a me non fuor cose create se non etterne]]：在我之前，没有被造之物，除了永恒的东西。fuor = furono。se non：除了。永恒之物指天使、天和原初物质：地狱是在路西法堕落时造的。</p>
{{quiz:s1}}
<h4>二、e io etterno duro</h4>
<p>[[e io etterno duro]]：而我永恒地存在。duro：durare（持续）现在时第一人称，不是形容词“硬”（第 66 课）。etterno 作副词用。</p>
<h4>三、Lasciate ogne speranza, voi ch'intrate</h4>
<p>[[Lasciate ogne speranza, voi ch'intrate]]：进来的人们，放弃一切希望。lasciate：voi 的命令式（第 49 课的 aiutate）。intrate = entrate。</p>
<div class="tip">这句话已经成为意大利语的成语，常被开玩笑地挂在考场、办公室门口。</div>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(7, 9), "quiz": [
 Q("y1r", "s1", "se non 在这里是？", "<<se non>> etterne", ["除了", "如果不", "否则"], "只有永恒之物。"),
 Q("y2r", "s1", "fuor 补全是？", "non <<fuor>> cose create", ["furono", "fuori", "fuoco"], "essere 远过去时。"),
 Q("y3r", "s2", "duro 在这里是？", "io etterno <<duro>>", ["我持续", "坚硬的", "困难的"], "durare 第一人称。"),
 Q("y4r", "s2", "lasciate 是谁的命令式？", "<<Lasciate>> ogne speranza", ["voi", "tu", "lui"], "你们放弃。"),
 Q("y5r", "s3", "intrate 今天怎么写？", "voi ch'<<intrate>>", ["entrate", "intorno", "entrata"], "进入。"),
 Q("y6r", "s3", "铭文共几行？", "Lasciate ogne speranza", ["九行", "三行", "六行"], "第 1–9 行。"),
]})

# ---------------------------------------------------------------- 98
L.append({"id": "t98", "t": "第三歌第 10–12 行：意思对我很难", "de": "il senso lor m'è duro", "min": 35, "html": V3(4) + """
<p>学 di colore oscuro、vid' ïo scritte、和 duro 的另一个意思。</p>
<h4>一、di colore oscuro</h4>
<p>[[Queste parole di colore oscuro]]：这些暗色的字。di + 名词描写特征（第 14 课的 a la gaetta pelle）。oscuro 既是颜色暗，也是意思难懂。</p>
<h4>二、vid' ïo scritte</h4>
<p>[[vid' ïo scritte al sommo d'una porta]]：我看见写在一扇门的顶上。vedere + 宾语 + 分词：看见……被写着。scritte 跟 parole 一致（阴性复数）。al sommo：在顶上。</p>
{{quiz:s1}}
<h4>三、il senso lor m'è duro</h4>
<p>[[Maestro, il senso lor m'è duro]]：老师，它们的意思对我很难（或：很严酷）。这次的 duro 是形容词，和上一课的 duro（我持续）同形押韵——又一个同音韵。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(10, 12), "quiz": [
 Q("z1r", "s1", "di colore oscuro 修饰？", "parole <<di colore oscuro>>", ["parole", "porta", "Maestro"], "暗色的字。"),
 Q("z2r", "s1", "scritte 为什么是 -e？", "vid' ïo <<scritte>>", ["跟 parole 一致", "跟 porta 一致", "跟 io 一致"], "阴性复数。"),
 Q("z3r", "s2", "al sommo 是？", "<<al sommo>> d'una porta", ["在顶上", "总共", "在梦里"], "最高处。"),
 Q("z4r", "s2", "这里的 duro 是？", "m'è <<duro>>", ["形容词：难、严酷", "动词：持续", "名词"], "同形押韵。"),
 Q("z5r", "s3", "lor 指什么？", "il senso <<lor>>", ["那些字", "那扇门", "那些人"], "它们的意思。"),
 Q("z6r", "s3", "oscuro 有几层意思？", "<<oscuro>>", ["颜色暗和意思难懂", "只有颜色暗", "只有可怕"], "双关。"),
]})

# ---------------------------------------------------------------- 99
L.append({"id": "t99", "t": "第三歌第 13–15 行：怯懦必须死在这里", "de": "ogne viltà convien che qui sia morta", "min": 35, "html": V3(5) + """
<p>学 accorta、si convien、和 convien che + 虚拟式。</p>
<h4>一、come persona accorta</h4>
<p>[[Ed elli a me, come persona accorta]]：他像一个明察的人那样对我说。accorta：机敏、明察的。省略了动词“说”。</p>
<h4>二、Qui si convien lasciare ogne sospetto</h4>
<p>[[Qui si convien lasciare ogne sospetto]]：在这里必须抛开一切疑虑。si convien：无人称“必须”（第 31 课的 a te convien）。sospetto：疑虑、犹疑。</p>
{{quiz:s1}}
<h4>三、convien che qui sia morta</h4>
<p>[[ogne viltà convien che qui sia morta]]：一切怯懦必须死在这里。convien che + 虚拟式（sia）。viltà：第 61 课的诊断，在这里被判了死刑。</p>
<p>门上写“放弃希望”，维吉尔说“放弃疑虑和怯懦”：一个对罪人说，一个对旅人说。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(13, 15), "quiz": [
 Q("A1r", "s1", "accorta 是什么意思？", "persona <<accorta>>", ["明察的", "缩短的", "同意的"], "机敏。"),
 Q("A2r", "s1", "si convien 是？", "Qui <<si convien>>", ["必须（无人称）", "方便", "聚会"], "无人称。"),
 Q("A3r", "s2", "sospetto 在这里是？", "ogne <<sospetto>>", ["疑虑", "嫌疑犯", "悬念"], "犹疑。"),
 Q("A4r", "s2", "convien che 后用？", "convien che qui <<sia>> morta", ["虚拟式", "直陈式", "不定式"], "必须……"),
 Q("A5r", "s3", "viltà 在第几课出现过？", "ogne <<viltà>>", ["第 61 课", "第 1 课", "第 30 课"], "维吉尔的诊断。"),
 Q("A6r", "s3", "维吉尔让但丁放弃什么？", "lasciare ogne sospetto", ["疑虑和怯懦", "希望", "生命"], "对旅人说。"),
]})

# ---------------------------------------------------------------- 100
L.append({"id": "t100", "t": "第三歌第 16–18 行：失去了理智之善的人", "de": "il ben de l'intelletto", "min": 40, "html": V3(6) + """
<p>学 siam venuti、ov' i' t'ho detto、和 il ben de l'intelletto。</p>
<h4>一、Noi siam venuti</h4>
<p>[[Noi siam venuti al loco ov' i' t'ho detto]]：我们来到了我对你说过的地方。siam venuti：近过去时，venire 用 essere（第 92 课），复数 -i。ov' = ove。</p>
{{quiz:s1}}
<h4>二、che tu vedrai le genti dolorose</h4>
<p>[[che tu vedrai le genti dolorose]]：你会看到痛苦的人群。vedrai：将来时（第 39 课）。dolorose：痛苦的，阴性复数。</p>
<h4>三、il ben de l'intelletto</h4>
<p>[[c'hanno perduto il ben de l'intelletto]]：他们失去了理智之善。理智之善 = 上帝（亚里士多德：真理是理智的善）。hanno perduto：近过去时，用 avere。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(16, 18), "quiz": [
 Q("B1r", "s1", "siam venuti 用哪个助动词？", "<<siam>> venuti", ["essere", "avere", "stare"], "移动用 essere。"),
 Q("B2r", "s1", "venuti 为什么是 -i？", "siam <<venuti>>", ["主语 noi 是复数", "修饰 loco", "固定"], "跟主语一致。"),
 Q("B3r", "s2", "vedrai 是哪个时态？", "tu <<vedrai>>", ["将来时", "远过去时", "现在时"], "vedere 的将来时。"),
 Q("B4r", "s2", "dolorose 修饰？", "le genti <<dolorose>>", ["genti", "loco", "intelletto"], "阴性复数。"),
 Q("B5r", "s3", "il ben de l'intelletto 指？", "<<il ben de l'intelletto>>", ["上帝（真理）", "聪明", "好成绩"], "理智之善。"),
 Q("B6r", "s3", "hanno perduto 用哪个助动词？", "c'<<hanno>> perduto", ["avere", "essere", "fare"], "及物动词用 avere。"),
]})

# ---------------------------------------------------------------- 101
L.append({"id": "t101", "t": "第三歌第 19–21 行：他握住我的手", "de": "mi mise dentro a le segrete cose", "min": 35, "html": V3(7) + """
<p>学 puose、mi confortai、和 segrete cose。</p>
<h4>一、la sua mano a la mia puose</h4>
<p>[[E poi che la sua mano a la mia puose]]：他把他的手放在我的手上之后。puose = pose（porre）。a la mia：省略了 mano。</p>
{{quiz:s1}}
<h4>二、con lieto volto, ond' io mi confortai</h4>
<p>[[con lieto volto, ond' io mi confortai]]：面带喜色，我因此得到安慰。lieto：愉快的。confortarsi：得到安慰。ond' = onde，因此。</p>
<h4>三、mi mise dentro a le segrete cose</h4>
<p>[[mi mise dentro a le segrete cose]]：他把我引进了隐秘的事物。mise：mettere 远过去时，不规则。segrete：隐秘的、与世隔绝的。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(19, 21), "quiz": [
 Q("C1r", "s1", "puose 今天怎么写？", "a la mia <<puose>>", ["pose", "puoi", "posò"], "porre 远过去时。"),
 Q("C2r", "s1", "a la mia 省略了什么？", "a la <<mia>>", ["mano", "vita", "anima"], "放在我的手上。"),
 Q("C3r", "s2", "lieto 是什么意思？", "con <<lieto>> volto", ["愉快的", "轻的", "读过的"], "喜悦。"),
 Q("C4r", "s2", "mi confortai 是？", "io <<mi confortai>>", ["我得到安慰", "我安慰了他", "我舒服了"], "反身。"),
 Q("C5r", "s3", "mise 的不定式？", "mi <<mise>>", ["mettere", "mirare", "mancare"], "放、引进。"),
 Q("C6r", "s3", "segrete cose 是？", "le <<segrete cose>>", ["隐秘的事物", "秘书", "秘密文件"], "与世隔绝之处。"),
]})

# ---------------------------------------------------------------- 102
L.append({"id": "t102", "t": "第三歌第 22–24 行：没有星星的空气", "de": "per l'aere sanza stelle", "min": 35, "html": V3(8) + """
<p>地狱的第一个印象是声音。学名词并列、risonavan、和 ne lagrimai。</p>
<h4>一、sospiri, pianti e alti guai</h4>
<p>[[Quivi sospiri, pianti e alti guai]]：在那里叹息、哭泣和高声的哀号。三个名词并列作主语，没有冠词：一片混乱。guai：哀号（今天多指“麻烦”）。</p>
{{quiz:s1}}
<h4>二、risonavan per l'aere sanza stelle</h4>
<p>[[risonavan per l'aere sanza stelle]]：在没有星星的空气中回荡。risonavan = risonavano。sanza stelle：全诗三篇都以 stelle 结尾；这里是星星的缺席。</p>
<h4>三、ne lagrimai</h4>
<p>[[per ch'io al cominciar ne lagrimai]]：所以我一开始就为此流泪。ne：为此（第 16 课）。al cominciar：一开始（第 11 课）。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(22, 24), "quiz": [
 Q("D1r", "s1", "guai 在这里是？", "alti <<guai>>", ["哀号", "麻烦", "保镖"], "古义。"),
 Q("D2r", "s1", "三个名词为什么没有冠词？", "sospiri, pianti e alti guai", ["表现混乱一片", "错误", "因为是复数"], "修辞效果。"),
 Q("D3r", "s2", "risonavan 补全是？", "<<risonavan>>", ["risonavano", "risonava", "risuonano"], "截尾。"),
 Q("D4r", "s2", "sanza stelle 有什么意义？", "l'aere <<sanza stelle>>", ["星星缺席，与各篇结尾相对", "夜晚", "阴天"], "没有希望。"),
 Q("D5r", "s3", "ne 在这里是？", "<<ne>> lagrimai", ["为此", "在", "其中"], "因此。"),
 Q("D6r", "s3", "但丁对地狱的第一反应是？", "ne <<lagrimai>>", ["流泪", "逃跑", "愤怒"], "怜悯。"),
]})

# ---------------------------------------------------------------- 103
L.append({"id": "t103", "t": "第三歌第 25–27 行：各种语言，可怕的话", "de": "Diverse lingue, orribili favelle", "min": 35, "html": V3(9) + """
<p>一长串名词，主语要到下一节才有动词。学 accenti、fioche、和 con elle。</p>
<h4>一、名词串</h4>
<p>[[Diverse lingue, orribili favelle, parole di dolore, accenti d'ira]]：各种语言，可怕的言语，痛苦的话，愤怒的声调。每对都是形容词 + 名词或名词 + di + 名词。favelle：言语（第 65 课）。</p>
{{quiz:s1}}
<h4>二、voci alte e fioche</h4>
<p>[[voci alte e fioche]]：高亢和嘶哑的声音。fioche：嘶哑、微弱的（第 21 课的 fioco，这里阴性复数）。</p>
<h4>三、suon di man con elle</h4>
<p>[[e suon di man con elle]]：还有随之而来的击掌声。man = mani（复数也可截成 man）。con elle：伴随它们，elle = esse，指那些声音。</p>
<p>动词 facevano 在下一节。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(25, 27), "quiz": [
 Q("E1r", "s1", "这一节有动词吗？", "Diverse lingue, orribili favelle", ["没有，在下一节", "有", "有两个"], "主语悬着。"),
 Q("E2r", "s1", "accenti d'ira 是？", "<<accenti d'ira>>", ["愤怒的声调", "重音符号", "口音"], "语气。"),
 Q("E3r", "s2", "fioche 是什么意思？", "voci alte e <<fioche>>", ["嘶哑微弱的", "花", "火"], "第 21 课的 fioco。"),
 Q("E4r", "s2", "lingue 在这里是？", "Diverse <<lingue>>", ["语言", "舌头（只有）", "舔"], "各种语言。"),
 Q("E5r", "s3", "elle 指什么？", "con <<elle>>", ["那些声音", "那些手", "她们"], "esse。"),
 Q("E6r", "s3", "suon di man 是？", "<<suon di man>>", ["击掌声", "手的音乐", "手机铃声"], "拍手。"),
]})

# ---------------------------------------------------------------- 104
L.append({"id": "t104", "t": "第三歌第 28–30 行：像旋风里的沙子", "de": "come la rena quando turbo spira", "min": 35, "html": V3(10) + """
<p>学 facevano un tumulto、s'aggira、和 turbo。</p>
<h4>一、facevano un tumulto</h4>
<p>[[facevano un tumulto, il qual s'aggira]]：形成一片喧嚣，它不停地旋转。facevano：上一节那一串名词的动词，复数。il qual 指 tumulto。aggirarsi：旋转、游荡。</p>
{{quiz:s1}}
<h4>二、sempre in quell' aura sanza tempo tinta</h4>
<p>[[sempre in quell' aura sanza tempo tinta]]：永远在那永久黑暗的空气里。sanza tempo：没有时间（永远）。tinta：染色的、昏暗的。</p>
<h4>三、come la rena quando turbo spira</h4>
<p>[[come la rena quando turbo spira]]：像旋风吹起时的沙子。rena：沙。turbo：旋风。spira：吹（第 34 歌的 nebbia spira）。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(28, 30), "quiz": [
 Q("F1r", "s1", "facevano 的主语是？", "<<facevano>> un tumulto", ["上一节那一串名词", "但丁", "风"], "复数。"),
 Q("F2r", "s1", "s'aggira 是什么意思？", "il qual <<s'aggira>>", ["旋转", "绕开", "激怒"], "aggirarsi。"),
 Q("F3r", "s2", "sanza tempo 是？", "<<sanza tempo>>", ["永远（没有时间）", "没空", "坏天气"], "永恒。"),
 Q("F4r", "s2", "tinta 是什么意思？", "sanza tempo <<tinta>>", ["昏暗的", "墨水", "颜色"], "染黑的。"),
 Q("F5r", "s3", "rena 是什么？", "la <<rena>>", ["沙子", "王后", "肾"], "沙。"),
 Q("F6r", "s3", "turbo 是什么？", "quando <<turbo>> spira", ["旋风", "涡轮", "浑浊"], "风暴。"),
]})

# ---------------------------------------------------------------- 105
L.append({"id": "t105", "t": "第三歌第 31–33 行：我听到的是什么", "de": "che è quel ch'i' odo?", "min": 35, "html": V3(11) + """
<p>学 d'error la testa cinta、odo、和 vinta。</p>
<h4>一、ch'avea d'error la testa cinta</h4>
<p>[[E io ch'avea d'error la testa cinta]]：而我头脑被困惑缠绕。cinta：缠绕的（cingere 的分词）。error：困惑、错误（也有“游荡”的意思）。</p>
{{quiz:s1}}
<h4>二、che è quel ch'i' odo?</h4>
<p>[[dissi: «Maestro, che è quel ch'i' odo?]]：我说：老师，我听到的是什么？odo：udire 现在时第一人称（第 82 课）。</p>
<h4>三、nel duol sì vinta</h4>
<p>[[e che gent' è che par nel duol sì vinta?]]：那些在痛苦中显得如此被压倒的是什么人？vinta：被战胜的（vincere 的分词）。gent' = gente，单数但指一群人。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(31, 33), "quiz": [
 Q("G1r", "s1", "cinta 是什么意思？", "la testa <<cinta>>", ["缠绕的", "腰带", "中国"], "cingere 分词。"),
 Q("G2r", "s1", "error 在这里是？", "d'<<error>>", ["困惑", "电脑错误", "罪"], "迷惑。"),
 Q("G3r", "s2", "odo 是谁？", "ch'i' <<odo>>", ["我", "他", "你"], "udire 第一人称。"),
 Q("G4r", "s2", "che è quel 是？", "<<che è quel>> ch'i' odo", ["那是什么", "谁在那里", "那么"], "疑问。"),
 Q("G5r", "s3", "vinta 是什么意思？", "sì <<vinta>>", ["被压倒的", "赢了", "葡萄酒"], "vincere 分词。"),
 Q("G6r", "s3", "gent' 为什么动词用单数？", "che <<gent'>> è", ["gente 是单数集合名词", "错误", "只有一个人"], "集合名词。"),
]})

# ---------------------------------------------------------------- 106
L.append({"id": "t106", "t": "第三歌第 34–36 行：没有骂名也没有赞誉地活过", "de": "sanza 'nfamia e sanza lodo", "min": 45, "html": V3(12) + """
<p>中立者出场。学 tegnon、coloro che、和 visser。然后通读第三歌第 1–36 行。</p>
<h4>一、Questo misero modo tegnon</h4>
<p>[[Questo misero modo tegnon l'anime triste]]：悲惨的灵魂处在这种悲惨的状态。tegnon = tengono，tenere 现在时第三人称复数，古体。宾语 questo misero modo 放在句首。</p>
{{quiz:s1}}
<h4>二、di coloro che visser</h4>
<p>[[di coloro che visser sanza 'nfamia e sanza lodo]]：那些活着既无骂名也无赞誉的人。coloro che（第 40 课）。visser = vissero，vivere 远过去时（第 24 课的 vissi）。'nfamia = infamia。lodo = lode。</p>
<p>他们是中立者：一生不做恶也不行善，从不选择。连地狱都不收他们，只能留在门内的前厅。</p>
<h4>三、通读</h4>
<ol class="steps"><li>背下铭文九行（第 1–9 行）。</li><li>找出所有声音的词：sospiri、pianti、guai、lingue、favelle、voci、suon。</li><li>找出三个 duro：etterno duro、m'è duro，以及它们的区别。</li></ol>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL3(34, 36), "quiz": [
 Q("H1r", "s1", "tegnon 今天怎么写？", "<<tegnon>>", ["tengono", "tengo", "tenne"], "tenere 第三人称复数。"),
 Q("H2r", "s1", "questo misero modo 是什么成分？", "<<Questo misero modo>> tegnon", ["宾语", "主语", "状语"], "宾语提前。"),
 Q("H3r", "s2", "visser 补全是？", "che <<visser>>", ["vissero", "visse", "vivere"], "远过去时复数。"),
 Q("H4r", "s2", "lodo 是什么意思？", "sanza <<lodo>>", ["赞誉", "泥", "法律判决"], "lode。"),
 Q("H5r", "s3", "这些灵魂是谁？", "visser sanza 'nfamia e sanza lodo", ["中立者", "异教徒", "贪婪者"], "从不选择的人。"),
 Q("H6r", "s3", "'nfamia 补全是？", "sanza <<'nfamia>>", ["infamia", "infanzia", "famiglia"], "骂名。"),
]})
