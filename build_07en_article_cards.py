# Year 7 Article Analysis Podcast: the site's lesson cards take the supplied document's learning intention, success criteria and Do Now (read back from lessonplans/07EN.js).
import re,json
P=json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});",open("lessonplans/07EN.js",encoding="utf-8").read(),re.S).group(1))
s=open("07EN.html",encoding="utf-8",newline="").read(); m=re.search(r"const SAVED=(\{.*\});",s); S=json.loads(m.group(1)); old=m.group(1); n=0
for k in [f"3-9-{i}" for i in range(1,5)]+[f"3-10-{i}" for i in range(1,5)]+[f"4-{w}-{i}" for w in (1,2,3) for i in range(1,5)]:
    for f,v in (("li",P[k]["li"]),("sc"," | ".join(P[k]["sc"])),("dn",P[k]["dn"])):
        if S.get(f"{k}-{f}")!=v: print(k,f,"|",S.get(f"{k}-{f}"),"=>",v[:80]); S[f"{k}-{f}"]=v; n+=1
nw=json.dumps(S,ensure_ascii=False,separators=(",",":")) if ": " not in old[:40] else json.dumps(S,ensure_ascii=False)
open("07EN.html","w",encoding="utf-8",newline="").write(s.replace(old,nw,1)); print(n,"entries changed")
