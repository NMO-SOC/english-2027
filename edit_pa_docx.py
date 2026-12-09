# One-off: rewrites Lessons 17-24 (Term 1 Weeks 5-6) of the Year 9 Presenting Argument lesson-plan Word file.
# Week 5: CAT intro + topic, research x2, speech structure. Week 6: writing the speech, voice and cue cards, refining.
import re,zipfile,shutil,sys
from xml.sax.saxutils import escape
SRC=r"C:\Users\NMO\Department of Education\8801-it - SouthOakleighCollege\2. Faculties\English\Year Level Folder\Year 9\English\Semester 1\1. Presenting Argument\Lesson Plans\09EN - Presenting Argument - Lesson Plans.docx"
BAK=r"C:\Users\NMO\AppData\Local\Temp\claude\s\492521113732\scratchpad\09EN-PA-original.docx"
LANG='<w:lang w:val="en-AU"/>'
def run(t,b=False): return f'<w:r><w:rPr>{"<w:b/><w:bCs/>" if b else ""}{LANG}</w:rPr><w:t xml:space="preserve">{escape(t)}</w:t></w:r>'
def runs(s): return "".join(run(x,i%2==1) for i,x in enumerate(s.split("**")) if x)
def para(s):
    if s.startswith("## "): return f'<w:p><w:pPr><w:rPr>{LANG}</w:rPr></w:pPr>{run(s[3:],True)}</w:p>'
    if s.startswith("- "): return f'<w:p><w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="11"/></w:numPr><w:rPr>{LANG}</w:rPr></w:pPr>{runs(s[2:])}</w:p>'
    return f'<w:p><w:pPr><w:rPr>{LANG}</w:rPr></w:pPr>{runs(s)}</w:p>'
def cell(md): return "".join(para(l) for l in md.strip().split("\n") if l.strip())
def L(li,sc,dn,note=""):
    return f"## Learning Intention\n{li}\n## Success Criteria\n"+"\n".join("- "+x for x in sc)+f"\n## Do Now (retrieval practice)\n{dn}"+(f"\n{note}" if note else "")
MODEL="""## The model speech (original, written for this unit)
“Good morning, everyone. Think about the last time you walked past the oval at lunch. Where were the students? Crammed into the corridors. Why? Because the oval has no shade.
Our school should plant shade trees on the oval, and I want to give you three reasons.
First, it is a matter of safety. Last summer the oval reached 38 degrees. That is dangerous, and no student should have to choose between the heat and the crowd.
Second, shade is about wellbeing. When students can sit outside, they talk, they laugh and they recharge. We all know how much better we feel after fresh air.
Third, trees pay us back. They cool the ground, they clean the air and they last for generations. This is an investment, not an expense.
So let us stop making students hide indoors. Let us give them the space they deserve. Plant the trees. Thank you.”"""
LES={
17:("Lesson 17: Analysing a Model Speech","Lesson 17: Introducing CAT 1 and Choosing a Topic",dict(
 L=L("We will understand CAT 1 and choose a topic for our speech.",["I can explain what CAT 1 asks me to do.","I can name the three criteria.","I can choose a topic and write my contention."],"Write one issue you feel strongly about and one reason why.","Collect a few responses. Students may return to this list when they choose their topic."),
 E="""## What CAT 1 asks you to do
In Week 7 each student delivers a persuasive speech to the class. Today students receive the CAT 1 task sheet. (Teacher note: hand out the task sheet and display the agreed time limit and conditions, including how cue cards are supplied.)
Revisit the three criteria in student language (see Lesson 1 for the Established descriptors):
- **Deliver:** a structured speech, with voice, eye contact and gesture that engage the audience.
- **Position:** inclusive and persuasive language that brings the audience along.
- **Justify:** reasons, evidence and evaluative words that support the contention.
## What makes a good topic
- It is an issue people can disagree about.
- It matters to the audience.
- You can find reliable information about it.
- You can give three reasons for your view.
## The contention
A contention is one clear sentence that states your position, for example: “Our school should plant shade trees on the oval.” Students may build on the issue from their written argument or choose a new one, as the task sheet allows.""",
 A="""## Activity 1: Read the task sheet
Students annotate the task sheet: the audience, the purpose, the time limit, the conditions and the criteria. Check understanding with three quick questions (cold-call).
## Activity 2: Brainstorm issues
Students list five possible issues and score each against the four topic questions (one point for each yes).
## Activity 3: Choose a topic
Students choose their topic and write their contention and three possible reasons on the task sheet.
## Activity 4: Topic check
Students share their contention with a partner, who says whether it is clear and arguable. The teacher checks and approves each topic before research begins.
## Extension
Write the strongest argument against your contention, and how you would answer it.""",
 R="- What makes your topic a good one for this audience?\n- Which of your three reasons are you most confident about?\n- What will you need to find out?",
 N="- Finish your contention and three possible reasons on the task sheet.\n- Next lesson we will start researching your topic.")),
18:("Lesson 18: Features of Voice: Presenting Argument Aloud","Lesson 18: Researching Our Topic (Part 1): Finding Reliable Sources",dict(
 L=L("We will find reliable sources and take notes for our speech.",["I can find at least two reliable sources.","I can check who wrote a source and when.","I can record key facts and where they came from."],"Write one way you could tell whether a website can be trusted."),
 E="""## How to tell if a source is reliable
- **Author:** is it written by an expert or an organisation you can name?
- **Date:** is it recent enough for your topic?
- **Evidence:** does it give facts, figures and references?
- **Purpose:** is it informing you, or trying to sell you something?
- **Agreement:** do other reliable sources say the same thing?
(Teacher note: statistics in the model speech are invented for teaching. Students must use real, checked information in their own speeches.)
## Taking notes
Take notes in your own words, not copied sentences. Use a three-column table: Fact or example, Source, Date. Model one entry aloud, for example: “Oval reached 38°C in January | Bureau of Meteorology | 2025”.""",
 A="""## Activity 1: Find sources
Students find at least two reliable sources on their topic, for example a government site, a news organisation or a research organisation.
## Activity 2: Check the sources
For each source, students answer the five questions above and keep or reject it, with a reason.
## Activity 3: Take notes
Students record at least six facts or examples in the notes table, with the source and date for each.
## Activity 4: Partner check
Partners swap notes and tick any entry that is missing a source or is copied word for word.
## Extension
Find one reliable source that disagrees with you and note what it says.""",
 R="- Which of your sources is the most reliable? How do you know?\n- Where do you still have gaps in your information?\n- How is note-taking in your own words different from copying?",
 N="- Add at least two more facts to your notes table.\n- Next lesson we will choose the strongest evidence.")),
19:("Lesson 19: Writing the Speech and Preparing Cue Cards","Lesson 19: Researching Our Topic (Part 2): Choosing the Strongest Evidence",dict(
 L=L("We will choose the strongest evidence for each reason.",["I can match evidence to each reason.","I can explain how my evidence supports my contention.","I can sort my research into three points."],"Write your contention from memory."),
 E="""## Evidence that persuades
- **Facts and statistics:** precise and checked.
- **Expert opinion:** a named person or organisation.
- **Examples:** a real case that the audience can picture.
- **Personal experience:** short, and used to support a reason, not to replace it.
Link each piece of evidence to its reason using the TEEL steps from Lesson 5.
## Sorting your research into three points
Group your notes by reason. Choose the three strongest reasons and the best evidence for each, and keep one spare. Check that every point supports the contention and no two points say the same thing.
## Evaluative language
The Justify criterion asks for words that show judgement, for example essential, harmful, unfair, dangerous. Choose one evaluative word for each of your points.""",
 A="""## Activity 1: Fill the gaps
Students find extra evidence for any reason with thin support.
## Activity 2: Sort the notes
Students sort their notes into three reasons and rank them from strongest to weakest.
## Activity 3: The evidence table
Students complete a four-column table: Reason, Evidence, Source, Why this supports my contention.
## Activity 4: Peer check
A partner reads the table and says which reason is the weakest and what would strengthen it.
## Extension
Write the best argument against your strongest point and how you would answer it.""",
 R="- Which piece of evidence will be most convincing to your audience?\n- Which reason still needs support?\n- How confident are you in your three points?",
 N="- Finish your evidence table.\n- Next lesson we will revise how a speech is structured.")),
20:("Lesson 20: First Rehearsal and Feedback","Lesson 20: Revising Speech Structure: Introduction, Three Body Points and Conclusion",dict(
 L=L("We will revise the structure of a speech: introduction, three body points and a conclusion.",["I can identify each part of a speech in a model.","I can plan an introduction that hooks the audience and states my contention.","I can plan three body points and a conclusion."],"Write one thing that makes a speaker convincing.","Collect responses on the board. Return to the list at the end of the lesson."),
 E="""## The structure of a persuasive speech
- **Introduction:** a hook that grabs attention, your contention and a preview of your three reasons.
- **Body point 1:** a signpost (First…), the reason, the evidence and a link back to the contention.
- **Body point 2:** a signpost (Second…), the reason, the evidence and a link back to the contention.
- **Body point 3:** a signpost (Third…), the reason, the evidence and a link back to the contention.
- **Conclusion:** restate the contention, remind the audience of your three reasons and finish with a call to action or a memorable final line.
"""+MODEL+"""
Read the speech aloud twice, once for sense and once while students label it.""",
 A="""## Activity 1: Label the model speech
Students label the hook, contention, preview, three signposts, three pieces of evidence, restated contention and call to action.
## Activity 2: Plan my speech
Students complete a one-page plan using their evidence table: hook, contention, preview, three body points (reason, evidence, link) and conclusion.
## Activity 3: Check the order
Students decide the order of their three points and explain it to a partner (for example, strongest point last so the audience remembers it).
## Activity 4: Structure checklist
Partners check each other’s plan against the structure above and give one suggestion.
## Extension
Write a second hook for your introduction and decide which is stronger.""",
 R="- Which part of the structure do you find hardest to write?\n- How do the signposts help a listener?\n- What will your call to action be?",
 N="- Finish your one-page speech plan.\n- Next week we will write the speech.")),
21:("Lesson 21: Refining the Speech Using Feedback","Lesson 21: Writing the Speech (Part 1): The Opening and First Point",dict(
 L=L("We will write the opening and first point of our speech for the ear.",["I can write an opening that hooks the audience and states my contention.","I can write my first point with a reason and evidence.","I can use direct address and signposts."],"Write your opening line, then check it against your plan from Lesson 20."),
 E="""## Writing for the ear
Students turn the one-page plan from Lesson 20 into a full script. A speech is written to be heard, so:
- **Direct address:** speak to the audience (you, we, let us).
- **Spoken rhythm:** short sentences, with a few longer ones for variety. Use the rule of three.
- **Signposts:** First, Second, Finally.
- **Repetition:** return to the contention in the opening, the middle and the end.
- **Contractions:** acceptable in speech where they sound natural.
## The opening
A strong opening has three parts: a hook (a question, a surprising fact or a short story), the contention and a preview of the three reasons. Model one opening aloud and name each part.""",
 A="""## Activity 1: Write the opening
Students write the opening in full. A partner reads it aloud to test whether it sounds natural.
## Activity 2: Write the first point
Students write the first body point as a spoken paragraph: signpost, reason, evidence (short and clear) and a link back to the contention.
## Activity 3: Read it aloud
Students read their script quietly aloud and mark any sentence that was hard to say, then shorten or rewrite it.
## Extension
Add a rhetorical question or an inclusive pronoun to the opening and explain its effect.""",
 R="- What did you change most when moving from your plan to spoken sentences?\n- Does your opening make the audience want to listen?\n- Which sentence was hardest to say aloud?",
 N="- Finish your opening and first point.\n- Next lesson we will write the rest of the speech.")),
22:("Lesson 22: Rehearsing the Whole Speech","Lesson 22: Writing the Speech (Part 2): Points Two and Three and the Conclusion",dict(
 L=L("We will write the rest of our speech and use persuasive language to position the audience.",["I can write points two and three with evidence.","I can write a conclusion that ends with a call to action.","I can use at least one persuasive technique in each point."],"Name one persuasive technique and give an example from your opening."),
 E="""## Using persuasive language to position the audience
The Position criterion asks for inclusive and persuasive language that brings the audience along. Revisit the effect verbs from Lesson 7 (positions, encourages, urges, unites). Aim for at least two techniques in the opening and one in each body point, for example inclusive language (we, us), rhetorical questions, emotive language, repetition and the rule of three.
## The conclusion
The conclusion is the last thing the audience hears. Restate the contention in new words, remind the audience of the three reasons in one sentence and finish with a call to action or a memorable closing line.""",
 A="""## Activity 1: Write points two and three
Students write points two and three as spoken paragraphs, with signposts, evidence and a link to the contention.
## Activity 2: Write the conclusion
Students write the conclusion in full and test the final line by reading it aloud.
## Activity 3: Add techniques and evaluative words
Students add at least one persuasive technique to each point and one evaluative word, and note the effect of each in the margin.
## Activity 4: Read the whole speech
Students read the whole script quietly aloud, with a timer, and record the time against the limit.
## Extension
Rewrite one paragraph so it sounds as persuasive as possible, and say what you changed.""",
 R="- Which sentence do you most want the audience to remember?\n- Which technique has the strongest effect in your speech?\n- Is your speech inside the time limit?",
 N="- Finish the script.\n- Next lesson we will practise delivery and make cue cards.")),
23:("Lesson 23: Checking the Speech Against the Criteria","Lesson 23: Features of Voice and Cue Cards",dict(
 L=L("We will plan features of voice and make cue cards for our speech.",["I can use volume, pace and pause for effect.","I can make cue cards with keywords.","I can mark pauses and emphasis on my cue cards."],"Read one sentence aloud three ways and choose the most persuasive.","Project this sentence: “We cannot keep ignoring the problem.” Students read it quietly to a partner in three ways (flat, urgent, slow and serious), then choose the most persuasive and say why."),
 E="""## Delivery is part of the argument
The Deliver criterion asks students to use tone, pace, eye contact and gesture to engage the audience.
- **Volume:** louder to stress a key point, softer to draw the audience in.
- **Pace:** slower for important ideas and evidence. Rushing is the most common error.
- **Pause:** a silence before or after a key line gives the audience time to think.
- **Tone:** the attitude your voice carries (serious, urgent, hopeful) should match your contention.
- **Eye contact:** look at the audience for a full phrase at a time, glancing at cue cards only briefly.
- **Gesture and posture:** stand tall, keep hands relaxed and use one or two deliberate gestures.
## Cue cards
A cue card holds keywords, not sentences. Write in large print, use no more than five or six words per line and number each card. Cue cards prompt memory; they are not read aloud. (Teacher note: confirm that cue-card supply for the CAT matches the assessment conditions.)
Mark up each card with a simple system: / for a short pause, // for a longer pause, underline for words to stress and LOOK where eye contact must be held.
Script: “Second, shade is about wellbeing. When students can sit outside, they talk, they laugh and they recharge.”  Cue card: “2. WELLBEING / talk, laugh, recharge”""",
 A="""## Activity 1: Voice laboratory
In pairs, students practise three lines, marking volume (underline), pause (a slash) and pace (an arrow), then read them to a partner who names the choices.
1. “Every year, we lose another playground.”
2. “This is not about convenience. It is about safety.”
3. “Together, we can make a difference, and we can start today.”
## Activity 2: Make the cue cards
Students make a numbered cue card for the opening, each point and the conclusion.
## Activity 3: Mark up the cards
Students mark pauses and stress on every card, and write LOOK where they will hold eye contact.
## Activity 4: Peer check
Partners listen to one point delivered from the cards and tick Yes, Sometimes or Not yet for volume, pace, pause, eye contact and clarity.
## Extension
Choose a line from your own speech and plan exactly how you will deliver it.""",
 R="- Which feature of voice do you use most naturally, and which feels least natural?\n- How did a pause change the effect of a sentence?\n- Do your cue cards support you without tempting you to read?",
 N="- Finish and mark up your cue cards.\n- Practise your opening and first point aloud twice at home.")),
24:("Lesson 24: Small-Group Rehearsal with a Timer","Lesson 24: Refining the Speech Using Feedback",dict(
 L=L("We will rehearse our speech and refine it using feedback.",["I can present my speech to a partner.","I can give specific feedback using the criteria.","I can use feedback to improve one section."],"Write one thing you will focus on when you present.","Students choose one feature of voice or structure to prioritise today."),
 E="""## Why rehearse with a partner
A partner is a safe first audience. Rehearsal reveals what a writer cannot hear alone: unclear sentences, rushed passages and unconvincing evidence. This run is a draft of the performance, not the finished one.
## Feedback linked to the criteria
Use the feedback routine from Lesson 14 (two strengths, one next step) against the three CAT criteria: **Deliver** (voice, eye contact, structure, cue cards), **Position** (inclusive and persuasive language) and **Justify** (reasons, evidence and evaluative words).
## The rehearsal routine
1. Presenter announces their one focus.
2. Presenter delivers the speech from cue cards. The partner listens and takes notes against the criteria.
3. Partner gives two strengths and one next step, with evidence from what they heard.
4. Presenter writes the feedback down and summarises it back.
## Refining is selective
Sort feedback into three groups: must change (affects the criteria), could change (improves quality) and leave (a matter of taste). Change the first group first.
## The time limit
Display the time limit for the CAT. A speech that runs over loses marks, and one that is far too short may not cover enough. Time the speech, then trim or add.""",
 A="""## Activity 1: Rehearsal with feedback
In pairs, students take turns presenting the whole speech from cue cards. The listener completes a feedback slip: Deliver, Position and Justify, with a tick, a comment and one next step.
## Activity 2: Sort the feedback
Presenters mark each piece of feedback must change, could change or leave, then rewrite or re-rehearse their weakest section and present it again.
## Activity 3: Timed run
One partner times while the other presents. Record the time against the limit and decide what to cut or add.
## Activity 4: Criteria check
Students match each criterion to a part of their speech and fix the thinnest one.
## Extension
Present with no cards in your hand, using them only if you need to.""",
 R="- How closely did your partner’s view match what you expected?\n- Which piece of feedback will make the biggest difference?\n- Are you inside the time limit? What will you change if not?",
 N="- Make the changes from your feedback to your script and cue cards.\n- Practise the whole speech aloud once, timed, before next lesson.")),
}
if __name__=="__main__":
    z=zipfile.ZipFile(SRC); shutil.copy(SRC,BAK) if not __import__("os").path.exists(BAK) else None
    x=z.read("word/document.xml").decode("utf8")
    for n,(old,new,cells) in LES.items():
        assert x.count(old+"</w:t>")==1,old
        x=x.replace(old+"</w:t>",escape(new)+"</w:t>")
        i=x.index(escape(new)+"</w:t>"); a=x.index("<w:tbl>",i); b=x.index("</w:tbl>",a)
        tbl=x[a:b]; rows=re.split(r"(?=<w:tr[ >])",tbl); assert len(rows)==7,len(rows)   # [pre, logo, L, E, A, R, N]
        for r,key in zip(range(2,7),"LEARN"):
            tcs=[m.start() for m in re.finditer(r"<w:tc[ >]",rows[r])]; assert len(tcs)==3
            s=rows[r].index("</w:tcPr>",tcs[2])+len("</w:tcPr>"); e=rows[r].rindex("</w:tc>")
            rows[r]=rows[r][:s]+cell(cells[key])+rows[r][e:]
        x=x[:a]+"".join(rows)+x[b:]
    for o,nw in [("Built in Lessons 10–12 (structure), 16 and 18–25 (speech planning, voice and rehearsal).","Built in Lessons 10–12 (structure), 16 and 20–25 (speech structure, writing, voice and rehearsal)."),
                 ("Built in Lessons 3, 6–7, 13 and 19.","Built in Lessons 3, 6–7, 13 and 22."),
                 ("Built in Lessons 2, 4–5, 9, 11 and 13.","Built in Lessons 2, 4–5, 9, 11, 13 and 18–19."),
                 ("Lessons 21, 23, 24 and 25 refer to","Lessons 17, 24 and 25 refer to"),
                 ("Model speech; features of voice; writing the speech and cue cards; first rehearsal","CAT 1 and topic; researching (two lessons); revising speech structure"),
                 ("Refining; whole-speech rehearsal; criteria check; small-group timed rehearsal","Writing the speech (two lessons); voice and cue cards; rehearsal and refining")]:
        assert x.count(o)==1,o; x=x.replace(o,escape(nw))
    out=SRC+".new"
    with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED) as zo:
        for it in z.infolist(): zo.writestr(it,x.encode("utf8") if it.filename=="word/document.xml" else z.read(it.filename))
    z.close(); shutil.move(out,SRC); print("docx updated")
