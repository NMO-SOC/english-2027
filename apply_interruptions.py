# Applies the 2027 interruptions (swimming carnival, walkathon, conferences, cross country, athletics, GAT, careers expo,
# Year 7 tech school, Year 10 work experience) to every plan: the lessons of an affected week are combined, not dropped.
# Run once: python apply_interruptions.py   (then python build.py <plans>). Re-running is refused if a plan already has the notes.
import re,json,sys,copy
BS=chr(92)
PLANS=["07EN","07ADVEN1","08EN","08ADVEN1","09EN","09ADVEN1","10EN","10ADVEN1","EN12","EN34"]
YEAR={"EN12":11,"EN34":12}
def year(c): return YEAR.get(c) or int(c[:2])
TERM_NOTES={1:{1:"Starts Wed",7:"Labour Day Mon",9:"Ends Thu (Good Fri)"},2:{10:"King's Bday Mon"},3:{},4:{5:"Cup Day Tue"}}
HOL={1:[7,9],2:[10],3:[],4:[5]}
# (term, week, note, years affected or None for all years)
EVENTS=[(1,2,"Year 12 excursion Thu",{12}),(1,2,"Swimming Carnival Fri",None),(1,9,"Walkathon Thu",None),
        (2,1,"Learning Conferences Wed",None),(2,4,"Cross Country Wed",None),(2,10,"Year 12 GAT Thu",{12}),
        (2,11,"Athletics Carnival Tue",None),(2,11,"Careers Expo Thu",{11,12}),(3,1,"Monash Tech School Tue",{7})]
CAT=re.compile(r"^(S[12]_|EXAM)")
CATLESSON=re.compile(r"\b(CAT|SAC)\b|assessment",re.I)
PFX=re.compile(r"^(We will|We are learning to|We are learning|To)\s+",re.I)
GERUND=re.compile(r"^[A-Z][a-z]+ing\b|^(Introduction|Revision|Reflection|Practice|Review|Structure|Features|Timed|Short)\b")
ADLIB={"title":"Ad libitum: catch-up","li":"We will catch up on any unfinished work.",
       "sc":"I can name what is unfinished. | I can finish one task. | I can plan my next step.","dn":"Name one thing to finish."}

def dump(o,orig):
    d=json.dumps(o,ensure_ascii=False)
    esc={chr(int(h,16)) for h in re.findall(re.escape(BS)+"u([0-9a-fA-F]{4})",orig)}|{"<",chr(0x2028),chr(0x2029)}
    return "".join(BS+"u%04x"%ord(ch) if ch in esc else ch for ch in d)

def get(S,t,w,i): return {k:S.get(f"{t}-{w}-{i}-{k}","") for k in ("title","li","sc","dn")}
def put(S,t,w,i,d):
    for k in ("title","li","sc","dn"):
        key=f"{t}-{w}-{i}-{k}"
        if d.get(k): S[key]=d[k]
        else: S.pop(key,None)
def merge(a,b):
    ti=" and ".join(x for x in ((a["title"] or ""),(b["title"] or "")) if x)
    if a["title"] and b["title"]:
        tb=b["title"]; ti=a["title"]+" and "+(tb[0].lower()+tb[1:] if GERUND.match(tb) else tb)
    la,lb=a["li"].rstrip("."),PFX.sub("",b["li"].rstrip("."))
    li=(la+(", and " if " and " in la else " and ")+lb+".") if la and lb else (a["li"] or b["li"])
    sa=[s for s in a["sc"].split(" | ") if s]; sb=[s for s in b["sc"].split(" | ") if s]
    sc=[];
    for x,y in zip(sa+[None]*3,sb+[None]*3):
        sc+= [s for s in (x,y) if s]
    sc=list(dict.fromkeys(sc))  # identical criteria in both lessons appear once
    return {"title":ti,"li":li,"sc":" | ".join(sc[:4]),"dn":a["dn"] or b["dn"]}

def combine(L,pairs):
    """L: list of lesson dicts; pairs: list of (i,j) adjacent index pairs (0-based) merged into one lesson each."""
    out=[];skip=set()
    for i,l in enumerate(L):
        if i in skip: continue
        p=next((p for p in pairs if p[0]==i),None)
        if p: out.append(merge(l,L[p[1]])); skip.add(p[1])
        else: out.append(l)
    return out

def pick_pair(L,is_cat):
    n=len(L)
    cats=[i for i,l in enumerate(L) if CATLESSON.search(l["title"]+" "+l["li"])]
    order=[(0,1),(2,3),(1,2)] if is_cat else [(2,3),(0,1),(1,2)]
    for a,b in order:
        if b<n and a not in cats and b not in cats: return (a,b)
    return order[0] if is_cat else (n-2,n-1)

def load(c):
    h=open(c+".html",encoding="utf-8",newline="").read().replace("\r\n","\n")
    P=re.search(r"^const PLAN=(.*);$",h,re.M).group(1); S=re.search(r"^const SAVED=(.*);$",h,re.M).group(1)
    return h,P,S

def run(c,report):
    h,Pt,St=load(c); P=json.loads(Pt); S=json.loads(St); y=year(c)
    if any("Swimming Carnival" in x[2] for x in P.get("notes",[])): sys.exit(c+": already applied")
    before=copy.deepcopy(S)
    notes={(n,w):l for n,w,l in P.get("notes",[])}
    counts={(n,w):k for n,w,k in P.get("lessonCount",[])}
    adlib=[tuple(x) for x in P.get("adlib",[])]
    lost={}
    for t,w,txt,yrs in EVENTS:
        if yrs and y not in yrs: continue
        lost.setdefault((t,w),[]).append(txt)
    for (t,w),evs in sorted(lost.items()):
        base=notes.get((t,w)) or TERM_NOTES[t].get(w)
        notes[(t,w)]="; ".join(([base] if base else [])+evs)
        slots=4; hol=w in HOL[t]
        if (t,w) in counts: slots=counts[(t,w)]
        L=[get(S,t,w,i) for i in range(1,5)][:slots]
        has=any(l["li"] or l["title"] for l in L)
        k=len(evs); new=slots-k
        is_cat=bool(CAT.match(S.get(f"{t}--{w}","").strip()))
        if slots==4 and k==2:   # two days lost: four lessons become two
            L2=combine(L,[(0,1),(2,3)]); counts[(t,w)]=2
        else:
            pr=pick_pair(L,is_cat); L2=combine(L,[pr])
            if hol or is_cat or slots<4:
                counts[(t,w)]=new
            else:  # ordinary week: three lessons plus an Ad libitum catch-up (the Labour Day week layout)
                if has:
                    L2.append(dict(ADLIB) if any(l["title"] for l in L) else {**ADLIB,"title":""})
                adlib.append((t,w))
        for i in range(1,5): put(S,t,w,i,L2[i-1] if i<=len(L2) else {})
        report.append(f"{c} T{t}W{w}: lost {k} -> {len(L2)} lessons{' + Ad libitum' if (t,w) in adlib else ''}{' (CAT week)' if is_cat else ''}")
    # Year 10 work experience: Term 3 Week 10 has no lessons; its four lessons are combined into Term 3 Week 9 and Term 4 Week 1
    if y==10:
        w9=[get(S,3,9,i) for i in range(1,5)]; w10=[get(S,3,10,i) for i in range(1,5)]; t1=[get(S,4,1,i) for i in range(1,5)]
        inA=merge(w10[0],w10[1]); inB=merge(w10[2],w10[3])
        n9=combine(w9,[(2,3)])+[inA]; n1=[inB]+t1[:2]+[merge(t1[2],t1[3])]
        for i in range(1,5): put(S,3,9,i,n9[i-1]); put(S,4,1,i,n1[i-1]); put(S,3,10,i,{})
        t10=S.pop("3--10",""); c10=S.pop("codes-3--10","")
        join=lambda x,y_:"; ".join(s for s in (x,y_) if s)
        S["3--9"]=join(S.get("3--9",""),t10); S["4--1"]=join(t10,S.get("4--1",""))
        for key,(a,b) in (("codes-3--9",(S.get("codes-3--9",""),c10)),("codes-4--1",(c10,S.get("codes-4--1","")))):
            seen=[];[seen.append(x) for x in (a+", "+b).split(", ") if x and x not in seen]; S[key]=", ".join(seen)
        P.setdefault("greyWeeks",[]).append([3,10,"Work Experience"])
        report.append(f"{c} T3W10: Work Experience, no lessons; lessons combined into T3W9 and T4W1")
    P["notes"]=[[n,w,l] for (n,w),l in sorted(notes.items())]
    if counts: P["lessonCount"]=[[n,w,k] for (n,w),k in sorted(counts.items())]
    if adlib: P["adlib"]=[list(x) for x in sorted(set(adlib))]
    h=h.replace("const PLAN="+Pt+";","const PLAN="+json.dumps(P,ensure_ascii=False)+";",1).replace("const SAVED="+St+";","const SAVED="+dump(S,St)+";",1)
    open(c+".html","w",encoding="utf-8",newline="").write(h)
    return before,S

if __name__=="__main__":
    rep=[]
    for c in (sys.argv[1:] or PLANS): run(c,rep)
    print("\n".join(rep))
