# Year 11 Crisis (crafting texts) lesson plans: docx -> lessonplans/EN12.js (E, A, R, N as written) and EN12.html Term 2 W1-W4 lesson text.
# LI, success criteria, Do Nows and titles are drafted to match the site's style (the docx has none of the Do Nows). Run: python build_en12_crisis.py, then python build.py EN12.html
import re,json,docx
F=r"C:/Users/NMO/Downloads/2027 Year 11 Crisis LEARN Lesson Plans.docx"
SLOTS=[f"2-{w}-{i}" for w,n in ((1,4),(2,4),(3,4),(4,3)) for i in range(1,n+1)]   # 15 slots, including the Week 1 ad libitum slot
T=[ # title, learning intention, success criteria, Do Now
("Crisis: what is a crisis?","We will explore what a crisis is and how people respond to one.",["I can explain what causes a crisis.","I can describe how people cope.","I can name the four forms I can choose from."],"Write one word you link with the word crisis."),
("Mentor text 1: voice in The Catcher in the Rye","We will analyse how Salinger creates a distinctive first-person voice.",["I can identify features of Holden's voice.","I can explain how his voice shows he is in crisis.","I can support my point with an example."],"Describe in one sentence how someone you know speaks."),
("Mentor text 1: grief, guilt and voice","We will analyse how Salinger shows grief and guilt, and experiment with voice.",["I can explain how understatement shows grief.","I can use concrete detail to reveal feeling.","I can write an opening in a distinctive voice."],"Show sadness in one sentence without using the word sad."),
("Mentor text 2: The Light of Coincidence","We will understand how Kennedy builds a story around a moral test.",["I can summarise the narrator's dilemma.","I can explain the choice he makes.","I can explain how the anecdotes build to the crisis."],"Write one sentence about a hard choice someone has to make."),
("Mentor text 2: motif, voice and fragments","We will analyse how Kennedy uses motif, voice and sentence fragments.",["I can explain how the jigsaw mirrors the decision.","I can explain the effect of a sentence fragment.","I can use an object as a motif in my writing."],"Define motif in your own words."),
("Mentor text 3: tension in O'Flaherty's story","We will analyse how O'Flaherty creates tension in a third-person narrative.",["I can explain how setting creates tension.","I can explain the effect of short sentences.","I can describe the sniper's changing emotions."],"Write one way a writer can make a reader feel tense."),
("Showing emotion and twist endings","We will show emotion through action and write a twist ending.",["I can show a feeling through action.","I can use a physical sensation to show emotion.","I can end with a short, surprising final line."],"Show the feeling nervous through one action, without naming it."),
("Mentor text 4: Rowling on failure","We will understand how Rowling reflects on a personal crisis.",["I can summarise Rowling's key ideas about failure.","I can identify features of personal reflection.","I can explain what she learned."],"Write one thing you have learned from a mistake."),
("Mentor text 4: techniques and a reflective opening","We will analyse Rowling's techniques and write a reflective opening.",["I can explain how humour, confession and paradox engage an audience.","I can move from anecdote to insight.","I can write a reflective opening."],"Define paradox and give one example."),
("Choosing a crisis, form and persona","We will choose a crisis, a form and a persona for our piece.",["I can choose a crisis for my piece.","I can explain why my form suits my idea.","I can describe my persona or main character."],"List two crises you could write about."),
("Planning the structure","We will plan the structure of our piece.",["I can plan a beginning, middle and end.","I can choose techniques from the mentor texts.","I can explain my plan to a partner."],"Name one technique you want to borrow and the text it comes from."),
("Drafting the opening","We will draft an opening that establishes voice, setting and crisis.",["I can hook the reader.","I can establish a clear voice and point of view.","I can introduce the crisis."],"Write the first line of your piece."),
("Developing the middle","We will develop the middle of our piece through significant events or reflection.",["I can build towards a turning point.","I can show, rather than tell, my persona's feelings.","I can keep the sequence clear."],"Write one event that leads to your turning point."),
("Drafting the ending and peer feedback","We will draft an ending and give useful peer feedback.",["I can write an ending that resolves or reflects on the crisis.","I can give specific feedback using the checklist.","I can name one change I will make."],"Write one thing a good ending should do."),
("Editing and the Writer's Statement","We will edit our piece and explain our writing choices.",["I can edit for expression, spelling and punctuation.","I can explain my choices in a Writer's Statement.","I can check my piece against the task."],"Find and fix one error in your last paragraph.")]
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
d=docx.Document(F); assert len(d.tables)==15
H=lambda x:{"r":[[True,x]]}
D={}
for i,t in enumerate(d.tables):
    title,li,sc,dn=T[i]
    L=[H("Learning Intention"),{"r":[[False,li]]},H("Success Criteria")]+[{"b":1,"r":[[False,s]]} for s in sc]+[H("Do Now (retrieval practice)"),{"r":[[False,dn]]}]
    rows=[{"k":"L","label":"Learning Clarity","p":L}]+[{"k":k,"label":l,"p":conv(t.rows[j].cells[1])} for j,(k,l) in zip(range(1,5),[("E","Explain"),("A","Application"),("R","Reflect"),("N","Next steps")])]
    D[SLOTS[i]]={"n":i+1,"title":title,"li":li,"sc":sc,"dn":dn,"rows":rows}
logo=re.search(r'window\.LESSON_LOGO="[^"]*";',open("lessonplans/09EN.js",encoding="utf-8").read()).group(0)
open("lessonplans/EN12.js","w",encoding="utf-8").write(logo+"\nwindow.LESSON_PLANS="+json.dumps(D,ensure_ascii=False,separators=(",",":"))+";\n")
s=open("EN12.html",encoding="utf-8",newline="").read()
m=re.search(r"const SAVED=(\{.*\});",s); S=json.loads(m.group(1)); old=m.group(1)
for k,l in D.items():
    S[f"{k}-title"]=l["title"]; S[f"{k}-li"]=l["li"]; S[f"{k}-sc"]=" | ".join(l["sc"]); S[f"{k}-dn"]=l["dn"]
new=json.dumps(S,ensure_ascii=False,separators=(",",":")) if ": " not in old[:40] else json.dumps(S,ensure_ascii=False)
open("EN12.html","w",encoding="utf-8",newline="").write(s.replace(old,new,1))
print("ok",len(D))
