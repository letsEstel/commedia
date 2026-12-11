# Source for lessons.json: run `python3 courses/it-basics/lessons.src.py`.
# One lesson per terzina. [[…]] = clickable, speakable example from the Inferno text.
# Quiz items are written with the correct option FIRST; the script rotates the options so the
# answer does not always sit in the same place.
import json, pathlib, re

L = []
L.append({"id": "t1", "t": "第 1–3 行：幽暗的森林", "de": "Nel mezzo del cammin", "min": 40, "html": """
<p>这门课不先讲语法表。一课只读三行诗，用到什么讲什么。读完这一课，这三行可以不看译文读懂，并且背下来。</p>
<p>[[Nel mezzo del cammin di nostra vita]]</p><p>[[mi ritrovai per{in} una selva oscura,]]</p><p>[[ché la diritta via era smarrita.]]</p>
<p>在我们人生旅程的中途，我发觉自己身在一片幽暗的森林里，因为正路已经迷失。</p>
<h4>一、读音</h4>
<p>意大利语怎么写就怎么读，每个字母都发音。点任何一个词都能听到读音。这三行需要知道的只有五件事。</p>
<div class="scroll"><table class="tbl"><thead><tr><th>写法</th><th>读法</th><th>这三行里</th></tr></thead><tbody>
<tr><td>五个元音</td><td>啊、诶、衣、哦、乌，永远读足，不弱化</td><td>[[vita]] 读“维塔”</td></tr>
<tr><td>zz</td><td>前半拍停住，再放开</td><td>[[mezzo]] 读 <span data-nolink>med-dzo</span></td></tr>
<tr><td>ch</td><td>永远读 <span data-nolink>[k]</span></td><td>[[ché]] 读“凯”</td></tr>
<tr><td>sc 在 a、o、u 前</td><td><span data-nolink>[sk]</span></td><td>[[oscura]] 读 <span data-nolink>o-sku-ra</span></td></tr>
<tr><td>双辅音</td><td>停一拍再放开，像日语的促音</td><td>[[cammin]] · [[diritta]] · [[smarrita]]</td></tr>
</tbody></table></div>
<p>重音一般落在倒数第二个音节：<span data-nolink>VI-ta、o-SCU-ra、smar-RI-ta</span>。落在最后一个音节时必须写出重音符号，所以 [[ché]] 带一撇。[[ritrovai]] 的重音在最后的 <span data-nolink>-vai</span> 上，这是它作为“我做了”的标志，第四节会讲。</p>
{{quiz:s1}}
<h4>二、一行十一个音节</h4>
<p>《神曲》每一行都是十一个音节，最后一个重音固定落在第十个音节上。数一数前两行：</p>
<p class="formula"><span data-nolink>Nel · mez · zo · del · cam · min · di · no · stra · VI · ta</span></p>
<p class="formula"><span data-nolink>mi · ri · tro · vai · per · u · na · sel · va‿o · SCU · ra</span></p>
<p>第二行按词来数有十二个音节。[[selva]] 的词尾元音和 [[oscura]] 的词首元音连成一个音节读，这叫连音。朗读时两个元音都要发出来，只是滑过去不停顿。但丁把 cammino 写成 [[cammin]]，也是为了让第一行正好十一个音节。</p>
<h4>三、nel、del：粘在一起的两个词</h4>
<p>第一行七个词里有两个是合成的：介词碰到定冠词 il，就粘成一个词。</p>
<div class="scroll"><table class="tbl"><thead><tr><th>写出来</th><th>拆开</th><th>意思</th></tr></thead><tbody>
<tr><td>[[nel mezzo]]</td><td>in + il mezzo</td><td>在 那个中间</td></tr>
<tr><td>[[del cammin]]</td><td>di + il cammino</td><td>那条路 的</td></tr>
</tbody></table></div>
<p>di 是“……的”，但语序和中文相反：被修饰的在前，“的”在后。所以这一行要从后往前读：[[nostra vita]]（我们的人生）→ [[del cammin di]]（的路途的）→ [[nel mezzo]]（中途）。</p>
{{quiz:s2}}
<h4>四、ritrovai：主语藏在词尾里</h4>
<p>第二行没有“我”这个词。意大利语的动词词尾已经说明了是谁做的，主语通常不写。</p>
<p>ritrovare（重新找到）去掉 -are，加上 -ai，就是“我……了”，讲的是过去一件已经完成的事。这个时态叫远过去时，是讲故事用的时态，整部《神曲》的情节都靠它推进。之后看到任何以 -ai 结尾的动词，都可以先当成“我做了某事”。</p>
<p>前面的 [[mi]] 是“我自己”。[[mi ritrovai]] 字面是“我重新找到了我自己”，意思是“我回过神来，发现自己在……”。但丁不是走进森林的，是醒过来才发现已经在里面了。</p>
<h4>五、era smarrita：词尾互相呼应</h4>
<p>名词有阴阳性。[[vita]]、[[selva]]、[[via]] 都以 -a 结尾，都是阴性。修饰它们的词要跟着变成 -a：</p>
<p>[[nostra vita]] · [[una selva oscura]] · [[la diritta via era smarrita]]</p>
<p>这对读诗很有用。诗的语序自由，一个形容词可能离它的名词很远，看词尾就知道谁修饰谁。[[smarrita]] 在行尾，隔着 [[era]]，但 -a 告诉你它说的是 [[via]]。</p>
<p>[[era]] 是“是”的过去形式，但和 [[ritrovai]] 不是同一种过去。[[ritrovai]] 是一个事件：那一刻我发觉了。[[era smarrita]] 是当时的状态：路处于迷失之中。事件和状态用两种时态，这是意大利语叙事最基本的分工，后面每一课都会再遇到。</p>
{{quiz:s3}}
<h4>六、换成今天的意大利语</h4>
<p>A metà del cammino della nostra vita mi ritrovai in una selva oscura, perché avevo smarrito la retta via.</p>
<p>对照着看，但丁和今天的差别只有四处：[[cammin]] 少了词尾，[[nostra]] 前面省了冠词，[[per{in}]] 今天说 in，[[ché]] 今天说 perché。七百年前的诗，意大利的中学生今天仍然直接读原文，原因就在这里。</p>
<h4>背诵</h4>
<p>回到这一课开头的三行，点朗读跟着读三遍，再合上屏幕背一遍。这三行是意大利语里最有名的句子。</p>
<p>读一读：去《地狱篇》第一歌，读第 1–3 行，把“语法”和“注解”都点开。</p>
""", "quiz": [
 {"id": "a1", "sec": "s1", "q": "这个词的 ch 怎么读？", "de": "<<ché>> la diritta via", "opts": ["像“凯”的声母", "像“七”的声母", "不发音"], "why": "ch 永远读硬音。h 的作用就是让 c 在 e、i 前保持这个读法。"},
 {"id": "a2", "sec": "s1", "q": "重音落在哪个音节？", "de": "una selva <<oscura>>", "opts": ["倒数第二个", "最后一个", "第一个"], "why": "没有重音符号的词，重音一般在倒数第二个音节。"},
 {"id": "a3", "sec": "s2", "q": "拆开是哪两个词？", "de": "<<Nel>> mezzo", "opts": ["in + il", "ne + il", "non + il"], "why": "介词 in 碰到冠词 il，连写成 nel。"},
 {"id": "a4", "sec": "s2", "q": "在词典里要查哪个形式？", "de": "del <<cammin>>", "opts": ["cammino", "cammina", "cammini"], "why": "截尾去掉的是 -o。前面的 del（di + il）也说明它是阳性单数。"},
 {"id": "a5", "sec": "s2", "q": "这是谁的人生？", "de": "di <<nostra>> vita", "opts": ["我们的", "我的", "你们的"], "why": "nostra 是“我们的”。但丁没有用 mia（我的）。"},
 {"id": "a6", "sec": "s3", "q": "是谁“发觉”？", "de": "mi <<ritrovai>>", "opts": ["我", "他", "森林"], "why": "-ai 是远过去时第一人称单数的词尾，主语“我”不用写出来。"},
 {"id": "a7", "sec": "s3", "q": "它以 -a 结尾，说的是谁？", "de": "ché la diritta via era <<smarrita>>", "opts": ["路（via）", "路途（cammin）", "说话的人"], "why": "smarrita 是阴性单数，和 via 一致。cammin 是阳性；但丁是男性，要说“我迷失了”得用 smarrito。"},
 {"id": "a8", "sec": "s3", "q": "为什么用这个形式，而不用 fu？", "de": "la diritta via <<era>> smarrita", "opts": ["描写当时的状态", "讲一个瞬间完成的动作", "表示将来"], "why": "era 是未完成过去时，讲背景和状态：我发觉的时候，路已经处在迷失之中。"},
 {"id": "a9", "sec": "s3", "q": "这里是什么意思？", "de": "<<per>> una selva oscura", "opts": ["在……里", "为了", "被"], "why": "per 后面跟地点，表示在那个范围里。后面跟不定式才是“为了”。"}
]})

exec(pathlib.Path(__file__).with_name("lessons_2_12.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_13_24.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_25_36.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_37_46.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_c2a.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_c2b.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_c2c.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_c2d.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_c3a.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_c3b.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_c3c.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_c3d.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_c4a.py").read_text(encoding="utf8"))
exec(pathlib.Path(__file__).with_name("lessons_c4b.py").read_text(encoding="utf8"))

out = []
for l in L:
    def inline(m):   # [[…]] renders as a block quote; inside running prose keep the words inline (they stay clickable)
        body = m.group(1)
        if re.fullmatch(r"(\s*\[\[.*?\]\]\s*·?)+", body):
            return m.group(0)
        return "<p>" + re.sub(r"\[\[(.*?)\]\]", lambda x: re.sub(r"\{[^}]*\}", "", x.group(1)), body) + "</p>"
    l = dict(l, html=re.sub(r"<p>(.*?)</p>", inline, l["html"].strip(), flags=re.S))
    for i, q in enumerate(l["quiz"]):
        k = (i * 2 + 1) % len(q["opts"])          # rotate so the answer moves around
        q["opts"] = q["opts"][-k:] + q["opts"][:-k] if k else q["opts"]
        q["ans"] = k
    out.append(l)
pathlib.Path(__file__).with_name("lessons.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
print("wrote", len(out), "lesson(s); answer positions:", [q["ans"] for l in out for q in l["quiz"]])
