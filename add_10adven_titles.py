# Adds a short title to every Year 10 Advanced lesson that has none (the SAVED data of 10ADVEN1.html), then run sync_lessonplans.py and build.py.
import re,json
T={"1-3-1":"Structure of a personal text response","1-3-2":"Planning a personal text response","1-3-3":"Practice essay (timed)","1-3-4":"Practice essay: second attempt","1-4-1":"CAT 1: personal text response (part 1)","1-4-2":"CAT 1: personal text response (part 2)",
"1-7-3":"Timed practice test: English conventions","1-7-4":"Reviewing results and setting goals","1-8-1":"Practice test 1","1-8-2":"Practice test 2","1-8-3":"CAT 2: English conventions (part 1)","1-8-4":"CAT 2: English conventions (part 2)",
"1-9-1":"Crafting texts and the framework of love","1-9-2":"The types of love","1-9-3":"Applying the framework of love to writing",
"2-2-3":"Comparing Brideshead Revisited and Purgatorio","2-2-4":"Mentor texts and my creative text","2-3-1":"Structure of the creative text assessment","2-3-2":"Criteria for the creative text","2-3-3":"Planning a creative text","2-3-4":"Modelling a creative text",
"2-4-1":"Timed practice: creative text","2-4-2":"Reviewing against the criteria","2-4-3":"Refining and setting goals","2-4-4":"Catch-up","2-5-1":"Timed practice 1: creative text","2-5-2":"Timed practice 2: a new form","2-5-3":"Timed practice 3: turning point and ending","2-5-4":"Final timed practice",
"2-6-1":"CAT 3: creative text (part 1)","2-6-2":"CAT 3: creative text (part 2)","2-6-3":"CAT 3: creative text (part 3)","2-6-4":"CAT 3: creative text (part 4)",
"2-7-1":"Revising the framework of love and mentor texts","2-7-2":"Revising the criteria for creating texts","2-7-3":"Exam practice: planning and drafting","2-7-4":"Reviewing practice creative texts","2-8-1":"Revising word classes and sentences","2-8-2":"Revising punctuation and capital letters","2-8-3":"Conventions practice test","2-8-4":"Reviewing the practice test",
"2-10-1":"Choosing a persuasive topic","2-10-2":"Central message and persuasive techniques","2-10-3":"Researching and structuring the speech","2-10-4":"Sharing topics and feedback","2-11-1":"Finding credible sources","2-11-2":"Structure and language of the speech","2-11-3":"Practising delivery","2-11-4":"Catch-up",
"3-1-1":"Refining structure and language","3-1-2":"Rehearsing the speech","3-1-3":"Rehearsing with feedback","3-1-4":"Finalising the speech","3-2-1":"The task and criteria","3-2-2":"Final rehearsal","3-2-3":"CAT 1: oral presentations (part 1)","3-2-4":"CAT 1: oral presentations (part 2)",
"3-3-1":"Thou, thee and thy","3-3-2":"Verb endings and negation","3-3-3":"Period vocabulary and questions","3-3-4":"Everyday questions","3-4-1":"Talking about the language","3-4-2":"Sustaining an authentic voice","3-4-3":"Address and register in role-play","3-4-4":"Practice conversation",
"3-5-1":"Revising address and register","3-5-2":"Revising verbs and vocabulary","3-5-3":"CAT 2: conversation (part 1)","3-5-4":"CAT 2: conversation (part 2)",
"3-9-4":"Themes: ambition, guilt, fate and free will","4-1-1":"Characters in Macbeth","4-1-2":"The analytical essay introduction","4-1-3":"Forming contentions","4-1-4":"Planning an analytical essay","4-2-1":"Writing introductions","4-2-2":"Body paragraphs: What, How, Why","4-2-3":"Writing conclusions","4-2-4":"Analysing a model essay",
"4-3-1":"Practice essay 1","4-3-2":"Practice essay 2","4-3-3":"CAT 3: analytical essay (part 1)","4-3-4":"CAT 3: analytical essay (part 2)","4-4-1":"Revising plot, characters and themes","4-4-2":"Memorising quotes","4-4-3":"Using quotes in an essay","4-4-4":"Revising from CAT 3 feedback",
"4-5-1":"Model essay and planning","4-5-2":"Timed paragraph without notes","4-5-3":"Introductions and conclusions from memory","4-5-4":"Exam-style practice essay","4-7-1":"Macbeth on film","4-7-2":"Analysing a film scene","4-7-3":"Comparing the film and the play","4-7-4":"Planning a film analysis"}
s=open("10ADVEN1.html",encoding="utf-8",newline="").read()
m=re.search(r"const SAVED=(\{.*\});\r?\n",s); d=json.loads(m.group(1))
for ea in (False,True):
    if json.dumps(d,ensure_ascii=ea)==m.group(1): break
else: raise SystemExit("format differs")
need={k[:-3] for k in d if k.endswith("-li")}; miss=[k for k in need if not d.get(k+"-title")]
assert set(miss)<=set(T),sorted(set(miss)-set(T))
for k in miss: d[k+"-title"]=T[k]
open("10ADVEN1.html","w",encoding="utf-8",newline="").write(s.replace(m.group(1),json.dumps(d,ensure_ascii=ea),1)); print("added",len(miss))
