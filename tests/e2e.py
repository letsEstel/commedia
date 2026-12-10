#!/usr/bin/env python3
"""End-to-end smoke test in a real browser (Playwright + Chromium) for the 神曲 site.

  python3 tests/e2e.py docs/index.html        # the website build (served over http so data/*.json can load)
  python3 tests/e2e.py dist/index.html        # the one-file build

Checks: shelf, every Latin-script word on every page is a dictionary link, the reader (terzine, rhyme letters,
per-line glosses, grammar and commentary layers, tense colouring), the course (all lessons open, quizzes answer,
answers are not always in the same place), the table of contents, deep links and themes, on a phone and a desktop.
"""
import sys, pathlib, threading, http.server, functools
from playwright.sync_api import sync_playwright

page = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "docs/index.html").resolve()
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(page.parent)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/{page.name}"

AUDIT = r"""() => {
  const HARD='.de,.w,.lw,script,style,svg,input,textarea,select,option,title,#toast,.sl-word,.rh,[data-nolink]';
  const CTRL='button,a,[data-open],[data-route],[data-jump],[role="button"],.qopt,.tab';
  const bad={}; const tw=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
  while(tw.nextNode()){ const n=tw.currentNode, p=n.parentElement; if(!p||p.closest(HARD)) continue;
    if(p.closest(CTRL)&&!p.closest('[data-linkok]')) continue;
    for(const w of n.data.match(/[A-Za-zÀ-ÖØ-öø-ÿ]{2,}/g)||[]) bad[w]=(bad[w]||0)+1; }
  return Object.keys(bad); }"""

fails = 0
def ok(cond, msg):
    global fails
    fails += not cond
    print(("✓ " if cond else "✗ ") + msg)

with sync_playwright() as p:
    b = p.chromium.launch()
    for vp in ({"width": 390, "height": 844}, {"width": 1280, "height": 900}):
        tag = "手机" if vp["width"] < 600 else "桌面"
        ctx = b.new_context(viewport=vp, has_touch=vp["width"] < 600)
        ctx.route("**/fonts.g*/**", lambda r: r.abort())
        pg = ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(URL); pg.wait_for_timeout(500)
        books = pg.evaluate("LIB.books.filter(b=>!b.planned).map(b=>({id:b.id, live:(b.chapters||[]).filter(c=>!c.planned).map(c=>c.id)}))")
        courses = pg.evaluate("LIB.courses.map(c=>c.id)")
        ok(pg.is_visible("#v-lib") and pg.locator("#shelf .book").count() >= len(books), f"[{tag}] 书架：{len(books)} 本书、{len(courses)} 门课")
        routes = ["lib"] + [f"{c}~intro" for c in courses] + [f"{x['id']}~{v}" for x in books for v in ("home", "intro", "vocab")]
        routes += [f"{x['id']}~ch-{c}" for x in books for c in x["live"]]
        missing = set()
        for r in routes:
            pg.goto(URL + "#" + r); pg.wait_for_timeout(350)
            pg.evaluate("()=>document.querySelectorAll('.lesson-body,.notes,.comm,.zh').forEach(e=>e.hidden=false)")
            pg.wait_for_timeout(60)
            missing |= set(pg.evaluate(AUDIT))
        ok(not missing, f"[{tag}] {len(routes)} 个页面上的意大利语都可点" + (f"；不可点：{sorted(missing)[:20]}" if missing else ""))

        bk, ch = books[0]["id"], books[0]["live"][0]
        pg.goto(URL + "#lib"); pg.reload(); pg.wait_for_timeout(400)
        pg.goto(URL + f"#{bk}~ch-{ch}"); pg.wait_for_timeout(600)
        first = pg.locator("#text .sent").first
        ok(first.locator(".vl").count() == 3, f"[{tag}] 精读：三行一节，节内分行")
        ok(first.locator(".rh").all_inner_texts() == ["A", "B", "A"] and pg.locator("#text .sent").nth(1).locator(".rh").all_inner_texts() == ["B", "C", "B"],
           f"[{tag}] 精读：行尾韵脚 ABA BCB")
        w = first.locator('.w[data-g]').nth(1)
        w.click(); pg.wait_for_timeout(250)
        slip = "#sheet" if pg.evaluate("document.querySelector('#sheet').classList.contains('open')") else "#slipDesk"
        ok("这一行里的意思" in pg.inner_text(slip), f"[{tag}] 词卡先给这一行里的意思，再给词典义")
        pg.keyboard.press("Escape"); pg.wait_for_timeout(150)
        if pg.locator("#sheet .sheet-x:visible").count(): pg.locator("#sheet .sheet-x:visible").click(); pg.wait_for_timeout(300)
        for a, sel, name in (("gram", ".notes", "语法"), ("comm", ".comm", "注解")):
            first.locator(f'[data-a="{a}"]').click(); pg.wait_for_timeout(100)
            ok(first.locator(sel).is_visible(), f"[{tag}] 精读：「{name}」展开")
        pg.click("#tgColor"); pg.wait_for_timeout(100)
        ok(pg.locator('#text .de.color .w[data-t="r"]').count() > 0 and pg.locator('#text .de.color .w[data-t="i"]').count() > 0,
           f"[{tag}] 语法着色：远过去时和未完成过去时分色")
        pg.click("#tgColor")

        c0 = courses[0]
        n = pg.evaluate(f"LIB.courses.find(c=>c.id==='{c0}').lessons.length")
        ans = pg.evaluate(f"LIB.courses.find(c=>c.id==='{c0}').lessons.flatMap(l=>(l.quiz||[]).map(q=>q.ans))")
        ok(len(set(ans)) > 1, f"[{tag}] 练习答案不总在同一个位置（{n} 课，{len(ans)} 题）")
        good = 0
        for i in range(1, n + 1):
            pg.goto(URL + f"#{c0}~intro-{i}"); pg.wait_for_timeout(350)
            les = pg.locator(f"#lessons .lesson:nth-child({i})")
            if les.locator(".lesson-body").is_visible() and les.locator(".qopt").count():
                les.locator(".qopt").first.click(); pg.wait_for_timeout(80)
                good += les.locator(".qwhy").count() >= 1
        ok(good == n, f"[{tag}] {good} / {n} 课能打开、练习可作答")

        pg.goto(URL + f"#{bk}~toc"); pg.wait_for_timeout(500)
        ok(pg.is_visible("#chlist") and pg.locator("#chlist .ch-row").count() == pg.evaluate(f"LIB.books.find(b=>b.id==='{bk}').chapters.length"), f"[{tag}] 目录列出全部各歌")
        sid = f"{ch}-1-0"
        pg.goto(URL + f"#{bk}~s-{sid}"); pg.wait_for_timeout(600)
        ok(pg.locator(f"#s-{sid}").count() == 1 and pg.evaluate(f"document.querySelector('#s-{sid}').getBoundingClientRect().top") < 400, f"[{tag}] 深链接直达某一节")

        pg.goto(URL + "#lib"); pg.wait_for_timeout(300)
        pg.click("#themeBtn"); pg.wait_for_timeout(150)
        pg.click('#themeMenu .th-opt[data-theme="dark"]'); pg.wait_for_timeout(150)
        pg.reload(); pg.wait_for_timeout(400)
        ok(pg.evaluate("document.documentElement.dataset.theme") == "dark", f"[{tag}] 夜读主题生效，刷新后保留")
        ok(pg.evaluate("document.documentElement.scrollWidth") <= vp["width"], f"[{tag}] 没有横向溢出")
        ok(not errs, f"[{tag}] 无脚本错误" + (f"：{errs[:3]}" if errs else ""))
        ctx.close()
    b.close()
srv.shutdown()
print("全部通过" if not fails else f"{fails} 项未通过")
sys.exit(1 if fails else 0)
