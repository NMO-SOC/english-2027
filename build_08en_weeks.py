# Year 8 "Week 2" lessons 1-4 (docx) -> site T1 W3 slots 1-4 in lessonplans/08EN.js. Run: python build_08en_w3.py
import re,json,docx
import sys
F=sys.argv[1] if len(sys.argv)>1 else r"C:/Users/NMO/Downloads/year8english_week2_lessons.docx"
WK=sys.argv[2] if len(sys.argv)>2 else "3"   # site week the four lessons go to; or "5:4,6:4,7:2@3" = lessons per site week, in file order
KEYS=[]
for part in WK.split(","):
    w,_,n=part.partition(":"); n,_,st=n.partition("@"); st=int(st or 1); KEYS+=[f"1-{w}-{j}" for j in range(st,st+int(n or 4))]   # "7:2@3" = site week 7, 2 lessons starting at slot 3
cl=lambda s:re.sub(r"[ \t]+"," ",s.replace("\xa0"," ").replace("\n"," ")).strip()
def runs(p):
    out=[]
    for r in p.runs:
        t=r.text.replace("\xa0"," ").replace("\n"," ")
        if not t: continue
        b=bool(r.bold)
        if out and out[-1][0]==b: out[-1][1]+=t
        else: out.append([b,t])
    if out: out[0][1]=out[0][1].lstrip(); out[-1][1]=out[-1][1].rstrip()
    return [r for r in out if r[1]]
def conv(cell):
    P=[]
    for p in cell.paragraphs:
        r=runs(p)
        if not r: continue
        num=p._p.pPr is not None and p._p.pPr.numPr is not None
        if num: P.append({"b":1,"r":r})
        elif all(x[0] for x in r): P.append({"r":[[True,"".join(x[1] for x in r).strip()]]})
        else: P.append({"r":r})
        if cell.tables and ((p.text.startswith("The words below")) or (p.text.startswith("Students will practice turning") ) or (p.text.startswith("Giving Helpful") and False)):
            T=cell.tables[0]
            if all(not cl(x.cells[1].text) for x in T.rows[1:]): P.append({"r":[[False,"Words to upgrade: "+", ".join(cl(x.cells[0].text) for x in T.rows[1:])+"."]]})
            else:
                P.append({"r":[[True,cl(T.rows[0].cells[0].text)+" / "+cl(T.rows[0].cells[1].text)]]})
                for x in T.rows[1:]: P.append({"b":1,"r":[[False,cl(x.cells[0].text)+(" \u2192 "+cl(x.cells[1].text) if cl(x.cells[1].text) else "")]]})
    return P
d=docx.Document(F); D=json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});",open("lessonplans/08EN.js",encoding="utf-8").read()).group(1))
for i,t in enumerate(d.tables):
    title=cl(t.rows[0].cells[0].text).split(":",1)[1].strip()
    L=cl(t.rows[1].cells[2].text); li=re.search(r"Learning Intention:\s*(.*?)\s*Success Criteria",L).group(1)
    sc=[cl(p.text) for p in t.rows[1].cells[2].paragraphs[:[q.text.strip().startswith("DO NOW") for q in t.rows[1].cells[2].paragraphs].index(True)] if p._p.pPr is not None and p._p.pPr.numPr is not None]
    dn=re.sub(r"^DO NOW:\s*","",cl(t.rows[1].cells[2].paragraphs[-1].text)) if False else None
    dnp=[p for p in t.rows[1].cells[2].paragraphs if p.text.strip().startswith("DO NOW")]
    dn=cl(dnp[0].text)[len("DO NOW"):].lstrip(": ").strip()
    # Do Now may continue in later paragraphs
    idx=[p.text for p in t.rows[1].cells[2].paragraphs].index(dnp[0].text)
    more=[cl(p.text) for p in t.rows[1].cells[2].paragraphs[idx+1:] if p.text.strip()]
    if dn.endswith(":") and more: dn=dn+" "+" ".join(more)   # Do Now that introduces questions: keep the questions on the site too
    H=lambda x:{"r":[[True,x]]}
    Lp=[H("Learning Intention"),{"r":[[False,li]]},H("Success Criteria")]+[{"b":1,"r":[[False,s]]} for s in sc]+[H("Do Now (retrieval practice)"),{"r":[[False,dn]]}]+[{"b":1,"r":[[False,m]]} for m in more]
    rows=[("L","Learning Clarity",Lp)]+[(k,l,conv(t.rows[j].cells[2])) for j,(k,l) in zip(range(2,6),[("E","Explain"),("A","Application"),("R","Reflect"),("N","Next steps")])]
    D[KEYS[i]]={"n":int(KEYS[i][-1]),"title":title,"li":li,"sc":sc,"dn":dn,"rows":[{"k":k,"label":l,"p":p} for k,l,p in rows]}
    print(i+1,title,len(sc),len(dn),len(more))
logo=re.search(r'window\.LESSON_LOGO="[^"]*";',open("lessonplans/08EN.js",encoding="utf-8").read()).group(0)
open("lessonplans/08EN.js","w",encoding="utf-8").write(logo+"\nwindow.LESSON_PLANS="+json.dumps(D,ensure_ascii=False,separators=(",",":"))+";\n")

if ":" in WK:   # also sync title, learning intention, success criteria and Do Now on the site page (multi-week form only)
    h=open("08EN.html",encoding="utf-8",newline="").read()
    m=re.search(r"const SAVED=(\{.*\});",h); S=json.loads(m.group(1)); old=m.group(1)
    for k in KEYS:
        l=D[k]; S[k+"-title"]=l["title"]; S[k+"-li"]=l["li"]; S[k+"-sc"]=" | ".join(l["sc"]); S[k+"-dn"]=l["dn"]
    new=json.dumps(S,ensure_ascii=False,separators=(",",":")) if ": " not in old[:40] else json.dumps(S,ensure_ascii=False)
    open("08EN.html","w",encoding="utf-8",newline="").write(h.replace(old,new,1))
