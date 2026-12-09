# Source for lessons.json: run `python3 courses/it-basics/lessons.src.py` to regenerate.
# [[…]] = clickable example, taken from the Inferno text (same annotation as the text);
# {{quiz:sN}} = place the quiz items with "sec": "sN" here. <<…>> marks the word a quiz item asks about.
import json, pathlib

L = []

# ---------------------------------------------------------------- 1
L.append({"id": "pron", "t": "字母、发音与省音", "de": "Lettere e suoni", "min": 45, "html": """
<p>意大利语几乎是“怎么写就怎么读”：每个字母都发音，词尾没有不发音的字母，规则也比英语少得多。这一课把读音规则一次讲完，再讲但丁书里最常见的写法：省音的撇号。点任何一个意大利语词都能听到读音，多点几次。</p>
<h4>一、五个元音</h4>
<div class="scroll"><table class="tbl"><thead><tr><th>字母</th><th>读音（近似）</th><th>《地狱篇》里的例子</th></tr></thead><tbody>
<tr><td>a</td><td>“啊”</td><td>[[vita]] · [[paura]] · [[amara]]</td></tr>
<tr><td>e</td><td>“诶”，有开口和闭口两种，初学可以不分</td><td>[[selva]] · [[pensier]] · [[sempre]]</td></tr>
<tr><td>i</td><td>“衣”</td><td>[[vidi]] · [[ritrovai]]</td></tr>
<tr><td>o</td><td>“哦”，也分开口闭口</td><td>[[colle]] · [[volto]] · [[sonno]]</td></tr>
<tr><td>u</td><td>“乌”</td><td>[[oscura]] · [[dura]] · [[punto]]</td></tr>
</tbody></table></div>
<p>元音永远读清楚，不会弱化成英语那样含糊的音。<b>每个元音都单独成音</b>：paura 读 pa-u-ra，三个音节。</p>
<h4>二、c 和 g：看后面的元音</h4>
<p>这是唯一需要专门记的规则，汉语拼音的直觉在这里会帮倒忙。</p>
<div class="scroll"><table class="tbl"><thead><tr><th>写法</th><th>读音</th><th>例子</th></tr></thead><tbody>
<tr><td>c + a / o / u</td><td>[k]，像“卡”</td><td>[[cosa]] · [[colle]] · [[cammin]]</td></tr>
<tr><td>c + e / i</td><td>[tʃ]，像“七”</td><td>[[cominciar]]：co-min-ciar，第一个 c 读 [k]，ci 读“七”</td></tr>
<tr><td>ch + e / i</td><td>[k]：加 h 是为了保持“卡”音</td><td>[[ché]] · [[ecco]] 里的 cc 读 [kk]</td></tr>
<tr><td>g + a / o / u</td><td>[g]</td><td>[[lago]] · [[guardai]]</td></tr>
<tr><td>g + e / i</td><td>[dʒ]，像“机”</td><td>[[già]] · [[leggera]] · [[selvaggia]] · [[raggi]]</td></tr>
</tbody></table></div>
<div class="tip">ci、gi 后面再跟一个元音时，i 只是一个标记，自己不发音：già 读“架”，selvaggia 读 sel-vad-ja，raggi 读 rad-ji。</div>
<p>其他几个特殊组合：<b>gn</b> 像“娘”的声母，<b>gl + i</b> 是舌面边音（像“利亚”连读），<b>sc + e / i</b> 像“诗”，<b>z</b> 读 [ts] 或 [dz]：[[mezzo]] 读 med-dzo。<b>h</b> 永远不发音：[[ho]] 就读 o。</p>
{{quiz:s1}}
<h4>三、双辅音：要停一下</h4>
<p>两个相同的辅音要读得更长，像日语的促音：前一个音节收住，停一拍，再读后一个音节。意思可以因此不同。</p>
<p>[[smarrita]] · [[colle]] · [[sonno]] · [[abbandonai]] · [[affannata]] · [[ecco]]</p>
<h4>四、重音和重音符号</h4>
<p>大多数词的重音在倒数第二个音节：[[vita]] VI-ta，[[oscura]] o-SCU-ra，[[paura]] pa-U-ra。重音落在<b>最后一个音节</b>时，必须写重音符号。</p>
<p>重音符号还能区分两个拼写相同的词，读但丁时一定要看清楚：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>带重音</th><th>不带重音</th></tr></thead><tbody>
<tr><td>[[è]] 是</td><td>[[e]] 和</td></tr>
<tr><td>[[ché]] 因为</td><td>[[che]] 那个；以至于</td></tr>
<tr><td>[[là]] 那里</td><td>[[la]] 冠词</td></tr>
<tr><td>[[sì]] 如此</td><td>[[si]] 自己</td></tr>
<tr><td>[[vòlto]] 转过身</td><td>[[volto]] 脸</td></tr>
</tbody></table></div>
{{quiz:s2}}
<h4>五、省音：撇号是省掉的元音</h4>
<p>两个元音碰在一起时，意大利语常常省掉一个，用撇号 ' 表示。现代意大利语也这样做（l'acqua），但丁用得更多。读的时候，<b>撇号的位置就是一个被省掉的元音</b>，把它补回来就是完整的词：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>但丁写</th><th>补回来</th><th>省掉的</th></tr></thead><tbody>
<tr><td>[[Tant' è amara]]</td><td>tanto è amara</td><td>tanto 的 o</td></tr>
<tr><td>[[ch{rel}'i{io}' vi trovai]]</td><td>che io vi trovai</td><td>che 的 e，io 的 o</td></tr>
<tr><td>[[v'ho scorte]]</td><td>vi ho scorte</td><td>vi 的 i</td></tr>
<tr><td>[[d'un colle]]</td><td>di un colle</td><td>di 的 i</td></tr>
<tr><td>[[l{la}'acqua]]</td><td>la acqua</td><td>la 的 a</td></tr>
<tr><td>[[che{cong} 'l{il} piè fermo]]</td><td>che il piè fermo</td><td>il 的 i（撇号在前）</td></tr>
<tr><td>[[anzi 'mpediva]]</td><td>anzi impediva</td><td>impediva 的 i（撇号在前）</td></tr>
</tbody></table></div>
<p>撇号在词尾，省的是这个词最后的元音；撇号在词首，省的是这个词开头的元音。网站上点 ch、i、l 这些“半个词”，词卡会告诉你它原来是什么。</p>
<h4>六、截尾：词尾的 -o、-e 不见了</h4>
<p>还有一种省略不写撇号：在辅音 l、n、r 后面，词尾的 -o 或 -e 直接去掉。诗人用它来凑音节数（第 12 课讲诗律）。</p>
<p>[[cammin]] = cammino · [[pensier]] = pensiero · [[dir]] = dire · [[ben]] = bene · [[cor]] = cuore · [[allor]] = allora</p>
<div class="tip">遇到一个查不到的、以 l、n、r 结尾的词，试着在后面补上 -o、-e 或 -a。不定式尤其常见：trattar、ridir、rimirar、cominciar、ritornar，补上 -e 就是词典里的形式。</div>
{{quiz:s3}}
<h4>小结</h4>
<ul><li>元音读清楚，每个都单独成音。</li><li>c、g 在 e、i 前变软（七、机），在 a、o、u 前是硬音；加 h 保持硬音。</li><li>双辅音要停一拍。</li><li>重音符号区分 è / e、ché / che、là / la、sì / si。</li><li>撇号 = 省掉的元音，补回来就是完整的词；l、n、r 后面的 -o、-e 常常直接去掉。</li></ul>
<p>学完这一课，可以试着朗读《地狱篇》第一歌第 1–3 行，先不管意思，把每个音读出来。</p>
""", "quiz": [
 {"id": "p1", "sec": "s1", "de": "<<già>> vestite", "opts": ["读“架”（[dʒ]）", "读“嘎”（[g]）"], "ans": 0, "why": "g 在 i 前读软音 [dʒ]；后面还有元音 a，i 就只是标记，不单独发音。"},
 {"id": "p2", "sec": "s1", "de": "<<colle>>", "opts": ["c 读 [k]", "c 读“七”"], "ans": 0, "why": "c 在 o 前是硬音 [k]。"},
 {"id": "p3", "sec": "s1", "de": "<<ché>> la diritta via", "opts": ["ch 读 [k]", "ch 读“七”"], "ans": 0, "why": "ch 永远是 [k]，h 的作用就是让 c 在 e、i 前保持硬音。"},
 {"id": "p4", "sec": "s2", "de": "Tant' <<è>> amara", "opts": ["是", "和"], "ans": 0, "why": "带重音的 è 是 essere 的“是”；不带重音的 e 才是“和”。"},
 {"id": "p5", "sec": "s2", "de": "<<là>> dove terminava quella valle", "opts": ["那里", "冠词“这”"], "ans": 0, "why": "带重音的 là 是副词“那里”；冠词是不带重音的 la。"},
 {"id": "p6", "sec": "s3", "de": "<<v'>>intrai", "opts": ["vi（在那里）", "voi（你们）"], "ans": 0, "why": "v' 是 vi 省掉了 i：v'intrai = vi entrai，我进到那里。"},
 {"id": "p7", "sec": "s3", "de": "<<cor>>", "opts": ["cuore（心）", "corpo（身体）"], "ans": 0, "why": "cor 是 cuore 的古体截尾形式。corpo 在第 28 行另有出现，没有省略。"}
]})

# ---------------------------------------------------------------- 2
L.append({"id": "nouns", "t": "名词：阴阳性和单复数", "de": "Il nome", "min": 45, "html": """
<p>意大利语的每个名词都有性：阳性或阴性。没有中性，这比德语简单。性决定了前面用什么冠词、后面的形容词用什么词尾，所以读的时候要随时知道一个名词是阳性还是阴性。好在词尾大多会告诉你。</p>
<h4>一、看词尾猜性</h4>
<div class="scroll"><table class="tbl"><thead><tr><th>词尾</th><th>性</th><th>例子</th></tr></thead><tbody>
<tr><td>-o</td><td>几乎都是阳性</td><td>[[mezzo]] · [[lago]] · [[corpo]] · [[sonno]]</td></tr>
<tr><td>-a</td><td>大多是阴性</td><td>[[vita]] · [[selva]] · [[via]] · [[paura]] · [[cosa]]</td></tr>
<tr><td>-e</td><td>两种都有，要单独记</td><td>阳性 [[colle]]、阴性 [[valle]]、[[notte]]、[[morte]]</td></tr>
</tbody></table></div>
<div class="tip">-a 结尾的阳性名词是少数，但《地狱篇》第 17 行就有一个：[[del pianeta]]（行星）。来自希腊语的 -ma、-ta 词常常是阳性。看见 il / del 这些阳性冠词在 -a 词前面，就知道遇到了例外。</div>
<h4>二、复数：换最后一个元音</h4>
<p>意大利语的复数不加 -s，而是把词尾元音换掉：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>单数</th><th>复数</th><th>例子</th></tr></thead><tbody>
<tr><td>-o（阳性）</td><td>-i</td><td>il raggio → [[raggi]]</td></tr>
<tr><td>-a（阴性）</td><td>-e</td><td>la cosa → [[cose]] · la spalla → [[spalle]] · la volta → [[volte]]</td></tr>
<tr><td>-e（两性）</td><td>-i</td><td>la notte → notti · il colle → colli</td></tr>
</tbody></table></div>
<p>所以看到一个以 -i 结尾的名词，多半是阳性复数或 -e 词的复数；以 -e 结尾的，可能是阴性复数，也可能是 -e 词的单数，要看冠词。</p>
{{quiz:s1}}
<h4>三、形容词要跟着名词变</h4>
<p>形容词和名词的性数一致，词尾也是 -o / -a / -i / -e 这一套。阴性单数名词配 -a 结尾的形容词：</p>
<p>[[selva oscura]] · [[selva selvaggia]] · [[la diritta via]] · [[cosa dura]] · [[persona viva]]</p>
<p>阴性复数名词配 -e：[[le sue spalle]] · [[l{le}'altre cose]]</p>
<p>以 -e 结尾的形容词，单数阴阳同形：[[forte]]、[[verace]]。</p>
<div class="tip">形容词一般放在名词后面：selva oscura（森林 幽暗的）。放在前面的往往带感情色彩或者是诗的语序：la diritta via、la verace via。</div>
<h4>四、过去分词也要一致</h4>
<p>这一点对读但丁特别有用：过去分词经常像形容词一样，跟它描写的名词一致。看词尾就能知道它在说谁。</p>
<p>[[la diritta via era smarrita]]：smarrita 是阴性单数，说的是 via。</p>
<p>[[vestite già de{dei}' raggi]]：vestite 是阴性复数，所以它修饰的是上一行的 spalle，不是“我”。</p>
<p>[[una lonza … che{rel} di pel macolato era coverta]]：coverta 是阴性单数，说的是 lonza。</p>
{{quiz:s2}}
<h4>小结</h4>
<ul><li>-o 阳性，-a 阴性，-e 两种都有；il pianeta 这类例外看冠词。</li><li>复数换元音：-o → -i，-a → -e，-e → -i。</li><li>形容词、过去分词和名词的性数一致；看词尾就能找到它修饰的是谁。</li></ul>
""", "quiz": [
 {"id": "n1", "sec": "s1", "de": "l'altre <<cose>>", "opts": ["阴性复数", "阳性单数", "阴性单数"], "ans": 0, "why": "cosa 是阴性，复数把 -a 换成 -e：cose。"},
 {"id": "n2", "sec": "s1", "de": "de' <<raggi>>", "opts": ["阳性复数", "阴性复数"], "ans": 0, "why": "raggio 是阳性，复数 -o 变 -i。"},
 {"id": "n3", "sec": "s1", "de": "del <<pianeta>>", "opts": ["阳性", "阴性"], "ans": 0, "why": "前面是 del（= di + il），il 是阳性冠词。pianeta 是 -a 结尾的阳性名词。"},
 {"id": "n4", "sec": "s2", "de": "che di pel macolato era <<coverta>>", "opts": ["说的是豹（lonza）", "说的是毛（pel）"], "ans": 0, "why": "coverta 是阴性单数，pel 是阳性，所以 coverta 只能跟阴性的 lonza 一致：豹被斑点毛皮覆盖。"},
 {"id": "n5", "sec": "s2", "de": "<<vestite>> già de' raggi del pianeta", "opts": ["说的是山肩（spalle）", "说的是“我”"], "ans": 0, "why": "vestite 是阴性复数，只有 spalle 符合。"}
]})

# ---------------------------------------------------------------- 3
L.append({"id": "art", "t": "冠词，以及介词和冠词连写", "de": "Articoli e preposizioni", "min": 60, "html": """
<p>意大利语的冠词比德语少，只看性和数，没有格。但冠词会和前面的介词粘在一起，变成 del、nel、al 这样的小词。第一歌第一行就有两个，这是初学读意大利语最大的拦路虎。</p>
<h4>一、定冠词</h4>
<div class="scroll"><table class="tbl"><thead><tr><th></th><th>阳性</th><th>阴性</th></tr></thead><tbody>
<tr><td>单数，辅音前</td><td>[[il]]（但丁也常用 [[lo]]）</td><td>[[la]]</td></tr>
<tr><td>单数，元音前</td><td>l' ：[[l{lo}'animo]]</td><td>l' ：[[l{la}'acqua]]、[[l{la}'erta]]</td></tr>
<tr><td>复数</td><td>i / gli</td><td>[[le]]：[[le sue spalle]]</td></tr>
</tbody></table></div>
<p>现代意大利语中，lo 只用在 s + 辅音、z 等开头的阳性词前（lo studio），其余用 il。但丁的时代没有这么严格：[[lo passo]] 今天要说 il passo。</p>
<div class="tip">'l 是 il 的另一种省音：前一个词以元音结尾时，il 的 i 被吞掉，撇号写在前面。[[sì che{cong} 'l{il} piè fermo sempre era 'l{il} più basso]] = sì che il piè fermo sempre era il più basso。</div>
<h4>二、不定冠词</h4>
<p>阳性 [[un]]（s + 辅音前用 uno），阴性 [[una]]，元音前写 un'。[[una selva oscura]] · [[d'un colle]] · [[una lonza]]</p>
{{quiz:s1}}
<h4>三、介词和冠词连写</h4>
<p>五个最常用的介词 di、a、da、in、su，后面跟定冠词时会粘成一个词。规则是：介词 + 冠词，di 变 de-，in 变 ne-。</p>
<div class="scroll"><table class="tbl"><thead><tr><th></th><th>+ il</th><th>+ la</th><th>+ i</th><th>+ le</th><th>+ l'</th></tr></thead><tbody>
<tr><td>di（的）</td><td>[[del]]</td><td>della</td><td>dei / [[de{dei}']]</td><td>delle</td><td>dell'</td></tr>
<tr><td>a（到、在）</td><td>[[al]]</td><td>alla</td><td>ai</td><td>alle</td><td>all'</td></tr>
<tr><td>in（在……里）</td><td>[[nel]]</td><td>nella</td><td>nei</td><td>nelle</td><td>nell'</td></tr>
</tbody></table></div>
<p>da（从）和 su（在……上）同理：dal、dalla、sul、sulla。</p>
<p>读的时候反过来拆：看到 del，就想“di + il”，也就是“……的”加上一个阳性单数名词。</p>
<p>[[Nel mezzo del cammin]] = in il mezzo di il cammino：在 路 的 中间。</p>
<p>[[nel lago del cor]] = in il lago di il cuore：在 心 的 湖 里。</p>
<p>[[al piè d'un colle]] = a il piede di un colle：在 一座山丘 的 脚 下。</p>
{{quiz:s2}}
<h4>四、但丁分开写的情况</h4>
<p>但丁的抄本常常把介词和冠词分开写，现代版本保留了这种写法。拆开的反而容易认：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>但丁</th><th>现代</th></tr></thead><tbody>
<tr><td>[[de l{le}'altre cose]]</td><td>delle altre cose</td></tr>
<tr><td>[[a la riva]]</td><td>alla riva</td></tr>
<tr><td>[[a l{la}'acqua]]</td><td>all'acqua</td></tr>
<tr><td>[[de l{la}'erta]]</td><td>dell'erta</td></tr>
<tr><td>[[de{dei}' raggi]]</td><td>dei raggi</td></tr>
</tbody></table></div>
<h4>五、物主形容词前的冠词</h4>
<p>现代意大利语说“我的路”要加冠词：[[il mio cammino]]。物主形容词跟名词的性数走，不跟“我”走：nostra vita（vita 阴性），le sue spalle（spalle 阴性复数，sue = 它的）。诗里常常省掉冠词（[[di nostra vita]]），或者把物主形容词放到名词后面（[[l{lo}'animo mio]]）。</p>
{{quiz:s3}}
<h4>小结</h4>
<ul><li>定冠词：il / lo / l'，la / l'，i / gli，le。不定冠词：un / uno，una。</li><li>介词 + 冠词粘在一起：del = di + il，nel = in + il，al = a + il。看到就拆开。</li><li>但丁常分开写：de l'、a la，读起来更容易。</li><li>物主形容词跟名词的性数一致。</li></ul>
""", "quiz": [
 {"id": "a1", "sec": "s1", "de": "<<lo>> passo", "opts": ["定冠词，阳性单数", "宾格代词“它”"], "ans": 0, "why": "lo 后面跟着名词 passo，是冠词。现代意大利语这里用 il。"},
 {"id": "a2", "sec": "s2", "de": "<<nel>> lago del cor", "opts": ["in + il", "ne + il", "in + la"], "ans": 0, "why": "nel = in + il。lago 是阳性单数。"},
 {"id": "a3", "sec": "s2", "de": "quasi <<al>> cominciar de l'erta", "opts": ["a + il", "a + la"], "ans": 0, "why": "al = a + il。不定式 cominciar 前加了冠词，变成名词“开始”。"},
 {"id": "a4", "sec": "s2", "de": "vestite già <<de'>> raggi", "opts": ["dei = di + i", "della = di + la"], "ans": 0, "why": "raggi 是阳性复数，冠词是 i；di + i = dei，省音写成 de'。"},
 {"id": "a5", "sec": "s3", "de": "le <<sue>> spalle", "opts": ["因为 spalle 是阴性复数", "因为说话人是女性"], "ans": 0, "why": "物主形容词跟它修饰的名词一致，和“谁的”无关。这里是“它（山丘）的肩膀”。"}
]})

# ---------------------------------------------------------------- 4
L.append({"id": "verbs", "t": "动词：三种变位、essere 和 avere", "de": "Il verbo", "min": 75, "html": """
<p>意大利语的主语经常不写出来，因为动词词尾已经告诉你是谁。第一歌第 2 行 mi ritrovai 就没有“我”，-ai 这个词尾就是“我”。所以读意大利语，看动词词尾就像看主语。</p>
<h4>一、三种变位</h4>
<p>动词按不定式的词尾分三类。词典里查的都是不定式：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>类</th><th>不定式词尾</th><th>本课例子</th></tr></thead><tbody>
<tr><td>第一类</td><td>-are</td><td>trovare、guardare、passare、lasciare（但丁省成 [[trattar]]、[[rimirar]]、[[cominciar]]、[[ritornar]]）</td></tr>
<tr><td>第二类</td><td>-ere</td><td>vedere、volgere、scorgere</td></tr>
<tr><td>第三类</td><td>-ire</td><td>smarrire、fuggire、uscire、impedire、partire</td></tr>
</tbody></table></div>
<div class="tip">但丁的不定式常截掉 -e：[[dir]] = dire，[[ridir]] = ridire。看到以 -ar、-er、-ir 结尾、意思像动作的词，补上 -e 去查。</div>
<h4>二、现在时：六个人称</h4>
<p>以第一类 guardare（看）为例。去掉 -are，加上词尾：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>人称</th><th>-are</th><th>-ere</th><th>-ire</th></tr></thead><tbody>
<tr><td>io 我</td><td>guardo</td><td>volgo</td><td>fuggo</td></tr>
<tr><td>tu 你</td><td>guardi</td><td>volgi</td><td>fuggi</td></tr>
<tr><td>lui / lei 他 / 她</td><td>guarda</td><td>volge</td><td>fugge</td></tr>
<tr><td>noi 我们</td><td>guardiamo</td><td>volgiamo</td><td>fuggiamo</td></tr>
<tr><td>voi 你们</td><td>guardate</td><td>volgete</td><td>fuggite</td></tr>
<tr><td>loro 他们</td><td>guardano</td><td>volgono</td><td>fuggono</td></tr>
</tbody></table></div>
<p>第一歌开头是回忆，现在时不多，但有几处用得很有意思：</p>
<p>[[che{rel} nel pensier rinova la paura]]：现在时。写诗时一想起来，恐惧还在。</p>
<p>[[che{rel} mena dritto altrui per ogne calle]]：现在时。太阳永远在引路，这是普遍的真理。</p>
<p>[[si volge a l{la}'acqua perigliosa e guata]]：现在时。明喻里描写的是“一个人通常会怎样”。</p>
{{quiz:s1}}
<h4>三、essere（是）和 avere（有）</h4>
<p>这两个动词最不规则，也最重要：它们本身是“是”和“有”，又是构成过去时态的助动词。先认识现在时：</p>
<div class="scroll"><table class="tbl"><thead><tr><th></th><th>essere 是</th><th>avere 有</th></tr></thead><tbody>
<tr><td>io</td><td>sono</td><td>[[ho]]</td></tr>
<tr><td>tu</td><td>sei</td><td>hai</td></tr>
<tr><td>lui / lei</td><td>[[è]]</td><td>ha</td></tr>
<tr><td>noi</td><td>siamo</td><td>abbiamo</td></tr>
<tr><td>voi</td><td>siete</td><td>avete</td></tr>
<tr><td>loro</td><td>sono</td><td>hanno</td></tr>
</tbody></table></div>
<p>avere 的 h 不发音，只是为了区分 ho（我有）和 o（或者）、ha（他有）和 a（到）。</p>
<p>[[Tant' è amara]]：它如此苦涩。[[è cosa dura]]：是件难事。</p>
<h4>四、反身动词：mi、si</h4>
<p>有些动词要带一个“自己”：ritrovarsi（发觉自己身在）、volgersi（转身）、partirsi（离开）。词典里写成 -arsi、-ersi、-irsi，用的时候把 si 换成对应人称的代词，放在动词前面：</p>
<p>[[mi ritrovai]]：我（mi）发觉自己。[[si volge]]：他（si）转身。[[si volse]]：（心神）转过身。</p>
<div class="tip">读的时候，看到动词前面有 mi、ti、si、ci、vi，先想到它可能是反身代词“自己”，或者是宾语“我 / 你 / 他……”。第 7 课专门讲这些小代词。</div>
{{quiz:s2}}
<h4>五、不定式的用法</h4>
<p>不定式（-are、-ere、-ire）在句子里常跟在介词后面：</p>
<ul><li>per + 不定式 = 为了：[[per trattar del ben]]</li><li>a + 不定式 = 去做（目的）或“说起来”：[[a dir qual era]]、[[a rimirar lo passo]]</li><li>冠词 + 不定式 = 名词：[[al cominciar]]（在开始处）</li><li>essere per + 不定式 = 正要：[[fui per ritornar]]</li></ul>
{{quiz:s3}}
<h4>小结</h4>
<ul><li>三类动词：-are、-ere、-ire。词典里查不定式。</li><li>主语常省略，看词尾：-o 我，-i 你，-a / -e 他。</li><li>essere、avere 不规则，要背；它们还是助动词。</li><li>反身动词带 mi / si，放在动词前。</li><li>介词 + 不定式：per 为了，a 去，冠词 + 不定式 = 名词。</li></ul>
""", "quiz": [
 {"id": "v1", "sec": "s1", "de": "che nel pensier <<rinova>> la paura", "opts": ["现在时，第三人称单数", "远过去时，第一人称单数"], "ans": 0, "why": "rinnovare 去掉 -are，加 lui 的词尾 -a：rinnova（但丁写单 n）。主语是 che（指森林）。"},
 {"id": "v2", "sec": "s1", "de": "si <<volge>> a l'acqua", "opts": ["volgere，第二类", "volgare，第一类"], "ans": 0, "why": "-e 结尾的 lui 形式（volge）来自 -ere 动词：volgere，转。"},
 {"id": "v3", "sec": "s2", "de": "<<mi>> ritrovai per una selva oscura", "opts": ["反身代词“自己”", "物主“我的”"], "ans": 0, "why": "ritrovarsi 是反身动词，mi 是“我自己”：我发觉自己身在……"},
 {"id": "v4", "sec": "s3", "de": "<<per>> trattar del ben", "opts": ["为了", "穿过"], "ans": 0, "why": "per + 不定式表示目的：为了讲述。"},
 {"id": "v5", "sec": "s3", "de": "ch'i' fui <<per>> ritornar più volte vòlto", "opts": ["正要", "为了"], "ans": 0, "why": "essere per + 不定式 = 正要做某事：我好几次正要回去。"}
]})

# ---------------------------------------------------------------- 5
L.append({"id": "remoto", "t": "远过去时：讲故事的时态", "de": "Il passato remoto", "min": 75, "html": """
<p>《神曲》是一个人讲自己的旅程，叙事的骨架全是远过去时（passato remoto）：我发觉、我离弃、我抬头、我看见。现代口语里它用得少了，但在文学作品里无处不在。所以这里比普通教材更早教它。</p>
<h4>一、规则变化</h4>
<div class="scroll"><table class="tbl"><thead><tr><th>人称</th><th>-are（trovare）</th><th>-ere（credere）</th><th>-ire（partire）</th></tr></thead><tbody>
<tr><td>io</td><td>trov<b>ai</b></td><td>cred<b>ei</b></td><td>part<b>ii</b></td></tr>
<tr><td>tu</td><td>trov<b>asti</b></td><td>cred<b>esti</b></td><td>part<b>isti</b></td></tr>
<tr><td>lui / lei</td><td>trov<b>ò</b></td><td>cred<b>é</b></td><td>part<b>ì</b></td></tr>
<tr><td>noi</td><td>trov<b>ammo</b></td><td>cred<b>emmo</b></td><td>part<b>immo</b></td></tr>
<tr><td>voi</td><td>trov<b>aste</b></td><td>cred<b>este</b></td><td>part<b>iste</b></td></tr>
<tr><td>loro</td><td>trov<b>arono</b></td><td>cred<b>erono</b></td><td>part<b>irono</b></td></tr>
</tbody></table></div>
<p>读《地狱篇》最要紧的是两个形式：<b>-ai = 我做了</b>，<b>-ò = 他做了</b>。第一歌里但丁自己是主角，-ai 遍地都是：</p>
<p>[[mi ritrovai]] · [[ch{rel}'i{io}' vi trovai]] · [[la verace via abbandonai]] · [[guardai in alto]] · [[ch{rel}'i{io}' passai con tanta pieta]]</p>
<p>-ò：[[che{rel} non lasciò già mai persona viva]]（那关口从未让人活着过去）。</p>
<div class="tip">-ò 带重音符号。lasciò（他让）和 lascio（我让，现在时）只差一个重音符号，意思和时态都不同。</div>
{{quiz:s1}}
<h4>二、不规则的远过去时</h4>
<p>很多 -ere 动词的远过去时不规则，但不规则也有规律：只有 io、lui、loro 三个人称不规则，其他人称照常。第一歌里的：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>不定式</th><th>io</th><th>lui</th><th>本课</th></tr></thead><tbody>
<tr><td>essere 是</td><td>fui</td><td>fu</td><td>[[fui al piè d'un colle giunto]] · [[Allor fu la paura un poco queta]]</td></tr>
<tr><td>vedere 看见</td><td>vidi</td><td>vide</td><td>[[vidi le sue spalle]]</td></tr>
<tr><td>volgere 转</td><td>volsi</td><td>volse</td><td>[[si volse a retro]]</td></tr>
<tr><td>riprendere 重新开始</td><td>ripresi</td><td>riprese</td><td>[[ripresi via]]</td></tr>
<tr><td>avere 有</td><td>ebbi（古体 èi）</td><td>ebbe</td><td>[[Poi ch{cong}'èi posato]]</td></tr>
</tbody></table></div>
<div class="tip">不规则的 io 形式大多以 -i 结尾（fui、vidi、volsi、ripresi），lui 形式以 -e 结尾（vide、volse、riprese）。看到一个陌生动词以 -si、-se 结尾，很可能是不规则远过去时，词典会告诉你原形。</div>
{{quiz:s2}}
<h4>三、什么时候用远过去时</h4>
<p>远过去时讲<b>一件完成了的事</b>：它发生了，结束了，故事往下走。把第一歌里的远过去时按顺序连起来，就是情节本身：</p>
<ol class="steps"><li>[[mi ritrovai]]：我发觉自己在森林里</li><li>[[abbandonai]]：（因为）我离弃了正路</li><li>[[fui … giunto]]：我到了山脚</li><li>[[guardai]] … [[vidi]]：我抬头，看见阳光</li><li>[[fu … queta]]：恐惧平息了</li><li>[[si volse]]：心神回头望</li><li>[[ripresi via]]：我重新上路</li></ol>
<p>情节之外的背景、状态（路是迷失的、我睡意昏沉、心神还在逃）用另一个时态：未完成过去时，下一课讲。</p>
{{quiz:s3}}
<h4>小结</h4>
<ul><li>远过去时 = 讲故事、讲完成了的事。</li><li>-ai 我做了，-ò 他做了（-are 动词）。</li><li>不规则的只有 io、lui、loro：fui / fu，vidi / vide，volsi / volse。</li><li>把一段里的远过去时连起来，就是情节的骨架。</li></ul>
""", "quiz": [
 {"id": "r1", "sec": "s1", "de": "<<guardai>> in alto", "opts": ["我望（远过去时）", "他望（远过去时）", "我望（现在时）"], "ans": 0, "why": "-ai 是 -are 动词远过去时 io 的词尾。现在时是 guardo。"},
 {"id": "r2", "sec": "s1", "de": "che non <<lasciò>> già mai persona viva", "opts": ["它让（远过去时，第三人称）", "我让（现在时）"], "ans": 0, "why": "带重音的 -ò 是远过去时 lui 的词尾。主语是 che（指关口）。"},
 {"id": "r3", "sec": "s2", "de": "e <<vidi>> le sue spalle", "opts": ["vedere", "vivere"], "ans": 0, "why": "vidi 是 vedere（看见）的不规则远过去时，第一人称单数。"},
 {"id": "r4", "sec": "s2", "de": "si <<volse>> a retro", "opts": ["volgere，第三人称单数", "volere，第一人称单数"], "ans": 0, "why": "volse 是 volgere 的远过去时，lui 形式。主语是 l'animo mio（我的心神）。"},
 {"id": "r5", "sec": "s3", "de": "<<ripresi>> via per la piaggia diserta", "opts": ["推进情节的事件", "背景描写"], "ans": 0, "why": "远过去时讲情节里一次完成的动作：我重新上路。"}
]})

# ---------------------------------------------------------------- 6
L.append({"id": "imperf", "t": "未完成过去时与复合时态", "de": "Imperfetto e tempi composti", "min": 75, "html": """
<p>上一课的远过去时推动情节，这一课的两种形式负责其余的一切：未完成过去时描写背景和状态，复合时态（助动词 + 过去分词）表示“已经”。学完这一课，第一歌第 1–36 行的动词就全部认识了。</p>
<h4>一、未完成过去时：非常规则</h4>
<div class="scroll"><table class="tbl"><thead><tr><th>人称</th><th>-are</th><th>-ere</th><th>-ire</th></tr></thead><tbody>
<tr><td>io</td><td>termin<b>avo</b></td><td>volg<b>evo</b></td><td>fugg<b>ivo</b></td></tr>
<tr><td>tu</td><td>-avi</td><td>-evi</td><td>-ivi</td></tr>
<tr><td>lui / lei</td><td>termin<b>ava</b></td><td>volg<b>eva</b></td><td>fugg<b>iva</b></td></tr>
<tr><td>noi</td><td>-avamo</td><td>-evamo</td><td>-ivamo</td></tr>
<tr><td>voi</td><td>-avate</td><td>-evate</td><td>-ivate</td></tr>
<tr><td>loro</td><td>-avano</td><td>-evano</td><td>-ivano</td></tr>
</tbody></table></div>
<p>标志就是 <b>-v-</b>：-ava、-eva、-iva。essere 是唯一的例外：ero、eri、[[era]]……（但丁时代第一人称也说 era）。</p>
<p>第一歌里的：[[terminava]] · [[ch{rel}'ancor fuggiva]] · [[anzi 'mpediva]] · [[la diritta via era smarrita]] · [[tant' era pien di sonno]]</p>
<div class="tip">但丁有时省掉 -v-：[[avea]] = aveva，[[partia]] = partiva。看到 -ea、-ia 结尾的动词，补一个 v 试试。</div>
{{quiz:s1}}
<h4>二、两种过去时怎么分工</h4>
<p>同一个过去，意大利语分成两层：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>远过去时</th><th>未完成过去时</th></tr></thead><tbody>
<tr><td>发生了什么（事件）</td><td>当时是什么样（状态、背景）</td></tr>
<tr><td>一次，完成了</td><td>持续的，重复的，还没完的</td></tr>
<tr><td>[[la verace via abbandonai]] 我离弃了正路</td><td>[[la diritta via era smarrita]] 正路（处于）迷失（状态）</td></tr>
<tr><td>[[si volse a retro]] 心神转过身</td><td>[[ch{rel}'ancor fuggiva]] 它还在逃</td></tr>
</tbody></table></div>
<p>第 34–35 行全是未完成过去时：豹子不是挡了一下，而是一直不走、一直挡着：[[e non mi si partia dinanzi al volto]]、[[anzi 'mpediva tanto il mio cammino]]。</p>
{{quiz:s2}}
<h4>三、复合时态：助动词 + 过去分词</h4>
<p>过去分词的规则形式：-are → <b>-ato</b>，-ere → <b>-uto</b>，-ire → <b>-ito</b>。但丁书里很多是不规则的：giunto（giungere）、scorto（scorgere）、compunto（compungere）、vòlto（volgere）、coperto（coprire）。</p>
<p>助动词 avere 或 essere 加上过去分词，表示“已经”。助动词用什么时态，整个就是什么时态的“已经”：</p>
<div class="scroll"><table class="tbl"><thead><tr><th>助动词</th><th>名称</th><th>例子</th></tr></thead><tbody>
<tr><td>现在时</td><td>近过去时：已经做了</td><td>[[v'ho scorte]]：我（在那里）看见了</td></tr>
<tr><td>未完成过去时</td><td>过去完成时：当时已经做了</td><td>[[m'avea di paura il cor compunto]] · [[m'era durata]]</td></tr>
<tr><td>远过去时</td><td>先过去时：做完之后</td><td>[[poi ch{cong}'i{io}' fui al piè d'un colle giunto]] · [[poi ch{cong}'èi posato]]</td></tr>
</tbody></table></div>
<h4>四、用 essere 还是 avere，以及分词的一致</h4>
<p>大多数动词用 avere。表示移动、状态变化的动词（andare、venire、giungere、durare、uscire）和所有反身动词用 essere。</p>
<p>用 essere 时，过去分词要和主语性数一致：[[la paura … m'era durata]]：durata 是阴性单数，因为主语 paura 是阴性单数。</p>
<p>但丁的时代，用 avere 时分词也常和前面的宾语一致：[[l{le}'altre cose ch{rel}'i{io}' v'ho scorte]]：scorte 是阴性复数，跟着 cose。现代意大利语一般说 ho scorto。</p>
<div class="tip">复合时态的两部分常被拆开：[[fui al piè d'un colle giunto]]，[[m'avea di paura il cor compunto]]。看到 fui、era、avea 这些助动词，往后找过去分词，可能要找到行尾。</div>
{{quiz:s3}}
<h4>小结</h4>
<ul><li>未完成过去时的标志是 -v-：-ava、-eva、-iva；但丁有时写 -ea、-ia。</li><li>远过去时讲事件，未完成过去时讲状态和背景。</li><li>助动词 + 过去分词 = “已经”；助动词的时态决定是哪一种“已经”。</li><li>用 essere 时，分词跟主语一致；在但丁书里，用 avere 时分词也常跟前面的宾语一致。</li></ul>
<p>学完第 1–6 课，可以读《地狱篇》第一歌第 1–36 行了。</p>
""", "quiz": [
 {"id": "i1", "sec": "s1", "de": "là dove <<terminava>> quella valle", "opts": ["未完成过去时", "远过去时"], "ans": 0, "why": "-ava 是第一类动词未完成过去时 lui 的词尾。"},
 {"id": "i2", "sec": "s1", "de": "che m'<<avea>> di paura il cor compunto", "opts": ["aveva", "ebbe"], "ans": 0, "why": "avea 是 aveva 省掉了 -v-，未完成过去时。"},
 {"id": "i3", "sec": "s2", "de": "anzi '<<mpediva>> tanto il mio cammino", "opts": ["一直在阻挡（持续）", "挡了一下（一次性）"], "ans": 0, "why": "impediva 是未完成过去时，描写持续的状态：豹子一直挡在路上。"},
 {"id": "i4", "sec": "s3", "de": "la paura … m'era <<durata>>", "opts": ["阴性单数，跟着主语 paura", "阳性单数，跟着 lago"], "ans": 0, "why": "durare 用 essere 做助动词，过去分词和主语 paura 一致。"},
 {"id": "i5", "sec": "s3", "de": "Ma poi ch'i' <<fui>> al piè d'un colle giunto", "opts": ["助动词，要往后找过去分词 giunto", "独立的“我是”"], "ans": 0, "why": "fui … giunto 是先过去时：在我到达山脚之后。分词 giunto 放在了行尾。"}
]})

out = pathlib.Path(__file__).with_name("lessons.json")
out.write_text(json.dumps([{k: (v.strip() if isinstance(v, str) else v) for k, v in l.items()} for l in L], ensure_ascii=False, indent=1) + "\n", encoding="utf8")
print("wrote", out, len(L), "lessons")
