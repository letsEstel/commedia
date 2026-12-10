# Builds text/cN.json from the source files in this folder.
#   c1.json keeps its hand-edited units for lines 1–36 (sections whose first line ≤ 36) and appends the sections
#   defined in c1b.py, c1c.py … in name order. Cantos II+ are built entirely from cNa.py, cNb.py …
# Run: python3 books/inferno/src/assemble.py
import json, pathlib, re, importlib.util

HERE = pathlib.Path(__file__).parent
TEXT = HERE.parent / "text"


def load(p):
    spec = importlib.util.spec_from_file_location(p.stem, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.SECTION


def unit(u, a):
    lines = u["de"].count("//") + 1
    b = a + lines - 1
    n = list(u.get("sx", [])) + (["换成今天的意大利语：" + u["mod"]] if u.get("mod") else []) + list(u.get("n", []))
    return {"de": u["de"], "zh": u["zh"], "n": n, "c": u["c"], "pg": f"第 {a} 行" if a == b else f"第 {a}–{b} 行"}, b + 1


def build(canto, keep_until=0):
    out = []
    nxt = 1
    path = TEXT / f"c{canto}.json"
    if keep_until and path.exists():
        for sec in json.loads(path.read_text(encoding="utf8")):
            if int(sec["k"]) <= keep_until:
                out.append(sec)
        nxt = keep_until + 1
    for src in sorted(HERE.glob(f"c{canto}[a-z].py")):
        S = load(src)
        sec = {"h": S["h"], "t": S["t"], "k": str(nxt), "s": []}
        for u in S["units"]:
            x, nxt = unit(u, nxt)
            sec["s"].append(x)
        out.append(sec)
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    print(f"c{canto}: {sum(len(s['s']) for s in out)} units, lines 1–{nxt - 1}")


if __name__ == "__main__":
    build(1, keep_until=36)
    for c in range(2, 35):
        if list(HERE.glob(f"c{c}[a-z].py")):
            build(c)
