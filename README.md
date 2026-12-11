# 神曲 · 意大利语原典逐词精读

网站：**https://letsestel.github.io/commedia/**

但丁《神曲》意大利语原文逐行精读，配一门从零开始的意大利语入门课。工具和模板来自姊妹站 [Lesepult](https://github.com/letsEstel/lesepult) 的 reader-kit：一样的词卡、行间释义、练习、生词本和离线阅读，语言规则换成了 `profiles/it-zh.json`。

## 内容

- `courses/it-basics/`：意大利语入门课。一课读一节诗（三行），现有 154 课（第一至第三歌全部，第四歌第 1–42 行），例句全部取自《地狱篇》。课程源文件是 `lessons.src.py`（第 1 课）、`lessons_2_12.py`、`lessons_13_24.py`、`lessons_25_36.py`、`lessons_37_46.py`、`lessons_c2a.py`、`lessons_c2b.py`、`lessons_c2c.py` 、`lessons_c2d.py`（第二歌）和 `lessons_c3a.py`、`lessons_c3b.py`、`lessons_c3c.py`、`lessons_c3d.py`（第三歌）和 `lessons_c4a.py`、`lessons_c4b.py`（第四歌），运行 `lessons.src.py` 生成 `lessons.json`；练习题按“正确答案写在第一个”录入，脚本会轮换位置。
- `books/inferno/`：《地狱篇》，34 歌，每歌一章（`text/c1.json` …）。三行一节是一个单位，行与行之间用 ` // ` 分开；每节有译文 `zh`、语法 `n` 和注解 `c`（典故、寓意、校勘）。词典在 `lexicon/*.tsv`。
- `shared/lexicon/`：全站词典，收录讲解、注释、界面里出现的意大利语词。

## 标注写法（和 Lesepult 的区别）

意大利语没有格，所以不标格，只在一个拼写有几种身份时标义项：

| 写法 | 含义 |
|---|---|
| `che{rel}` / `che{cong}` | 关系代词 / 连词 |
| `ch{rel}'i{io}'` | 省音：撇号留在词外，`ch`、`i` 各自查词典（`ch#rel`、`i#io`） |
| `l{la}'acqua`、`'l{il}` | 省音的冠词，标出它原来是哪个冠词 |
| `de{dei}'` | `de'` = dei |
| `per{in}` | per 表示“在……里到处”，不是“为了” |
| `via{=路}` | 这个词在这一行里的意思，显示为行间释义；不写就用词典的第一个义项。可以和义项连用：`che{rel:=它}` |

词典每个词形一行：`词形|原形|词性|语法|释义|用法注释`。释义的第一个义项显示为行间释义。

## 更新网站

```bash
python3 courses/it-basics/lessons.src.py                  # 改了课程后
python3 scripts/check.py                                   # 检查：缺词、全站每个意大利语词都查得到
python3 scripts/build.py --standalone -o docs/index.html   # 生成网站
python3 scripts/build.py                                   # 生成单文件版本 dist/index.html，可以直接打开
python3 tests/e2e.py docs/index.html                       # 浏览器测试（需要 playwright）
```

GitHub Pages 从 `main` 分支的 `docs/` 文件夹发布。

## 进度

见 [ROADMAP.md](ROADMAP.md)。

原文据 Giorgio Petrocchi 校订本的通行文本（公有领域）。注释、讲解与中文译文为本站编写（AI 辅助），一定有错，欢迎在网站上点「纠错」。
