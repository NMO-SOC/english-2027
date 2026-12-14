# Copy the newest Word file from each unit's "Assessments & Rubrics" folder into assessments/<plan>/ and
# write the unit -> file map into template.html (ASSESS_FILES). Then run build.py on the plans.
# Usage: python sync_assessments.py
import re,json,shutil,os,glob,docx
# a guide-only stub (a short document with no task or rubric) is not offered for download
def is_stub(p):
    d=docx.Document(p); return len(d.paragraphs)<=12 and not d.tables
ROOT=r"C:\Users\NMO\Department of Education\8801-it - SouthOakleighCollege\2. Faculties\English\Year Level Folder"
tpl=open("template.html",encoding="utf-8",newline="").read()
fol=json.loads(re.search(r"const CM_FOLDERS=(\{.*?\n\});",tpl,re.S).group(1))
out={}
# Units where the newest file is not the real task: file picked by hand (path under the year's English or Advanced English folder)
PICK={("07EN","Article Analysis Podcast"):"Semester 2/2. Article Analysis Podcast/Assessments & Rubrics/Year_7_English_CAT_2_Analysing articles final.docx",
      ("08EN","The Giver Essay"):"Semester 1/3. The Giver Essay/Assessments & Rubrics/Year 8 The Giver CAT Draft 2027.docx"}
for code,units in fol.items():
    m=re.match(r"(\d+)(ADV)?EN",code); base=os.path.join(ROOT,f"Year {int(m[1])}","Advanced English" if m[2] else "English")
    for unit,f in units.items():
        c=[p for p in glob.glob(os.path.join(base,"Semester *",f,"Assessments & Rubrics","*.docx"))
           if not os.path.basename(p).startswith("~$")]
        if (code,unit) in PICK: c=[os.path.join(base,*PICK[(code,unit)].split("/"))]
        if not c: print("none ",code,unit); continue
        p=max(c,key=os.path.getmtime)
        if is_stub(p): print("stub ",code,unit); continue
        d=os.path.join("assessments",code); os.makedirs(d,exist_ok=True)
        shutil.copy2(p,d); out.setdefault(code,{})[unit]=f"assessments/{code}/{os.path.basename(p)}"
        print("ok   ",code,unit,"<-",os.path.basename(p))
# Years 11 and 12: files are chosen by hand, keyed by the SAC tile's week (term--week)
VCE={"EN12":{"Year 11/English Units 1&2":{"2--9":None,
  "1--1":"Unit 2/Area of Study 1 - Language Analysis/U2AOS2B.docx",
  "1--9":"Unit 1/Area of Study 1 - The Castle/U1AOS1.docx",
  "2--4":"Unit 1/Area of Study 2 - Crafting Texts (Crisis)/FINAL_2026 U1AOS2A New.docx",
  "2--6":"Unit 1/Area of Study 2 - Crafting Texts (Crisis)/U3AOS2B.docx",
  "3--8":"Unit 2/Area of Study 1 - Language Analysis/U2AOS2A.docx",
  "4--3":"Unit 2/Area of Study 2 - Rainbow's End/U2 AOS1.docx"}},
 "EN34":{"Year 12/English  and EAL Units 3&4":{"1--9":"Unit 3/Area of Study 1 - Picnic at Hanging Rock/U3AOS1.docx",
  "2--3":"Unit 3/Area of Study 2 - Creating Texts (Personal Journeys)/U3AOS2B.docx",
  "2--5":"Unit 3/Area of Study 2 - Creating Texts (Personal Journeys)/U3AOS2A.docx",
  "1--1":"Unit 4/Area of Study 2 - The Lottery and Other Stories/U4AOS2B.docx",
  "3--5":"Unit 4/Area of Study 2 - The Lottery and Other Stories/U4AOS2A.docx",
  "3--10":"Unit 4/Area of Study 1 - Analysing Argument/U4 AOS1.docx"}}}
RENAME={("EN12","4--3"):"Year 11 U2 AOS1 - Rainbows End SAC.docx"}
for code,d in VCE.items():
    for base,m in d.items():
        for k,rel in m.items():
            if not rel: continue
            p=os.path.join(ROOT,base,os.path.dirname(rel),"Assessments & Rubrics",os.path.basename(rel))
            nm=RENAME.get((code,k),os.path.basename(p))  # downloaded name
            dd=os.path.join("assessments",code); os.makedirs(dd,exist_ok=True); shutil.copy2(p,os.path.join(dd,nm))
            out.setdefault(code,{})[k]=f"assessments/{code}/{nm}"; print("ok   ",code,k,"<-",os.path.basename(p))
# Exams: keyed by the exam tile's week (term--week); the file is under the class folder
EXAMS={("08EN","2--9"):"Year 8/English/Semester 1/Exam/year8englishexam_SEM1_2027.docx",
       ("08EN","4--6"):"Year 8/English/Semester 2/Exam/year8_englishexam_2027 semester 2.docx"}
for (code,k),rel in EXAMS.items():
    p=os.path.join(ROOT,*rel.split("/")); dd=os.path.join("assessments",code); os.makedirs(dd,exist_ok=True); shutil.copy2(p,dd)
    out.setdefault(code,{})[k]=f"assessments/{code}/{os.path.basename(p)}"; print("ok   ",code,k,"<-",os.path.basename(p))
line="const ASSESS_FILES="+json.dumps(out,ensure_ascii=False)+";"
tpl=re.sub(r"^const ASSESS_FILES=.*;$",lambda _:line,tpl,flags=re.M)
open("template.html","w",encoding="utf-8",newline="").write(tpl)
