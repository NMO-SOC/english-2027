# Year 7 Mainstream Persuasive Poster, Term 2 Weeks 8-9: the teacher's own lesson plans (docx) replace the drafted ones.
# Usage: python -X utf8 -I build_07en_poster_w89.py <folder> [go]   (no "go" = dry run: prints the site-field differences only)
import re, json, sys, os, docx
from docx.oxml.ns import qn

FOLDER = sys.argv[1]
GO = len(sys.argv) > 2 and sys.argv[2] == "go"
FILES = {"2-8-1": "L1.docx", "2-8-2": "L2.docx", "2-8-3": "L3.docx", "2-8-4": "L4.docx",
         "2-9-1": "L1[1].docx", "2-9-2": "L2[1].docx", "2-9-3": "L3[1].docx", "2-9-4": "L4[1].docx"}
LABEL = {"L": "Learning Clarity", "E": "Explain", "A": "Application", "R": "Reflect", "N": "Next steps"}


def lines(el):  # paragraph text, split where Word has a line break
    out, cur = [], ""
    for x in el.iter():
        if x.tag == qn("w:t"): cur += x.text or ""
        elif x.tag == qn("w:br"): out.append(cur); cur = ""
    out.append(cur)
    return [s.strip() for s in out if s.strip()]


def convert(path, n):
    d = docx.Document(path)
    rows, cur, title, li, sc, dn = [], None, "", "", [], ""
    state = None  # inside L: "sc" while reading success criteria
    for el in d.element.body:
        t = el.tag.split("}")[1]
        if t == "tbl":
            tb = docx.table.Table(el, d)
            for r in tb.rows[1:]:
                cells = [c.text.strip() for c in r.cells]
                txt = cells[0] + (" — " + cells[1] if len(cells) > 1 and cells[1] else "")
                cur["p"].append({"b": 1, "r": [[False, txt]]})
            continue
        if t != "p": continue
        ls = lines(el)
        if not ls: continue
        pPr = el.find(qn("w:pPr"))
        num = pPr is not None and pPr.find(qn("w:numPr")) is not None
        head = pPr is not None and pPr.find(qn("w:outlineLvl")) is not None
        txt = ls[0]
        if head:
            m = re.match(r"^([LEARN]) — ", txt)
            if m:
                cur = {"k": m.group(1), "label": LABEL[m.group(1)], "p": []}; rows.append(cur); state = None; continue
            m = re.search(r"Lesson [IV]+: (.+)$", txt)
            if m and cur is None: title = m.group(1).strip(); continue
            cur["p"].append({"r": [[True, txt]]}); continue
        if cur is None: continue
        if cur["k"] == "L":
            if txt == "Learning Intention":
                li = ls[1]; cur["p"] += [{"r": [[True, "Learning Intention"]]}, {"r": [[False, li]]}]; continue
            if txt == "Success Criteria":
                cur["p"].append({"r": [[True, "Success Criteria"]]}); state = "sc"; continue
            if txt.startswith("Retrieval Practice"):
                dn = " ".join(ls[1:]); state = None
                cur["p"] += [{"r": [[True, "Do Now (retrieval practice)"]]}] + [{"r": [[False, s]]} for s in ls[1:]]; continue
            if state == "sc" and num:
                sc.append(txt); cur["p"].append({"b": 1, "r": [[False, txt]]}); continue
        if txt == "Scaffolding and challenge":
            cur["p"].append({"r": [[True, txt]]}); continue
        for s in ls:
            cur["p"].append({"b": 1, "r": [[False, s]]} if num else {"r": [[False, s]]})
    return {"n": n, "title": title, "li": li, "sc": sc, "dn": dn, "rows": rows}


D = {k: convert(os.path.join(FOLDER, f), int(k.split("-")[2])) for k, f in FILES.items()}
for k, v in D.items():
    assert v["title"] and v["li"] and len(v["sc"]) >= 2 and v["dn"] and [r["k"] for r in v["rows"]] == list("LEARN"), (k, v["title"], [r["k"] for r in v["rows"]])

s = open("07EN.html", encoding="utf-8", newline="").read()
m = re.search(r"const SAVED=(\{.*\});", s); S = json.loads(m.group(1)); old = m.group(1); ch = 0
for k, v in D.items():
    for f, val in (("title", v["title"]), ("li", v["li"]), ("sc", " | ".join(v["sc"])), ("dn", v["dn"])):
        if S.get(f"{k}-{f}") != val:
            ch += 1; print(f"{k} {f}\n   site: {S.get(f'{k}-{f}')}\n   file: {val}")
print(ch, "site fields differ;", {k: sum(len(r['p']) for r in v['rows']) for k, v in D.items()})
if GO:
    for k, v in D.items():
        for f, val in (("title", v["title"]), ("li", v["li"]), ("sc", " | ".join(v["sc"])), ("dn", v["dn"])): S[f"{k}-{f}"] = val
    nw = json.dumps(S, ensure_ascii=False, separators=(",", ":")) if ": " not in old[:40] else json.dumps(S, ensure_ascii=False)
    open("07EN.html", "w", encoding="utf-8", newline="").write(s.replace(old, nw, 1))
    js = "lessonplans/07EN.js"; J = open(js, encoding="utf-8").read()
    LP = json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});", J).group(1)); LP.update(D)
    logo = re.search(r'window\.LESSON_LOGO="[^"]*";', J).group(0)
    open(js, "w", encoding="utf-8").write(logo + "\nwindow.LESSON_PLANS=" + json.dumps(LP, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("written")
