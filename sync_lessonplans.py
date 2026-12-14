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
              "Year 9/English/Semester 2/1. Creative Writing (Memoir)/Lesson Plans/09EN - Creative Writing (Memoir) - Lesson Plans.docx"],
       "10ADVEN1":[r"C:\Users\NMO\OneDrive - Department of Education\_2026\10ADVEN\End of Year\LP.docx"],
       "07EN":["Year 7/English/Semester 2/1. His Name was Walter TEEL Paragraph/Lesson Plans/07EN - His Name was Walter TEEL Paragraph - Lesson Plans.docx"]}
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
AF_SLOTS=[(t,w,i) for t,w in [(3,6),(3,7),(3,8),(3,9),(3,10),(4,1),(4,2)] for i in range(1,5)]+[(4,3,i) for i in range(1,5)]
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
            num,title=re.match(r"Lesson (\d+): (.*)",cur).groups()
            if n>=len(slots): cur=None; continue   # the plan has more lessons than the site has slots; the extras stay in the Word file only
            t,w,i=slots[n]; n+=1
            out[f"{t}-{w}-{i}"]={"n":int(num),"title":title,"li":li,"sc":sc,"dn":dn,"rows":rows}; cur=None
    return out
def parse_v4(path):
    # Fourth style (His Name was Walter): paragraphs, not tables. A "TERM n / WEEK n / LESSON n" line starts each lesson, Heading2 lines
    # "L -", "E -", "A -", "R -", "N -" start its rows, and "TEACHING RESOURCE" sections after a lesson are added to its Activities row.
    body=ET.fromstring(zipfile.ZipFile(path).read("word/document.xml")).find(W+"body")
    text=lambda e:"".join(t.text or "" for t in e.iter(W+"t"))
    sty=lambda p:(lambda s:s.get(W+"val") if s is not None else "")((p.find(W+"pPr").find(W+"pStyle") if p.find(W+"pPr") is not None else None))
    out={};cur=None;res=None;sec=None
    for p in body:
        if p.tag!=W+"p": continue
        t=text(p).strip(); s=sty(p)
        m=re.match(r"TERM (\d+)\s*/\s*WEEK (\d+)\s*/\s*LESSON (\d)(\s*•\s*TEACHING RESOURCE)?",t)
        if s=="Meta" and m:
            key=f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
            if m.group(4): res=key; cur=None; sec=2; out[key]["rows"][2]["p"].append({"r":[[True,"Teaching resource"]]}); continue
            cur=out[key]={"n":0,"title":"","rows":[{"k":k,"label":l,"p":[]} for k,l in zip("LEARN",["Learning Clarity","Explain","Activities","Reflect","Next steps"])]}; res=None; sec=None; continue
        if cur is None and res is None: continue
        if not t: continue
        tgt=cur or out[res]
        if s=="Heading1": 
            if cur is not None and not cur["title"]: cur["title"]=t
            else: tgt["rows"][2]["p"].append({"r":[[True,t]]})
            continue
        if s=="Meta" or t.startswith("Curriculum codes:"): continue
        if s=="Heading2":
            sec="LEARN".index(t[0]) if cur is not None else 2
            continue
        if sec is None: continue
        rows=tgt["rows"]
        if cur is not None and sec==0: rows[0]["p"].append({"x":t,"r":runs(p)}); continue
        d=para(p)
        if s=="ClassroomStep":
            mm=re.match(r"(\d+)\.\s*",t)
            if mm: r=runs(p); r[0][1]=re.sub(r"^\s*\d+\.\s*","",r[0][1]); d={"n":mm.group(1)+".","r":r}
        elif s=="Heading3": d={"r":[[True,t]]}
        rows[sec]["p"].append(d)
    for key,l in out.items():
        P=l["rows"][0]["p"]; li=[];sc=[];dn=[];mode=None
        for q in P:
            x=q["x"]
            if x.lower().startswith("learning intention:"): mode="li"; li.append(x.split(":",1)[1].strip()); continue
            if x.lower().startswith("success criteria"): mode="sc"; continue
            if x.lower().startswith("do now:"): mode="dn"; dn.append(re.sub(r"^\s*Do Now:\s*","","".join(b[1] for b in q["r"]))); continue
            (sc if mode=="sc" else dn if mode=="dn" else li).append(x)
        H=lambda t:{"r":[[True,t]]}
        l["rows"][0]["p"]=[H("Learning Intention")]+[{"r":[[False,x]]} for x in li]+[H("Success Criteria")]+[{"b":1,"r":[[False,x]]} for x in sc]+[H("Do Now (retrieval practice)")]+[{"r":[[False,x]]} for x in dn]
        l["n"]=int(re.sub(r"\D","",key.split("-")[2]) or 0)
    return out
# Fifth style (Year 10 Advanced 2026, a Compass export): the Nth dated lesson in the file holds one table, row 0 the logo, then L, E, A, R, N rows.
# MAP_10ADV says which 2026 lesson fills which 2027 slot (only lessons whose content is the same); the Learning Clarity row is rebuilt from the site's own entries.
MAP_10ADV={26:"1-4-3",27:"1-4-4",28:"1-5-1",29:"1-5-2",30:"1-5-3",31:"1-5-4",32:"1-6-1",33:"1-6-2",34:"1-6-3",35:"1-6-4",36:"1-7-1",41:"1-7-2",37:"1-7-3",
           3:"1-9-2",43:"1-9-1",44:"2-1-1",45:"2-1-2",46:"2-1-3",47:"2-2-1"}
def parse_v5(path):
    body=ET.fromstring(zipfile.ZipFile(path).read("word/document.xml")).find(W+"body")
    text=lambda e:"".join(t.text or "" for t in e.iter(W+"t"))
    site=json.loads(re.search(r"const SAVED=(\{.*\});\n",open("10ADVEN1.html",encoding="utf-8").read()).group(1))
    out={};i=-1;want=None
    for k in body:
        if k.tag==W+"p" and re.match(r"\w+day, \d",text(k).replace("\xa0"," ")): i+=1; want=MAP_10ADV.get(i)
        elif k.tag==W+"tbl" and want:
            rows=[]
            for tr in k.findall(W+"tr")[1:]:
                tc=tr.findall(W+"tc")
                if len(tc)<3: continue
                lab=text(tc[1]).strip(); ps=[para(p) for p in tc[2].findall(W+"p") if text(p).strip()]
                rows.append({"k":text(tc[0]).strip(),"label":RELABEL.get(lab,lab),"p":ps})
            li,sc,dn=(site[f"{want}-{x}"] for x in ("li","sc","dn")); H=lambda t:{"r":[[True,t]]}
            rows[0]["p"]=[H("Learning Intention"),{"r":[[False,li]]},H("Success Criteria")]+[{"b":1,"r":[[False,x.strip()]]} for x in sc.split(" | ")]+[H("Do Now (retrieval practice)"),{"r":[[False,dn]]}]
            out[want]={"n":int(want.split("-")[2]),"title":site.get(f"{want}-title",""),"li":li,"sc":sc.split(" | "),"dn":dn,"rows":rows}; want=None
    return out
def parse_any(path):
    if path.endswith("LP.docx"): return parse_v5(path)
    return parse_v4(path) if "Walter" in path else parse_v2(path) if "Animal Farm" in path else parse_v3(path) if "Memoir" in path else parse(path)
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
        for f in files: d.update(parse_any(f if os.path.isabs(f) else os.path.join(ROOT,*f.split("/"))))
        for k in SKIP.get(code,()): d.pop(k,None)
        from PIL import Image; import io
        im=Image.open(io.BytesIO(zipfile.ZipFile(os.path.join(ROOT,*FILES["09EN"][0].split("/"))).read("word/media/image1.png"))); im=im.resize((300,round(im.height*300/im.width)),Image.LANCZOS)   # small, so a paste that ignores the display size is still modest
        buf=io.BytesIO(); im.save(buf,"PNG",optimize=True); logo=base64.b64encode(buf.getvalue()).decode()   # the school logo from the table's header row
        open(f"lessonplans/{code}.js","w",encoding="utf-8").write('window.LESSON_LOGO="data:image/png;base64,'+logo+'";\nwindow.LESSON_PLANS='+json.dumps(d,ensure_ascii=False,separators=(",",":"))+";\n")
        print(code,len(d),"lessons",sorted(d,key=lambda k:[int(x) for x in k.split("-")])[:3],"...")
    # tell the template which classes have lesson-plan files
    t=open("template.html",encoding="utf-8",newline="").read()
    t=re.sub(r"const LESSON_PLAN_CODES=\[[^\]]*\];","const LESSON_PLAN_CODES="+json.dumps(["08EN"]+list(FILES))+";",t,count=1)  # 08EN comes from build_08en_plans.py
    open("template.html","w",encoding="utf-8",newline="").write(t)
