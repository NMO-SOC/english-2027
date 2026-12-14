# adjustments/<code>.txt (## T-W-L, then S: support / X: extension lines) -> adjustments/<code>.js, which the plan loads for the Adjustments button.
# Run: python build_adjustments.py   (then python build.py <plans>, commit and push)
import glob,json,os,re
for f in sorted(glob.glob("adjustments/*.txt")):
    code=os.path.basename(f)[:-4]; d={}; k=None
    for ln in open(f,encoding="utf-8").read().splitlines():
        if ln.startswith("## "): k=ln[3:].strip(); d[k]={"s":[],"x":[]}
        elif ln[:3] in ("S: ","X: "): d[k][ln[0].lower()].append(ln[3:].strip())
    lp=open(f"lessonplans/{code}.js",encoding="utf-8").read()
    plans=json.JSONDecoder().raw_decode(lp[lp.index("window.LESSON_PLANS=")+20:])[0]
    bad=[k for k in d if k not in plans]; miss=[k for k in plans if k not in d]
    bad2=[k for k,v in d.items() if not v["s"] or not v["x"]]
    print(code,len(d),"adjustments; unknown:",bad,"missing:",len(miss),"incomplete:",bad2)
    open(f"adjustments/{code}.js","w",encoding="utf-8").write("window.ADJUSTMENTS="+json.dumps(d,ensure_ascii=False,separators=(",",":"))+";\n")
