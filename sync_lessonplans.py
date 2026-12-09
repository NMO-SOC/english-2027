# Reads the unit lesson-plan Word files from the shared drive (one L.E.A.R.N table per lesson) and writes
# lessonplans/<code>.js, which the plan loads so a lesson's "Copy full lesson plan" button works.
# Run: python sync_lessonplans.py   (then python build.py <plans>, commit and push)
import os,re,json,zipfile,base64
from xml.etree import ElementTree as ET
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
ROOT=r"C:\Users\NMO\Department of Education\8801-it - SouthOakleighCollege\2. Faculties\English\Year Level Folder"
# class code -> Word lesson-plan files (the lessons are placed by the "Term N, Week N, Lesson I" line under each lesson heading)
FILES={"09EN":["Year 9/English/Semester 1/1. Presenting Argument/Lesson Plans/09EN - Presenting Argument - Lesson Plans.docx",
              "Year 9/English/Semester 2/2. Animal Farm/Lesson Plans/09EN - Animal Farm Analytical Essay - Lesson Plans.docx",
              "Year 9/English/Semester 2/1. Creative Writing (Memoir)/Lesson Plans/09EN - Creative Writing (Memoir) - Lesson Plans.docx"]}
ROMAN={"I":1,"II":2,"III":3,"IV":4,"Ad libitum":4}   # the fourth slot of a short week is labelled Ad libitum
def runs(p):
    out=[]
    for r in p.findall(W+"r"):
        rp=r.find(W+"rPr"); b=rp is not None and rp.find(W+"b") is not None and rp.find(W+"b").get(W+"val") not in ("0","false")
        t="".join((" " if e.tag==W+"tab" else (e.text or "")) for e in r if e.tag in (W+"t",W+"tab"))
        if not t: continue
        if out and out[-1][0]==b: out[-1][1]+=t
        else: out.append([b,t])
    return out
def para(p):
    ppr=p.find(W+"pPr"); bullet=ppr is not None and ppr.find(W+"numPr") is not None
    r=runs(p)
    if r and not bullet and re.fullmatch(r"\d+\.\s*",r[0][1]) and len(r)>1:   # typed list numbers: "1." then the text
        return {"n":r[0][1].strip(),"r":[[b,t.lstrip() if i==1 else t] for i,(b,t) in enumerate(r[1:],1)]}
    return {"b":1,"r":r} if bullet else {"r":r}
def parse(path):
    body=ET.fromstring(zipfile.ZipFile(path).read("word/document.xml")).find(W+"body")
    text=lambda p:"".join(t.text or "" for t in p.iter(W+"t"))
    out={};cur=None;sub=None
    for k in body:
        if k.tag==W+"p":
            t=text(k)
            if re.match(r"Lesson \d+: ",t): cur=t;sub=None
            elif cur and not sub and (m:=re.search(r"Term (\d+), Week (\d+), (Lesson (?:I{1,3}|IV)|Ad libitum)\b",t)): sub=m
        elif k.tag==W+"tbl" and cur and sub:
            rows=[]
            for tr in k.findall(W+"tr")[1:]:      # row 0 is the logo
                tc=tr.findall(W+"tc")
                if len(tc)<3: continue
                rows.append({"k":text(tc[0]),"label":text(tc[1]),"p":[para(p) for p in tc[2].findall(W+"p") if text(p).strip()]})
            n,title=re.match(r"Lesson (\d+): (.*)",cur).groups()
            slot=ROMAN[sub.group(3).replace("Lesson ","")]
            out[f"{sub.group(1)}-{sub.group(2)}-{slot}"]={"n":int(n),"title":title,"rows":rows}
            cur=sub=None
    return out
# Second style (Animal Farm): one table per lesson with a Do Now row first, then L, E, A (Application), R and N rows, and no Term/Week
# labels. Lessons are placed on the plan in order, from AF_SLOTS.
AF_SLOTS=[(t,w,i) for t,w in [(3,6),(3,7),(3,8),(3,9),(3,10),(4,1),(4,2)] for i in range(1,5)]+[(4,3,1),(4,3,2)]
# lessons whose plan no longer matches the site (Weeks 1 and 2 of Year 9 were merged into Week 2 once Week 1 was dropped)
SKIP={"09EN":{f"1-{w}-{i}" for w in (1,2) for i in range(1,5)}}
RELABEL={"Application":"Activities","Next Steps":"Next steps"}
def parse_v2(path,slots=AF_SLOTS):
    body=ET.fromstring(zipfile.ZipFile(path).read("word/document.xml")).find(W+"body")
    text=lambda e:"".join(t.text or "" for t in e.iter(W+"t"))
    out={};cur=None;n=0
    for k in body:
        if k.tag==W+"p" and re.match(r"Lesson \d+: ",text(k)): cur=text(k)
        elif k.tag==W+"tbl" and cur:
            trs=k.findall(W+"tr"); cells=[tr.findall(W+"tc") for tr in trs]
            dn=text(cells[0][1]).strip(); lt=cells[1][1].findall(W+"p")
            li=re.sub(r"^Learning intention:\s*","",text(lt[0]),flags=re.I).strip()
            sc=[x.strip() for x in re.split(r"(?<=\.)\s+(?=I can)",re.sub(r"^Success criteria:\s*","",text(lt[1]),flags=re.I))]
            L=[{"r":[[True,"Learning Intention"]]},{"r":[[False,li]]},{"r":[[True,"Success Criteria"]]}]+[{"b":1,"r":[[False,x]]} for x in sc]+[{"r":[[True,"Do Now (retrieval practice)"]]},{"r":[[False,dn]]}]
            rows=[{"k":"L","label":"Learning Clarity","p":L}]
            for tc in cells[2:]:
                lab=text(tc[0]).strip(); rows.append({"k":lab[0],"label":RELABEL.get(lab[2:],lab[2:]),"p":[para(p) for p in tc[1].findall(W+"p") if text(p).strip()]})
            num,title=re.match(r"Lesson (\d+): (.*)",cur).groups(); t,w,i=slots[n]; n+=1
            out[f"{t}-{w}-{i}"]={"n":int(num),"title":title,"li":li,"sc":sc,"dn":dn,"rows":rows}; cur=None
    return out
def parse_any(path):
    return parse_v2(path) if "Animal Farm" in path else parse_v3(path) if "Memoir" in path else parse(path)
def parse_v3(path):
    # Third style (Memoir): one table per lesson; row 0 holds the title and a "Term N, Week N, Lesson X" line, then L, E, A, R and N rows
    body=ET.fromstring(zipfile.ZipFile(path).read("word/document.xml")).find(W+"body")
    text=lambda e:"".join(t.text or "" for t in e.iter(W+"t"))
    out={}
    for k in body:
        if k.tag!=W+"tbl": continue
        trs=k.findall(W+"tr"); head=[text(p) for p in trs[0].iter(W+"p")]
        m=re.search(r"Term (\d+), Week (\d+), (Lesson (?:I{1,3}|IV)|Ad libitum)\b"," ".join(head)); n=re.match(r"Lesson (\d+) \W+ (.*)",head[0])
        if not m or not n: continue
        rows=[]
        for tr in trs[1:]:
            tc=tr.findall(W+"tc")
            if len(tc)<3: continue
            ps=[]
            for p in tc[2].findall(W+"p"):
                if not text(p).strip(): continue
                d=para(p); ppr=p.find(W+"pPr"); st=ppr.find(W+"pStyle") if ppr is not None else None
                if st is not None and st.get(W+"val")=="ListBullet": d={"b":1,"r":d["r"]}
                d["r"]=[[b,t.strip() if i in (0,len(d["r"])-1) else t] for i,(b,t) in enumerate(d["r"])]
                ps.append(d)
            rows.append({"k":text(tc[0]),"label":RELABEL.get(text(tc[1]),text(tc[1])),"p":ps})
        out[f"{m.group(1)}-{m.group(2)}-{ROMAN[m.group(3).replace('Lesson ','')]}"]={"n":int(n.group(1)),"title":n.group(2),"rows":rows}
    return out
if __name__=="__main__":
    os.makedirs("lessonplans",exist_ok=True)
    for code,files in FILES.items():
        d={}
        for f in files: d.update(parse_any(os.path.join(ROOT,*f.split("/"))))
        for k in SKIP.get(code,()): d.pop(k,None)
        from PIL import Image; import io
        im=Image.open(io.BytesIO(zipfile.ZipFile(os.path.join(ROOT,*files[0].split("/"))).read("word/media/image1.png"))); im=im.resize((300,round(im.height*300/im.width)),Image.LANCZOS)   # small, so a paste that ignores the display size is still modest
        buf=io.BytesIO(); im.save(buf,"PNG",optimize=True); logo=base64.b64encode(buf.getvalue()).decode()   # the school logo from the table's header row
        open(f"lessonplans/{code}.js","w",encoding="utf-8").write('window.LESSON_LOGO="data:image/png;base64,'+logo+'";\nwindow.LESSON_PLANS='+json.dumps(d,ensure_ascii=False,separators=(",",":"))+";\n")
        print(code,len(d),"lessons",sorted(d,key=lambda k:[int(x) for x in k.split("-")])[:3],"...")
    # tell the template which classes have lesson-plan files
    t=open("template.html",encoding="utf-8",newline="").read()
    t=re.sub(r"const LESSON_PLAN_CODES=\[[^\]]*\];","const LESSON_PLAN_CODES="+json.dumps(["08EN"]+list(FILES))+";",t,count=1)  # 08EN comes from build_08en_plans.py
    open("template.html","w",encoding="utf-8",newline="").write(t)
