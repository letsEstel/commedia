# Lessons 141–148 of the Italian course: Canto IV lines 1–24, one terzina each.
# Exec'd after lessons_c3d.py, so Q and L are in scope.
_T4 = json.loads((pathlib.Path(__file__).resolve().parents[2] / "books/inferno/text/c4.json").read_text(encoding="utf8"))
_U4 = [s for sec in _T4 for s in sec["s"]]


def V4(n):
    u = _U4[n - 1]
    return "".join(f"<p>[[{ln.strip()}]]</p>" for ln in u["de"].split("//")) + f"<p>{u['zh']}</p>"


TAIL4 = lambda a, b: f"<h4>背诵</h4><p>回到这一课开头的三行，跟着朗读读三遍，再合上屏幕背一遍，连上第四歌前面学过的诗行。</p><p>读一读：去《地狱篇》第四歌，读第 {a}–{b} 行，把“语法”和“注解”都点开。</p>"

# ---------------------------------------------------------------- 141
L.append({"id": "t141", "t": "第四歌第 1–3 行：一声惊雷", "de": "Ruppemi l'alto sonno ne la testa", "min": 40, "html": V4(1) + """
<p>但丁醒来，已在河对岸。学 ruppemi、truono、和 mi riscossi。</p>
<h4>一、Ruppemi l'alto sonno ne la testa un greve truono</h4>
<p>[[Ruppemi l'alto sonno ne la testa un greve truono]]：一声沉重的雷打破了我脑中深沉的睡眠。ruppemi = mi ruppe，rompere 远过去时贴 mi（第 96 课的 fecemi）。主语 un greve truono 在第二行。truono = tuono。greve：第 109 课。</p>
{{quiz:s1}}
<h4>二、sì ch'io mi riscossi</h4>
<p>[[sì ch'io mi riscossi come persona ch'è per forza desta]]：我惊醒了，像一个被硬生生弄醒的人。riscuotersi：惊醒。per forza：被迫。desta：醒的（第 12 课的 desto）。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL4(1, 3), "quiz": [
 Q("q1t", "s1", "Ruppemi 拆开是？", "<<Ruppemi>>", ["mi ruppe", "rompe + mi", "mi rompe"], "远过去时贴 mi。"),
 Q("q2t", "s1", "主语是什么？", "un greve <<truono>>", ["truono（雷）", "sonno", "testa"], "在第二行。"),
 Q("q3t", "s2", "truono 今天怎么写？", "un greve <<truono>>", ["tuono", "trono", "turno"], "雷。"),
 Q("q4t", "s2", "mi riscossi 是什么意思？", "io <<mi riscossi>>", ["我惊醒", "我收钱", "我摇头"], "riscuotersi。"),
 Q("q5t", "s3", "per forza 是？", "<<per forza>> desta", ["被迫", "用力", "当然"], "强行。"),
 Q("q6t", "s3", "desta 是什么意思？", "per forza <<desta>>", ["醒的", "右边", "唤醒"], "第 12 课。"),
]})

# ---------------------------------------------------------------- 142
L.append({"id": "t142", "t": "第四歌第 4–6 行：我在哪里", "de": "per conoscer lo loco dov' io fossi", "min": 35, "html": V4(2) + """
<p>学 intorno mossi、fiso、和间接疑问的虚拟式 fossi。</p>
<h4>一、l'occhio riposato intorno mossi</h4>
<p>[[e l'occhio riposato intorno mossi]]：我向四周转动休息过的眼睛。mossi：muovere 远过去时第一人称（第 14 课 mosse）。riposato：休息过的。</p>
<h4>二、dritto levato, e fiso riguardai</h4>
<p>[[dritto levato, e fiso riguardai]]：直身站起，定睛细看。fiso：凝视地（形容词作副词）。riguardai：第 112 课。</p>
{{quiz:s1}}
<h4>三、dov' io fossi</h4>
<p>[[per conoscer lo loco dov' io fossi]]：想知道我在什么地方。间接疑问里可以用虚拟式 fossi：不确定。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL4(4, 6), "quiz": [
 Q("r1t", "s1", "mossi 是谁？", "intorno <<mossi>>", ["我", "他", "你们"], "远过去时第一人称。"),
 Q("r2t", "s1", "fiso 是什么意思？", "e <<fiso>> riguardai", ["凝视地", "固定的价格", "物理"], "定睛。"),
 Q("r3t", "s2", "fossi 为什么是虚拟式？", "dov' io <<fossi>>", ["间接疑问，不确定", "命令", "将来"], "不知道在哪。"),
 Q("r4t", "s2", "riposato 是什么意思？", "l'occhio <<riposato>>", ["休息过的", "放回的", "回答的"], "睡过。"),
 Q("r5t", "s3", "dritto levato 是？", "<<dritto levato>>", ["直身站起", "右边举起", "权利取消"], "起身。"),
 Q("r6t", "s3", "per conoscer 是？", "<<per conoscer>>", ["为了知道", "通过认识", "因为知道"], "目的。"),
]})

# ---------------------------------------------------------------- 143
L.append({"id": "t143", "t": "第四歌第 7–9 行：深渊的边缘", "de": "su la proda mi trovai de la valle d'abisso dolorosa", "min": 35, "html": V4(3) + """
<p>学 vero è che、proda、和 'ntrono。</p>
<h4>一、Vero è che</h4>
<p>[[Vero è che 'n su la proda mi trovai]]：事实是，我发现自己在边缘上。vero è che：事实是、诚然。proda：边、岸。mi trovai：第 1 课的 mi ritrovai。</p>
{{quiz:s1}}
<h4>二、de la valle d'abisso dolorosa</h4>
<p>[[de la valle d'abisso dolorosa]]：那痛苦的深渊之谷。形容词 dolorosa 修饰 valle，被 d'abisso 隔开。</p>
<p>[[che 'ntrono accoglie d'infiniti guai]]：它汇聚无数哀号，轰响如雷。'ntrono：雷鸣（和开头的 truono 同根）。accoglie：收拢。guai：第 102 课。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL4(7, 9), "quiz": [
 Q("s1t", "s1", "vero è che 是？", "<<Vero è che>>", ["事实是", "真的吗", "如果是真的"], "诚然。"),
 Q("s2t", "s1", "proda 是什么？", "la <<proda>>", ["边缘", "船头（今义）", "证明"], "岸边。"),
 Q("s3t", "s2", "dolorosa 修饰？", "la valle d'abisso <<dolorosa>>", ["valle", "abisso", "proda"], "阴性单数。"),
 Q("s4t", "s2", "'ntrono 是什么？", "che <<'ntrono>>", ["雷鸣", "宝座", "进入"], "雷鸣。"),
 Q("s5t", "s3", "accoglie 是什么意思？", "<<accoglie>>", ["收拢", "欢迎（只是）", "摘"], "汇聚。"),
 Q("s6t", "s3", "guai 在这里是？", "infiniti <<guai>>", ["哀号", "麻烦", "保镖"], "第 102 课。"),
]})

# ---------------------------------------------------------------- 144
L.append({"id": "t144", "t": "第四歌第 10–12 行：看不见底", "de": "io non vi discernea alcuna cosa", "min": 35, "html": V4(4) + """
<p>学三个形容词、per + 不定式（尽管）、和 discernea。</p>
<h4>一、Oscura e profonda era e nebulosa</h4>
<p>[[Oscura e profonda era e nebulosa]]：它黑暗、深邃、雾气弥漫。三个形容词夹着动词 era，都是阴性，修饰 valle。</p>
{{quiz:s1}}
<h4>二、per ficcar lo viso a fondo</h4>
<p>[[tanto che, per ficcar lo viso a fondo, io non vi discernea alcuna cosa]]：以至于尽管我把目光投向底部，也辨不出任何东西。per + 不定式在这里是“尽管”（让步）。ficcar lo viso：把目光钉住。discernea = discerneva。vi：在那里。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL4(10, 12), "quiz": [
 Q("t1t", "s1", "三个形容词修饰？", "<<Oscura e profonda>> era <<e nebulosa>>", ["valle", "proda", "cosa"], "阴性。"),
 Q("t2t", "s1", "nebulosa 是什么意思？", "e <<nebulosa>>", ["雾气弥漫的", "星云", "模糊的想法"], "多雾。"),
 Q("t3t", "s2", "这里的 per + 不定式是？", "<<per>> ficcar lo viso", ["尽管", "为了", "因为"], "让步。"),
 Q("t4t", "s2", "ficcar lo viso 是？", "<<ficcar lo viso>>", ["定睛凝视", "插脸", "面对面"], "目光钉住。"),
 Q("t5t", "s3", "discernea 今天怎么写？", "non vi <<discernea>>", ["discerneva", "discese", "discerno"], "省 -v-。"),
 Q("t6t", "s3", "vi 在这里是？", "non <<vi>> discernea", ["在那里", "你们", "路"], "地点。"),
]})

# ---------------------------------------------------------------- 145
L.append({"id": "t145", "t": "第四歌第 13–15 行：维吉尔脸色惨白", "de": "cominciò il poeta tutto smorto", "min": 35, "html": V4(5) + """
<p>学 discendiam、smorto、和 primo / secondo。</p>
<h4>一、Or discendiam</h4>
<p>[[Or discendiam qua giù nel cieco mondo]]：现在我们下到这盲目的世界去吧。discendiam：noi 的命令式（第 111 课）。cieco：盲的（第 110 课）。</p>
{{quiz:s1}}
<h4>二、tutto smorto</h4>
<p>[[cominciò il poeta tutto smorto]]：诗人面色惨白地说。smorto：惨白的。tutto 作副词：完全。</p>
<h4>三、Io sarò primo, e tu sarai secondo</h4>
<p>[[Io sarò primo, e tu sarai secondo]]：我走在前，你走在后。和第二歌最后的“你是领路人”相呼应，第 34 歌出地狱时也是 el primo e io secondo。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL4(13, 15), "quiz": [
 Q("u1t", "s1", "discendiam 是？", "Or <<discendiam>>", ["noi 的命令式", "他们下去了", "我下去"], "我们下去吧。"),
 Q("u2t", "s1", "cieco mondo 指？", "nel <<cieco mondo>>", ["地狱", "人间", "盲人的世界"], "没有光。"),
 Q("u3t", "s2", "smorto 是什么意思？", "tutto <<smorto>>", ["惨白的", "死了", "熄灭"], "面无血色。"),
 Q("u4t", "s2", "tutto 在这里是？", "<<tutto>> smorto", ["副词：完全", "一切", "所有人"], "修饰形容词。"),
 Q("u5t", "s3", "sarò、sarai 是？", "Io <<sarò>> … tu <<sarai>>", ["将来时", "条件式", "虚拟式"], "essere。"),
 Q("u6t", "s3", "谁走在前？", "Io sarò primo", ["维吉尔", "但丁", "卡隆"], "领路人。"),
]})

# ---------------------------------------------------------------- 146
L.append({"id": "t146", "t": "第四歌第 16–18 行：你也害怕？", "de": "se tu paventi che suoli al mio dubbiare esser conforto", "min": 35, "html": V4(6) + """
<p>学 mi fui accorto、paventi、和 suoli。</p>
<h4>一、che del color mi fui accorto</h4>
<p>[[E io, che del color mi fui accorto]]：而我注意到了他的脸色。accorgersi di：注意到。mi fui accorto：古代的先过去时，用 essere。</p>
{{quiz:s1}}
<h4>二、Come verrò, se tu paventi</h4>
<p>[[dissi: «Come verrò, se tu paventi]]：我说：如果你都害怕，我怎么来？paventi：害怕（paventare）。verrò：将来时。</p>
<p>[[che suoli al mio dubbiare esser conforto?]]：你一向是我犹疑时的安慰。suoli：习惯于（solere，第 33 歌的 solëa）。dubbiare：犹疑，不定式作名词。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL4(16, 18), "quiz": [
 Q("v1t", "s1", "mi fui accorto 是什么意思？", "<<mi fui accorto>>", ["我注意到了", "我被缩短", "我同意了"], "accorgersi。"),
 Q("v2t", "s1", "color 指什么？", "del <<color>>", ["维吉尔的脸色", "颜色（泛指）", "那些人"], "惨白。"),
 Q("v3t", "s2", "paventi 是什么意思？", "se tu <<paventi>>", ["害怕", "地板", "爸爸"], "paventare。"),
 Q("v4t", "s2", "suoli 是什么意思？", "che <<suoli>>", ["你习惯于", "你独自", "地面"], "solere。"),
 Q("v5t", "s3", "dubbiare 是？", "al mio <<dubbiare>>", ["犹疑（名词）", "加倍", "怀疑者"], "不定式作名词。"),
 Q("v6t", "s3", "conforto 是什么意思？", "esser <<conforto>>", ["安慰", "舒适的家具", "比较"], "支撑。"),
]})

# ---------------------------------------------------------------- 147
L.append({"id": "t147", "t": "第四歌第 19–21 行：那不是恐惧，是怜悯", "de": "quella pietà che tu per tema senti", "min": 35, "html": V4(7) + """
<p>学 dipigne、per tema、和 pietà。</p>
<h4>一、L'angoscia de le genti … nel viso mi dipigne</h4>
<p>[[L'angoscia de le genti che son qua giù, nel viso mi dipigne quella pietà]]：下面这些人的痛苦，在我脸上画出了那种怜悯。dipigne = dipinge，描画。mi：我的（脸上）。</p>
{{quiz:s1}}
<h4>二、che tu per tema senti</h4>
<p>[[quella pietà che tu per tema senti]]：你误以为是恐惧的那种怜悯。per tema：当作恐惧（per 表示“当作”）。senti：感觉到、理解为。</p>
<p>pietà：怜悯（第 48 课的 pietate；第 82 课的 pieta 是悲苦）。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL4(19, 21), "quiz": [
 Q("w1t", "s1", "dipigne 今天怎么写？", "nel viso mi <<dipigne>>", ["dipinge", "dipinto", "dice"], "描画。"),
 Q("w2t", "s1", "angoscia 是什么？", "L'<<angoscia>>", ["痛苦", "角落", "鳗鱼"], "苦恼。"),
 Q("w3t", "s2", "per tema 是？", "che tu <<per tema>> senti", ["当作恐惧", "因为恐惧", "为了主题"], "误解。"),
 Q("w4t", "s2", "维吉尔脸色白是因为？", "quella pietà", ["怜悯", "恐惧", "寒冷"], "不是怕。"),
 Q("w5t", "s3", "senti 在这里是？", "tu … <<senti>>", ["理解为", "听", "坐"], "感觉、以为。"),
 Q("w6t", "s3", "pietà 和 pieta 的区别？", "quella <<pietà>>", ["怜悯与悲苦", "没有区别", "石头与怜悯"], "重音不同。"),
]})

# ---------------------------------------------------------------- 148
L.append({"id": "t148", "t": "第四歌第 22–24 行：进入第一圈", "de": "nel primo cerchio che l'abisso cigne", "min": 40, "html": V4(8) + """
<p>学 andiam、ne sospigne、和 cigne。</p>
<h4>一、Andiam, ché la via lunga ne sospigne</h4>
<p>[[Andiam, ché la via lunga ne sospigne]]：走吧，长路催着我们。andiam：noi 的命令式。ne = ci，我们（第 52 课也见过 ne 作“我们”）。sospigne = sospinge，推着。</p>
{{quiz:s1}}
<h4>二、Così si mise e così mi fé intrare</h4>
<p>[[Così si mise e così mi fé intrare]]：他就这样动身，也就这样让我进去。si mise：mettersi，动身。mi fé intrare：使我进入（fare + 不定式）。intrare：第 94 课的 intrai。</p>
<h4>三、nel primo cerchio che l'abisso cigne</h4>
<p>[[nel primo cerchio che l'abisso cigne]]：进入环绕深渊的第一圈。cigne = cinge，环绕（第 105 课的 cinta）。第一圈：灵薄狱，未受洗者和古代贤人。</p>
<p>一百四十八课。下一课起，维吉尔会讲灵薄狱里的人：包括他自己。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL4(22, 24), "quiz": [
 Q("x1t", "s1", "andiam 是？", "<<Andiam>>", ["noi 的命令式", "他们走", "我走"], "我们走吧。"),
 Q("x2t", "s1", "ne 在这里是？", "<<ne>> sospigne", ["我们（ci）", "其中", "在"], "宾语。"),
 Q("x3t", "s2", "mi fé intrare 是？", "<<mi fé intrare>>", ["让我进入", "我进入了", "相信我进入"], "fare + 不定式。"),
 Q("x4t", "s2", "si mise 在这里是？", "Così <<si mise>>", ["动身", "穿上", "放置"], "mettersi。"),
 Q("x5t", "s3", "cigne 今天怎么写？", "l'abisso <<cigne>>", ["cinge", "cielo", "cinque"], "环绕。"),
 Q("x6t", "s3", "第一圈是？", "nel <<primo cerchio>>", ["灵薄狱", "淫欲者", "中立者"], "未受洗者和贤人。"),
]})
