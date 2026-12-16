# Year 9 Mainstream Whale Rider: the teacher's 23 lesson plans (docx, one table per lesson) -> the 23 lesson slots of Term 1 Weeks 8-9 and Term 2 Weeks 1-4.
# Usage: python -X utf8 -I build_09en_whalerider.py "<lesson plans.docx>" [go]    (no "go" = dry run: prints the site-field differences only)
# Site titles are kept; learning intention, success criteria and Do Now are synced from the file; the L, E, A, R, N rows are the file's own text.
import re, json, sys, docx
from docx.oxml.ns import qn

SRC = sys.argv[1]; GO = len(sys.argv) > 2 and sys.argv[2] == "go"
SLOTS = ["1-8-1", "1-8-2", "1-8-3", "1-8-4", "1-9-1", "1-9-2", "1-9-3", "2-1-1", "2-1-2", "2-1-3", "2-1-4",
         "2-2-1", "2-2-2", "2-2-3", "2-2-4", "2-3-1", "2-3-2", "2-3-3", "2-3-4", "2-4-1", "2-4-2", "2-4-3", "2-4-4"]
KEEP_LI = {"1-9-2": "We will analyse lighting, sound and editing in film."}
LABEL = {"L": "Learning Clarity", "E": "Explain", "A": "Application", "R": "Reflect", "N": "Next steps"}
d = docx.Document(SRC); rels = d.part.rels
assert len(d.tables) == len(SLOTS), len(d.tables)


def isbold(r):
    b = r.find(qn("w:rPr")); x = b.find(qn("w:b")) if b is not None else None
    return x is not None and x.get(qn("w:val")) not in ("0", "false")


def segs(p):  # a paragraph split at line breaks: [[[bold, text], ...], ...]; picture runs have no text and drop out
    out, cur = [], []
    for r in p.iter(qn("w:r")):
        bold = isbold(r)
        for x in r:
            if x.tag == qn("w:t") and x.text: cur.append([bold, x.text])
            elif x.tag == qn("w:br"): out.append(cur); cur = []
    out.append(cur); res = []
    for s in out:
        m = []
        for b, t in s:
            if m and m[-1][0] == b: m[-1][1] += t
            else: m.append([b, t])
        if "".join(t for _, t in m).strip(): res.append(m)
    return res


plain = lambda runs: "".join(t for _, t in runs).strip()
def trim(runs):
    runs = [list(x) for x in runs]; runs[0][1] = runs[0][1].lstrip(); runs[-1][1] = runs[-1][1].rstrip(); return runs


def link_urls(p):  # hyperlink targets, without the tracking parameter the file carries
    return [re.sub(r"\?utm_source=\S+$", "", rels[h.get(qn("r:id"))].target_ref) for h in p.iter(qn("w:hyperlink")) if h.get(qn("r:id"))]


def cell_items(cell):  # [(is_bullet, runs)] in document order; nested tables become a bold header line plus bullets
    items = []
    for el in cell._tc:
        if el.tag == qn("w:p"):
            pPr = el.find(qn("w:pPr")); num = pPr is not None and pPr.find(qn("w:numPr")) is not None
            ss = segs(el); urls = link_urls(el)
            for i, s in enumerate(ss):
                s = trim(s)
                if urls and i == len(ss) - 1: s = s + [[False, ": " + urls[0]]]
                items.append((num and i == 0, s))
        elif el.tag == qn("w:tbl"):
            for ri, tr in enumerate(el.iter(qn("w:tr"))):
                cs = ["".join(x.text or "" for x in tc.iter(qn("w:t"))).strip() for tc in tr.iter(qn("w:tc"))]
                txt = " — ".join(c for c in cs if c)
                if txt: items.append((ri > 0, [[ri == 0, txt]]))
    return items


P = lambda b, runs: ({"b": 1} if b else {}) | {"r": runs}


def convert(tb, k):
    cells = lambda r: [c for i, c in enumerate(r.cells) if not any(c._tc is x._tc for x in r.cells[:i])]
    lc = cell_items(cells(tb.rows[1])[-1])
    li = None; sc = []; dn = []; state = None
    for b, r in lc:
        t = plain(r)
        if t.startswith("Learning Intention:"): li = t.split(":", 1)[1].strip(); state = None
        elif t.startswith("Success Criteria"): state = "sc"
        elif t.upper().startswith("DO NOW"):
            state = "dn"; rest = t.split(":", 1)[1].strip()
            if rest: dn.append(rest)
        elif state == "sc" and b: sc.append(re.sub(r"^I I can ", "I can ", t))  # the file has "I I can" in Lesson 12
        elif state == "dn": dn.append(t)
    if k in KEEP_LI: li = KEEP_LI[k]  # Lesson 06's file text repeats Lesson 05's learning intention; the site's own line matches its success criteria
    assert li and len(sc) >= 2 and dn, (k, li, sc, dn)
    L = [P(0, [[True, "Learning Intention"]]), P(0, [[False, li]]), P(0, [[True, "Success Criteria"]])] + [P(1, [[False, s]]) for s in sc]
    L += [P(0, [[True, "Do Now (retrieval practice)"]])] + [P(0, [[False, x]]) for x in dn]
    rows = [{"k": "L", "label": LABEL["L"], "p": L}]
    for ri, key in ((2, "E"), (3, "A"), (4, "R"), (5, "N")):
        rows.append({"k": key, "label": LABEL[key], "p": [P(b, r) for b, r in cell_items(cells(tb.rows[ri])[-1])]})
    dnf = dn[1] if dn[0].endswith(":") else dn[0]
    return {"n": int(k.split("-")[2]), "title": None, "li": li, "sc": sc, "dn": dnf, "rows": rows}


s = open("09EN.html", encoding="utf-8", newline="").read()
m = re.search(r"const SAVED=(\{.*\});", s); S = json.loads(m.group(1)); old = m.group(1)
D = {}
for k, tb in zip(SLOTS, d.tables):
    v = convert(tb, k); v["title"] = S[k + "-title"]; D[k] = v
ch = 0
for k, v in D.items():
    for f, val in (("li", v["li"]), ("sc", " | ".join(v["sc"])), ("dn", v["dn"])):
        if S.get(f"{k}-{f}") != val:
            ch += 1; print(f"{k} {f}\n   site: {S.get(f'{k}-{f}')}\n   file: {val}")
print(ch, "site fields differ;", {k: sum(len(r['p']) for r in v['rows']) for k, v in D.items()})
if GO:
    for k, v in D.items():
        for f, val in (("li", v["li"]), ("sc", " | ".join(v["sc"])), ("dn", v["dn"])): S[f"{k}-{f}"] = val
    nw = json.dumps(S, ensure_ascii=False, separators=(",", ":")) if ": " not in old[:40] else json.dumps(S, ensure_ascii=False)
    open("09EN.html", "w", encoding="utf-8", newline="").write(s.replace(old, nw, 1))
    js = "lessonplans/09EN.js"; J = open(js, encoding="utf-8").read()
    LP = json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});", J).group(1)); LP.update(D)
    logo = re.search(r'window\.LESSON_LOGO="[^"]*";', J).group(0)
    open(js, "w", encoding="utf-8").write(logo + "\nwindow.LESSON_PLANS=" + json.dumps(LP, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("written")
