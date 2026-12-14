# Year 8 Mainstream oral presentation lesson plans (pasted text, no Word file) -> lessonplans/08EN.js and the 08EN.html lesson text.
# Run: python build_08en_plans.py   (then python build.py 08EN, commit and push)
import re,json
SILENT="Five minutes of silent reading. (This must be a physical book, digital books/reading on your laptop is not permitted for this task.)"
H=lambda t:{"r":[[True,t]]}; P=lambda t:{"r":[[False,t]]}; B=lambda t:{"b":1,"r":[[False,t]]}
def lesson(n,title,li,sc,E,A,R,N):
    L=[H("Learning Intention"),P(li),H("Success Criteria")]+[B(x) for x in sc]+[H("Do Now (retrieval practice)"),P(SILENT)]
    rows=[("L","Learning Clarity",L),("E","Explain",E),("A","Application",A),("R","Reflect",[P(R)]),("N","Next steps",[P(N)])]
    return {"n":n,"title":title,"li":li,"sc":sc,"dn":SILENT,"rows":[{"k":k,"label":l,"p":p} for k,l,p in rows]}
D={}
D["1-2-1"]=lesson(1,"Welcome to Year 8 English!","We will understand the Year 8 English routines and assessment tasks.",
 ["I can name the four assessment tasks.","I can explain class routines.","I can set one goal for the year."],
 [H("Introduction"),P("Welcome back! Miss Tatman hopes everyone had a fantastic holiday break, and that you are all feeling ready and energised for this exciting year of English!"),P("Reminder: All students are expected to bring a physical novel to read, a workbook, pens, and a charged laptop to class.")],
 [H("English Assessment Overview"),
  B("This year, you will have six assessments in English: Four CATs (one per term) and two exams (one in the middle of the year, one at the end.)"),
  B("The first one will be a three-minute oral presentation in front of the class. This will be presented in week seven (write this down in your planners.)"),
  B("Class will go over the remaining CATs for the year."),
  H("English Routines"),
  B("Class brainstorm: What are some of the class routines we followed in English today and during Head Start?"),
  B("Think-pair-share: Why are classroom routines helpful?"),
  B("Miss Tatman will present a series of scenarios to students (EG. ‘You arrive to class without a workbook or pen’) and students will discuss and vote on helpful solutions."),
  H("Goal Setting in English"),
  B("Think of one thing you want to achieve this year. (It must be related to English!) Students write down their goals in their planners."),
  B("Your goal might be to get a High/Exceeding in all of your CATs, it might be to improve your spelling and grammar, or it might be to write a book of your own! Be creative!")],
 "What was a challenging part of understanding older versions of English?","We are going to look at what makes a good public speaker.")
D["1-2-2"]=lesson(2,"What Makes a Good Public Speaker?","We will identify what makes a speaker clear and engaging.",
 ["I can name three features of a strong speaker.","I can explain why they matter.","I can give an example."],
 [H("Introduction"),P("A lot of people think they are ‘bad’ public speakers because they feel nervous during it. However, public speaking is a skill and it’s one that can be improved upon! The fact is that most people are not naturally good at speaking in front of an audience, but the more practice you have speaking in front of a crowd, the more confident you will become.")],
 [H("‘Good’ Public Speaking"),
  B("Teacher will model example of ‘bad’ public speaking and ‘good’ public speaking."),
  B("Class discussion: What makes the ‘good’ speech better than the ‘bad’ one? (Posture, volume, eye contact, etc.)"),
  B("Class will watch Simon Link’s Kids Need Recess Ted Talk. Students will note down one thing Simon did well in his speech."),
  B("Teacher-led discussion: Simon made mistakes when he gave his speech. What did you notice him do when he made mistakes?"),
  H("Paired Speaking Activity"),
  B("In pairs, students speak for 30 seconds about a familiar topic. (EG. Favourite movie, sport, or hobby.)"),
  B("After the 30 seconds are up, the listening partner tells the speaker three things they did well or could improve upon. (Hint: You can give feedback on things such as pace, volume, or eye contact.)"),
  B("Students then swap roles and repeat the activity."),
  H("Identifying Public Speaking Skills"),
  B("Class will watch Hailey Hardcastle’s speech Why Teens Need Mental Health Days."),
  B("Teacher will assign a public speaking skill to each table. (One for voice, one for gesture, one for body language, eye contact, etc.)"),
  B("As they watch, students will write down in dot points everything they notice about how Hailey is demonstrating that specific skill."),
  B("Class discussion: What did you notice about Hailey’s presentation?"),
  P("Students to complete exit ticket: One thing that makes someone a good public speaker is …")],
 "Is there a particular public speaking skill you would like to improve?","We are going to look at how to structure a speech.")
D["1-2-3"]=lesson("3-4","Speech Structure","We will plan a talk with an introduction, body and conclusion.",
 ["I can write an introduction that hooks the audience.","I can order points logically.","I can end with a clear conclusion."],
 [H("Introduction"),P("Today, you are going to write a one-minute mini speech on a (school appropriate) topic of your choosing! You do not have to memorise your speech or stand up at the front of the room, this is intended to be a chance for you all to have a go at low-stakes speaking in front of the class."),
  P("All speeches need to follow a structure."),
  B("Introduction: Introduce your topic and try to grab your audience’s attention."),
  B("Body: Explore a key idea, reason, or example for your speech."),
  B("Conclusion: Finish with a final thought or memorable statement. You want your speech to stick with your audience long after you’ve finished, so try to end with a bang!"),
  P("Class will watch an example of a short speech and identify its structure.")],
 [H("Writing Mini Speeches"),
  B("Students will begin writing one-minute mini speeches on a topic of their choosing. (100-200 words.)"),
  B("Ideas for your speech could include:"),
  B("Should students have homework?"),B("Should mobile phones be allowed at school?"),B("My role model/hero is …"),B("Why kindness matters."),B("How we can all show our HRRRT Values at school."),B("Why cats are better than dogs. (Miss Tatman is a bit biased here!)"),
  H("Rehearsing"),
  B("When it comes to public speaking, you never want the first time you say your whole speech from beginning to end to be presentation day."),
  B("Fantastic public speakers always make sure to rehearse their speeches ahead of time."),
  B("In pairs, students will practice rehearsing their mini speeches. The listener will give two pieces of feedback: One thing the speaker did well, and one thing they can improve upon."),
  H("Presenting Mini Speeches"),
  B("Class will move tables and chairs so everyone’s chairs are in a circle in the room."),
  B("Students do not have to stand up to present their mini speeches, they can sit in their chairs and read aloud."),
  B("Remember, everyone feels nervous about public speaking. The goal for this is to have a go at talking in front of an audience. It’s totally okay if you mess up, or need to pause or take a breath. Just do your best!"),
  P("Congratulations to everyone who had a go at giving their mini speeches!")],
 "Did you find presenting your mini speech easier or more challenging than you anticipated? Why do you think you feel this way?","We are going to look at how to speaking to an audience.")
D["1-2-4"]=lesson(5,"English Across Time","We will trace how English has changed from Old English to today.",
 ["I can name three periods of English.","I can give one example of an older word.","I can explain one cause of change."],
 [H("Introduction"),P("Today you are going to be looking at the history of language."),P("Class discussion: What language are we speaking right now? Why are we speaking it?")],
 [H("PowerPoint Presentation/Activity Booklet"),
  B("Students will listen as teacher presents PowerPoint on language change."),
  B("Students will work through the Old English and Shakespearean English activities in the workbook."),
  H("Shakespearean English"),
  B("Students will be provided with short excerpt from Romeo and Juliet."),
  B("In pairs, students will try translating it into modern-day English."),
  B("Class discussion: Was everyone’s translation the same? What changes did we notice in each other’s work? Did you notice any words that we still use today?"),
  H("Inventing Words"),
  B("Now that students have looked at the past history of English, they will think about the future of English."),
  B("Individually, students will invent a new slang word for the English language."),
  B("Rules: This slang word must be brand new (I.E. It is not a slang word that already exists) and it must make sense. There are examples of how students can invent slang words on the PPT."),
  P("Class will vote on the most creative/inventive slang word."),
  P("Homework: In your activity books is a task where you need to interview (ideally an older) family member about slang language and expressions they used when they were your age. This task is due next lesson.")],
 "Do I have a stronger understanding of how English has changed over time?","We are going to look at slang language.")
# the logo is shared with the other lesson-plan files
logo=re.search(r'window\.LESSON_LOGO="[^"]*";',open("lessonplans/09EN.js",encoding="utf-8").read()).group(0)
open("lessonplans/08EN.js","w",encoding="utf-8").write(logo+"\nwindow.LESSON_PLANS="+json.dumps(D,ensure_ascii=False,separators=(",",":"))+";\n")
# the site's lesson text follows the plans
s=open("08EN.html",encoding="utf-8",newline="").read()
m=re.search(r"const SAVED=(\{.*\});",s); S=json.loads(m.group(1))
for k,l in D.items():
    t,w,i=k.split("-")
    S[f"{k}-title"]=l["title"]; S[f"{k}-li"]=l["li"]; S[f"{k}-sc"]=" | ".join(l["sc"]); S[f"{k}-dn"]=l["dn"]
S["1--2"]="Introduction to speaking skills; English across time"
new=json.dumps(S,ensure_ascii=False,separators=(",",":"))
old=m.group(1)
s=s.replace(old,new if ": " not in old[:40] else json.dumps(S,ensure_ascii=False),1)
open("08EN.html","w",encoding="utf-8",newline="").write(s)
print("ok",len(D))
