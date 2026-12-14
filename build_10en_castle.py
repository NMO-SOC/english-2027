# Year 10 Mainstream film unit (The Castle): reuse the Year 11 Castle lesson plans (lessonplans/EN12.js), "SAC" -> "CAT".
# 29 lessons go into 3-6-1..4-3-4 (28 slots) and 4-4-1; the 4-4-2/3 CAT essay slots are untouched.
import re,json
E=json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});",open("lessonplans/EN12.js",encoding="utf-8").read()).group(1))
src=[f"1-{w}-{i}" for w in range(2,9) for i in range(1,5)]+["1-9-1"]
dst=[f"{t}-{w}-{i}" for t,w in ((3,6),(3,7),(3,8),(3,9),(4,1),(4,2),(4,3)) for i in range(1,5)]+["4-4-1"]
fix=lambda s:re.sub(r"\bSAC\b","CAT",s)
def walk(o):
    if isinstance(o,str): return fix(o)
    if isinstance(o,list): return [walk(x) for x in o]
    if isinstance(o,dict): return {k:walk(v) for k,v in o.items()}
    return o
J=open("lessonplans/09EN.js",encoding="utf-8").read(); logo=re.search(r'window\.LESSON_LOGO="[^"]*";',J).group(0)
D={}
for a,b in zip(src,dst):
    l=walk(E[a]); l["n"]=int(b.split("-")[2]); D[b]=l
open("lessonplans/10EN.js","w",encoding="utf-8").write(logo+"\nwindow.LESSON_PLANS="+json.dumps(D,ensure_ascii=False,separators=(",",":"))+";\n")
s=open("10EN.html",encoding="utf-8",newline="").read()
m=re.search(r"const SAVED=(\{.*\});",s); S=json.loads(m.group(1)); old=m.group(1)
for k,l in D.items():
    S[k+"-title"]=l["title"]; S[k+"-li"]=l["li"]; S[k+"-sc"]=" | ".join(l["sc"]); S[k+"-dn"]=l["dn"]
nw=json.dumps(S,ensure_ascii=False,separators=(",",":")) if ": " not in old[:40] else json.dumps(S,ensure_ascii=False)
open("10EN.html","w",encoding="utf-8",newline="").write(s.replace(old,nw,1)); print("ok",len(D))
