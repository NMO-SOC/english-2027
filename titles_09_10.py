# Short lesson titles for the 09EN and 10EN lessons that had none (a title shows after the lesson number, as on the VCE plans).
import re,json
T9="""1-3-1|Choosing an issue and planning
1-3-2|Structuring a written argument
1-3-3|Drafting the introduction and body
1-3-4|Drafting the conclusion
1-4-1|Precise and persuasive language
1-4-2|Editing and giving feedback
1-4-3|Proofreading and finishing
1-4-4|From written argument to speech plan
1-5-1|Introducing CAT 1 and choosing a topic
1-5-2|Finding reliable sources
1-5-3|Choosing the strongest evidence
1-5-4|Structuring a speech
1-6-1|Writing the opening and first point
1-6-2|Writing points two and three and the conclusion
1-6-3|Voice and cue cards
1-6-4|Rehearsing and refining
1-7-1|Final rehearsal
1-7-2|CAT 1: presentations
1-7-3|CAT 1: presentations
1-7-4|Finishing presentations and reflecting
1-8-1|Introducing Whale Rider
1-8-2|Setting: Whangara, New Zealand
1-8-3|Māori culture and the legend of Paikea
1-8-4|Predicting how context shapes the story
1-9-1|Introducing CAMELS+D: camera
1-9-2|Lighting, sound and editing
1-9-3|Applying CAMELS+D to a clip
2-1-4|Ad libitum: catch-up
2-2-1|Characters: Pai
2-2-2|Characters: Koro
2-2-3|Nanny Flowers, Porourangi and Rawiri
2-2-4|Relationships that drive the story
2-3-1|Theme: tradition and change
2-3-2|Theme: gender and leadership
2-3-3|Themes: family and belonging
2-3-4|Culture and identity
2-4-1|Scene analysis and sound
2-4-2|Symbols and an analytical paragraph
2-4-3|Setting, landscape and symbolism
2-4-4|Ad libitum: catch-up
2-5-1|Essay introductions
2-5-2|Body paragraphs: What, How, Why
2-5-3|Conclusions
2-5-4|Analysing a model essay
2-6-1|Unpacking the prompt
2-6-2|Planning a practice essay
2-6-3|Timed practice essay
2-6-4|Reviewing and editing
2-7-1|Reviewing feedback for CAT 2
2-7-2|CAT 2: essay writing
2-7-3|CAT 2: essay writing
2-7-4|Reflecting and setting exam goals
2-8-1|Exam structure
2-8-2|Revising argument and persuasive techniques
2-8-3|Revising analytical essays
2-8-4|Timed exam practice
2-10-1|Introducing creative writing and memoir
2-10-2|Reading a mentor memoir
2-10-3|Features of memoir
2-10-4|Brainstorming memories
2-11-1|Memoir openings
2-11-2|Imagery and symbolism
2-11-3|Sentence structure for effect
2-11-4|Ad libitum: catch-up
3-1-1|Memory and storytelling
3-1-2|Developing voice
3-1-3|Perspective
3-1-4|Vocabulary for mood and tone
3-2-1|Memoir structures
3-2-2|Flashback and time shifts
3-2-3|Figurative language
3-2-4|Reflective endings
3-3-1|Planning the memoir
3-3-2|Drafting the opening
3-3-3|Drafting the body and ending
3-3-4|Feedback on drafts
3-4-1|Revising with feedback
3-4-2|Editing sentences and vocabulary
3-4-3|Proofreading
3-4-4|Finalising against the criteria
3-5-1|Preparing for CAT 1
3-5-2|CAT 1: memoir writing
3-5-3|CAT 1: memoir writing
3-5-4|Sharing and reflecting
4-4-1|Contention, tone and audience
4-4-2|Persuasive techniques in opinion pieces
4-4-3|How language positions readers
4-4-4|Visuals in persuasive texts
4-5-1|Semester 2 exam structure
4-5-2|Persuasive language practice
4-5-3|Animal Farm short answers
4-5-4|Reviewing answers and revision goals"""
T10="""1-6-1|Themes: love and hate
1-6-2|Themes: fate, conflict and youth
1-6-3|Key characters
1-6-4|Who is to blame?
1-7-1|Views and values
1-7-2|Language and views on love, family and honour
1-7-3|Social, moral and ethical positions
1-7-4|Our own interpretation
1-8-1|Essay introductions
1-8-2|Body paragraphs: What, How, Why
1-8-3|Embedding quotations
1-8-4|Conclusions
1-9-1|Unpacking a prompt and planning
1-9-2|Timed practice essay
1-9-3|Feedback and editing
2-1-1|Reviewing feedback for the CAT
2-1-2|CAT: essay writing
2-1-3|Reflecting and setting exam goals
2-2-1|Introducing Year 10 English
2-2-2|Mentor texts: what engages readers
2-2-3|Voice in mentor texts
2-2-4|Brainstorming ideas
2-3-1|Creating a character
2-3-2|Creating a setting
2-3-3|Narrative voice
2-3-4|Vocabulary for mood and tone
2-4-1|Narrative structures
2-4-2|Crafting an opening
2-4-3|Sentence variety and endings
2-4-4|Ad libitum: catch-up
2-5-1|Planning the creative piece
2-5-2|Drafting
2-5-3|Feedback on drafts
2-5-4|Editing for control and coherence
2-6-1|Preparing for the CAT
2-6-2|CAT: creative writing
2-6-3|CAT: creative writing
2-6-4|Sharing and reflecting
2-7-1|Semester 1 exam structure
2-7-2|Creative writing techniques
2-7-3|Timed creative response
2-7-4|Reviewing and setting goals
2-8-1|Film evidence
2-8-2|Contentions for unseen prompts
2-8-3|Exam-conditions essay
2-8-4|Reviewing and finalising revision
2-10-1|Introducing written argument and speech
2-10-2|A model written argument
2-10-3|Structure of a written argument
2-10-4|Brainstorming issues
2-11-1|Building an argument with evidence
2-11-2|Building and rebutting arguments
2-11-3|A persuasive body paragraph
2-11-4|Ad libitum: catch-up
3-1-1|Persuasive techniques
3-1-2|Language, views and values
3-1-3|Precise vocabulary for an audience
3-1-4|Drafting the introduction and first paragraph
3-2-1|Planning the written argument
3-2-2|Completing the draft
3-2-3|Editing and feedback
3-2-4|From written argument to speech plan
3-3-1|A model persuasive speech
3-3-2|Speech structure, voice and body language
3-3-3|Persuasive techniques in our speech
3-3-4|Writing the speech and cue cards
3-4-1|Rehearsing and giving feedback
3-4-2|Refining with feedback
3-4-3|Rehearsing for a partner
3-4-4|Checking against the criteria
3-5-1|Final rehearsal
3-5-2|CAT: presentations
3-5-3|CAT: presentations
3-5-4|Finishing and reflecting
3-6-1|Introducing the film study
3-6-2|Researching the context
3-6-3|How the film reflects its context
3-6-4|Predicting the film's ideas
3-7-1|Revising CAMELS+D
3-7-2|Camera and editing
3-7-3|Sound, lighting and mise-en-scène
3-7-4|Positioning the audience
3-8-1|Viewing: the opening
3-8-2|Viewing: conflict develops
3-8-3|Viewing: climax and ending
3-8-4|Comparing first and final impressions
3-9-1|The main character
3-9-2|Supporting characters
3-9-3|How characters change
3-9-4|Characters and context
4-1-1|Themes
4-1-2|Social, moral and ethical positions
4-1-3|Values, beliefs and interpretation
4-1-4|Key scene and sound
4-2-1|Symbols, motifs and meaning
4-2-2|Essay introductions
4-2-3|Body paragraphs: What, How, Why
4-2-4|Conclusions and a model essay
4-3-1|Unpacking, planning and timed practice
4-3-2|Feedback and editing
4-4-1|Reviewing feedback for the CAT
4-4-2|CAT: film essay
4-4-3|CAT: film essay
4-4-4|Reflecting and setting exam goals
4-5-1|Semester 2 exam structure
4-5-2|Revising Romeo and Juliet
4-5-3|Timed exam questions
4-5-4|Reviewing answers"""
for code,txt in (("09EN",T9),("10EN",T10)):
    s=open(code+".html",encoding="utf-8",newline="").read()
    m=re.search(r"const SAVED=(\{.*\});",s); S=json.loads(m.group(1)); old=m.group(1)
    try: P=json.loads(re.search(r"window\.LESSON_PLANS=(\{.*\});",open(f"lessonplans/{code}.js",encoding="utf-8").read()).group(1))
    except FileNotFoundError: P={}
    n=0
    for line in txt.splitlines():
        k,t=line.split("|")
        if (S.get(f"{k}-title") or "").strip() or not S.get(f"{k}-li"): continue
        S[f"{k}-title"]=(P.get(k,{}).get("title") or t).strip(); n+=1
    new=json.dumps(S,ensure_ascii=False,separators=(",",":")) if ": " not in old[:40] else json.dumps(S,ensure_ascii=False)
    open(code+".html","w",encoding="utf-8",newline="").write(s.replace(old,new,1)); print(code,"titles added",n,"| left without:",[k[:-3] for k in S if re.match(r"\d-\d+-\d-li$",k) and S[k] and not (S.get(k[:-3]+"-title") or "").strip()])
