# Lessons 2–12 of the Italian course: one terzina each. Run via lessons.src.py (exec'd there; L, json, pathlib, re in scope).
# V(n) inserts the three verses of terzina n (1-based) as clickable lines plus the Chinese translation, taken from the book text.
_T = json.loads((pathlib.Path(__file__).resolve().parents[2] / "books/inferno/text/c1.json").read_text(encoding="utf8"))
_U = [s for sec in _T for s in sec["s"]]


def V(n):
    u = _U[n - 1]
    return "".join(f"<p>[[{ln.strip()}]]</p>" for ln in u["de"].split("//")) + f"<p>{u['zh']}</p>"


def Q(id, sec, q, de, opts, why):
    return {"id": id, "sec": sec, "q": q, "de": de, "opts": opts, "why": why}


TAIL = lambda a, b: f"<h4>背诵</h4><p>回到这一课开头的三行，跟着朗读读三遍，再合上屏幕背一遍。背的时候连上前面学过的诗行，一直从第 1 行背到第 {b} 行。</p><p>读一读：去《地狱篇》第一歌，读第 {a}–{b} 行，把“语法”和“注解”都点开。</p>"

# ---------------------------------------------------------------- 2
L.append({"id": "t2", "t": "第 4–6 行：说起来就害怕", "de": "Ahi quanto a dir", "min": 40, "html": V(2) + """
<p>这一节有三个新东西：一个带重音的小词、一串跟着名词变的形容词，以及意大利语里最常用的词 che。</p>
<h4>一、è 和 e</h4>
<p>第 4 行有两个 e：[[qual era è cosa dura]]。带重音符号的 è 是“是”，不带的 e 是“和”。第 5 行的两个 e 都是“和”：[[aspra e forte]]。</p>
<p>意大利语有一批这样的词对，只靠重音符号区分。读但丁时要盯住这个小撇：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>带重音</th><th>不带重音</th></tr></thead><tbody>
<tr><td>[[è]] 是</td><td>[[e]] 和</td></tr>
<tr><td>[[ché]] 因为</td><td>[[che]] 那个；以至于</td></tr>
<tr><td>[[là]] 那里</td><td>[[la]] 冠词</td></tr>
<tr><td>[[sì]] 如此</td><td>[[si]] 自己</td></tr>
</tbody></table></div>
{{quiz:s1}}
<h4>二、名词的性和数，形容词跟着变</h4>
<p>上一课说过，-a 结尾的名词大多是阴性，-o 结尾的大多是阳性。修饰它的形容词要用同样的性数：</p>
<div class="scroll"><table class="tbl"><thead><tr><th></th><th>阳性</th><th>阴性</th></tr></thead><tbody>
<tr><td>单数</td><td>-o：il cammino oscuro</td><td>-a：la selva oscura</td></tr>
<tr><td>复数</td><td>-i：i cammini oscuri</td><td>-e：le selve oscure</td></tr>
</tbody></table></div>
<p>第 5 行一个名词带了三个形容词，前两个都是 -a：[[esta selva selvaggia e aspra e forte]]。第三个 [[forte]] 以 -e 结尾：-e 结尾的形容词阴阳同形，单数都是 -e，复数都是 -i。</p>
<div class="tip">-e 结尾的名词也是两性都有：la notte（阴性）、il colle（阳性）。只能看冠词或形容词判断。</div>
<h4>三、che：最常用的词</h4>
<p>[[che{rel} nel pensier rinova la paura]]：这里的 che 是关系代词，意思是“它”，指前面的某个名词。指谁？往前找一个意思说得通的名词：能“重新唤起恐惧”的，是森林。</p>
<p>che 不变形，不分阴阳单复，可以指人也可以指物，可以做主语也可以做宾语。读的时候每遇到一个 che，先问：它指前面哪个名词？它在从句里做什么？</p>
{{quiz:s2}}
<h4>四、现在时：写诗的人此刻在害怕</h4>
<p>前三行全是过去时。这一节突然出现了现在时：[[è cosa dura]]（此刻说出来很难）、[[rinova la paura]]（此刻一想就害怕）。</p>
<p>现在时的词尾：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>人称</th><th>-are（rinnovare）</th><th>-ere（volgere）</th><th>essere</th></tr></thead><tbody>
<tr><td>io 我</td><td>rinnovo</td><td>volgo</td><td>sono</td></tr>
<tr><td>tu 你</td><td>rinnovi</td><td>volgi</td><td>sei</td></tr>
<tr><td>lui / lei 他 / 她</td><td>rinnova</td><td>volge</td><td>è</td></tr>
<tr><td>noi 我们</td><td>rinnoviamo</td><td>volgiamo</td><td>siamo</td></tr>
<tr><td>voi 你们</td><td>rinnovate</td><td>volgete</td><td>siete</td></tr>
<tr><td>loro 他们</td><td>rinnovano</td><td>volgono</td><td>sono</td></tr>
</tbody></table></div>
<p>但丁写 [[rinova]]，单个 n，今天写 rinnova。中世纪的拼写还没有统一，双辅音常写成单辅音，读的时候照今天的读法即可。</p>
<h4>五、截尾和古体</h4>
<p>[[a dir]] = a dire，[[qual]] = quale，[[pensier]] = pensiero：l、n、r 后面的词尾元音被截掉。[[esta]] 是 questa 的古体。</p>
<p>a + 不定式在这里是“说起来、要说”：[[Ahi quanto a dir qual era è cosa dura]] = 唉，要说出它是什么样子，是多么难的事。</p>
{{quiz:s3}}
""" + TAIL(4, 6), "quiz": [
 Q("b1", "s1", "这个词是什么意思？", "qual era <<è>> cosa dura", ["是", "和", "那个"], "带重音符号的 è 是 essere 的第三人称单数“是”。"),
 Q("b2", "s1", "这个词是什么意思？", "selvaggia <<e>> aspra", ["和", "是", "它"], "不带重音的 e 是连词“和”。"),
 Q("b3", "s2", "che 指的是什么？", "<<che>> nel pensier rinova la paura", ["森林", "恐惧", "说话的人"], "能在回想中重新唤起恐惧的，是上一行的 esta selva。"),
 Q("b4", "s2", "forte 是什么性？", "selvaggia e aspra e <<forte>>", ["阴阳同形，这里配阴性的 selva", "只能是阳性", "复数"], "-e 结尾的形容词单数阴阳同形。"),
 Q("b5", "s3", "为什么用现在时？", "che nel pensier <<rinova>> la paura", ["写诗时一想起来还会害怕", "森林现在还在", "现在时就是过去时"], "叙事用过去时，诗人此刻的感受用现在时。"),
 Q("b6", "s3", "在词典里要查哪个形式？", "nel <<pensier>>", ["pensiero", "pensare", "pensieri"], "截尾去掉的是 -o；前面的 nel = in + il 说明它是阳性单数。"),
 Q("b7", "s3", "这个词今天怎么写？", "<<esta>> selva", ["questa", "està", "essa"], "esta 是 questa 的古体。"),
]})

# ---------------------------------------------------------------- 3
L.append({"id": "t3", "t": "第 7–9 行：比死还苦", "de": "Tant' è amara", "min": 45, "html": V(3) + """
<p>这一节的撇号特别多。学会把它们“补回来”，但丁书里一半的难词就不难了。</p>
<h4>一、撇号：被省掉的元音</h4>
<p>两个元音碰在一起，前一个常被省掉，用撇号表示。读的时候把它补回来：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>但丁写</th><th>补回来</th></tr></thead><tbody>
<tr><td>[[Tant' è amara]]</td><td>tanto è amara</td></tr>
<tr><td>[[ch{rel}'i{io}' vi trovai]]</td><td>che io vi trovai</td></tr>
<tr><td>[[de l{le}'altre cose]]</td><td>de le altre cose</td></tr>
<tr><td>[[ch{rel}'i{io}' v'ho scorte]]</td><td>che io vi ho scorte</td></tr>
</tbody></table></div>
<p>i' 是 io 的缩写，在但丁书里非常多。网站上点 ch、i、l、v 这些“半个词”，词卡会写出原来的样子。</p>
{{quiz:s1}}
<h4>二、tanto … che：如此……以至于</h4>
<p>[[Tant' è amara che{cong} poco è più morte]]：它如此苦，以至于死亡也只是稍稍更苦。</p>
<p>tanto 放在形容词或动词前，che 引出结果。这个结构在第一歌里出现了好几次，认住它，长句就有了骨架。第 11–12 行、第 35–36 行还会再见到。</p>
<h4>三、将来时：dirò</h4>
<p>[[dirò de l{le}'altre cose]]：我要说说别的事物。dirò 是 dire 的将来时，第一人称单数。将来时的词尾很好认，重音在最后：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>io</th><th>tu</th><th>lui</th><th>noi</th><th>voi</th><th>loro</th></tr></thead><tbody>
<tr><td>-ò</td><td>-ai</td><td>-à</td><td>-emo</td><td>-ete</td><td>-anno</td></tr>
<tr><td>dirò</td><td>dirai</td><td>dirà</td><td>diremo</td><td>direte</td><td>diranno</td></tr>
</tbody></table></div>
<div class="tip">注意：dirò 的 -ò 是将来时“我”，lasciò 的 -ò 是远过去时“他”。看词干：dir- 后面直接加 -ò 是将来时（-are 动词是 -erò：troverò）；去掉 -are 再加 -ò 是远过去时（lasci-ò）。</div>
{{quiz:s2}}
<h4>四、ho + 过去分词：已经做了</h4>
<p>[[v'ho scorte]]：我在那里看见了。ho 是 avere（有）的现在时“我”，后面跟过去分词，意思是“我已经……”。这叫近过去时，今天意大利人说话最常用的过去时。</p>
<p>过去分词的规则形式：-are → -ato，-ere → -uto，-ire → -ito。scorgere 的分词不规则，是 scorto。但丁写 scorte，用的是阴性复数，因为宾语 cose 是阴性复数。今天一般不再这样变，说 ho scorto。</p>
<h4>五、per + 不定式：为了</h4>
<p>[[per trattar del ben]]：为了讲述那善。per 后面跟名词时是“为了、穿过、在……里”，跟不定式时就是“为了做某事”。</p>
{{quiz:s3}}
""" + TAIL(7, 9), "quiz": [
 Q("c1", "s1", "补回来是哪个词？", "<<Tant'>> è amara", ["tanto", "tante", "tanta"], "副词 tanto 在元音前省去 -o。"),
 Q("c2", "s1", "ch'i' 补回来是什么？", "del ben <<ch'i'>> vi trovai", ["che io", "chi io", "che il"], "ch' = che，i' = io：我所找到的。"),
 Q("c3", "s2", "che 在这里引出什么？", "Tant' è amara <<che>> poco è più morte", ["结果：以至于", "原因：因为", "关系：它"], "tanto … che：如此……以至于。"),
 Q("c4", "s2", "这是什么时态？", "<<dirò>> de l'altre cose", ["将来时，我", "远过去时，他", "现在时，我"], "dire 的将来时第一人称单数。"),
 Q("c5", "s3", "为什么是 scorte 而不是 scorto？", "cose ch'i' v'ho <<scorte>>", ["分词跟前面的宾语 cose 一致", "主语是女性", "这是将来时"], "但丁时代，avere 的过去分词常和前置宾语的性数一致。cose 是阴性复数。"),
 Q("c6", "s3", "per 在这里是什么意思？", "<<per>> trattar del ben", ["为了", "在……里", "穿过"], "per + 不定式表示目的。"),
]})

# ---------------------------------------------------------------- 4
L.append({"id": "t4", "t": "第 10–12 行：睡意昏沉", "de": "Io non so ben ridir", "min": 40, "html": V(4) + """
<p>第一歌的第一部分到这里结束：但丁交代了他是怎么迷路的。这一节学否定、间接问句，以及意大利语叙事最重要的一对时态。</p>
<h4>一、否定：non 放在动词前</h4>
<p>[[Io non so ben ridir]]：我不能确切复述。否定只要在变位动词前加 non，比英语、德语都简单。</p>
<p>so 是 sapere（知道）的现在时“我”，后面直接跟不定式：non so ridir = 我不知道怎么复述，也就是“说不清”。</p>
<h4>二、io 写出来的时候</h4>
<p>上一课说过，主语通常不写。这里偏偏写了 [[Io]]，而且放在行首。写出来就是强调：别的我能说，唯独这件事，我说不清。</p>
<h4>三、间接问句：com' i' v'intrai</h4>
<p>[[com' i{io}' v'intrai]] = come io vi entrai：我是怎样进到那里的。come（怎样）引出一个问题，这个问题做 so 的宾语。意大利语的间接问句语序和陈述句一样，不需要倒装。</p>
<p>[[v'intrai]] = vi entrai。intrare 是 entrare 的古体，今天只说 entrare。</p>
{{quiz:s1}}
<h4>四、未完成过去时：当时的状态</h4>
<p>[[tant' era pien di sonno a quel punto]]：在那一刻，我是那样睡意昏沉。era 是 essere 的未完成过去时。这个时态描写当时的样子、背景、持续的状态，标志是 -v-（-ava、-eva、-iva），只有 essere 例外：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>人称</th><th>essere</th><th>terminare</th></tr></thead><tbody>
<tr><td>io</td><td>ero（但丁也写 era）</td><td>terminavo</td></tr>
<tr><td>lui / lei</td><td>era</td><td>terminava</td></tr>
<tr><td>loro</td><td>erano</td><td>terminavano</td></tr>
</tbody></table></div>
<p>这里的 era 主语是“我”。今天说 ero，但丁时代第一人称也用 era，要看上下文。</p>
<h4>五、事件和状态：第二次对照</h4>
<p>同一行里两种过去：</p>
<p>[[tant' era pien di sonno]]：状态。那时我处于昏睡之中。</p>
<p>[[la verace via abbandonai]]：事件。我离弃了真路，一次性的，已经发生了。</p>
<p>第 3 行说“路是迷失的”（era smarrita，状态）；到这里才第一次用“我”作主语承认：是我离弃了它（abbandonai，事件）。时态的选择本身就是意思。</p>
{{quiz:s2}}
<h4>六、宾语提前</h4>
<p>[[che{cong} la verace via abbandonai]]：正常语序是 abbandonai la verace via。诗里为了押韵，宾语常提到动词前面。abbandonai 和第 8 行的 trovai、第 10 行的 intrai 押韵。</p>
<p>找宾语的办法：先找动词，再看哪个名词没有介词、又不是主语。</p>
{{quiz:s3}}
""" + TAIL(10, 12), "quiz": [
 Q("d1", "s1", "这句话是什么意思？", "Io <<non>> so ben ridir", ["我说不清", "我说得清", "我不想说"], "non + 变位动词 = 否定。"),
 Q("d2", "s1", "intrai 今天怎么说？", "com' i' v'<<intrai>>", ["entrai", "intrare", "entra"], "intrai 是 entrai 的古体，entrare 的远过去时“我”。"),
 Q("d3", "s2", "这里的 era 主语是谁？", "tant' <<era>> pien di sonno", ["我", "他", "路"], "pien di sonno 说的是“我”：我那时充满睡意。今天用 ero。"),
 Q("d4", "s2", "abbandonai 表示什么？", "la verace via <<abbandonai>>", ["一次发生的事件", "当时持续的状态", "将来的打算"], "-ai 结尾的远过去时讲已经完成的事件。"),
 Q("d5", "s3", "la verace via 在句中是什么成分？", "che <<la verace via>> abbandonai", ["宾语，提到了动词前", "主语", "地点状语"], "abbandonai 的主语是“我”（词尾 -ai），离弃的对象是路。"),
 Q("d6", "s3", "abbandonai 和哪些词押韵？", "<<abbandonai>>", ["trovai、intrai", "vita、smarrita", "punto、sonno"], "第 8、10、12 行押 -ai 韵。"),
]})

# ---------------------------------------------------------------- 5
L.append({"id": "t5", "t": "第 13–15 行：山丘脚下", "de": "Ma poi ch'i' fui", "min": 45, "html": V(5) + """
<p>这一节是个“悬着”的句子：整整三行都是时间从句，主句要到下一节才出现。这一课学复合时态，以及怎样在拆开的句子里找到它的两半。</p>
<h4>一、poi che：在……之后</h4>
<p>[[Ma poi ch{cong}'i{io}' fui al piè d'un colle giunto]]：但在我到达一座山丘脚下之后。poi che 是“在……之后”，后面接一个已经完成的动作。</p>
<h4>二、两个助动词：essere 和 avere</h4>
<p>上一课学了 ho + 过去分词。“已经”还可以用 essere 来构成。哪个动词用哪个助动词，规则大致是：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>助动词</th><th>动词</th><th>本歌例子</th></tr></thead><tbody>
<tr><td>avere</td><td>大多数动词，尤其带宾语的</td><td>v'ho scorte，m'avea … compunto</td></tr>
<tr><td>essere</td><td>移动和变化：到达、离开、持续、出来；所有反身动词</td><td>fui … giunto，m'era durata</td></tr>
</tbody></table></div>
<p>助动词用什么时态，整个结构就是什么时态的“已经”：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>助动词的时态</th><th>名称</th><th>例子</th></tr></thead><tbody>
<tr><td>现在时 ho</td><td>近过去时</td><td>v'ho scorte：我（已经）看见了</td></tr>
<tr><td>未完成过去时 avea / era</td><td>过去完成时</td><td>m'avea compunto：（那时）已经刺痛了</td></tr>
<tr><td>远过去时 fui</td><td>先过去时</td><td>fui giunto：（在……之后）我到达了</td></tr>
</tbody></table></div>
{{quiz:s1}}
<h4>三、拆开的复合时态</h4>
<p>诗里的助动词和分词经常被隔开：</p>
<p>[[fui al piè d'un colle giunto]]：fui …… giunto，中间插进“在一座山丘脚下”。</p>
<p>[[che{rel} m'avea di paura il cor compunto]]：avea …… compunto，中间插进“以恐惧”“心”。</p>
<div class="tip">读法：看到 fui、era、ho、avea 这些助动词，先往后找过去分词（-ato、-uto、-ito，或者 giunto、compunto 这类不规则的），常常要找到行尾。找到了，再回头看中间的部分。</div>
<h4>四、m' = 我的</h4>
<p>[[m'avea di paura il cor compunto]]：字面是“对我刺痛了心”。意大利语说身体部位时，常用 mi（对我）来表示“我的”，而不用物主形容词。中文说“刺痛了我的心”。</p>
<p>avea = aveva：但丁常省掉未完成过去时的 v。</p>
{{quiz:s2}}
<h4>五、截短的词和连写</h4>
<p>[[al piè d'un colle]] = a il piede di un colle：在一座山丘的脚下。al = a + il，d'un = di un，piè = piede，[[cor]] = cuore。这一行四个词里三个都被缩短了。</p>
{{quiz:s3}}
""" + TAIL(13, 15), "quiz": [
 Q("e1", "s1", "fui … giunto 是什么意思？", "poi ch'i' <<fui>> al piè d'un colle giunto", ["我到达了（之后）", "我是一个到达者", "我将要到达"], "fui 是 essere 的远过去时，和过去分词 giunto 组成先过去时。"),
 Q("e2", "s1", "为什么 giungere 用 essere 做助动词？", "fui al piè d'un colle <<giunto>>", ["它表示到达，是移动动词", "因为主语是“我”", "因为在诗里"], "表示移动、到达的动词用 essere。"),
 Q("e3", "s2", "avea 的过去分词在哪里？", "che m'<<avea>> di paura il cor compunto", ["行尾的 compunto", "paura", "没有分词"], "avea …… compunto 被中间的词隔开了。"),
 Q("e4", "s2", "m' 在这里表示什么？", "che <<m'>>avea di paura il cor compunto", ["我的（心）", "我自己", "从我这里"], "用 mi 表示身体部位的主人：刺痛了我的心。"),
 Q("e5", "s3", "piè 在词典里是哪个词？", "al <<piè>> d'un colle", ["piede", "più", "piano"], "piè 是 piede 的截短形式。"),
 Q("e6", "s3", "这三行的主句在哪里？", "Ma poi ch'i' fui al piè d'un colle <<giunto>>", ["在下一节第 16 行", "就在第 13 行", "在第 15 行"], "第 13–15 行都是时间从句，主句 guardai … e vidi 在第 16 行。"),
]})

# ---------------------------------------------------------------- 6
L.append({"id": "t6", "t": "第 16–18 行：山肩的光", "de": "guardai in alto", "min": 40, "html": V(6) + """
<p>悬着的句子在这里落地：guardai（我望）。这一课学不规则的远过去时、物主形容词，以及一个以 -a 结尾的阳性名词。</p>
<h4>一、不规则的远过去时：vidi</h4>
<p>[[guardai in alto e vidi le sue spalle]]：我向上望，看见了它的肩膀。guardai 是规则的（guardare 去 -are 加 -ai）。vidi 是 vedere（看见）的远过去时，不规则。</p>
<p>不规则的远过去时有个规律：只有“我、他、他们”三个人称不规则，而且“我”多以 -i 结尾，“他”多以 -e 结尾：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>不定式</th><th>io</th><th>lui</th></tr></thead><tbody>
<tr><td>vedere 看见</td><td>vidi</td><td>vide</td></tr>
<tr><td>essere 是</td><td>fui</td><td>fu</td></tr>
<tr><td>volgere 转</td><td>volsi</td><td>volse</td></tr>
<tr><td>riprendere 重新开始</td><td>ripresi</td><td>riprese</td></tr>
</tbody></table></div>
<p>后面三个都会在第一歌里遇到。</p>
{{quiz:s1}}
<h4>二、物主形容词跟名词走</h4>
<p>[[le sue spalle]]：它的肩膀。sue 是“他的 / 她的 / 它的”的阴性复数形式。为什么是阴性复数？因为 spalle 是阴性复数，和“它”（山丘，阳性单数）无关。</p>
<div class="scroll"><table class="tbl"><thead><tr><th></th><th>阳性单数</th><th>阴性单数</th><th>阳性复数</th><th>阴性复数</th></tr></thead><tbody>
<tr><td>我的</td><td>mio</td><td>mia</td><td>miei</td><td>mie</td></tr>
<tr><td>他 / 她的</td><td>suo</td><td>sua</td><td>suoi</td><td>sue</td></tr>
<tr><td>我们的</td><td>nostro</td><td>nostra</td><td>nostri</td><td>nostre</td></tr>
</tbody></table></div>
<p>suo 不区分“他的”“她的”“它的”，要看上下文。这里的“它”是第 13 行的山丘。</p>
<h4>三、阳性的 -a 名词</h4>
<p>[[del pianeta]]：del = di + il，il 是阳性冠词。pianeta 以 -a 结尾，却是阳性。这类词多来自希腊语：il pianeta、il poeta、il problema。</p>
<div class="tip">判断名词的性，冠词比词尾可靠。看见 il、del、al、un 在一个 -a 词前面，它就是阳性。</div>
{{quiz:s2}}
<h4>四、过去分词当形容词</h4>
<p>[[vestite già de{dei}' raggi del pianeta]]：（肩膀）已经披着行星的光芒。vestite 是 vestire（穿）的过去分词，阴性复数，因为它修饰 spalle。这一行没有动词，整行都是 spalle 的修饰语。</p>
<p>de' = dei = di + i：raggi 是阳性复数，冠词是 i。</p>
<h4>五、现在时：永远如此的事</h4>
<p>[[che{rel} mena dritto altrui per{in} ogne calle]]：它引领人们在每条路上笔直前行。叙事用过去时，这里却是现在时 mena，因为说的是普遍的道理：太阳永远在引路。</p>
<p>[[altrui]] 是文雅词，“别人、世人”。[[ogne]] = ogni（每一个），不变形。</p>
{{quiz:s3}}
""" + TAIL(16, 18), "quiz": [
 Q("f1", "s1", "vidi 的不定式是什么？", "e <<vidi>> le sue spalle", ["vedere", "vivere", "venire"], "vidi 是 vedere 的不规则远过去时，第一人称单数。"),
 Q("f2", "s1", "guardai 和 vidi 是什么关系？", "<<guardai>> in alto e vidi", ["两个先后发生的事件", "一个事件和一个状态", "一个现在时和一个过去时"], "两个都是远过去时：先望，再看见。"),
 Q("f3", "s2", "为什么是 sue？", "le <<sue>> spalle", ["因为 spalle 是阴性复数", "因为山丘是阴性", "因为但丁是复数"], "物主形容词的性数跟它修饰的名词一致。"),
 Q("f4", "s2", "pianeta 是什么性？", "del <<pianeta>>", ["阳性", "阴性"], "前面是 del（di + il），il 是阳性冠词。"),
 Q("f5", "s3", "vestite 修饰谁？", "<<vestite>> già de' raggi", ["spalle（肩膀）", "raggi（光线）", "说话的人"], "vestite 是阴性复数，只能配 spalle。"),
 Q("f6", "s3", "为什么用现在时 mena？", "che <<mena>> dritto altrui", ["说的是永远如此的道理", "写错了", "表示将来"], "太阳引路是普遍的事实，用现在时。"),
]})

# ---------------------------------------------------------------- 7
L.append({"id": "t7", "t": "第 19–21 行：一夜的恐惧", "de": "Allor fu la paura", "min": 35, "html": V(7) + """
<p>这一节学 essere 作助动词时的一个规则：分词要和主语一致。顺便看看但丁的韵脚是怎么排的。</p>
<h4>一、主语可以放在后面</h4>
<p>[[Allor fu la paura un poco queta]]：于是恐惧稍稍平静了。主语 la paura 放在了动词 fu 后面。意大利语的动词词尾已经标明人称，语序就很自由：主语前置、后置都可以。</p>
<p>找主语的办法：先找变位动词（fu），再找一个和它人称、数一致的名词（la paura，第三人称单数）。</p>
<h4>二、essere + 分词：分词跟主语一致</h4>
<p>[[che{rel} nel lago del cor m'era durata]]：它（恐惧）在我心湖里已经持续了。era durata 是过去完成时，助动词是 essere。</p>
<p>用 essere 做助动词时，过去分词要和主语性数一致，就像形容词一样：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>主语</th><th>形式</th></tr></thead><tbody>
<tr><td>la paura（阴性单数）</td><td>era durat<b>a</b></td></tr>
<tr><td>il dolore（阳性单数）</td><td>era durat<b>o</b></td></tr>
<tr><td>le paure（阴性复数）</td><td>erano durat<b>e</b></td></tr>
</tbody></table></div>
<div class="tip">这个规则对读诗很有帮助：看分词的词尾，就知道主语是谁。第 13 行 fui … giunto 用 -o，因为主语是男性的“我”。</div>
{{quiz:s1}}
<h4>三、时间状语不需要介词</h4>
<p>[[la notte ch{rel}'i{io}' passai con tanta pieta]]：在我焦苦度过的那一夜里。la notte 前面没有介词，直接作时间状语：整整一夜。</p>
<h4>四、韵脚：三行一组，环环相扣</h4>
<p>把这一节和前一节的行尾放在一起：</p>
<div class="scroll"><table class="tbl"><tbody>
<tr><td>16</td><td>spalle</td><td>A</td></tr><tr><td>17</td><td>pianeta</td><td>B</td></tr><tr><td>18</td><td>calle</td><td>A</td></tr>
<tr><td>19</td><td>queta</td><td>B</td></tr><tr><td>20</td><td>durata</td><td>C</td></tr><tr><td>21</td><td>pieta</td><td>B</td></tr>
</tbody></table></div>
<p>每一节的第一、三行押韵；中间一行的韵，成为下一节第一、三行的韵。这就是三韵句（terza rima），是但丁为《神曲》发明的格律。整部诗就这样一节扣一节地往前走，一万四千多行不断。</p>
<p>为了押 -eta 韵，但丁用了 [[queta]]（= quieta）和 [[pieta]]：pieta 的重音在 e 上，是一个古词形，意思是焦苦。</p>
{{quiz:s2}}
""" + TAIL(19, 21), "quiz": [
 Q("g1", "s1", "这句话的主语是什么？", "Allor fu <<la paura>> un poco queta", ["la paura（恐惧）", "说话的人", "allor"], "主语可以放在动词后面。fu 是第三人称单数，配 la paura。"),
 Q("g2", "s1", "为什么是 durata？", "m'era <<durata>>", ["跟主语 paura（阴性单数）一致", "跟“我”一致", "跟 notte 一致"], "essere 作助动词时，分词和主语一致。主语是关系代词 che，指 paura。"),
 Q("g3", "s1", "如果主语是 le paure，应该怎么写？", "m'era <<durata>>", ["m'erano durate", "m'era durate", "m'erano durata"], "复数主语：助动词用 erano，分词用阴性复数 -e。"),
 Q("g4", "s2", "pieta 是什么意思？", "con tanta <<pieta>>", ["焦苦、痛苦", "怜悯", "虔诚"], "pieta 是古词形，重音在 e 上，和今天的 pietà（怜悯）不同。"),
 Q("g5", "s2", "第 19 行的 queta 和哪两个词押韵？", "un poco <<queta>>", ["pianeta、pieta", "spalle、calle", "durata、affannata"], "三韵句：中间一行的韵（pianeta）成为下一节首尾两行的韵。"),
]})

# ---------------------------------------------------------------- 8
L.append({"id": "t8", "t": "第 22–24 行：逃上岸的人", "de": "E come quei", "min": 40, "html": V(8) + """
<p>《神曲》的第一个明喻。这三行只是半个句子，要到下一节的 così 才接上。这一课学怎样读长明喻，以及反身动词。</p>
<h4>一、come … così：正如……也……</h4>
<p>但丁的明喻常常很长：先用 come（正如）讲一个比喻的场景，讲完了，再用 così（也这样）回到正题。读的时候先找到 così，知道比喻在哪里结束：</p>
<p>[[E come quei che{rel} con lena affannata]] …… （第 25 行）così l'animo mio ……</p>
<p>就像那个……的人，我的心神也这样……</p>
<h4>二、quei：那个人</h4>
<p>[[quei]] = quello，指示代词“那个（人）”，后面跟关系从句 che …：quei che = 那个……的人。这是但丁很常用的说法，今天说 colui che 或 chi。</p>
<div class="scroll"><table class="tbl"><thead><tr><th></th><th>单数</th><th>复数</th></tr></thead><tbody>
<tr><td>阳性</td><td>quello / quel（但丁也写 quei）</td><td>quelli / quei</td></tr>
<tr><td>阴性</td><td>quella</td><td>quelle</td></tr>
</tbody></table></div>
<p>第 14 行的 [[quella valle]]、第 11 行的 [[quel punto]] 都是同一个词。</p>
{{quiz:s1}}
<h4>三、过去分词短语</h4>
<p>[[uscito fuor del pelago a la riva]]：从大海出来到了岸上。uscito 是 uscire（出去）的过去分词，修饰 quei。这一行和上一行的 [[con lena affannata]]（带着急促的呼吸）都是插在中间的描写，主干要跳过它们去找。</p>
<p>[[pelago]] 是文雅词，等于 mare（海）。[[a la riva]] = alla riva。</p>
<h4>四、反身动词：si volge</h4>
<p>[[si volge a l{la}'acqua perigliosa e guata]]：转身望着险恶的水，凝视着。volgersi（转身）是反身动词：动作作用于自己，要带一个“自己”。这个“自己”随人称变化，放在动词前面：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>io</th><th>tu</th><th>lui / lei</th><th>noi</th><th>voi</th><th>loro</th></tr></thead><tbody>
<tr><td>mi volgo</td><td>ti volgi</td><td>si volge</td><td>ci volgiamo</td><td>vi volgete</td><td>si volgono</td></tr>
</tbody></table></div>
<p>第 2 行的 [[mi ritrovai]] 也是反身动词：我发觉自己。</p>
{{quiz:s2}}
<h4>五、明喻里用现在时</h4>
<p>volge、guata 都是现在时。明喻讲的是“一个人通常会怎样”，不是某一次的事，所以用现在时。下一节回到但丁自己，就会换回远过去时。</p>
<p>[[guata]] 是古词，“盯着看”，常带着恐惧。[[perigliosa]] = pericolosa（危险的）。</p>
{{quiz:s3}}
""" + TAIL(22, 24), "quiz": [
 Q("h1", "s1", "这个明喻在哪里回到正题？", "E <<come>> quei che con lena affannata", ["下一节第 25 行的 così", "第 24 行的 guata", "第 23 行的 riva"], "come …… così：正如……也……"),
 Q("h2", "s1", "quei 是什么意思？", "E come <<quei>> che", ["那个人", "他们的", "这里"], "quei = quello，和后面的 che 合起来是“那个……的人”。"),
 Q("h3", "s2", "uscito 修饰谁？", "<<uscito>> fuor del pelago a la riva", ["那个人（quei）", "大海", "岸"], "过去分词短语描写 quei 的状态：从海里出来了。"),
 Q("h4", "s2", "si 是什么？", "<<si>> volge a l'acqua", ["反身代词：他自己", "是的", "如此"], "volgersi = 转身。不带重音的 si 是反身代词，带重音的 sì 才是“如此、是的”。"),
 Q("h5", "s3", "“我转身”怎么说？", "si <<volge>>", ["mi volgo", "si volgo", "mi volge"], "反身代词和动词都要跟着人称变：io → mi volgo。"),
 Q("h6", "s3", "为什么用现在时？", "si volge a l'acqua perigliosa e <<guata>>", ["明喻讲的是通常的情形", "事情现在正在发生", "表示命令"], "明喻描写普遍的场景，所以用现在时。"),
]})

# ---------------------------------------------------------------- 9
L.append({"id": "t9", "t": "第 25–27 行：回望关口", "de": "così l'animo mio", "min": 35, "html": V(9) + """
<p>明喻回到正题。这一节学同一个动词换时态、a + 不定式，以及意大利语不会抵消的双重否定。</p>
<h4>一、volge 和 volse</h4>
<p>上一节明喻里 [[si volge]]（现在时，常态），这一节叙事里 [[si volse]]（远过去时，这一次）。同一个动词 volgersi，换一个时态，就从比喻回到了故事。</p>
<p>volse 是不规则的远过去时，第 6 课的表里见过：volsi（我）、volse（他）。</p>
<h4>二、物主形容词放在后面</h4>
<p>[[così l{lo}'animo mio]]：我的心神。今天一般说 il mio animo，物主形容词在前、加冠词。放在名词后面，语气更重，在诗里和呼语里常见。</p>
<p>[[ch{rel}'ancor fuggiva]]：它仍在逃。fuggiva 是未完成过去时：持续的动作，还在进行。</p>
{{quiz:s1}}
<h4>三、a + 不定式：去做</h4>
<p>[[si volse a retro a rimirar lo passo]]：转向后面，去回望那个关口。这一行有两个 a，作用不同：</p>
<ul><li>a retro：方向，“向后”，今天说 indietro。</li><li>a rimirar：a + 不定式，目的，“去回望”。</li></ul>
<p>[[rimirar]] = rimirare：ri-（再）+ mirare（看）。ri- 是很常用的前缀：ritrovare（重新找到）、ridire（复述）、riprendere（重新开始）、ritornare（返回）。</p>
<h4>四、冠词 lo</h4>
<p>[[lo passo]]：今天说 il passo。现代意大利语里，阳性单数冠词 lo 只用在 s + 辅音、z 等开头的词前（lo studio），其余用 il。但丁的时代没有这么严格。</p>
{{quiz:s2}}
<h4>五、双重否定：越否定越强</h4>
<p>[[che{rel} non lasciò già mai persona viva]]：它从来没有让一个活人离开。non …… mai = 从来不。意大利语的两个否定词不会互相抵消，而是加强：non … mai（从不）、non … niente（什么都不）、non … nessuno（谁都不）。</p>
<p>già mai 是“从来、曾经”的加强说法，今天合写成 giammai。</p>
<p>[[lasciò]]：lasciare 的远过去时“他”，词尾 -ò 带重音。</p>
{{quiz:s3}}
""" + TAIL(25, 27), "quiz": [
 Q("i1", "s1", "volse 是什么时态？", "si <<volse>> a retro", ["远过去时，第三人称单数", "现在时，第三人称单数", "过去分词"], "volgere 的不规则远过去时：volsi、volse。"),
 Q("i2", "s1", "fuggiva 表示什么？", "ch'ancor <<fuggiva>>", ["持续的动作：还在逃", "一次完成的逃跑", "将来要逃"], "未完成过去时（-iva）描写持续、未完成的动作。"),
 Q("i3", "s2", "a rimirar 的 a 表示什么？", "<<a>> rimirar lo passo", ["目的：去回望", "方向：向后", "地点：在"], "a + 不定式表示目的。"),
 Q("i4", "s2", "rimirar 的前缀 ri- 是什么意思？", "a <<rimirar>> lo passo", ["再、回", "不", "向前"], "ri- 表示再一次、回头：rimirare = 回望、再看。"),
 Q("i5", "s3", "non … mai 是什么意思？", "che <<non>> lasciò già mai persona viva", ["从来没有", "并非从来没有", "有时"], "意大利语双重否定是加强，不是抵消。"),
 Q("i6", "s3", "lasciò 的主语是谁？", "che non <<lasciò>> già mai persona viva", ["关口（che 指 passo）", "我", "心神"], "-ò 是远过去时第三人称单数；che 指前面的 passo。"),
]})

# ---------------------------------------------------------------- 10
L.append({"id": "t10", "t": "第 28–30 行：最难的一行", "de": "Poi ch'èi posato", "min": 40, "html": V(10) + """
<p>这一节有第一歌里争论最多的一行。语法上，这一课把定冠词全部学完，再学比较级。</p>
<h4>一、èi = ebbi</h4>
<p>[[Poi ch{cong}'èi posato un poco il corpo lasso]]：在我让疲惫的身体稍作休息之后。èi 是 ebbi 的古体，avere 的远过去时“我”。èi posato 和第 13 行的 fui giunto 一样，是先过去时，跟在 poi che 后面。</p>
<p>avere 的远过去时：ebbi、avesti、ebbe、avemmo、aveste、ebbero。</p>
{{quiz:s1}}
<h4>二、定冠词全表</h4>
<p>第一歌里已经见过所有的定冠词形式，现在把它们放在一起：</p>
<div class="scroll"><table class="tbl"><thead><tr><th></th><th>辅音前</th><th>s + 辅音、z 前</th><th>元音前</th></tr></thead><tbody>
<tr><td>阳性单数</td><td>il（il corpo）</td><td>lo</td><td>l'（l'animo）</td></tr>
<tr><td>阳性复数</td><td>i</td><td>gli</td><td>gli</td></tr>
<tr><td>阴性单数</td><td>la（la piaggia）</td><td>la</td><td>l'（l'acqua、l'erta）</td></tr>
<tr><td>阴性复数</td><td>le（le spalle）</td><td>le</td><td>le / l'（l'altre）</td></tr>
</tbody></table></div>
<p>但丁还有一个今天不用的写法：'l。[[sì che{cong} 'l{il} piè fermo]]：前一个词以元音结尾时，il 的 i 被吞掉，撇号写在前面。'l = il。</p>
{{quiz:s2}}
<h4>三、sì che：以至于</h4>
<p>[[sì che{cong} 'l{il} piè fermo sempre era 'l{il} più basso]]：以至于站稳的脚总是在低处。sì che 和 tanto … che 一样引出结果。带重音的 sì 是“如此”，不带重音的 si 是“自己”。</p>
<h4>四、比较级：più</h4>
<p>[['l{il} più basso]]：更低的那一个（两只脚里）。意大利语的比较级很简单：più + 形容词 = 更……；冠词 + più + 形容词 = 最……：</p>
<div class="scroll"><table class="tbl"><tbody>
<tr><td>basso</td><td>低的</td></tr><tr><td>più basso</td><td>更低的</td></tr><tr><td>il più basso</td><td>最低的；（两者中）低的那个</td></tr>
</tbody></table></div>
<h4>五、这一行到底什么意思</h4>
<p>字面上：上坡时，承重的那只脚总是在后、在下。说明他在往上爬，很慢、很吃力。</p>
<p>寓意上：中世纪神学有“灵魂的两只脚”的说法，一只是理智，一只是意志或爱欲。站稳的那只拖在下面：理智想往上走，爱欲还牵在地上。所以光凭自己，爬不上这座山。精读的“注解”里写了更多。</p>
<p>[[ripresi via per{in} la piaggia diserta]]：ripresi 是 riprendere 的不规则远过去时，“我重新上路”。</p>
{{quiz:s3}}
""" + TAIL(28, 30), "quiz": [
 Q("j1", "s1", "èi 今天怎么写？", "Poi ch'<<èi>> posato", ["ebbi", "ero", "ho"], "èi 是 ebbi 的古体，avere 的远过去时“我”。"),
 Q("j2", "s1", "ripresi 是什么意思？", "<<ripresi>> via", ["我重新开始（上路）", "他重新开始", "重新开始的"], "riprendere 的不规则远过去时，第一人称单数。"),
 Q("j3", "s2", "'l 是什么？", "sì che <<'l>> piè fermo", ["定冠词 il", "代词 lo（它）", "介词 al"], "'l = il，前一个词以元音结尾时 i 被省掉。"),
 Q("j4", "s2", "l'acqua 的 l' 原来是哪个冠词？", "a <<l'>>acqua", ["la", "il", "le"], "acqua 是阴性单数，冠词 la 在元音前省成 l'。"),
 Q("j5", "s3", "il più basso 是什么意思？", "era 'l <<più>> basso", ["（两只脚里）低的那只", "更高的", "非常低"], "冠词 + più + 形容词 = 最……，两者之中就是“较……的那个”。"),
 Q("j6", "s3", "sì che 引出什么？", "<<sì>> che 'l piè fermo", ["结果", "原因", "条件"], "sì che = 以至于，和 tanto … che 一样。"),
]})

# ---------------------------------------------------------------- 11
L.append({"id": "t11", "t": "第 31–33 行：豹", "de": "Ed ecco", "min": 35, "html": V(11) + """
<p>第一只野兽出现。这一节的语法不难，正好用来总结古今词形的规律：学会了这几条，但丁书里大部分“怪词”都能自己认出来。</p>
<h4>一、ecco：看哪</h4>
<p>[[Ed ecco, quasi al cominciar de l{la}'erta,]]：看哪，几乎就在陡坡开始的地方。ecco 引出眼前突然出现的东西，后面直接跟名词，不需要动词：ecco una lonza = 看，一只豹。</p>
<p>[[Ed]] = e：在元音前加一个 d，读起来不卡。同样还有 ad（= a）、od（= o）。</p>
<h4>二、不定式当名词</h4>
<p>[[al cominciar]]：在开始处。不定式前面加上冠词，就变成名词：il cominciare（开始）、il parlare（说话）。al = a + il。</p>
{{quiz:s1}}
<h4>三、副词放在后面</h4>
<p>[[una lonza leggiera e presta molto]]：一只轻捷而极其迅疾的豹。molto（很）一般放在形容词前（molto presta），这里为了押韵放到了后面，和第 34 行的 volto、第 36 行的 vòlto 押韵。</p>
<p>molto 作副词时不变形；作形容词“很多的”时要变：molta paura、molte volte。</p>
<h4>四、古今词形的规律</h4>
<p>到这里，第一歌里的古词形已经见过不少。它们大多有规律：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>规律</th><th>但丁</th><th>今天</th></tr></thead><tbody>
<tr><td>截尾：l、n、r 后去掉 -o、-e</td><td>[[cammin]]、[[pensier]]、[[cor]]</td><td>cammino、pensiero、cuore</td></tr>
<tr><td>i 和 e 互换</td><td>[[diserta]]、[[intrai]]</td><td>deserta、entrai</td></tr>
<tr><td>o 和 u 互换</td><td>[[macolato]]</td><td>maculato</td></tr>
<tr><td>v 和 p 互换</td><td>[[coverta]]</td><td>coperta</td></tr>
<tr><td>单辅音和双辅音</td><td>[[rinova]]</td><td>rinnova</td></tr>
<tr><td>省掉 -v-</td><td>[[avea]]、[[partia]]</td><td>aveva、partiva</td></tr>
<tr><td>多一个 i</td><td>[[leggiera]]</td><td>leggera</td></tr>
</tbody></table></div>
<div class="tip">遇到查不到的词，按这张表试着“现代化”：换一个元音，补一个辅音，加上词尾。</div>
{{quiz:s2}}
<h4>五、era coverta：状态</h4>
<p>[[che{rel} di pel macolato era coverta]]：它身上覆盖着斑点的毛。era + 过去分词在这里描写状态：豹是“被覆盖着的”。coverta 是阴性单数，和 lonza 一致。di 在这里表示“用……”。</p>
{{quiz:s3}}
""" + TAIL(31, 33), "quiz": [
 Q("k1", "s1", "ecco 后面为什么没有动词？", "Ed <<ecco>>", ["ecco 本身就引出出现的东西", "动词被省略成撇号", "这是命令式"], "ecco + 名词 = 看，……出现了。"),
 Q("k2", "s1", "al cominciar 是什么意思？", "quasi <<al>> cominciar de l'erta", ["在开始处", "为了开始", "开始了"], "冠词 + 不定式 = 名词；al = a + il。"),
 Q("k3", "s2", "macolato 今天怎么写？", "di pel <<macolato>>", ["maculato", "macchiato", "malato"], "o 和 u 互换：macolato → maculato（带斑点的）。"),
 Q("k4", "s2", "coverta 今天怎么写？", "era <<coverta>>", ["coperta", "coverto", "scoperta"], "v 和 p 互换：coverta → coperta，coprire 的过去分词。"),
 Q("k5", "s3", "coverta 为什么是 -a？", "che di pel macolato era <<coverta>>", ["跟 lonza（阴性单数）一致", "跟 pel 一致", "因为是复数"], "che 指 lonza；essere + 分词时，分词跟主语一致。"),
 Q("k6", "s3", "molto 在这里修饰什么？", "leggiera e presta <<molto>>", ["presta（迅疾的）", "lonza", "volto"], "副词 molto 修饰形容词 presta：极其迅疾。为押韵放在了后面。"),
]})

# ---------------------------------------------------------------- 12
L.append({"id": "t12", "t": "第 34–36 行：拦路，与全段通读", "de": "e non mi si partia", "min": 50, "html": V(12) + """
<p>最后一课。学两个小代词连用、essere per + 不定式，然后把第 1–36 行从头读一遍。</p>
<h4>一、mi si：两个小代词连用</h4>
<p>[[e non mi si partia dinanzi al volto]]：它不肯从我的脸前离开。两个小代词放在动词前：</p>
<ul><li>si：属于 partirsi（离开）这个反身动词，古代常用反身形式。</li><li>mi：“我的”，和第 15 行的 m'avea … il cor 一样，表示脸是谁的。</li></ul>
<p>意大利语的小代词（mi、ti、si、ci、vi、lo、la、ne……）都贴在变位动词前面，两个连用时有固定的顺序。读的时候不必背规则，只要把它们一个个拆开，问：这个是“自己”，那个是“我的 / 给我”。</p>
<p>[[partia]] = partiva，未完成过去时：豹一直不走。</p>
{{quiz:s1}}
<h4>二、anzi：反而</h4>
<p>[[anzi 'mpediva tanto il mio cammino]]：反而那样挡住我的路。anzi 纠正前面的否定：不但不走，反而……。</p>
<p>'mpediva 这种撇号在词首的写法，第 1 课见过：前一个词 anzi 以元音结尾，impediva 的 i 被省掉。'mpediva = impediva。</p>
<p>[[il mio cammino]]：今天的意大利语，物主形容词前要加冠词。</p>
<h4>三、essere per + 不定式：正要</h4>
<p>[[ch{cong}'i{io}' fui per ritornar più volte vòlto]]：以至于我好几次转过身、正要回去。fui per ritornar = 我正要回去，essere per + 不定式表示“即将、正要”。</p>
<p>[[più volte]]：好几次。[[vòlto]]：volgere 的过去分词，“转过身的”，修饰“我”。</p>
{{quiz:s2}}
<h4>四、同音韵</h4>
<p>第 32、34、36 行押韵：molto、volto、vòlto。后两个拼写几乎一样：</p>
<div class="scroll"><table class="tbl"><tbody>
<tr><td>[[volto]]</td><td>名词，脸</td><td>o 读开口音</td></tr>
<tr><td>[[vòlto]]</td><td>volgere 的过去分词，转过身的</td><td>本站依校订本标出重音符号</td></tr>
</tbody></table></div>
<p>同一个拼写、不同意思的词互相押韵，叫同音韵（rima equivoca）。但丁把“面对”和“转身”押在一起：豹挡在脸前，人就转身了。</p>
{{quiz:s3}}
<h4>五、通读第 1–36 行</h4>
<p>到这里，第一歌前 36 行用到的语法都学过了。回到精读，按下面的顺序把全段读一遍：</p>
<ol class="steps"><li>关掉行间释义，打开“听全文”，跟着听一遍，不看译文。</li><li>每一节先自己说出主干：谁，做了什么。说不出来的，点开“语法”。</li><li>找出所有远过去时（-ai、-ò、vidi、fui、volse、ripresi），连起来就是情节。</li><li>找出所有未完成过去时（era、terminava、fuggiva、partia、'mpediva），它们是背景。</li><li>最后打开“注解”，读一遍典故。</li></ol>
<p>第一歌后面还有一百行：时间和季节给了但丁希望，狮子和母狼把他逼回低处，维吉尔出现。</p>
""" + TAIL(34, 36), "quiz": [
 Q("l1", "s1", "si 属于哪个动词？", "non mi <<si>> partia", ["partirsi（离开）", "sapere", "essere"], "partirsi 是反身形式的“离开”。"),
 Q("l2", "s1", "partia 今天怎么写？", "non mi si <<partia>>", ["partiva", "partì", "parte"], "省掉了未完成过去时的 -v-：partia = partiva。"),
 Q("l3", "s2", "'mpediva 补回来是什么？", "anzi <<'mpediva>>", ["impediva", "empediva", "mpediva 就是原形"], "撇号在词首：前一个词以元音结尾，省掉了 impediva 的 i。"),
 Q("l4", "s2", "fui per ritornar 是什么意思？", "ch'i' fui <<per>> ritornar", ["我正要回去", "我为了回去而存在", "我回去了"], "essere per + 不定式 = 正要做某事。"),
 Q("l5", "s3", "vòlto 是什么意思？", "più volte <<vòlto>>", ["转过身的", "脸", "好几次"], "vòlto 是 volgere 的过去分词；volto 是名词“脸”。"),
 Q("l6", "s3", "molto、volto、vòlto 是第几行？", "presta <<molto>>", ["第 32、34、36 行", "第 31、33、35 行", "第 34、35、36 行"], "三韵句：每节中间一行的韵，成为下一节首尾两行的韵。"),
]})
