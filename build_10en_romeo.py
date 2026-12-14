# Year 10 Mainstream Romeo and Juliet (Term 1 Weeks 2-5): the 25 scene plans in the supplied Word file go into the 14 reading lessons (1-2-3 .. 1-5-4), several scenes per lesson where the site groups them.
# Act 2's prologue has no plan in the file, and Act 5 Scenes 2-3 have no slot of their own, so they go into 1-5-4. Merges into lessonplans/10EN.js (the Castle lessons stay).
import re,json,zipfile,sys
from xml.etree import ElementTree as ET
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
t=lambda e:"".join(x.text or "" for x in e.iter(W+"t")).strip()
SRC=r"C:\Users\NMO\Downloads\2027 Romeo_and_Juliet_LEARN_Lesson_Plans.docx"
b=ET.fromstring(zipfile.ZipFile(SRC).read("word/document.xml")).find(W+"body")
sc=[]; 
for k in b:
    if k.tag==W+"p" and t(k): name=t(k)
    elif k.tag==W+"tbl": sc.append((name,{t(r.findall(W+"tc")[0])[0:2].strip() if t(r.findall(W+"tc")[0])!="Do Now" else "DN":[t(p) for p in r.findall(W+"tc")[1].findall(W+"p") if t(p)] for r in k.findall(W+"tr")}))
assert len(sc)==25
SLOT=[("1-2-3",3),("1-2-4",3),("1-3-1",1),("1-3-2",1),("1-3-3",1),("1-3-4",3),("1-4-1",1),("1-4-2",1),("1-4-3",2),("1-4-4",1),("1-5-1",1),("1-5-2",2),("1-5-3",2),("1-5-4",3)]
assert sum(n for _,n in SLOT)==25
site=json.loads(re.search(r"const SAVED=(\{.*\});",open("10EN.html",encoding="utf-8").read()).group(1))
H=lambda s:{"r":[[True,s]]}; P=lambda s:{"r":[[False,s]]}
def lc(d):
    li=re.sub(r"^Learning intention:\s*","",d["L"][0]); c=re.sub(r"^Success criteria:\s*","",d["L"][1])
    return [H("Learning Intention"),P(li),H("Success Criteria")]+[{"b":1,"r":[[False,x.strip()]]} for x in re.split(r"(?<=\.)\s+(?=I can)",c)]+[H("Do Now")]+[P(x) for x in d["DN"]]
lp=json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});",open("lessonplans/10EN.js",encoding="utf-8").read()).group(1)); logo=re.search(r'window\.LESSON_LOGO="[^"]*";',open("lessonplans/10EN.js",encoding="utf-8").read()).group(0)
i=0; labels=dict(L="Learning Clarity",E="Explain",A="Application",R="Reflect",N="Next steps")
for key,n in SLOT:
    ss=sc[i:i+n]; i+=n; rows={k:[] for k in "LEARN"}
    for name,d in ss:
        for k in "LEARN":
            if n>1: rows[k].append(H(name))
            rows[k]+= lc(d) if k=="L" else [P(x) for x in d[k]]
    lp[key]={"n":int(key.split("-")[2]),"title":site.get(key+"-title",""),"li":site.get(key+"-li",""),"sc":[],"dn":"","rows":[{"k":k,"label":labels[k],"p":rows[k]} for k in "LEARN"]}
open("lessonplans/10EN.js","w",encoding="utf-8").write(logo+"\nwindow.LESSON_PLANS="+json.dumps(dict(sorted(lp.items(),key=lambda kv:[int(x) for x in kv[0].split("-")])),ensure_ascii=False,separators=(",",":"))+";\n")
print(len(lp),"lessons in 10EN.js")
# Site cards take the document's wording (learning intention, success criteria, Do Now); Act 5 Scene 1's lesson covers Scenes 1-3, so its title says so.
i=0; s=open("10EN.html",encoding="utf-8",newline="").read(); m=re.search(r"const SAVED=(\{.*\});",s); S=json.loads(m.group(1)); old=m.group(1)
for key,n in SLOT:
    ss=sc[i:i+n]; i+=n
    li=" ".join(re.sub(r"^Learning intention:\s*","",d["L"][0]) for _,d in ss)
    crit=[x.strip() for _,d in ss for x in re.split(r"(?<=\.)\s+(?=I can)",re.sub(r"^Success criteria:\s*","",d["L"][1]))]
    dn=" ".join(x for _,d in ss for x in d["DN"])
    S[key+"-li"]=li; S[key+"-sc"]=" | ".join(crit); S[key+"-dn"]=dn
    if key=="1-5-4": S[key+"-title"]="Act 5, Scenes 1–3"
    lp[key].update(li=li,sc=crit,dn=dn,title=S.get(key+"-title",lp[key]["title"]))
nw=json.dumps(S,ensure_ascii=False,separators=(",",":")) if ": " not in old[:40] else json.dumps(S,ensure_ascii=False)
open("10EN.html","w",encoding="utf-8",newline="").write(s.replace(old,nw,1))
open("lessonplans/10EN.js","w",encoding="utf-8").write(logo+"\nwindow.LESSON_PLANS="+json.dumps(dict(sorted(lp.items(),key=lambda kv:[int(x) for x in kv[0].split("-")])),ensure_ascii=False,separators=(",",":"))+";\n")
