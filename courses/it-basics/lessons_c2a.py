# Lessons 47–58 of the Italian course: Canto II lines 1–36, one terzina each.
# Exec'd from lessons.src.py after lessons_37_46.py, so Q and L are in scope.
_T2 = json.loads((pathlib.Path(__file__).resolve().parents[2] / "books/inferno/text/c2.json").read_text(encoding="utf8"))
_U2 = [s for sec in _T2 for s in sec["s"]]


def V2(n):
    u = _U2[n - 1]
    return "".join(f"<p>[[{ln.strip()}]]</p>" for ln in u["de"].split("//")) + f"<p>{u['zh']}</p>"


TAIL2 = lambda a, b: f"<h4>背诵</h4><p>回到这一课开头的三行，跟着朗读读三遍，再合上屏幕背一遍，连上第二歌前面学过的诗行。</p><p>读一读：去《地狱篇》第二歌，读第 {a}–{b} 行，把“语法”和“注解”都点开。</p>"

# ---------------------------------------------------------------- 47
L.append({"id": "t47", "t": "第二歌第 1–3 行：白天正在离去", "de": "Lo giorno se n'andava", "min": 40, "html": V2(1) + """
<p>第二歌开始。黄昏，万物休息，只有但丁一个人准备上路。学 andarsene、lo 冠词、和 animai。</p>
<h4>一、se n'andava：离去</h4>
<p>[[Lo giorno se n'andava]]：白天正在离去。andarsene（离开）由 andare + si + ne 组成：se ne va（他离开）、se n'andava（他正在离开）。si 在 ne 前变成 se。</p>
<p>[[Lo giorno]]：古代 lo 也用在普通辅音前，今天说 il giorno。</p>
{{quiz:s1}}
<h4>二、l'aere bruno toglieva</h4>
<p>[[e l'aere bruno toglieva li animai che sono in terra da le fatiche loro]]：昏暗的空气把地上的生灵从劳作中解脱出来。togliere … da：把……从……拿走。animai = animali，古体。fatiche：劳作，阴性复数。loro 放在名词后：它们的。</p>
{{quiz:s2}}
<h4>三、io sol uno</h4>
<p>[[e io sol uno]]：而我独自一人。sol uno：唯一的一个。句子跨到下一节：一切都休息了，只有我准备战斗。这是维吉尔《埃涅阿斯纪》式的夜景开头。</p>
{{quiz:s3}}
""" + TAIL2(1, 3), "quiz": [
 Q("A1", "s1", "se n'andava 的不定式？", "Lo giorno <<se n'andava>>", ["andarsene", "andare", "sedersi"], "andare + si + ne：离开。"),
 Q("A2", "s1", "lo giorno 今天怎么说？", "<<Lo giorno>>", ["il giorno", "lo stesso", "la notte"], "古代 lo 用在普通辅音前。"),
 Q("A3", "s2", "animai 今天怎么写？", "li <<animai>>", ["animali", "anime", "amore"], "古体，省掉 l。"),
 Q("A4", "s2", "toglieva … da 是？", "<<toglieva>> li animai … <<da>> le fatiche", ["把……从……解脱", "给……带来", "拿走送给"], "togliere da：从……拿走。"),
 Q("A5", "s3", "sol uno 是什么意思？", "e io <<sol uno>>", ["独自一人", "太阳一个", "只有一次"], "唯一的一个。"),
 Q("A6", "s3", "fatiche loro 的 loro 指？", "da le fatiche <<loro>>", ["生灵们", "白天", "但丁"], "它们的劳作。"),
]})

# ---------------------------------------------------------------- 48
L.append({"id": "t48", "t": "第二歌第 4–6 行：路途和怜悯之战", "de": "a sostener la guerra", "min": 40, "html": V2(2) + """
<p>学 apparecchiarsi a、sì … sì、和将来时 ritrarrà。</p>
<h4>一、m'apparecchiava a sostener</h4>
<p>[[m'apparecchiava a sostener la guerra]]：我准备承受战斗。apparecchiarsi a + 不定式：准备做。sostener = sostenere，承受。</p>
<h4>二、sì … sì：既……又</h4>
<p>[[sì del cammino e sì de la pietate]]：既是路途的，也是怜悯的。sì … sì（e sì）= 既……又。pietate = pietà，对罪人的怜悯：看见地狱的痛苦是一场内心的战斗。</p>
{{quiz:s1}}
<h4>三、la mente che non erra</h4>
<p>[[che ritrarrà la mente che non erra]]：不会出错的记忆将会描绘这场战斗。ritrarrà：ritrarre（描绘）的将来时。mente 在这里是记忆。che 的第一个指 guerra（宾语），第二个指 mente（主语）。</p>
<div class="tip">ritrarre 和第 38 课的 trarre 同源：拉出、描绘。</div>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(4, 6), "quiz": [
 Q("B1", "s1", "apparecchiarsi a 是？", "m'<<apparecchiava>> a sostener", ["准备", "出现", "装饰"], "准备做某事。"),
 Q("B2", "s1", "sì … sì 是什么意思？", "<<sì>> del cammino e <<sì>> de la pietate", ["既……又", "是……是", "如此……以至于"], "两者都。"),
 Q("B3", "s2", "pietate 今天怎么写？", "de la <<pietate>>", ["pietà", "pietra", "pieno"], "古体：pietate = pietà。"),
 Q("B4", "s2", "ritrarrà 是哪个时态？", "che <<ritrarrà>>", ["将来时", "远过去时", "条件式"], "ritrarre 的将来时。"),
 Q("B5", "s3", "第一个 che 指什么？", "<<che>> ritrarrà", ["guerra（宾语）", "mente", "pietate"], "记忆将描绘这场战斗。"),
 Q("B6", "s3", "mente 在这里是？", "la <<mente>> che non erra", ["记忆", "谎言", "薄荷"], "不会出错的记忆。"),
]})

# ---------------------------------------------------------------- 49
L.append({"id": "t49", "t": "第二歌第 7–9 行：呼唤缪斯", "de": "O muse, o alto ingegno", "min": 40, "html": V2(3) + """
<p>史诗的呼告。学 voi 的命令式、远过去时 scrivesti、和 si parrà。</p>
<h4>一、or m'aiutate</h4>
<p>[[O muse, o alto ingegno, or m'aiutate]]：缪斯们啊，崇高的才智啊，现在帮助我吧。aiutate 是 voi 的命令式（你们帮助！），小代词 mi 放在前面——古代诗歌里可以这样。</p>
{{quiz:s1}}
<h4>二、o mente che scrivesti ciò ch'io vidi</h4>
<p>[[o mente che scrivesti ciò ch'io vidi]]：记录下我所见之事的记忆啊。scrivesti：远过去时第二人称（-esti）。ciò che：……的东西。</p>
<h4>三、qui si parrà</h4>
<p>[[qui si parrà la tua nobilitate]]：在这里将显出你的高贵。si parrà：parere 将来时 + si，“将显现”。nobilitate = nobiltà。</p>
<p>三个呼唤对象：缪斯（外来的灵感）、才智（自己的天赋）、记忆（亲身的经历）。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(7, 9), "quiz": [
 Q("C1", "s1", "aiutate 是谁的命令式？", "or m'<<aiutate>>", ["voi", "tu", "noi"], "你们帮助！"),
 Q("C2", "s1", "muse 是谁？", "O <<muse>>", ["缪斯女神们", "音乐", "博物馆"], "诗的女神。"),
 Q("C3", "s2", "scrivesti 是谁写？", "che <<scrivesti>>", ["你", "我", "他们"], "-esti：第二人称。"),
 Q("C4", "s2", "ciò che 是什么意思？", "<<ciò ch'>>io vidi", ["……的东西", "因为", "这个人"], "我所看见的。"),
 Q("C5", "s3", "si parrà 是？", "qui <<si parrà>>", ["将显现", "将离开", "将说"], "parere 将来时。"),
 Q("C6", "s3", "nobilitate 今天怎么写？", "la tua <<nobilitate>>", ["nobiltà", "nobile", "novità"], "古体：nobilitate = nobiltà。"),
]})

# ---------------------------------------------------------------- 50
L.append({"id": "t50", "t": "第二歌第 10–12 行：看我的力量够不够", "de": "guarda la mia virtù s'ell' è possente", "min": 40, "html": V2(4) + """
<p>但丁开始犹豫。学间接疑问句 se、prima che + 虚拟式。</p>
<h4>一、Poeta che mi guidi</h4>
<p>[[Poeta che mi guidi]]：引导我的诗人。che 指 Poeta，动词用第二人称 guidi，因为是在对他说话（第 27 课的 spandi）。</p>
<h4>二、guarda … s'ell' è possente</h4>
<p>[[guarda la mia virtù s'ell' è possente]]：看看我的力量是否足够。se 在这里是“是否”，引出间接疑问。ell' = ella，指 virtù。possente：强大的。</p>
{{quiz:s1}}
<h4>三、prima ch'… tu mi fidi</h4>
<p>[[prima ch'a l'alto passo tu mi fidi]]：在你把我托付给这艰险的道路之前。prima che + 虚拟式：在……之前。fidi：fidare 虚拟式，托付。l'alto passo：艰难的关口。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(10, 12), "quiz": [
 Q("D1", "s1", "guidi 为什么是第二人称？", "Poeta che mi <<guidi>>", ["在对维吉尔说话", "主语是我", "是命令式"], "che 指 Poeta，即“你”。"),
 Q("D2", "s1", "se 在这里是？", "<<s'>>ell' è possente", ["是否", "如果", "自己"], "间接疑问。"),
 Q("D3", "s2", "ell' 指什么？", "s'<<ell'>> è possente", ["virtù", "Poeta", "passo"], "ella，阴性。"),
 Q("D4", "s2", "prima che 后面用？", "prima ch'… tu mi <<fidi>>", ["虚拟式", "直陈式", "将来时"], "在……之前。"),
 Q("D5", "s3", "possente 是什么意思？", "è <<possente>>", ["强大的", "可能的", "拥有的"], "有力的。"),
 Q("D6", "s3", "alto passo 是？", "a l'<<alto passo>>", ["艰险的道路", "高高的一步", "大声地走"], "艰难的关口。"),
]})

# ---------------------------------------------------------------- 51
L.append({"id": "t51", "t": "第二歌第 13–15 行：埃涅阿斯下过冥界", "de": "di Silvïo il parente", "min": 40, "html": V2(5) + """
<p>但丁举先例：埃涅阿斯活着去过冥界。学 tu dici che、远过去时 andò、和副词 -mente。</p>
<h4>一、Tu dici che</h4>
<p>[[Tu dici che di Silvïo il parente]]：你说西尔维乌斯的父亲……。parente 在这里是“父亲”（第 23 课学过）。西尔维乌斯是埃涅阿斯的儿子，所以“西尔维乌斯的父亲”就是埃涅阿斯：迂回的说法。</p>
{{quiz:s1}}
<h4>二、ad immortale secolo andò</h4>
<p>[[corruttibile ancora, ad immortale secolo andò]]：尚是可朽之身，去了不朽的世界。secolo：世界（不是“世纪”）。andò：andare 远过去时第三人称。ad：a 在元音前写作 ad。</p>
<h4>三、sensibilmente：用感官</h4>
<p>[[e fu sensibilmente]]：而且是以肉身去的。-mente 加在形容词阴性形式后，构成副词：sensibile 去掉 e，加 mente。</p>
<div class="scroll"><table class="tbl"><tbody>
<tr><td>sensibile</td><td>sensibilmente</td></tr>
<tr><td>pieno</td><td>pienamente</td></tr>
</tbody></table></div>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(13, 15), "quiz": [
 Q("E1", "s1", "西尔维乌斯的父亲是谁？", "di Silvïo il <<parente>>", ["埃涅阿斯", "维吉尔", "安喀塞斯"], "迂回地指埃涅阿斯。"),
 Q("E2", "s1", "dici 是谁说？", "Tu <<dici>>", ["你", "我", "他"], "dire 现在时第二人称。"),
 Q("E3", "s2", "secolo 在这里是？", "immortale <<secolo>>", ["世界", "世纪", "时代"], "古义：世界。"),
 Q("E4", "s2", "andò 是哪个时态？", "secolo <<andò>>", ["远过去时", "现在时", "将来时"], "andare 远过去时第三人称。"),
 Q("E5", "s3", "sensibilmente 怎么构成？", "fu <<sensibilmente>>", ["形容词 + mente", "名词 + mente", "动词 + mente"], "副词后缀。"),
 Q("E6", "s3", "corruttibile 是？", "<<corruttibile>> ancora", ["可朽的", "腐败的官员", "正确的"], "会死的肉身。"),
]})

# ---------------------------------------------------------------- 52
L.append({"id": "t52", "t": "第二歌第 16–18 行：至善的仇敌待他宽厚", "de": "l'avversario d'ogne male", "min": 40, "html": V2(6) + """
<p>学 i = gli、dovea + 不定式、和 'l chi e 'l quale。</p>
<h4>一、l'avversario d'ogne male</h4>
<p>[[Però, se l'avversario d'ogne male cortese i fu]]：因此，如果一切恶的仇敌待他宽厚。“一切恶的仇敌”就是上帝。cortese：宽厚的。i = gli，“对他”，古体。</p>
{{quiz:s1}}
<h4>二、ch'uscir dovea di lui</h4>
<p>[[pensando l'alto effetto ch'uscir dovea di lui]]：考虑到将从他身上产生的崇高结果。dovea = doveva：将要、注定。dovere + 不定式在这里是“注定会”。</p>
<h4>三、'l chi e 'l quale</h4>
<p>[[e 'l chi e 'l quale]]：以及“谁”和“什么样”。疑问词加冠词变成名词：他的后代是谁（罗马人），是什么样（帝国）。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(16, 18), "quiz": [
 Q("F1", "s1", "l'avversario d'ogne male 是谁？", "<<l'avversario d'ogne male>>", ["上帝", "撒旦", "维吉尔"], "一切恶的仇敌。"),
 Q("F2", "s1", "i 在这里相当于？", "cortese <<i>> fu", ["gli（对他）", "冠词", "io"], "古体间接宾语。"),
 Q("F3", "s2", "dovea 今天怎么写？", "<<dovea>>", ["doveva", "dove", "dovette"], "省掉 -v-。"),
 Q("F4", "s2", "dovea uscir 是？", "ch'uscir <<dovea>>", ["注定会产生", "必须离开", "想出去"], "dovere：注定。"),
 Q("F5", "s3", "'l chi e 'l quale 是什么结构？", "<<'l chi e 'l quale>>", ["疑问词加冠词作名词", "两个人名", "关系代词"], "“谁”和“怎样”。"),
 Q("F6", "s3", "cortese 是什么意思？", "<<cortese>> i fu", ["宽厚的", "宫廷", "短的"], "仁慈宽厚。"),
]})

# ---------------------------------------------------------------- 53
L.append({"id": "t53", "t": "第二歌第 19–21 行：罗马之父", "de": "de l'alma Roma e di suo impero", "min": 40, "html": V2(7) + """
<p>学 non pare + 形容词、被动 fu eletto、和 alma。</p>
<h4>一、non pare indegno</h4>
<p>[[non pare indegno ad omo d'intelletto]]：在有理智的人看来，这并非不配。non + in- 双重否定：十分配得上。omo d'intelletto：有理智的人。</p>
<h4>二、per padre eletto</h4>
<p>[[ch'e' fu de l'alma Roma e di suo impero ne l'empireo ciel per padre eletto]]：因为他在至高天被选为崇高的罗马和它的帝国之父。fu eletto：被选。per padre：作为父亲。e' = egli。</p>
{{quiz:s1}}
<h4>三、alma、empireo</h4>
<p>[[alma]]：崇高的、哺育万物的（拉丁语 alma）。[[empireo]]：至高天，上帝所在的天。但丁认为罗马帝国是神意安排的。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(19, 21), "quiz": [
 Q("G1", "s1", "non pare indegno 的意思？", "<<non pare indegno>>", ["十分配得上", "看起来不配", "不出现"], "双重否定。"),
 Q("G2", "s1", "omo d'intelletto 是？", "ad <<omo d'intelletto>>", ["有理智的人", "知识分子团体", "人的理智"], "有理性的人。"),
 Q("G3", "s2", "fu eletto 是什么语态？", "per padre <<eletto>>", ["被动", "主动", "反身"], "被选。"),
 Q("G4", "s2", "e' 指谁？", "ch'<<e'>> fu", ["埃涅阿斯", "上帝", "罗马"], "egli：他。"),
 Q("G5", "s3", "empireo 是什么？", "ne l'<<empireo>> ciel", ["至高天", "帝国", "空气"], "上帝所在的天。"),
 Q("G6", "s3", "alma 在这里是？", "l'<<alma>> Roma", ["崇高的", "灵魂", "武器"], "形容词，崇高、哺育的。"),
]})

# ---------------------------------------------------------------- 54
L.append({"id": "t54", "t": "第二歌第 22–24 行：圣地", "de": "u' siede il successor del maggior Piero", "min": 35, "html": V2(8) + """
<p>学 a voler dir lo vero、u' = dove、和 maggior。</p>
<h4>一、la quale e 'l quale</h4>
<p>[[la quale e 'l quale]]：前者和后者，指罗马（阴性）和帝国（阳性）。quale 带冠词，指代前面的名词。</p>
<h4>二、a voler dir lo vero</h4>
<p>[[a voler dir lo vero]]：说实话。a + 不定式作插入语。lo vero：真相。</p>
{{quiz:s1}}
<h4>三、u' siede</h4>
<p>[[fu stabilita per lo loco santo u' siede il successor del maggior Piero]]：是为了伟大的彼得的继承者所坐的圣地而建立的。u' = ove，在那里（极古的形式）。siede：sedere 现在时，坐。maggior Piero：更伟大的彼得，圣彼得；他的继承者是教宗。</p>
<p>但丁的意思：罗马帝国的意义，在于为教会准备了所在地。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(22, 24), "quiz": [
 Q("H1", "s1", "la quale e 'l quale 指？", "<<la quale e 'l quale>>", ["罗马和帝国", "哪个和哪个", "她和他"], "阴性指罗马，阳性指帝国。"),
 Q("H2", "s1", "a voler dir lo vero 是？", "<<a voler dir lo vero>>", ["说实话", "想说真话的人", "为了真理"], "插入语。"),
 Q("H3", "s2", "u' 是什么意思？", "<<u'>> siede", ["在那里（ove）", "一个", "或者"], "古体：在那里。"),
 Q("H4", "s2", "siede 的不定式？", "u' <<siede>>", ["sedere", "sentire", "seguire"], "坐。"),
 Q("H5", "s3", "il successor del maggior Piero 是？", "<<il successor del maggior Piero>>", ["教宗", "皇帝", "维吉尔"], "圣彼得的继承者。"),
 Q("H6", "s3", "stabilita 跟哪个词一致？", "fu <<stabilita>>", ["la quale（罗马）", "loco", "vero"], "阴性单数。"),
]})

# ---------------------------------------------------------------- 55
L.append({"id": "t55", "t": "第二歌第 25–27 行：胜利与教宗的披风", "de": "del papale ammanto", "min": 35, "html": V2(9) + """
<p>学 dare vanto、intese、和 furon cagione。</p>
<h4>一、onde li dai tu vanto</h4>
<p>[[Per quest' andata onde li dai tu vanto]]：通过你为之赞美他的这次远行。andata：远行（andare 的过去分词作名词）。dare vanto：赞美。li = gli，对他。onde：为此。</p>
{{quiz:s1}}
<h4>二、intese cose</h4>
<p>[[intese cose che furon cagione di sua vittoria e del papale ammanto]]：他听到了一些事，那些事成了他胜利和教宗披风的原因。intese：intendere 远过去时，听到、明白。在冥界，安喀塞斯向埃涅阿斯预言了罗马的未来。</p>
<p>papale ammanto：教宗的披风，即教宗权力。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(25, 27), "quiz": [
 Q("I1", "s1", "andata 是什么？", "quest' <<andata>>", ["远行", "她走了", "一次"], "过去分词作名词。"),
 Q("I2", "s1", "dai vanto 是？", "li <<dai>> tu <<vanto>>", ["赞美", "给予虚荣", "打败"], "dare vanto：称赞。"),
 Q("I3", "s2", "intese 的不定式？", "<<intese>> cose", ["intendere", "intrare", "invidiare"], "听到、明白。"),
 Q("I4", "s2", "furon cagione 是？", "che <<furon cagione>>", ["成了原因", "被惩罚了", "是笼子"], "cagione = causa。"),
 Q("I5", "s3", "ammanto 是什么？", "del papale <<ammanto>>", ["披风", "爱人", "命令"], "教宗的披风。"),
 Q("I6", "s3", "谁对埃涅阿斯预言了罗马？", "intese cose", ["安喀塞斯", "维吉尔", "但丁"], "他在冥界的父亲。"),
]})

# ---------------------------------------------------------------- 56
L.append({"id": "t56", "t": "第二歌第 28–30 行：拣选的器皿", "de": "Andovvi poi lo Vas d'elezïone", "min": 35, "html": V2(10) + """
<p>第二个先例：圣保罗。学 andovvi、recarne、和 principio a。</p>
<h4>一、Andovvi：去了那里</h4>
<p>[[Andovvi poi lo Vas d'elezïone]]：后来拣选的器皿也去了那里。andovvi = vi andò，vi（那里）贴在动词后，v 双写。Vas d'elezïone：拉丁语 vas electionis，“拣选的器皿”，《使徒行传》对保罗的称呼。保罗在《哥林多后书》里说他被提到第三层天。</p>
{{quiz:s1}}
<h4>二、per recarne conforto</h4>
<p>[[per recarne conforto a quella fede]]：为了从那里给那个信仰带回鼓舞。recarne = recare + ne，带回（从那里）。per + 不定式：为了。</p>
<h4>三、ch'è principio a la via di salvazione</h4>
<p>[[ch'è principio a la via di salvazione]]：它是救恩之路的开端。salvazione = salvezza。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(28, 30), "quiz": [
 Q("J1", "s1", "Andovvi 拆开是？", "<<Andovvi>>", ["vi andò", "andare + vi", "andò + via"], "远过去时贴上 vi。"),
 Q("J2", "s1", "Vas d'elezïone 指谁？", "lo <<Vas d'elezïone>>", ["圣保罗", "圣彼得", "埃涅阿斯"], "拣选的器皿。"),
 Q("J3", "s2", "recarne 拆开是？", "per <<recarne>>", ["recare + ne", "re + carne", "recarsi"], "带回（从那里）。"),
 Q("J4", "s2", "per + 不定式是？", "<<per>> recarne", ["为了", "因为", "穿过"], "目的。"),
 Q("J5", "s3", "salvazione 今天怎么说？", "di <<salvazione>>", ["salvezza", "salire", "saluto"], "救恩。"),
 Q("J6", "s3", "ch'è 的 che 指？", "fede <<ch'è>> principio", ["fede（信仰）", "conforto", "via"], "信仰是救恩之路的开端。"),
]})

# ---------------------------------------------------------------- 57
L.append({"id": "t57", "t": "第二歌第 31–33 行：我不是埃涅阿斯，也不是保罗", "de": "Io non Enëa, io non Paulo sono", "min": 40, "html": V2(11) + """
<p>但丁的自谦。学 perché + 不定式、concede、和 né … né。</p>
<h4>一、perché venirvi?</h4>
<p>[[Ma io, perché venirvi? o chi 'l concede?]]：可是我，为什么要去那里？谁允许？perché + 不定式：省略主语的疑问，语气更急。venirvi = venire + vi。concede：允许。</p>
{{quiz:s1}}
<h4>二、Io non Enëa, io non Paulo sono</h4>
<p>[[Io non Enëa, io non Paulo sono]]：我不是埃涅阿斯，我不是保罗。sono 放在最后，两个短句共用一个动词。一个代表帝国，一个代表教会：但丁的两大主题。</p>
<h4>三、né io né altri</h4>
<p>[[me degno a ciò né io né altri 'l crede]]：无论我还是别人，都不认为我配做这件事。né … né：既不……也不（第 35 课）。me 提前强调。</p>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(31, 33), "quiz": [
 Q("K1", "s1", "perché venirvi? 是什么结构？", "<<perché venirvi>>?", ["perché + 不定式的疑问", "命令", "因为来"], "省略主语，语气急。"),
 Q("K2", "s1", "concede 是什么意思？", "chi 'l <<concede>>", ["允许", "结束", "承认失败"], "concedere：允许。"),
 Q("K3", "s2", "sono 被几个短句共用？", "io non Paulo <<sono>>", ["两个", "一个", "三个"], "我不是埃涅阿斯，我不是保罗。"),
 Q("K4", "s2", "埃涅阿斯和保罗分别代表？", "Enëa … Paulo", ["帝国和教会", "希腊和罗马", "诗和哲学"], "但丁的两大主题。"),
 Q("K5", "s3", "né io né altri 是？", "<<né io né altri>>", ["我和别人都不", "我或别人", "不是我是别人"], "既不……也不。"),
 Q("K6", "s3", "Enëa 上的分音符表示？", "<<Enëa>>", ["e 和 a 分开读", "重音", "省音"], "E-ne-a 三个音节。"),
]})

# ---------------------------------------------------------------- 58
L.append({"id": "t58", "t": "第二歌第 34–36 行：怕这趟路是疯狂的", "de": "temo che la venuta non sia folle", "min": 45, "html": V2(12) + """
<p>学 temere che + 虚拟式、abbandonarsi、和 me' ch'i' non ragiono。然后通读第二歌第 1–36 行。</p>
<h4>一、se del venire io m'abbandono</h4>
<p>[[Per che, se del venire io m'abbandono]]：所以，如果我交付自己去走这一趟。abbandonarsi a：交付自己、听任。del venire：冠词 + 不定式作名词。</p>
<h4>二、temo che … non sia folle</h4>
<p>[[temo che la venuta non sia folle]]：我怕这趟来是疯狂的。temere che + 虚拟式（sia）。这里的 non 不是否定，是“赘词”：害怕的从句里常加一个 non，意思不变。</p>
<div class="tip">folle（疯狂的）：第二十六歌尤利西斯把自己的航行称为 folle volo（疯狂的飞翔）。但丁怕自己成为尤利西斯。</div>
{{quiz:s1}}
<h4>三、Se' savio</h4>
<p>[[Se' savio; intendi me' ch'i' non ragiono]]：你是智者，你比我说得更明白。me' = meglio（第 38 课）。ragiono：我讲述、推理。</p>
<h4>四、通读</h4>
<ol class="steps"><li>听第二歌第 1–36 行。</li><li>找出两个先例：埃涅阿斯（13–27 行）、保罗（28–30 行）。</li><li>找出但丁犹豫的三句：guarda la mia virtù、perché venirvi、temo che … sia folle。</li></ol>
{{quiz:s2}}
{{quiz:s3}}
""" + TAIL2(34, 36), "quiz": [
 Q("L1", "s1", "m'abbandono 是什么意思？", "io <<m'abbandono>>", ["我交付自己", "我放弃了", "我被抛弃"], "abbandonarsi：听任、交付。"),
 Q("L2", "s1", "temo che 后用？", "temo che … non <<sia>>", ["虚拟式", "直陈式", "不定式"], "害怕的内容。"),
 Q("L3", "s2", "这里的 non 是否定吗？", "la venuta <<non>> sia folle", ["不是，是赘词", "是否定", "是疑问"], "害怕从句的赘词 non。"),
 Q("L4", "s2", "folle 是什么意思？", "non sia <<folle>>", ["疯狂的", "人群", "叶子"], "疯狂、鲁莽。"),
 Q("L5", "s3", "me' ch'i' non ragiono 是？", "intendi <<me'>> ch'i' non ragiono", ["比我说的更明白", "我不讲道理", "我和你一样"], "me' = meglio。"),
 Q("L6", "s3", "savio 是什么意思？", "Se' <<savio>>", ["有智慧的", "保存的", "味道"], "智者。"),
]})
