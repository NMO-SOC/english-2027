# Year 10 Mainstream Creating Texts unit: the teacher's 7 lesson plans (docx) -> the 16 lessons of Term 2 Weeks 2-5.
# Usage: python -X utf8 -I build_10en_creating.py "<lesson plans.docx>" [go]    (no "go" = dry run, prints the site-field differences)
import re, json, sys, docx
from docx.oxml.ns import qn

SRC = sys.argv[1]; GO = len(sys.argv) > 2 and sys.argv[2] == "go"
# (table index in the file, title) for each slot, in order; a stage's last slot gets the "final lesson of series" Next Steps
SLOTS = [("2-2-1", 0, "Mentor texts"), ("2-2-2", 0, "Mentor texts (continued)"), ("2-2-3", 0, "Mentor texts (final lesson)"),
         ("2-2-4", 1, "Complex and challenging ideas"), ("2-3-1", 1, "Complex and challenging ideas (continued)"),
         ("2-3-2", 2, "Purpose"), ("2-3-3", 2, "Purpose (continued)"),
         ("2-3-4", 3, "Audience"), ("2-4-1", 3, "Audience (continued)"),
         ("2-4-2", 4, "Sustained voice"), ("2-4-3", 4, "Sustained voice (continued)"),
         ("2-4-4", 5, "Reviewing, editing and refining"), ("2-5-1", 5, "Reviewing, editing and refining (continued)"),
         ("2-5-2", 6, "CAT writing: planning and drafting"), ("2-5-3", 6, "CAT writing: drafting"), ("2-5-4", 6, "CAT writing: reviewing and refining")]
LAST = {"2-2-3", "2-3-1", "2-3-3", "2-4-1", "2-4-3", "2-5-1", "2-5-4"}
VERB = {"using": "use", "exploring": "explore", "drafting": "draft"}
LABEL = {"L": "Learning Clarity", "E": "Explain", "A": "Application", "R": "Reflect", "N": "Next steps"}
d = docx.Document(SRC)


def segs(p):  # a paragraph split at line breaks into runs-lists: [[(bold,text)...], ...]
    out, cur = [], []
    for r in p._p.iter(qn("w:r")):
        b = r.find(qn("w:rPr")); bold = b is not None and b.find(qn("w:b")) is not None and b.find(qn("w:b")).get(qn("w:val")) not in ("0", "false")
        for x in r:
            if x.tag == qn("w:t") and x.text: cur.append([bold, x.text])
            elif x.tag == qn("w:br"): out.append(cur); cur = []
    out.append(cur)
    res = []
    for s in out:
        m = []
        for b, t in s:
            if m and m[-1][0] == b: m[-1][1] += t
            else: m.append([b, t])
        txt = "".join(t for _, t in m)
        if txt.strip(): res.append([[b, t] for b, t in m])
    return res


def cell_paras(c):  # [(is_bullet, runs)]
    out = []
    for p in c.paragraphs:
        pPr = p._p.find(qn("w:pPr")); num = pPr is not None and pPr.find(qn("w:numPr")) is not None
        for i, s in enumerate(segs(p)): out.append((num and i == 0, s))
    return out


def content(row):  # the row's last distinct cell
    cs = []
    for c in row.cells:
        if not any(c._tc is x._tc for x in cs): cs.append(c)
    return cs[-1]


def P(b, runs): return ({"b": 1} if b else {}) | {"r": runs}
plain = lambda runs: "".join(t for _, t in runs).strip()


def build(ti, k):
    tb = d.tables[ti]
    dn_paras = cell_paras(content(tb.rows[0])); dn = plain(dn_paras[0][1])
    lc = cell_paras(content(tb.rows[1]))
    li = sc_prefix = None; sc = []; lines = [plain(r) for _, r in lc]
    i = next(j for j, l in enumerate(lines) if l.startswith("Learning Intention")); li = lines[i + 1].rstrip()
    m = re.match(r"^We are (using|exploring|drafting) (.*)$", li); assert m, li
    li = f"We will {VERB[m.group(1)]} {m.group(2)}"
    j = next(j for j, l in enumerate(lines) if l.startswith("Success criteria"))
    pre = re.sub(r"^.*?(I can)", r"\1", lines[j + 1]).strip().rstrip(":").strip()
    for b, r in lc[j + 2:]:
        t = plain(r).rstrip(";.").strip(); t = re.sub(r";?\s*and$", "", t).strip()
        sc.append(f"{pre} {t}.")
    if not sc: sc = [lines[j + 1]]
    L = [P(0, [[True, "Learning Intention"]]), P(0, [[False, li]]), P(0, [[True, "Success Criteria"]])] + [P(1, [[False, s]]) for s in sc]
    L += [P(0, [[True, "Do Now (retrieval practice)"]])] + [P(b, r) for b, r in dn_paras]
    rows = [{"k": "L", "label": LABEL["L"], "p": L}]
    for ri, key in ((2, "E"), (3, "A"), (4, "R"), (5, "N")):
        ps = cell_paras(content(tb.rows[ri]))
        if key == "N" and ti == 0:  # Mentor Texts: two Next Steps lines, the second for the final lesson of the series
            t2 = plain(ps[1][1]).strip("[]"); t2 = re.sub(r"^Final lesson of series:\s*", "", t2)
            ps = [(False, [[False, t2]])] if k in LAST else ps[:1]
        rows.append({"k": key, "label": LABEL[key], "p": [P(b, r) for b, r in ps]})
    return {"title": None, "li": li, "sc": sc, "dn": dn, "rows": rows}


s = open("10EN.html", encoding="utf-8", newline="").read()
m = re.search(r"const SAVED=(\{.*\});", s); S = json.loads(m.group(1)); old = m.group(1)
D = {}
for k, ti, title in SLOTS:
    v = build(ti, k); v["n"] = int(k.split("-")[2]); v["title"] = title; D[k] = v
ch = 0
for k, v in D.items():
    for f, val in (("title", v["title"]), ("li", v["li"]), ("sc", " | ".join(v["sc"])), ("dn", v["dn"])):
        if S.get(f"{k}-{f}") != val:
            ch += 1; print(f"{k} {f}\n   site: {S.get(f'{k}-{f}')}\n   file: {val}")
print(ch, "site fields differ")
if GO:
    for k, v in D.items():
        for f, val in (("title", v["title"]), ("li", v["li"]), ("sc", " | ".join(v["sc"])), ("dn", v["dn"])): S[f"{k}-{f}"] = val
    nw = json.dumps(S, ensure_ascii=False, separators=(",", ":")) if ": " not in old[:40] else json.dumps(S, ensure_ascii=False)
    open("10EN.html", "w", encoding="utf-8", newline="").write(s.replace(old, nw, 1))
    js = "lessonplans/10EN.js"; J = open(js, encoding="utf-8").read()
    LP = json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});", J).group(1)); LP.update(D)
    logo = re.search(r'window\.LESSON_LOGO="[^"]*";', J).group(0)
    open(js, "w", encoding="utf-8").write(logo + "\nwindow.LESSON_PLANS=" + json.dumps(LP, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("written")
