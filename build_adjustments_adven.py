# Draft Support and Extension lines (2 + 2) for each Year 7 and Year 8 Advanced lesson, built from the lesson's own Application activity headings. Run before build_adjustments.py. DRAFT: teachers to refine.
import re,json
def heads(p):
    out=[]
    for r in p["rows"]:
        if r["k"]=="A":
            for q in r["p"]:
                if len(q["r"])==1 and q["r"][0][0]:
                    t=re.sub(r"^(Activity \d+: |CAT: )","",q["r"][0][1]); out.append(t if t[:2].isupper() else t[:1].lower()+t[1:])
    return out
for code in ("07ADVEN1","08ADVEN1"):
    P=json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});",open(f"lessonplans/{code}.js",encoding="utf-8").read(),re.S).group(1)); out=["# DRAFT: generated from each lesson's Application activities; teachers to refine."]
    for k in sorted(P,key=lambda k:[int(x) for x in k.split("-")]):
        h=heads(P[k]); t=P[k]["title"].lower() or "this lesson"; a1=h[0] if h else t; a2=h[1] if len(h)>1 else t; a3=h[-1] if h else t
        out.append(f"## {k}")
        if "CAT" in P[k]["title"]:
            out+=["S: Provide the CAT checklist and the adjustments in the student's plan (for example extra time, a reader or scribe).","S: Give a short prompt card of the main parts of the task to keep beside the work.",f"X: Strengthen your strongest section and justify one deliberate choice you made.","X: Add one extra piece of evidence or detail that deepens your response."]
        else:
            out+=[f"S: Give a worked example and a sentence frame for the \"{a1}\" activity.",f"S: Provide a word bank or checklist for the \"{a2}\" activity so students can check their work as they go.",f"X: Extend the \"{a3}\" activity: explain why one choice is stronger than another, using evidence.","X: Apply the same skill to a new example or text and justify your thinking in a short paragraph."]
    open(f"adjustments/{code}.txt","w",encoding="utf-8").write("\n".join(out)+"\n")
