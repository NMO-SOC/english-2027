# Year 8 Advanced S2 CAT 3: Oral Issues Presentation. DRAFT task sheet and developmental rubric in the school's CAT layout (header table, task, conditions, requirements, rubric); teachers to check.
import os
from docx import Document
from docx.shared import Pt,RGBColor,Cm
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document(); d.styles["Normal"].font.name="Calibri"; d.styles["Normal"].font.size=Pt(11)
for s in d.sections: s.left_margin=s.right_margin=Cm(2); s.top_margin=s.bottom_margin=Cm(1.8)
def shade(c,hexc):
    p=c._tc.get_or_add_tcPr(); sh=OxmlElement("w:shd"); sh.set(qn("w:val"),"clear"); sh.set(qn("w:fill"),hexc); p.append(sh)
def tbl(rows,widths=None,head=False):
    t=d.add_table(rows=len(rows),cols=len(rows[0])); t.style="Table Grid"; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,r in enumerate(rows):
        for j,x in enumerate(r):
            c=t.cell(i,j); c.text=""; p=c.paragraphs[0]; run=p.add_run(x); run.font.size=Pt(10)
            if (head and i==0) or (j==0 and not head): run.bold=True
            if head and i==0: shade(c,"1F3864"); run.font.color.rgb=RGBColor(255,255,255)
            if widths: c.width=Cm(widths[j])
    return t
def H(t,l=1): d.add_heading(t,level=l)
def P(t,b=False):
    p=d.add_paragraph(); r=p.add_run(t); r.bold=b; return p
def B(items):
    for x in items: d.add_paragraph(x,style="List Bullet")
tbl([["Name",""],["Teacher",""]],[3,14]); d.add_paragraph()
P("South Oakleigh College",True); P("Year 8 Advanced English  |  Semester 2  |  CAT 3 (08ADVEN1_S2_CAT3)",True)
tbl([["Task: Prepare and deliver a persuasive oral presentation (4 to 5 minutes) about a contemporary issue that matters to young people. Research the issue, take a clear position, support it with reliable evidence and persuade your audience using voice, language and slides."]],[17]); d.add_paragraph()
tbl([["Assessment Conditions: Students must produce their own work and be able to demonstrate and authenticate this. Draft notes, research notes and discussions with teachers are types of evidence. AI may not be used to write the script. Students deliver the presentation live to the class. Slides and cue cards may be used; the script may not be read word for word. Students submit their slides, script or cue cards, and source list."],["By submitting this task, students acknowledge that they have adhered to the above conditions."]],[17]); d.add_paragraph()
P("High Expectations – Respect – Responsibility – Resilience – Teamwork",True)
H("Oral Issues Presentation",1)
P("Due: Term 4, Week 4.",True)
P("Curriculum codes: VC2E8LY01, VC2E8LY05, VC2E8LY09")
H("The driving question",2)
P("What is an important issue facing young people today, and how can you persuade an audience to share your position?")
H("The task",2)
P("You will choose an issue, research it using a range of reliable sources, develop a clear position and present a persuasive talk to your class. Your presentation must show that you can weigh evidence, consider other views and communicate your ideas clearly and persuasively.")
H("Choosing an issue",2)
P("Your issue must be arguable (reasonable people can disagree), relevant to your audience and supported by evidence you can find. Some examples are below. You may choose your own with teacher approval.")
B(["Should schools start later in the morning?","Should social media be restricted for people under 16?","Should students have a say in what they learn?","Should mobile phones be banned in schools?","Do video games help or harm young people?","Should homework be banned?"])
H("Your presentation must include",2)
B(["An opening that grabs the audience's attention","A clear statement of your position (your contention)","At least three reasons, each supported by evidence from reliable sources","Consideration of an opposing view and your response to it (rebuttal)","Persuasive language (for example rhetorical questions, emotive language, repetition, direct address, the rule of three)","A strong conclusion that leaves the audience with a call to action or a lasting thought","Slides that support your talk (images, key words, data), not the full script","A list of at least three sources"])
H("Process and evidence of learning",2)
B(["Choose and test your issue (Term 3, Week 10)","Research and evaluate sources, and take notes (Term 3, Week 10 to Term 4, Week 1)","Structure your talk and draft a script (Term 4, Week 1)","Practise voice, pace and engagement; use feedback (Term 4, Weeks 2 and 3)","Complete final checks and deliver the presentation (Term 4, Week 4)"])
H("Success criteria",2)
B(["I can explain my issue and state a clear position.","I can support my position with relevant, reliable evidence.","I can acknowledge another view and respond to it.","I can use persuasive language and structure my talk clearly.","I can use my voice, pace, eye contact and slides to engage my audience.","I can talk within the time and without reading from a script."])
H("Developmental rubric",2)
P("The descriptors show what the student can do at each stage: Requires Support, Developing, Established, Highly Developed, Exceeding.")
R=[["Criteria","Requires Support","Developing","Established","Highly Developed","Exceeding"],
["Position and understanding of the issue","States an issue with little explanation.","States a position with some explanation of the issue.","Explains the issue and states a clear position.","Explains the issue with insight and a precise, arguable position.","Presents a sophisticated, original position that shows deep understanding of the issue."],
["Evidence and research","Uses little or irrelevant evidence.","Uses some evidence, with limited checking of sources.","Uses relevant evidence from reliable sources.","Selects and integrates strong evidence from a range of sources.","Evaluates sources and integrates a range of evidence seamlessly to strengthen the argument."],
["Reasoning and rebuttal","Gives opinions without reasons.","Gives reasons that are not fully developed; rebuttal limited.","Gives developed reasons and responds to an opposing view.","Develops logical reasons and rebuts opposing views convincingly.","Builds a cohesive, compelling line of reasoning that anticipates and answers counter-arguments."],
["Persuasive language and structure","Limited structure; few persuasive techniques.","Some structure; some persuasive techniques used.","Clear structure and appropriate persuasive techniques.","Purposeful structure and varied, effective persuasive techniques.","Crafts structure and language with flair to influence the audience throughout."],
["Delivery and engagement","Delivery is hard to follow; reads from notes.","Delivery is understandable; limited eye contact or variation.","Clear voice, pace and eye contact; slides support the talk.","Controlled, expressive delivery that engages the audience; slides add value.","Confident, polished delivery that holds the audience; slides and voice work together expertly."],
["Time and process","Talk is much too short or long; little evidence of drafting.","Talk is close to the time; some evidence of drafting.","Talk is within time; sources and notes are submitted.","Talk is well timed; process shows careful drafting and rehearsal.","Timing is precise; the process shows extensive planning, rehearsal and refinement."]]
tbl(R,[3.2,2.8,2.8,2.8,2.8,2.8],head=True)
d.add_paragraph(); P("DRAFT: written by Claude from the unit's lessons; teachers to check the conditions, criteria and rubric before issuing.")
out=r"C:\Users\NMO\Department of Education\8801-it - SouthOakleighCollege\2. Faculties\English\Year Level Folder\Year 8\Advanced English\Semester 2\3. Oral Issues Presentation\Assessments & Rubrics\2027 08ADVEN1 S2 CAT 3 - Oral Issues Presentation.docx"
d.save(out); print("saved")
