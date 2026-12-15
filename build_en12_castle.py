# Year 11 The Castle lesson plans: docx -> lessonplans/EN12.js (adds to Crisis) and EN12.html Term 1 W2-W8 + W9 L1 lesson text.
# 30 lessons in the file; the first 29 fill the slots, the last (self and peer assessment) stays in the Word file only.
import re,json,docx
F=r"C:/Users/NMO/Downloads/2027 Film study The Castle LEARN Lesson Plans .docx"
SLOTS=[f"1-{w}-{i}" for w in range(2,9) for i in range(1,5)]+["1-9-1"]
cl=lambda s:re.sub(r"[ \t]+"," ",s.replace("\xa0"," ").replace("\n"," ")).strip()
def conv(cell):
    P=[]
    for p in cell.paragraphs:
        r=[]
        for x in p.runs:
            t=x.text.replace("\xa0"," ").replace("\n"," ")
            if not t: continue
            b=bool(x.bold)
            if r and r[-1][0]==b: r[-1][1]+=t
            else: r.append([b,t])
        if not r: continue
        r[0][1]=r[0][1].lstrip(); r[-1][1]=r[-1][1].rstrip(); r=[x for x in r if x[1]]
        if not r: continue
        num=p._p.pPr is not None and p._p.pPr.numPr is not None
        P.append({"b":1,"r":r} if num else {"r":r})
    return P
d=docx.Document(F); assert len(d.tables)==30
titles=[p.text.strip() for p in d.paragraphs if p.style.name=="Heading 3"]; assert len(titles)==30
H=lambda x:{"r":[[True,x]]}
J=open("lessonplans/EN12.js",encoding="utf-8").read()
D=json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});",J).group(1))
new={}
for i,t in enumerate(d.tables[:29]):
    dn=cl(t.rows[1].cells[1].text)
    m=re.match(r"Learning intention:\s*(.*?)\s*Success criteria:\s*(.*)$",cl(t.rows[2].cells[1].text)); li=m.group(1); sc=re.findall(r"I can [^.]*\.",m.group(2))
    assert sc and "".join(sc).replace(" ","")==m.group(2).replace(" ","")
    li=re.sub(r"^We are learning (to|about|how) ",lambda x:"We will learn "+x.group(1)+" " if x.group(1)!="to" else "We will ",li)
    L=[H("Learning Intention"),{"r":[[False,li]]},H("Success Criteria")]+[{"b":1,"r":[[False,s]]} for s in sc]+[H("Do Now (retrieval practice)"),{"r":[[False,dn]]}]
    rows=[{"k":"L","label":"Learning Clarity","p":L}]+[{"k":k,"label":l,"p":conv(t.rows[j].cells[1])} for j,(k,l) in zip(range(3,7),[("E","Explain"),("A","Application"),("R","Reflect"),("N","Next steps")])]
    new[SLOTS[i]]={"n":int(SLOTS[i].split("-")[2]),"title":titles[i],"li":li,"sc":sc,"dn":dn,"rows":rows}
D.update(new)
logo=re.search(r'window\.LESSON_LOGO="[^"]*";',J).group(0)
open("lessonplans/EN12.js","w",encoding="utf-8").write(logo+"\nwindow.LESSON_PLANS="+json.dumps(D,ensure_ascii=False,separators=(",",":"))+";\n")
s=open("EN12.html",encoding="utf-8",newline="").read()
m=re.search(r"const SAVED=(\{.*\});",s); S=json.loads(m.group(1)); old=m.group(1)
for k,l in new.items():
    S[f"{k}-title"]=l["title"]; S[f"{k}-li"]=l["li"]; S[f"{k}-sc"]=" | ".join(l["sc"]); S[f"{k}-dn"]=l["dn"]
nw=json.dumps(S,ensure_ascii=False,separators=(",",":")) if ": " not in old[:40] else json.dumps(S,ensure_ascii=False)
open("EN12.html","w",encoding="utf-8",newline="").write(s.replace(old,nw,1))
print("ok",len(new),max(len(l["dn"]) for l in new.values()))
