# Reads the unit lesson-plan Word files from the shared drive (one L.E.A.R.N table per lesson) and writes
# lessonplans/<code>.js, which the plan loads so a lesson's "Copy full lesson plan" button works.
# Run: python sync_lessonplans.py   (then python build.py <plans>, commit and push)
import os,re,json,zipfile,base64
from xml.etree import ElementTree as ET
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
ROOT=r"C:\Users\NMO\Department of Education\8801-it - SouthOakleighCollege\2. Faculties\English\Year Level Folder"
# class code -> Word lesson-plan files (the lessons are placed by the "Term N, Week N, Lesson I" line under each lesson heading)
FILES={"07ADVEN1":["draft:07ADVEN1"],"08ADVEN1":["draft:08ADVEN1"],"09EN":["Year 9/English/Semester 1/1. Presenting Argument/Lesson Plans/09EN - Presenting Argument - Lesson Plans.docx",
              "Year 9/English/Semester 2/2. Animal Farm/Lesson Plans/09EN - Animal Farm Analytical Essay - Lesson Plans.docx",
              "Year 9/English/Semester 2/1. Creative Writing (Memoir)/Lesson Plans/09EN - Creative Writing (Memoir) - Lesson Plans.docx"],
       "10ADVEN1":[r"C:\Users\NMO\OneDrive - Department of Education\_2026\10ADVEN\End of Year\LP.docx"],
       "09ADVEN1":[r"C:\Users\NMO\OneDrive - Department of Education\_2026\09ADVEN1\End of Year\LPs.docx"],
       "07EN":["Year 7/English/Semester 2/1. His Name was Walter TEEL Paragraph/Lesson Plans/07EN - His Name was Walter TEEL Paragraph - Lesson Plans.docx",
              r"C:\Users\NMO\Downloads\Year 7 Term 1 English lessons Coraline.docx",
              r"C:\Users\NMO\Downloads\Term 4 article analysis year 7 lesson plans.docx",
              r"C:\Users\NMO\Downloads\year7week4\LESSON 1.docx",r"C:\Users\NMO\Downloads\year7week4\LESSON 2.docx",r"C:\Users\NMO\Downloads\year7week4\LESSON 3.docx",
              r"C:\Users\NMO\Downloads\year7week4\week 5 term 2\LESSON 1.docx",r"C:\Users\NMO\Downloads\year7week4\week 5 term 2\LESSON 2.docx",r"C:\Users\NMO\Downloads\year7week4\week 5 term 2\LESSON 3.docx",
              *[rf"C:\Users\NMO\Downloads\year7week4\week 5 term 2\Week6Term2\L{i}.docx" for i in (1,2,3,4)],
              *[rf"C:\Users\NMO\Downloads\year7week4\week 5 term 2\Week6Term2\week7term2\L{i}.docx" for i in (1,2,3,4)]]}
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
RELABEL={"Activities":"Application","Next Steps":"Next steps"}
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
            cur=out[key]={"n":0,"title":"","rows":[{"k":k,"label":l,"p":[]} for k,l in zip("LEARN",["Learning Clarity","Explain","Application","Reflect","Next steps"])]}; res=None; sec=None; continue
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
MAP_09ADV={"1-2-3":18,"1-3-1":19,"1-3-2":20,"1-4-3":24,"3-1-4":57,"3-2-1":71,"3-2-2":75,"3-3-2":72,"3-3-3":73,"3-5-1":80,"3-5-2":81,"3-5-3":85,"3-6-1":90,"3-6-2":91}
FIX_09ADV=[(" is due today, Monday 3 August"," is due today"),("S2_09ADVEN_CAT1: Analysing Argument, due today, Monday 3 August","CAT 2: Analysing Argument"),("S2_09ADVEN_CAT1","CAT 2")]
def parse_v5(path):
    code,html,mp,more,fix=("09ADVEN1","09ADVEN1.html",{v:k for k,v in MAP_09ADV.items()},"lp_09adven_draft",FIX_09ADV) if path.endswith("LPs.docx") else ("10ADVEN1","10ADVEN1.html",MAP_10ADV,"lp_10adven_draft",[])
    body=ET.fromstring(zipfile.ZipFile(path).read("word/document.xml")).find(W+"body")
    text=lambda e:"".join(t.text or "" for t in e.iter(W+"t"))
    site=json.loads(re.search(r"const SAVED=(\{.*\});\n",open(html,encoding="utf-8").read()).group(1))
    out={};i=-1;want=None
    for k in body:
        if k.tag==W+"p" and re.match(r"\w+day, \d",text(k).replace("\xa0"," ")): i+=1; want=mp.get(i)
        elif k.tag==W+"tbl" and want:
            rows=[]
            for tr in k.findall(W+"tr")[1:]:
                tc=tr.findall(W+"tc")
                if len(tc)<3: continue
                lab=text(tc[1]).strip(); ps=[para(p) for p in tc[2].findall(W+"p") if text(p).strip()]
                rows.append({"k":text(tc[0]).strip() or "LEARN"[len(rows)],"label":RELABEL.get(lab,lab),"p":ps})
            for r_ in rows:
                for p_ in r_["p"]:
                    for run in p_["r"]:
                        for a_,b_ in fix: run[1]=run[1].replace(a_,b_)
                    if code=="09ADVEN1" and "To Kill a Mockingbird" in "".join(x[1] for x in p_["r"]):   # 2026's next unit; 2027's is Julius Caesar
                        p_["r"]=[[False,"Looking ahead: our next unit is Julius Caesar by William Shakespeare. In the next lesson we research Shakespeare and his times."]]
            li,sc,dn=(site[f"{want}-{x}"] for x in ("li","sc","dn")); H=lambda t:{"r":[[True,t]]}
            rows[0]["p"]=[H("Learning Intention"),{"r":[[False,li]]},H("Success Criteria")]+[{"b":1,"r":[[False,x.strip()]]} for x in sc.split(" | ")]+[H("Do Now (retrieval practice)"),{"r":[[False,dn]]}]
            out[want]={"n":int(want.split("-")[2]),"title":site.get(f"{want}-title",""),"li":li,"sc":sc.split(" | "),"dn":dn,"rows":rows}; want=None
    MORE=__import__(more).MORE
    for key,rs in {**(DRAFT_10ADV if code=="10ADVEN1" else {}),**MORE}.items():
        li,sc,dn=(site[f"{key}-{x}"] for x in ("li","sc","dn")); H=lambda t:{"r":[[True,t]]}
        L={"k":"L","label":"Learning Clarity","p":[H("Learning Intention"),{"r":[[False,li]]},H("Success Criteria")]+[{"b":1,"r":[[False,x.strip()]]} for x in sc.split(" | ")]+[H("Do Now (retrieval practice)"),{"r":[[False,dn]]}]}
        out[key]={"n":int(key.split("-")[2]),"title":site.get(f"{key}-title",""),"li":li,"sc":sc.split(" | "),"dn":dn,"rows":[L]+[_row(*r) for r in rs]}
    return out

# Year 10 Advanced Term 1 Weeks 3-4 (Rear Window personal text response): the 2026 Cate Kennedy lessons (Explanation-Evidence-Connection paragraph,
# practice essay, CAT) re-written for Rear Window and the 2027 CAT 1. DRAFT, written by Claude from the 2026 structure; teachers to check.
def _row(k,label,items): return {"k":k,"label":label,"p":[{"r":[[True,t[1:]]]} if t[0]=="#" else {"b":1,"r":[[False,t[1:]]]} if t[0]=="-" else {"r":[[False,t]]} for t in items]}
PROMPTS=["#Practice prompts (draft: swap for the teacher's own)","-Rear Window shows that watching other people changes the watcher. Discuss, using your own experience or opinion.","-How does Hitchcock make us feel part of Jeff's watching? Do you think this is a good or bad thing?","-Rear Window suggests that everyone has a secret. Do you agree?","-Which relationship in Rear Window did you connect with most, and why?"]
DRAFT_10ADV={
"1-3-1":[("E","Explain",["#Personal text response","A personal text response combines analysis of the text with your own connection or opinion. Explain that the CAT prompt will ask students to write about Rear Window and connect it to their own experiences or views.","#Structure","-Introduction: a focus (contention) that answers the prompt","-Body paragraphs: Explanation (how Rear Window shows the idea), Evidence (a moment, shot or line from the film), Connection (how it links to your own life, experience or opinion)","-Conclusion: return to the prompt and the focus","Model one body paragraph, labelling Explanation, Evidence and Connection in three colours."]),
 ("A","Application",["#Activity 1: label a model","Students are given a model body paragraph on Rear Window and label the Explanation, Evidence and Connection.","#Activity 2: sort the essay","In pairs, students put the parts of a short model essay (introduction, three body paragraphs, conclusion) back into order and explain how they decided.","#Activity 3: plan a structure","Students draw a structure for their own practice essay: a focus, three points and a conclusion."]),
 ("R","Reflect",["Which part of the structure do you find hardest: the Evidence or the Connection? Why?"]),
 ("N","Next steps",["Bring one moment from Rear Window that you want to write about, and a personal connection to it."])],
"1-3-2":[("E","Explain",["Recap the structure of a personal text response. Explain that a strong focus is specific and can be proved with evidence from the film.","Model turning a prompt into a focus sentence, then three points that each have a film moment as evidence. Remind students of CAMELS+D as a way to find evidence (camera, mise-en-scene, lighting, sound, dialogue, editing)."]),
 ("A","Application",["#Choosing a focus","Students choose one of the practice prompts below, or one from the teacher, and write a one-sentence focus.","#Planning the essay","Students plan: introduction, three body paragraphs (Explanation, Evidence, Connection each) and a conclusion. For each point they note the film moment and the CAMELS+D feature they will use.","#Writing one paragraph","Students write one body paragraph using Explanation, Evidence, Connection."]+PROMPTS),
 ("R","Reflect",["#Peer feedback","In pairs, students swap paragraphs and give feedback on:","-Clarity of the explanation","-Strength of the evidence","-Relevance of the personal connection"]),
 ("N","Next steps",["Write two more paragraphs from your plan, using the same structure."])],
"1-3-3":[("E","Explain",["In this lesson you complete a timed practice essay modelled on your assessment. You will:","-Choose a prompt","-Write a clear focus that answers it","-Write an introduction, body paragraphs and a conclusion","-Use evidence from Rear Window and a personal connection","Strong writing is clearly structured, uses evidence, and says what you think."]),
 ("A","Application",["#Step 1: prompt and plan","Choose a prompt and complete your plan: a focus, three topic sentences, the film moments and CAMELS+D features you will use, and a connection for each.","#Step 2: write the essay (timed)","Write a complete response: an introduction with your focus, body paragraphs (Explanation, Evidence, Connection) and a conclusion that returns to the prompt. You may use your plan and your CAMELS+D notes."]+PROMPTS),
 ("R","Reflect",["After writing, answer in your book:","-What part of your essay are you most confident in?","-Which moment from the film did you connect with most?","-What will you do differently in the CAT?"]),
 ("N","Next steps",["Rewrite one paragraph with clearer structure or better evidence.","Start a quote and scene bank sorted by theme (watching, relationships, danger) for the CAT."])],
"1-3-4":[("E","Explain",["Recap what worked in the last practice essay. Share two strong sentences from the last lesson (with student permission) and say why they work.","Today students write a second timed essay on a different prompt, aiming to fix the one thing they chose to improve."]),
 ("A","Application",["#Step 1: set a goal","Write one thing you will do better than last time (for example a clearer focus, stronger evidence or a more specific connection).","#Step 2: prompt and plan","Choose a different prompt from last lesson and plan: focus, three points, evidence and connections.","#Step 3: write the essay (timed)","Write a complete response in the structure you have learned."]+PROMPTS),
 ("R","Reflect",["Did you meet your goal? What evidence in your essay shows it?","What will you change before the CAT?"]),
 ("N","Next steps",["Finish your quote and scene bank. Bring your bank and plans to the CAT lessons."])],
"1-4-1":[("E","Explain",["Today you begin CAT 1. You will receive a prompt about Rear Window and write about connections to the text or your opinions about it.","You will be assessed on a clear focus, a well-structured response, relevant evidence from the film, and clear writing. This task is linked to curriculum codes VC2E10LE02, VC2E10LA02 and VC2E10LY05.","Go through the conditions: time, what you may bring (your plan and notes, as the teacher directs) and what to do if you finish early."]),
 ("A","Application",["#Step 1: prompt and plan","Read the prompt carefully. Complete a plan with a focus, three topic sentences, the film moments and CAMELS+D features you will use, and a connection for each point.","#Step 2: write","Begin your response: introduction with your focus, then body paragraphs using Explanation, Evidence and Connection."]),
 ("R","Reflect",["How far through your plan are you? What do you need to finish next lesson?"]),
 ("N","Next steps",["Do not take the draft home unless the teacher directs. Rest and be ready to finish next lesson."])],
"1-4-2":[("E","Explain",["Today you finish CAT 1. Recap the conditions and how much time you have. Remind students to leave time for a conclusion and proofreading."]),
 ("A","Application",["#Step 1: finish writing","Complete your body paragraphs and write a conclusion that returns to the prompt.","#Step 2: proofread","Read your response aloud quietly or in your head. Check that each paragraph has Explanation, Evidence and Connection, and correct spelling, punctuation and capital letters."]),
 ("R","Reflect",["What part of your response are you proudest of? What would you improve with more time?"]),
 ("N","Next steps",["Hand in your work. Next lessons begin the English conventions unit: sentence types."])]}
def parse_v6(path):
    # Sixth style (Year 7 Persuasive Poster, Term 2 Weeks 4-5): one Word file per lesson, paragraphs and tables, sections headed "L —", "E —", "A —", "R —", "N —".
    # The Learning Clarity row keeps the site's learning intention, success criteria and Do Now, then the file's Do Now detail, teacher preparation and lesson purpose.
    wk=7 if "week7term2" in path else 6 if "Week6Term2" in path else 5 if "week 5" in path else 4; n=int(re.search(r"(?:LESSON |\\L)(\d)\.docx",path).group(1)); key=f"2-{wk}-{n}"
    site=json.loads(re.search(r"const SAVED=(\{.*\});\n",open("07EN.html",encoding="utf-8").read()).group(1))
    body=ET.fromstring(zipfile.ZipFile(path).read("word/document.xml")).find(W+"body")
    text=lambda e:"".join(t.text or "" for t in e.iter(W+"t"))
    HEAD=re.compile(r"^(Teacher [a-z ]+|Part [A-Z][^.]*|Possible student responses|Teacher answers|Activity \d.*|Do Now.*Retrieval Practice|Teacher Assessment and Differentiation|Purpose of the Lesson):?$")
    rows={k:[] for k in "LEARN"}; sec="L"; keep=False
    def add(d,t):
        nonlocal keep
        if sec=="L":
            if not keep and t.startswith("Retrieval Practice"): keep=True; return   # heading and Do Now are already in the rows above
            if not keep and t.startswith("Retrieval Practice"): keep=True; return   # heading and Do Now are already in the rows above
            if not keep and ((t.startswith("Do Now") and len(t)<40) or t.startswith("Teacher preparation")): keep=True
            if not keep: return
        rows[sec].append(d)
    for k in body:
        if k.tag==W+"tbl":
            for i,tr in enumerate(k.findall(W+"tr")):
                cells=["; ".join(text(p).strip() for p in tc.findall(W+"p") if text(p).strip()) for tc in tr.findall(W+"tc")]
                if sec!="L" or keep: rows[sec].append({"r":[[True," | ".join(cells)]]} if i==0 else {"b":1,"r":[[False," | ".join(cells)]]})
            continue
        if k.tag!=W+"p": continue
        t=text(k).strip()
        if not t: continue
        m=re.match(r"([LEARN])\s*[\u2014\u2013-]\s*\w",t) or re.match(r"(E)-EXPLAIN:?$",t)
        if m: sec=m.group(1); keep=False; continue
        d=para(k)
        if not d.get("b") and not d.get("n") and len(t)<=70 and (HEAD.match(t) or re.match(r"Activity \d",t) or t[-1] not in '.?!:\u201d"'): d={"r":[[True,t]]}
        add(d,t)
    li,sc,dn=(site[f"{key}-{x}"] for x in ("li","sc","dn")); H=lambda t:{"r":[[True,t]]}
    L=[H("Learning Intention"),{"r":[[False,li]]},H("Success Criteria")]+[{"b":1,"r":[[False,x.strip()]]} for x in sc.split(" | ")]+[H("Do Now (retrieval practice)"),{"r":[[False,dn]]}]+rows["L"]
    labels=dict(L="Learning Clarity",E="Explain",A="Application",R="Reflect",N="Next steps")
    return {key:{"n":n,"title":site.get(f"{key}-title",""),"li":li,"sc":sc.split(" | "),"dn":dn,"rows":[{"k":k,"label":labels[k],"p":(L if k=="L" else rows[k])} for k in "LEARN"]}}
def parse_v7(path):
    # Seventh style (Year 7 Coraline, Term 1): one Word file of 22 lessons in order; each has a "Learning Clarity" heading (the title heading before it, if any, starts the lesson)
    # and E / A / R / N marker headings. The lessons fill the Coraline slots in SLOTS_CORALINE in order; the plan keeps the document's own Learning Clarity content.
    body=ET.fromstring(zipfile.ZipFile(path).read("word/document.xml")).find(W+"body")
    text=lambda e:"".join(t.text or "" for t in e.iter(W+"t"))
    def sty(k):
        p=k.find(W+"pPr"); s=p.find(W+"pStyle") if p is not None else None
        return s.get(W+"val") if s is not None else ""
    items=[]
    for k in body:
        if k.tag==W+"p":
            if text(k).strip(): items.append(("p",sty(k),text(k).strip(),k))
        elif k.tag==W+"tbl":
            items.append(("t","",[["; ".join(text(p).strip() for p in tc.findall(W+"p") if text(p).strip()) for tc in tr.findall(W+"tc")] for tr in k.findall(W+"tr")],k))
    LS=lambda x:x[0]=="p" and re.match(r"(L \u2014 )?Learning Clarity$|\u2014 Learning Clarity$",x[2])
    TI=lambda x:x[0]=="p" and x[1]=="Heading1" and re.match(r"(Lesson (\d+|[IV]+)\s*[:\u2014]|Coraline\u2019s Character$)",x[2])
    ls=[i for i,x in enumerate(items) if LS(x)]; bounds=[]
    for n,i in enumerate(ls):
        tt=[j for j in range(max(0,i-8),i) if TI(items[j])]
        bounds.append(tt[-1] if tt and (n==0 or tt[-1]>ls[n-1]) else i)
    bounds.append(len(items))
    site=json.loads(re.search(r"const SAVED=(\{.*\});\n",open("07EN.html",encoding="utf-8").read()).group(1))
    H=lambda t:{"r":[[True,t]]}; out={}
    for n,key in enumerate(SLOTS_CORALINE):
        rows={k:[] for k in "LEARN"}; sec="L"; first=True
        for x in items[bounds[n]:bounds[n+1]]:
            if x[0]=="t":
                for i,r in enumerate(x[2]): rows[sec].append({"r":[[True," | ".join(r)]]} if i==0 else {"b":1,"r":[[False," | ".join(r)]]})
                continue
            tx=x[2]
            if first and (TI(x) or LS(x)): first=False; 
            if TI(x) or LS(x): continue
            m=re.match(r"([EARN]) \u2014 ",tx)
            if m: sec=m.group(1); continue
            if re.match(r"L \u2014 ",tx): continue
            m=re.match(r"Learning Intention:\s*(.+)",tx)
            if sec=="L" and m and x[1] in ("","Normal"): rows["L"]+= [H("Learning Intention"),{"r":[[False,m.group(1)]]}]; continue
            d=para(x[3]); bul=x[1].startswith("List")
            if x[1].startswith("Heading"): d={"r":[[True,tx]]}
            elif bul and not d.get("b"): d={"b":1,"r":d["r"]}
            rows[sec].append(d)
        labels=dict(L="Learning Clarity",E="Explain",A="Application",R="Reflect",N="Next steps")
        out[key]={"n":n+1,"title":site.get(f"{key}-title",""),"li":site.get(f"{key}-li",""),"sc":[],"dn":"","rows":[{"k":k,"label":labels[k],"p":rows[k]} for k in "LEARN"]}
    return out
SLOTS_CORALINE=["1-3-1","1-4-1","1-4-2","1-4-3","1-4-4","1-5-1","1-5-2","1-6-1","1-6-2","1-6-3","1-6-4","1-7-1","1-7-2","1-7-3","1-7-4","1-8-1","1-8-2","1-8-3","1-8-4","1-9-1","1-9-2","1-9-3"]
def parse_v8(path):
    # Eighth style (Year 7 Article Analysis Podcast, Term 3 Week 9 to Term 4 Week 3): flat paragraphs. A "LESSON n" heading starts each lesson; "L/E/A/R/N \u2014" Heading2s start the rows.
    # Plain short paragraphs inside a row are sub-headings (bold); a "\u2022" inside one paragraph splits it into bullets. The 20 lessons fill ART_SLOTS in order.
    body=ET.fromstring(zipfile.ZipFile(path).read("word/document.xml")).find(W+"body")
    text=lambda e:"".join(t.text or "" for t in e.iter(W+"t")).strip()
    def sty(k):
        p=k.find(W+"pPr"); s=p.find(W+"pStyle") if p is not None else None
        return s.get(W+"val") if s is not None else ""
    ls=[];
    for k in body:
        if k.tag==W+"p" and text(k) and not re.match(r"End of Unit|Assessment note",text(k)): ls.append((sty(k),text(k),k))
        elif k.tag==W+"p" and text(k): ls.append(("END",text(k),k))
    idx=[i for i,x in enumerate(ls) if x[0]=="Heading1" and re.match(r"LESSON \d+",x[1])]
    end=next((i for i,x in enumerate(ls) if x[0]=="END" or x[1].startswith("End of Unit")),len(ls))
    idx.append(end); out={}; labels=dict(L="Learning Clarity",E="Explain",A="Application",R="Reflect",N="Next steps")
    site=json.loads(re.search(r"const SAVED=(\{.*\});\n",open("07EN.html",encoding="utf-8").read()).group(1))
    H=lambda s:{"r":[[True,s]]}
    for n,key in enumerate(ART_SLOTS):
        rows={k:[] for k in "LEARN"}; sec=None; li="";sc=[];dn=[];mode=None
        for sy,tx,el in ls[idx[n]+1:idx[n+1]]:
            if re.match(r"Term \d, Week \d+, Lesson",tx): continue
            m=re.match(r"([LEARN]) \u2014 ",tx)
            if sy=="Heading2" and m: sec=m.group(1); mode=None; continue
            if sec=="L":
                if tx in("Learning Intention","Success Criteria","Do Now"): rows["L"].append(H(tx)); mode={"Learning Intention":"li","Success Criteria":"sc","Do Now":"dn"}[tx]; continue
                if mode=="li": li=tx
                elif mode=="sc": sc.append(tx)
                elif mode=="dn": dn.append(tx)
                rows["L"].append({"b":1,"r":[[False,tx]]} if sy.startswith("List") else {"r":[[False,tx]]}); continue
            d=para(el)
            if sy.startswith("List"):
                for x in [y.strip() for y in tx.split("\u2022") if y.strip()]: rows[sec].append({"b":1,"r":[[False,x]]})
            elif len(tx)<45 and not tx.endswith((".","?","!",":")) and sec in "EA": rows[sec].append(H(tx))
            else: rows[sec].append(d)
        out[key]={"n":int(key.split("-")[2]),"title":site.get(key+"-title",""),"li":li,"sc":sc,"dn":" ".join(dn),"rows":[{"k":k,"label":labels[k],"p":rows[k]} for k in "LEARN"]}
    return out
ART_SLOTS=["3-9-1","3-9-2","3-9-3","3-9-4","3-10-1","3-10-2","3-10-3","3-10-4","4-1-1","4-1-2","4-1-3","4-1-4","4-2-1","4-2-2","4-2-3","4-2-4","4-3-1","4-3-2","4-3-3","4-3-4"]
def parse_draft(code):
    # Year 7 and 8 Advanced: every lesson is drafted in lp_<code>_draft.py (the Learning Clarity row comes from the site)
    MORE=__import__("lp_"+code[:2]+"adven_draft").MORE
    site=json.loads(re.search(r"const SAVED=(\{.*\});\n",open(code+".html",encoding="utf-8").read()).group(1)); out={}; H=lambda t:{"r":[[True,t]]}
    for key,rs in MORE.items():
        li,sc,dn=(site[f"{key}-{x}"] for x in ("li","sc","dn"))
        L={"k":"L","label":"Learning Clarity","p":[H("Learning Intention"),{"r":[[False,li]]},H("Success Criteria")]+[{"b":1,"r":[[False,x.strip()]]} for x in sc.split(" | ")]+[H("Do Now (retrieval practice)"),{"r":[[False,dn]]}]}
        out[key]={"n":int(key.split("-")[2]),"title":site.get(f"{key}-title",""),"li":li,"sc":sc.split(" | "),"dn":dn,"rows":[L]+[_row(*r) for r in rs]}
    return out
def parse_any(path):
    if path.startswith("draft:"): return parse_draft(path[6:])
    if "article analysis" in path.lower(): return parse_v8(path)
    if "Coraline.docx" in path: return parse_v7(path)
    if "year7week4" in path: return parse_v6(path)
    if path.endswith(("LP.docx","LPs.docx")): return parse_v5(path)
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
        for f in files: d.update(parse_any(f if os.path.isabs(f) or f.startswith("draft:") else os.path.join(ROOT,*f.split("/"))))
        for k in SKIP.get(code,()): d.pop(k,None)
        from PIL import Image; import io
        im=Image.open(io.BytesIO(zipfile.ZipFile(os.path.join(ROOT,*FILES["09EN"][0].split("/"))).read("word/media/image1.png"))); im=im.resize((300,round(im.height*300/im.width)),Image.LANCZOS)   # small, so a paste that ignores the display size is still modest
        buf=io.BytesIO(); im.save(buf,"PNG",optimize=True); logo=base64.b64encode(buf.getvalue()).decode()   # the school logo from the table's header row
        open(f"lessonplans/{code}.js","w",encoding="utf-8").write('window.LESSON_LOGO="data:image/png;base64,'+logo+'";\nwindow.LESSON_PLANS='+json.dumps(d,ensure_ascii=False,separators=(",",":"))+";\n")
        print(code,len(d),"lessons",sorted(d,key=lambda k:[int(x) for x in k.split("-")])[:3],"...")
    # tell the template which classes have lesson-plan files
    t=open("template.html",encoding="utf-8",newline="").read()
    t=re.sub(r"const LESSON_PLAN_CODES=\[[^\]]*\];","const LESSON_PLAN_CODES="+json.dumps(["10EN","08EN","EN12"]+list(FILES))+";",t,count=1)  # 08EN comes from build_08en_plans.py
    open("template.html","w",encoding="utf-8",newline="").write(t)
