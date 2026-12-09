# Reads the unit lesson-plan Word files from the shared drive (one L.E.A.R.N table per lesson) and writes
# lessonplans/<code>.js, which the plan loads so a lesson's "Copy full lesson plan" button works.
# Run: python sync_lessonplans.py   (then python build.py <plans>, commit and push)
import os,re,json,zipfile,base64
from xml.etree import ElementTree as ET
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
ROOT=r"C:\Users\NMO\Department of Education\8801-it - SouthOakleighCollege\2. Faculties\English\Year Level Folder"
# class code -> Word lesson-plan files (the lessons are placed by the "Term N, Week N, Lesson I" line under each lesson heading)
FILES={"09EN":["Year 9/English/Semester 1/1. Presenting Argument/Lesson Plans/09EN - Presenting Argument - Lesson Plans.docx"]}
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
if __name__=="__main__":
    os.makedirs("lessonplans",exist_ok=True)
    for code,files in FILES.items():
        d={}
        for f in files: d.update(parse(os.path.join(ROOT,*f.split("/"))))
        from PIL import Image; import io
        im=Image.open(io.BytesIO(zipfile.ZipFile(os.path.join(ROOT,*files[0].split("/"))).read("word/media/image1.png"))); im=im.resize((300,round(im.height*300/im.width)),Image.LANCZOS)   # small, so a paste that ignores the display size is still modest
        buf=io.BytesIO(); im.save(buf,"PNG",optimize=True); logo=base64.b64encode(buf.getvalue()).decode()   # the school logo from the table's header row
        open(f"lessonplans/{code}.js","w",encoding="utf-8").write('window.LESSON_LOGO="data:image/png;base64,'+logo+'";\nwindow.LESSON_PLANS='+json.dumps(d,ensure_ascii=False,separators=(",",":"))+";\n")
        print(code,len(d),"lessons",sorted(d,key=lambda k:[int(x) for x in k.split("-")])[:3],"...")
    # tell the template which classes have lesson-plan files
    t=open("template.html",encoding="utf-8",newline="").read()
    t=re.sub(r"const LESSON_PLAN_CODES=\[[^\]]*\];","const LESSON_PLAN_CODES="+json.dumps(list(FILES))+";",t,count=1)
    open("template.html","w",encoding="utf-8",newline="").write(t)
