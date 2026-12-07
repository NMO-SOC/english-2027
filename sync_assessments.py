# Copy the newest Word file from each unit's "Assessments & Rubrics" folder into assessments/<plan>/ and
# write the unit -> file map into template.html (ASSESS_FILES). Then run build.py on the plans.
# Usage: python sync_assessments.py
import re,json,shutil,os,glob
ROOT=r"C:\Users\NMO\Department of Education\8801-it - SouthOakleighCollege\2. Faculties\English\Year Level Folder"
tpl=open("template.html",encoding="utf-8",newline="").read()
fol=json.loads(re.search(r"const CM_FOLDERS=(\{.*?\n\});",tpl,re.S).group(1))
out={}
for code,units in fol.items():
    m=re.match(r"(\d+)(ADV)?EN",code); base=os.path.join(ROOT,f"Year {int(m[1])}","Advanced English" if m[2] else "English")
    for unit,f in units.items():
        c=[p for p in glob.glob(os.path.join(base,"Semester *",f,"Assessments & Rubrics","*.docx"))
           if not os.path.basename(p).startswith("~$")]
        if not c: print("none ",code,unit); continue
        p=max(c,key=os.path.getmtime); d=os.path.join("assessments",code); os.makedirs(d,exist_ok=True)
        shutil.copy2(p,d); out.setdefault(code,{})[unit]=f"assessments/{code}/{os.path.basename(p)}"
        print("ok   ",code,unit,"<-",os.path.basename(p))
line="const ASSESS_FILES="+json.dumps(out,ensure_ascii=False)+";"
tpl=re.sub(r"^const ASSESS_FILES=.*;$",lambda _:line,tpl,flags=re.M)
open("template.html","w",encoding="utf-8",newline="").write(tpl)
