# Writes the Year 9 or Year 10 Advanced lesson plans (lessonplans/<code>.js) as Word files, one per unit, into the drive's Lesson Plans folders.
# Same layout the school's files use: "Lesson N: title", a "Term N, Week N, Lesson I" line, then a logo row and L/E/A/R/N rows. Run: python make_10adven_docx.py 09ADVEN1|10ADVEN1 [--write]
import json,re,sys,os,zipfile,io
from docx import Document
from docx.shared import Pt,Cm
CODE=sys.argv[1]
BASE=r"C:\Users\NMO\Department of Education\8801-it - SouthOakleighCollege\2. Faculties\English\Year Level Folder"
ROOT=BASE+("\\Year 7\\English" if CODE=="07EN" else "\\Year 10\\English" if CODE=="10EN" else "\\Year "+("9" if CODE.startswith("09") else "10")+"\\Advanced English")
LOGO_SRC=r"C:\Users\NMO\Department of Education\8801-it - SouthOakleighCollege\2. Faculties\English\Year Level Folder\Year 9\Advanced English"  # unused; logo comes from the site file
js=open(f"lessonplans/{CODE}.js",encoding="utf-8").read()
logo=re.search(r'LESSON_LOGO="data:image/png;base64,([^"]+)"',js).group(1)
plans=json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});",js,re.S).group(1))
import base64
key=lambda k:[int(x) for x in k.split("-")]
ordered=sorted(plans,key=key)
# (folder under ROOT, file name, first slot, last slot)
UNITS10=[("Semester 1/1. Rear Window","10ADVEN1 - Personal Text Response Essay (Rear Window) - Lesson Plans.docx","1-2-1","1-4-2"),
 ("Semester 1/2. English Conventions","10ADVEN1 - English Conventions - Lesson Plans.docx","1-4-3","1-8-4"),
 ("Semester 1/3. Love Framework of Ideas","10ADVEN1 - Love Framework of Ideas - Lesson Plans.docx","1-9-1","2-6-4"),
 ("Semester 1/3. Love Framework of Ideas","10ADVEN1 - Semester 1 Exam Revision - Lesson Plans.docx","2-7-1","2-8-4"),
 ("Semester 2/1. Oral Presentation","10ADVEN1 - Oral Presentation - Lesson Plans.docx","2-10-1","3-2-4"),
 ("Semester 2/2. Early Modern English","10ADVEN1 - Early Modern English - Lesson Plans.docx","3-3-1","3-5-4"),
 ("Semester 2/3. Macbeth","10ADVEN1 - Analytical Text Response Essay (Macbeth) - Lesson Plans.docx","3-6-1","4-3-4"),
 ("Semester 2/3. Macbeth","10ADVEN1 - Semester 2 Exam Revision and Film Analysis - Lesson Plans.docx","4-4-1","4-7-4")]
UNITS09=[("Semester 1/1. NAPLAN Practice","09ADVEN1 - NAPLAN Practice - Lesson Plans.docx","1-2-1","1-4-4"),
 ("Semester 1/2. Scene Analysis (12 Angry Men)","09ADVEN1 - Scene Analysis (12 Angry Men) - Lesson Plans.docx","1-5-1","1-8-2"),
 ("Semester 1/3. Crafting Texts","09ADVEN1 - Crafting Texts - Lesson Plans.docx","1-8-3","2-6-4"),
 ("Semester 1/3. Crafting Texts","09ADVEN1 - Semester 1 Exam Revision - Lesson Plans.docx","2-7-1","2-8-4"),
 ("Semester 2/1. Oral Presentation","09ADVEN1 - Oral Presentation - Lesson Plans.docx","2-10-1","3-1-4"),
 ("Semester 2/2. Analysing Argument","09ADVEN1 - Analysing Argument - Lesson Plans.docx","3-2-1","3-6-2"),
 ("Semester 2/3. Julius Caesar","09ADVEN1 - Analytical Text Response Essay (Julius Caesar) - Lesson Plans.docx","3-6-3","4-4-4"),
 ("Semester 2/3. Julius Caesar","09ADVEN1 - Semester 2 Exam Revision and Creative Writing - Lesson Plans.docx","4-5-1","4-7-4")]
UNITS07=[("Semester 1/1. Coraline Comprehension Questions","07EN - Coraline - Comprehension Questions - Lesson Plans.docx","1-3-1","2-3-4"),
 ("Semester 1/2. Persuasive Poster","07EN - Persuasive Poster - Lesson Plans.docx","2-4-1","2-9-4"),
 ("Semester 2/2. Article Analysis Podcast","07EN - Article Analysis Podcast - Lesson Plans.docx","3-9-1","4-3-4")]
UNITS10EN=[("Semester 1/2. Romeo and Juliet","10EN - Romeo and Juliet - Lesson Plans.docx","1-2-1","2-1-3")]
UNITS={"10EN":UNITS10EN,"07EN":UNITS07,"09ADVEN1":UNITS09,"10ADVEN1":UNITS10}[CODE]
# lessons with no full plan yet get only their Learning Clarity row, from the site's own entries
site=json.loads(re.search(r"const SAVED=(\{.*\});\r?\n",open(f"{CODE}.html",encoding="utf-8").read()).group(1))
def only_l(k):
    H=lambda t:{"r":[[True,t]]}
    L=[H("Learning Intention"),{"r":[[False,site[k+"-li"]]]},H("Success Criteria")]+[{"b":1,"r":[[False,x.strip()]]} for x in site[k+"-sc"].split(" | ")]+[H("Do Now (retrieval practice)"),{"r":[[False,site[k+"-dn"]]]}]
    return {"n":int(k.split("-")[2]),"title":site.get(k+"-title",""),"li":site[k+"-li"],"rows":[{"k":"L","label":"Learning Clarity","p":L},{"k":"E","label":"Explain","p":[{"r":[[False,"Full lesson plan not yet written."]]}]}]}
ROM={1:"Lesson I",2:"Lesson II",3:"Lesson III",4:"Lesson IV"}
def fill(cell,paras):
    cell.paragraphs[0]._element.getparent().remove(cell.paragraphs[0]._element)
    for p in paras or [{"r":[]}]:
        para=cell.add_paragraph(style="List Bullet" if p.get("b") else None)
        if p.get("n"): para.add_run(p["n"]+" ")
        for b,t in p["r"]:
            r=para.add_run(t); r.bold=bool(b)
        if not p["r"]: para.add_run("")
def make(first,last,fn):
    d=Document(); d.styles["Normal"].font.size=Pt(10); n=0
    for k in sorted({x[:-3] for x in site if x.endswith('-li') and site[x]}|set(plans),key=key):
        if not (key(first)<=key(k)<=key(last)): continue
        n+=1; p=plans.get(k) or only_l(k); t,w,i=map(int,k.split("-"))
        title=p.get("title") or re.sub(r"^We will ","",p.get("li","")).rstrip(".").capitalize()
        d.add_heading(f"Lesson {n}: {title}",level=2)
        d.add_paragraph(f"Term {t}, Week {w}, {ROM[i] if i<4 or True else ''}")
        tb=d.add_table(rows=1+len(p["rows"]),cols=3); tb.style="Table Grid"
        c=tb.rows[0].cells[0].merge(tb.rows[0].cells[2]); c.paragraphs[0].add_run().add_picture(io.BytesIO(base64.b64decode(logo)),width=Cm(4))
        for r,row in zip(tb.rows[1:],p["rows"]):
            r.cells[0].text=row["k"]; r.cells[1].text=row["label"]; fill(r.cells[2],row["p"])
            for c in r.cells[:2]:
                for run in c.paragraphs[0].runs: run.bold=True
            r.cells[0].width=Cm(1.2); r.cells[1].width=Cm(2.8); r.cells[2].width=Cm(12.5)
        d.add_page_break()
    d.save(fn); return n
write="--write" in sys.argv
for folder,name,a,b in UNITS:
    dest=os.path.join(ROOT,*folder.split("/"),"Lesson Plans",name)
    print(("WRITE " if write else "DRY   ")+dest.replace(ROOT,"…"),"(exists!)" if os.path.exists(dest) else "")
    if write:  # replaces the earlier generated LI/SC/Do Now files of the same name
        os.makedirs(os.path.dirname(dest),exist_ok=True); print("  lessons:",make(a,b,dest))
