# Year 9 Advanced 2027: draft L.E.A.R.N lesson content (Explain, Application, Reflect, Next steps) for the lessons that have no 2026 plan.
# DRAFT, written by Claude from the 2026 lesson style and the 2027 units and assessments; teachers to check. The Learning Clarity row comes from the site.
# Item syntax: "#Heading", "-bullet", plain paragraph.
def L(E,A,R,N): return [("E","Explain",E),("A","Application",A),("R","Reflect",R),("N","Next steps",N)]
MORE={}
def add(key,*a): MORE[key]=L(*a)
def timed(key,what,step1,step2,goal,nxt):
    add(key,[what],["#"+step1[0],step1[1],"#"+step2[0],step2[1]],[goal],[nxt])

# ---- Term 1 Weeks 2-4: NAPLAN Practice ----
add("1-2-1",["Welcome students and outline the year: Semester 1 is NAPLAN practice, scene analysis of 12 Angry Men and Crafting Texts. Show the assessment calendar (CAT 1 in Week 4, CAT 2 in Week 8, CAT 3 in Term 2 Week 6, exam in Term 2 Week 9) and where to find the course outline.","#NAPLAN writing","Explain that the NAPLAN writing task gives a prompt and asks for either a persuasive or narrative response. Students must identify the text type and audience, plan, and write a clear, structured piece in the time allowed. Show the marking criteria."],
 ["#Activity 1: routines","Go through classroom expectations, how work is submitted and how students are assessed.","#Activity 2: decode a prompt","Read a sample prompt together. Underline the text type, the audience and the position students must take.","#Activity 3: criteria","In pairs, rewrite each marking criterion in plain English."],
 ["What is one thing you want to improve in your writing this year?"],["Think of a position you could argue about and a reason for it."])
add("1-2-2",["Model a timed plan: spend the first five minutes on a plan with a position, three reasons and a closing idea. Show how an introduction, body paragraphs and a conclusion fit a 40-minute writing task."],
 ["#Step 1: plan (5 minutes)","Students choose a prompt and plan their response.","#Step 2: draft","Students write a full response under timed conditions.","#Step 3: check","In the last five minutes, check spelling, punctuation and paragraphs."],
 ["Which part of the writing process did the timer affect the most?"],["Highlight one sentence you are proud of."])
add("1-2-4",["Teach inference: the answer is not stated, but the text gives clues. Show how to find the clue, link it to what you know, and state the inference. Review how a NAPLAN reading test is timed."],
 ["#Activity 1: inference practice","Short extracts with inference questions. Students underline the clue and write the inference.","#Activity 2: timed reading test","Students complete a section of a NAPLAN-style reading test under timed conditions and mark it."],
 ["Which question type took the most time? Why?"],["Revise question types from this week."])
add("1-3-3",["Explain how vocabulary and cohesion improve writing: precise words, topic sentences, linking words (however, therefore, in addition) and consistent tense and pronouns. Show a weak and a strong paragraph."],
 ["#Activity 1: upgrade","Replace vague words with precise ones in a short paragraph.","#Activity 2: link","Add linking words and topic sentences to a paragraph so the ideas connect.","#Activity 3: check","Swap with a partner and check cohesion."],
 ["Which linking word will you use more in your writing?"],["Revise for tomorrow's practice test."])
add("1-3-4",["Explain the conventions of language test format: spelling, grammar and punctuation, with multiple-choice and short-answer questions. Remind students to read each question carefully and to use the marks as a guide."],
 ["#Timed practice test","Students complete a practice conventions test under timed conditions.","#Self-marking","Mark together and record the questions lost."],
 ["Which topic cost you the most marks?"],["Revise your weakest topic."])
add("1-4-1",["CAT 1 is an abridged NAPLAN-style test covering reading, writing and language conventions. Today we practise the planning and structure needed for the writing section. Recap: position, three reasons, introduction, body, conclusion."],
 ["#Step 1: read a prompt","Identify the text type and audience in a prompt.","#Step 2: plan","Plan a response with a position, supporting ideas and a structure.","#Step 3: share","Compare plans with a partner and improve them."],
 ["Is each of your ideas relevant to your position?"],["Plan a second response from a different prompt."])
add("1-4-2",["Today we practise timed writing for CAT 1. Remind students of the plan, the structure and how to leave time to check."],
 ["#Timed writing","Plan for five minutes, then write a full response.","#Review","Reread your response and check against the criteria."],
 ["Did you finish? What would you do differently?"],["Set one writing goal for CAT 1."])
add("1-4-4",["Evaluate timed writing against the NAPLAN criteria. Go through the criteria with a sample response and show how marks are awarded."],
 ["#Activity 1: mark a sample","Mark a sample response against the criteria and justify each mark.","#Activity 2: mark your own","Mark your own timed writing and set two goals."],
 ["What is the biggest thing that would raise your mark?"],["Use your goals in the CAT."])

# ---- Term 1 Weeks 5-7: film analysis and 12 Angry Men ----
add("1-5-1",["Introduce film analysis: filmmakers make deliberate choices to create meaning. Name the features: camera, acting, mise-en-scene, editing, lighting, sound and dialogue. Show the difference between describing what happens and analysing how it is made."],
 ["#Activity 1: watch","Watch a one-minute clip twice. Record what you see and hear.","#Activity 2: sort","Sort observations into film features.","#Activity 3: share","Say what each feature makes you think or feel."],
 ["Which film feature do you notice first when watching?"],["Notice one film technique in a show you watch this week."])
add("1-5-2",["Teach CAMELS + D (Camera, Acting, Mise-en-scene, Editing, Lighting, Sound, plus Dialogue) with one example of each. Model analysing a short clip with a What, How, Why paragraph."],
 ["#Activity 1: CAMELS + D table","Watch a short clip and complete a table with one observation per feature.","#Activity 2: What, How, Why","Write one analytical sentence about a feature, saying what it shows, how, and why it matters."],
 ["Which feature gave you the strongest evidence?"],["Add two more rows to your table."])
add("1-5-3",["Explain how technique creates meaning: a low angle makes a character look powerful, shadows suggest secrets, a fast cut speeds the pace. Show how to link a technique to its effect on the viewer."],
 ["#Activity 1: technique and effect","Match techniques to effects.","#Activity 2: analyse","Analyse a second clip, writing a technique-and-effect sentence for three features."],
 ["Choose one technique. What would the scene lose without it?"],["Find a clip you could analyse next lesson."])
add("1-5-4",["Compare how two films use technique for different purposes. Show how to compare: a point of comparison, evidence from each, and a link."],
 ["#Activity 1: compare","Watch two short clips and complete a comparison table.","#Activity 2: write","Write a short comparison paragraph."],
 ["Which film used technique more effectively? Why?"],["Revise CAMELS + D for the 12 Angry Men unit."])
add("1-6-1",["Introduce 12 Angry Men (1957), directed by Sidney Lumet from Reginald Rose's play: twelve jurors decide whether a teenager is guilty of murder, and the verdict must be unanimous. Give the historical and social context: the American justice system, the 1950s, prejudice and the idea of reasonable doubt."],
 ["#Activity 1: context research","In pairs, research one aspect of context (jury system, 1950s United States, the play's origin) and record key facts.","#Activity 2: share","Share findings with the class."],
 ["How might the context affect the way people in 1957 watched this film?"],["Add anything you learned to your context notes."])
add("1-6-2",["Show how context supports analysis: link a fact about the time or place to a film choice or idea. Model a sentence linking context and a scene."],
 ["#Activity 1: organise","Organise context notes into headings.","#Activity 2: link","Write three sentences linking context to what the film shows."],
 ["Which piece of context is most useful for analysis?"],["Complete your context notes before we watch."])
add("1-6-3",["Watch the first half of 12 Angry Men. Students track how the film builds tension: the single room, the heat, the first vote, and the arguments."],
 ["#Watching, part 1","Watch the first half, tracking tension in a table: moment, technique, effect.","#Discuss","Pause at key moments for short discussion."],
 ["Which moment made the tension rise most? How was it created?"],["Finish your tension table."])
add("1-6-4",["Reflect on how the film's choices shape the audience's view: who do we trust, and why? Look at how Juror 8 is framed, how the camera moves closer as the arguments intensify, and how the characters' prejudices are revealed."],
 ["#Activity 1: discuss","Discuss how we are positioned to side with the jurors.","#Activity 2: write","Write a paragraph on how the film shapes our view of Juror 8."],
 ["Did the film change your opinion? How?"],["Revise your CAMELS + D notes."])
add("1-7-1",["Show how to find key moments in a scene: a change in power, a turning point, a close-up that reveals a character. Model selecting a moment and the features that create it."],
 ["#Activity 1: select","Watch a scene and pick three key moments.","#Activity 2: justify","Explain why each is a key moment, using CAMELS + D."],
 ["Which moment would you choose for an analysis? Why?"],["Choose a scene you could analyse in a paragraph."])
add("1-7-2",["Practise writing an analytical paragraph: What (what the scene shows), How (techniques with evidence) and Why (the meaning). Model a paragraph and label each part."],
 ["#Activity 1: label","Label What, How and Why in a model paragraph.","#Activity 2: write","Write a paragraph analysing a scene from 12 Angry Men."],
 ["Which of What, How or Why is your strongest?"],["Redraft your paragraph."])
add("1-7-3",["Practise timed analysis under CAT conditions. CAT 2 asks students to analyse one of four or five still frames from 12 Angry Men, identify the CAMELS + D elements and explain the meaning created by the director."],
 ["#Timed practice","Students receive a still frame, identify CAMELS + D elements and write an analysis in the time given."],
 ["Which element did you find easiest to explain?"],["Review your response against the criteria."])
add("1-7-4",["Reflect on practice: use the criteria and a model response. Set goals for the CAT."],
 ["#Activity 1: review","Mark your response against the criteria.","#Activity 2: goals","Write three goals for the CAT."],
 ["What will you do differently in the CAT?"],["Revise CAMELS + D."])
add("1-8-1",["CAT 2 analysis practice. Today we analyse how dialogue and staging build tension in a scene. Show how dialogue (what is said, how, interruptions) and staging (where characters stand and move) shape meaning."],
 ["#Activity 1: watch","Watch a scene and note dialogue and staging.","#Activity 2: analyse","Write notes on how each builds tension, with a quote and a staging detail."],
 ["How does the film use staging to show who has power?"],["Prepare for the written analysis."])
add("1-8-2",["Today students write an analytical paragraph about a scene from 12 Angry Men, using What, How and Why and at least two CAMELS + D elements."],
 ["#Step 1: plan","Plan the paragraph.","#Step 2: write","Write the paragraph under timed conditions, then check against the criteria."],
 ["Is your evidence specific?"],["Redraft one sentence."])
add("1-8-3",["Introduce the penpal letter to our sister school in China. Explain the format of a personal letter: date, greeting, paragraphs, sign-off. Discuss tone and what to share about ourselves and our school. Be mindful of cultural differences and avoid slang."],
 ["#Activity 1: model","Read a model personal letter. Label the greeting, body and sign-off.","#Activity 2: draft","Draft the first paragraphs, introducing yourself and your school with specific details.","#Activity 3: questions","Write two questions for your penpal."],
 ["What would you most like your penpal to know about you?"],["Finish the draft."])
add("1-8-4",["Explain how to edit: reread aloud, check spelling and punctuation, cut repeated words and check the tone is friendly and clear."],
 ["#Activity 1: edit","Edit your own letter with a checklist.","#Activity 2: peer edit","Swap with a partner and give two suggestions.","#Activity 3: final copy","Write the final copy."],
 ["What did your partner's feedback improve?"],["Finish your final copy."])
add("1-9-1",["Plan a letter to a penpal in our sister school in China. Brainstorm what to include: family, interests, school life, community, and questions."],
 ["#Activity 1: brainstorm","Create a mind map of what to include.","#Activity 2: plan","Plan the letter paragraph by paragraph."],
 ["Which topics will be interesting for someone in another country?"],["Draft your first paragraph."])
add("1-9-2",["Teach clear, appropriate language for a personal letter: a friendly but respectful tone, simple sentences, explaining local terms. Show examples."],
 ["#Activity 1: draft","Draft the letter using your plan.","#Activity 2: tone check","Underline slang and replace it with clear language."],
 ["How could you make your letter more welcoming?"],["Finish your draft."])
add("1-9-3",["Edit and finalise the letter. Share letters with a partner and reflect on the writing process. Remind students of the checklist."],
 ["#Activity 1: edit and finalise","Edit and write the final copy.","#Activity 2: share and reflect","Share a paragraph with a partner and write a short reflection."],
 ["What are you most proud of in your letter?"],["Hand in your letter."])

# ---- Term 2 Weeks 1-8: Crafting Texts (Country) ----
add("2-1-1",["Introduce the unit: Crafting Texts, with the theme of Country. Distinguish a physical location from a cultural connection to place. Share First Nations understandings of Country as land, water, sky, people, stories and law, and the relationships it includes. Use respectful, accurate language."],
 ["#Activity 1: places that matter","Students list three places that matter to them and say why.","#Activity 2: Country","Read a short explanation of Country. Record the relationships it includes.","#Activity 3: discuss","Discuss how a place can be part of identity."],
 ["How is a place that matters to you different from a place you only visit?"],["Bring a photo or description of a place that matters to you."])
add("2-1-2",["Study 'The Man from Snowy River' by A.B. Paterson. Explain how Paterson constructs the Australian landscape and the bushman identity through rhythm, imagery and heroic language. Note whose perspective is missing."],
 ["#Activity 1: read","Read the poem aloud. Annotate for landscape and for the bushman.","#Activity 2: analyse","Write What, How and Why on one image of the landscape."],
 ["Whose experience of the land does this poem leave out?"],["Choose one image you will use as a model for your own writing."])
add("2-1-3",["Study Henry Lawson's 'The Drover's Wife' and compare with Paterson. Lawson shows the bush as harsh and lonely, with a woman's endurance at its centre. Teach the comparison: what each text says about the bush, how, and the effect."],
 ["#Activity 1: read","Read an extract. Annotate for setting and for the woman's attitude.","#Activity 2: compare","Complete a comparison table of Lawson and Paterson.","#Activity 3: create a sense of place","Write a short description of a place using one technique from each writer."],
 ["Which writer's version of the bush feels more real to you?"],["Revise the two texts."])
add("2-1-4",["Catch-up lesson for unfinished work on Paterson and Lawson. Extension for students who are finished: write a short comparison paragraph."],
 ["#Catch-up","Complete unfinished notes or paragraphs.","#Extension","Write a paragraph comparing the two writers' representations of the bush."],
 ["Which technique do you want to use in your own writing?"],["Revise the texts."])
add("2-2-1",["Study 'We Are Going' by Oodgeroo Noonuccal. The poem expresses the connection between Country and identity and the sense of loss as the Aboriginal people are displaced. Note the short lines and the repeated 'The' structure, and the use of sharp contrasts."],
 ["#Activity 1: read","Read the poem aloud twice. Annotate for Country, loss and voice.","#Activity 2: analyse","Write What, How and Why about one image."],
 ["How does the poem make you feel about the loss of Country?"],["Write down one line you would borrow a technique from."])
add("2-2-2",["Explore the historical context of dispossession and its effect on Country: colonisation, removal from land and the continuing connection to Country. Use accurate and respectful sources."],
 ["#Activity 1: context","Read a short factual summary of dispossession and record key facts.","#Activity 2: link","Link each fact to a line of 'We Are Going'."],
 ["How does knowing the context change your reading of the poem?"],["Add context notes to your folder."])
add("2-2-3",["Examine voice and perspective: whose voice speaks, to whom, and what it communicates about belonging and loss. Compare the voice in the poem with the voices in Paterson and Lawson."],
 ["#Activity 1: voice","Identify the speaker and audience of the poem.","#Activity 2: compare","Compare perspectives across three texts in a table."],
 ["Which perspective do you want to understand better?"],["Plan a reflective passage about a place."])
add("2-2-4",["Write a reflective passage about a place that shaped our identity. Teach reflective writing: describe a specific moment, show your feelings through detail, and say what you now understand. Use mentor texts for voice."],
 ["#Step 1: plan","Choose a place and a specific moment.","#Step 2: write","Write a reflective passage, using at least one technique from a mentor text."],
 ["What did you realise about the place as you wrote?"],["Finish the passage."])
add("2-3-1",["Study Carpentaria by Alexis Wright. Wright presents Country as a living presence, with the sea, the river and the land as characters. Show the use of personification and long, flowing sentences."],
 ["#Activity 1: read","Read an extract. Annotate for how Country is shown as alive.","#Activity 2: analyse","Write What, How and Why on one image."],
 ["How does Wright make Country feel alive?"],["Find another description of a place that feels alive."])
add("2-3-2",["Explore how setting can be woven into the action: instead of describing a place and then telling a story, the place shapes what characters do and feel. Show an example."],
 ["#Activity 1: analyse","Underline words that link setting and action in a model.","#Activity 2: write","Rewrite a plain description so that the setting affects the action."],
 ["How does your setting change what your character does?"],["Draft a short scene."])
add("2-3-3",["Study The Castle (Rob Sitch, 1997). The film shows the personal significance of a place through the Kerrigan family's love of their home. Teach how humour, dialogue and mise-en-scene show what the house means to them."],
 ["#Activity 1: watch","Watch a key scene.","#Activity 2: analyse","Complete a CAMELS + D table, and write What, How and Why for one feature."],
 ["Why does the house matter so much to Darryl?"],["Plan how place will matter in your own story."])
add("2-3-4",["Teach how to move between two time periods in a narrative: use a clear shift (a date, an object, a change of tense) so readers can follow. Show a model."],
 ["#Activity 1: model","Annotate a model that moves between two periods.","#Activity 2: write","Write a short narrative with a shift between a past and a present moment."],
 ["How did you signal the time shift?"],["Finish your narrative."])
add("2-4-1",["Review the five mentor texts (Paterson, Lawson, Oodgeroo, Wright, The Castle). Show how to compare them: choose a point (for example, how Country shapes identity) and find evidence in each."],
 ["#Activity 1: table","Complete a table comparing how each text represents Country.","#Activity 2: share","Share a surprising similarity or difference."],
 ["Which mentor text will you draw on most in your own writing?"],["Reread your favourite mentor text."])
add("2-4-2",["Plan a fictional narrative in which place plays an essential role. Teach planning: character, place, problem, turning point and ending. The place must change the story."],
 ["#Activity 1: plan","Complete a narrative plan.","#Activity 2: test","Explain to a partner why the story could not happen anywhere else."],
 ["Is the place essential to your plot?"],["Draft the opening."])
add("2-4-3",["Develop a reflective voice that shows insight rather than recounting events. Show a recount and a reflective version of the same moment. Teach 'show, don't tell' and the use of a closing insight."],
 ["#Activity 1: compare","Compare a recount with a reflection.","#Activity 2: rewrite","Rewrite a short recount as a reflective piece."],
 ["What insight does your piece offer?"],["Add an insight to your draft."])
add("2-4-4",["Catch-up lesson for unfinished work on the mentor texts, narrative plans and reflective writing."],
 ["#Catch-up","Complete unfinished work.","#Extension","Write a second opening for a different title."],
 ["What do you still need to do before the practice tasks?"],["Prepare for unseen titles."])
add("2-5-1",["CAT 3 gives students a random title connected to Country. Teach how to interpret a title in more than one way: literal, figurative, personal, cultural. Show how one title can lead to different stories."],
 ["#Activity 1: interpret","Interpret three titles in two ways each.","#Activity 2: choose","Choose the interpretation that lets you use your strongest technique."],
 ["Which interpretation is most original?"],["Practise with another title."])
add("2-5-2",["Plan a narrative from an unseen title under assessment conditions. Give a time limit and remind students to use a plan template."],
 ["#Step 1: unseen title","Students receive an unseen title.","#Step 2: plan (timed)","Complete a plan with place, character, problem, turning point and ending."],
 ["Is your plan clear enough to write from?"],["Review your plan."])
add("2-5-3",["Write a timed narrative using the techniques from the unit. Remind students of the techniques: place woven into action, a time shift, reflective voice, imagery and personification."],
 ["#Timed writing","Students write a narrative from their plan under timed conditions."],
 ["Which technique worked best?"],["Highlight your best paragraph."])
add("2-5-4",["Refine the practice narrative against the assessment criteria and set goals for CAT 3."],
 ["#Activity 1: review","Mark your narrative against the criteria.","#Activity 2: refine","Redraft the weakest paragraph.","#Activity 3: goals","Write three goals for the CAT."],
 ["What is your most important goal?"],["Revise the mentor texts."])
add("2-6-1",["CAT 3: students compose an original narrative in response to an unseen title connected to Country. Go through the conditions: silent, individual work, mentor texts allowed as directed."],
 ["#Step 1: title and plan","Students receive an unseen title and plan.","#Step 2: write","Begin the narrative under assessment conditions."],
 ["How is your plan helping you?"],["Do not share your title with other classes."])
add("2-6-2",["Continue CAT 3. Students complete the narrative and check it against the assessment criteria."],
 ["#Write","Complete the narrative.","#Check","Check the response against the criteria and proofread."],
 ["Is your ending connected to your title?"],["Hand in your work."])
add("2-6-3",["Reflect on how well the narrative met the assessment criteria. Use the criteria and a model narrative to compare."],
 ["#Activity 1: self-assess","Self-assess against the criteria.","#Activity 2: compare","Compare your piece with a model."],
 ["What did you do best?"],["Write one goal for the exam."])
add("2-6-4",["Reflect on growth as writers across the unit. Look back at the first reflective passage and the CAT."],
 ["#Activity 1: compare","Compare your first piece with your CAT.","#Activity 2: reflect","Write a paragraph about how your writing has changed."],
 ["Which technique have you learned that you will use again?"],["Revise for the exam."])
add("2-7-1",["The Semester 1 exam combines Creating Texts and Scene Analysis (12 Angry Men). Today we revise the features of a creating texts response: interpretation of the title, structure, technique and voice."],
 ["#Activity 1: checklist","Build a checklist of creating texts features.","#Activity 2: mark","Mark a sample against the checklist."],
 ["Which feature will you focus on?"],["Add to your checklist."])
add("2-7-2",["Practise interpreting an unseen title in more than one way, under time pressure."],
 ["#Activity 1: rapid interpretation","Interpret five unseen titles in two minutes each.","#Activity 2: choose and justify","Choose one and explain your choice."],
 ["Which kinds of titles are hardest for you?"],["Practise with a family member."])
add("2-7-3",["Timed creating texts writing for the exam. Remind students of the timing."],
 ["#Timed writing","Students receive a title and write a narrative under exam conditions."],
 ["How did you manage your time?"],["Review your piece."])
add("2-7-4",["Reflect on practice and identify next steps for the exam."],
 ["#Activity 1: review","Mark your practice piece.","#Activity 2: goals","Write two goals."],
 ["What is your biggest priority?"],["Revise 12 Angry Men next."])
add("2-8-1",["Revise the key characters and turning points of 12 Angry Men: Juror 8's first vote, the knife, the elderly man's testimony, the woman's glasses, Juror 3's breakdown and the final vote."],
 ["#Activity 1: character grid","Complete a grid of key jurors with their attitude and a key moment.","#Activity 2: timeline","Order the turning points."],
 ["Which turning point matters most?"],["Rewatch a key scene."])
add("2-8-2",["Practise analysing a scene from 12 Angry Men with CAMELS + D."],
 ["#Activity 1: still frame","Receive a still frame, identify CAMELS + D elements.","#Activity 2: analyse","Write an analysis using What, How and Why."],
 ["Which element gives the clearest meaning?"],["Practise with a different frame."])
add("2-8-3",["Write an analytical paragraph under timed conditions as in the exam."],
 ["#Timed paragraph","Students write a paragraph analysing a still frame under timed conditions."],
 ["What would you do differently?"],["Review the paragraph."])
add("2-8-4",["Reflect on scene analysis and plan next steps for the exam."],
 ["#Activity 1: mark","Mark against the criteria.","#Activity 2: plan","Write next steps."],
 ["How confident are you for the exam?"],["Final revision."])

# ---- Term 2 Weeks 10-11 and Term 3 Week 1: persuasive oral presentation ----
add("2-10-1",["Introduce the oral presentation: a persuasive speech on an item of the student's choice. Explain the purpose and structure: a hook, contention, arguments with evidence, a counter-argument and a call to action. Watch or read a model."],
 ["#Activity 1: model","Identify the parts of a model speech.","#Activity 2: criteria","Read the criteria."],
 ["What makes a speech persuasive?"],["Start thinking of a topic."])
add("2-10-2",["Teach how to choose a topic: something you care about, can argue and can find evidence for. 'Item of choice' can be an object, a place, a person, a food or an idea."],
 ["#Activity 1: brainstorm","List five possible items and one reason each is worth arguing for.","#Activity 2: choose","Rate each on interest, evidence and audience appeal and choose one."],
 ["Why did you choose this topic?"],["Collect two interesting facts about your topic."])
add("2-10-3",["Teach the central message: a single sentence stating what you want the audience to think or do. Model turning a topic into a central message."],
 ["#Activity 1: write","Write your central message in one sentence.","#Activity 2: improve","Revise it to be clearer and more persuasive."],
 ["Can someone repeat your message after hearing it once?"],["Think of three reasons that support your message."])
add("2-10-4",["Share the topic and message with a partner and give feedback: one strength, one question, one suggestion."],
 ["#Activity 1: share","Share topic and message.","#Activity 2: feedback","Give and record feedback."],
 ["What feedback will you act on?"],["Start researching over the break."])
add("2-11-1",["Teach reliable sources: who wrote it, when, why and what evidence it uses. Show reliable and unreliable examples."],
 ["#Activity 1: check","Check two sources with a checklist.","#Activity 2: research","Find two reliable sources and record evidence."],
 ["How did you decide your source was reliable?"],["Collect another source."])
add("2-11-2",["Organise research into a clear structure: hook, central message, three arguments, counter-argument, call to action. Show a planning template."],
 ["#Activity 1: plan","Complete a plan.","#Activity 2: check","Check that each argument has evidence."],
 ["Which argument is strongest?"],["Write the opening."])
add("2-11-3",["Practise speaking to build confidence: voice, pace, eye contact and posture. Reflect on the plan after practising."],
 ["#Activity 1: practise","Practise the opening in pairs.","#Activity 2: reflect","Reflect on what needs to change in your plan."],
 ["What part of speaking worries you most? What will help?"],["Practise at home."])
add("2-11-4",["Catch-up lesson for unfinished research and planning."],
 ["#Catch-up","Complete unfinished work.","#Extension","Practise your opening."],
 ["What do you need to do over the break?"],["Rehearse your speech."])
add("3-1-2",["Teach how to structure and rehearse: write cue cards with key words, not full sentences, and rehearse with a timer."],
 ["#Activity 1: cue cards","Make cue cards.","#Activity 2: rehearse","Rehearse in pairs and time yourself."],
 ["Did you stay within the time limit?"],["Rehearse again."])
add("3-1-3",["Refine delivery: vary your voice, pause for effect, use gestures and keep eye contact. Show a flat and an expressive version."],
 ["#Activity 1: experiment","Deliver one paragraph three different ways.","#Activity 2: feedback","Get feedback from a partner."],
 ["Which delivery feels most like you?"],["Rehearse with the changes."])

# ---- Term 3 Weeks 2-6: Analysing Argument ----
add("3-2-3",["Teach how to evaluate the strength of arguments: Is the evidence reliable? Is the reasoning logical? Does it appeal to the audience? Show a strong and a weak argument."],
 ["#Activity 1: evaluate","Rate three arguments on evidence, logic and audience appeal.","#Activity 2: justify","Explain your ratings in sentences."],
 ["Which argument convinced you most? Why?"],["Find one argument in the news and rate it."])
add("3-2-4",["Teach how to write a clear contention statement: it takes a position, is arguable and answers the question. Compare a weak contention with a strong one."],
 ["#Activity 1: improve","Improve weak contentions.","#Activity 2: write","Write contentions for three issues."],
 ["Is your contention specific and arguable?"],["Choose your best contention and add two arguments."])
add("3-3-1",["Introduce persuasive techniques and their purpose: every technique is chosen to make the audience think or feel something. Give examples: emotive language, statistics, anecdote, rhetorical questions, repetition."],
 ["#Activity 1: brainstorm","In pairs, list as many techniques as possible in two minutes.","#Activity 2: match","Match each technique to its purpose."],
 ["Which technique do you notice most in advertising?"],["Find an example of a technique."])
add("3-3-4",["Use persuasive techniques in our own writing. Model a paragraph with a contention, an argument and two techniques."],
 ["#Activity 1: write","Write a persuasive paragraph with at least three techniques.","#Activity 2: peer review","Swap and identify each technique."],
 ["Which technique worked best in your paragraph?"],["Revise the paragraph."])
add("3-4-1",["Introduce visual texts: images, layout, colour, symbols, font and the relationship between image and text. Teach the vocabulary: foreground, background, salience, gaze, colour."],
 ["#Activity 1: identify","Identify elements in a persuasive image.","#Activity 2: describe","Describe the effect of each."],
 ["Where do your eyes go first? Why?"],["Find a persuasive image."])
add("3-4-2",["Teach how visual techniques position the viewer: a direct gaze demands attention, a low angle makes someone powerful, colour sets mood. Model an analysis."],
 ["#Activity 1: analyse","Analyse a persuasive image for positioning.","#Activity 2: write","Write What, How and Why on one element."],
 ["How is the viewer meant to feel?"],["Find another image."])
add("3-4-3",["Teach how images and words work together: the caption, the slogan, the font. Show an example where the words change the meaning of the image."],
 ["#Activity 1: image and text","Cover the words, then uncover them. Note what changes.","#Activity 2: analyse","Write an analysis of how image and words work together."],
 ["What would be lost if the text was removed?"],["Write an analysis of a different text."])
add("3-4-4",["Write an analytical response to a visual text. Model a paragraph using What, How and Why."],
 ["#Step 1: plan","Plan the response.","#Step 2: write","Write a paragraph about a visual text."],
 ["Did you cover both the image and the words?"],["Redraft."])
add("3-5-4",["Analyse the techniques in a second article to build exam skills. Remind students of the approach: identify the technique, explain its effect and link it to the argument."],
 ["#Activity 1: annotate","Annotate the article for techniques.","#Activity 2: write","Write a paragraph analysing two techniques."],
 ["Which technique had the biggest effect on you?"],["Revise for the CAT."])
add("3-6-3",["Begin the Julius Caesar unit by researching the life and times of William Shakespeare: born in Stratford-upon-Avon in 1564, wrote plays and poems, worked with the Globe theatre and the King's Men, and died in 1616."],
 ["#Activity 1: research","Research Shakespeare's life and record key facts.","#Activity 2: present","Share one fact with the class."],
 ["Why do you think his plays are still performed?"],["Read about the Globe."])
add("3-6-4",["Research the historical context of Julius Caesar: the Roman Republic, Caesar's rise, the fear of a king, and the assassination on the Ides of March in 44 BC. Note that Shakespeare used Plutarch's Lives and wrote the play in about 1599."],
 ["#Activity 1: research","Research key facts and record them.","#Activity 2: timeline","Create a timeline of events."],
 ["Why might the fear of a king be dangerous?"],["Add to your timeline."])

# ---- Term 3 Weeks 7-10: reading Julius Caesar ----
def jc(sc,summary,focus,quote,q,nxt):
    return L(["Recap the previous scenes in two sentences. Today we read "+sc+".","#Summary",summary,"#Focus",focus],
     ["#Activity 1: read","Read the scenes aloud with parts, pausing for comprehension questions.","#Activity 2: annotate",f"Annotate for: {focus}","#Activity 3: close reading",f"Quote: {quote} Write What it says, How it is said and Why it matters."],[q],[nxt])
J=lambda k,*a: MORE.__setitem__(k,jc(*a))
J("3-7-1","Act 1, Scene 1","Roman citizens are celebrating Caesar's victory over Pompey's sons, and two tribunes, Flavius and Marullus, scold them for forgetting Pompey and remove the decorations from Caesar's statues.","Tension between the people and Caesar; the tribunes' anger.","'You blocks, you stones, you worse than senseless things!'","Why are the tribunes angry? Is their anger justified?","Predict what will happen to the tribunes.")
J("3-7-2","Act 1, Scene 2","A soothsayer warns Caesar to 'Beware the ides of March'. Cassius tests Brutus's loyalty, tells him Caesar is no better than any man, and uses flattery to bring him to join the conspiracy.","How Cassius persuades Brutus.","'The fault, dear Brutus, is not in our stars, / But in ourselves, that we are underlings.'","Which persuasive techniques does Cassius use?","Write one sentence describing Brutus's feelings.")
J("3-7-3","Act 1, Scene 3","A violent storm breaks over Rome. Casca tells Cicero of strange omens, and Cassius says the storm is a warning about Caesar. Cassius recruits Casca to the conspiracy.","How the storm builds tension and what it might mean.","'Those that with haste will make a mighty fire / Begin it with weak straws.'","What does the storm suggest about Rome?","Note two omens.")
J("3-7-4","Act 2, Scene 1","In his orchard, Brutus wrestles with his conscience and decides Caesar must die before he becomes a tyrant. The conspirators arrive; Brutus insists on killing only Caesar. Portia asks to share his secrets.","Brutus's reasons and his decision to join the conspiracy.","'It must be by his death.'","Is Brutus's reasoning convincing?","Write one sentence summarising his reasons.")
J("3-8-1","Act 2, Scenes 2 to 4","Calpurnia's dream and the omens warn Caesar to stay home. Decius reinterprets the dream and persuades him to go to the Senate. Artemidorus and Portia try to warn Caesar and Brutus.","Signs that Caesar may be in danger, and how Decius persuades him.","'Cowards die many times before their deaths; / The valiant never taste of death but once.'","Why does Caesar change his mind?","List the warnings Caesar ignores.")
J("3-8-2","Act 3, Scene 1","The conspirators stab Caesar, who dies with the words 'Et tu, Brute?'. Antony pretends to accept the conspirators and asks to speak at the funeral. Alone, he vows revenge and predicts civil war.","The assassination and Antony's grief.","'Cry 'Havoc!' and let slip the dogs of war.'","How does Antony's reaction differ from Brutus's?","Compare Brutus and Antony in a sentence.")
J("3-8-3","Act 3, Scene 2","Brutus speaks to the crowd and wins them over, saying he killed Caesar for Rome. Antony then speaks, repeating that 'Brutus is an honourable man' until the crowd turns against the conspirators.","Brutus's and Antony's funeral speeches and the persuasive techniques in each.","'Friends, Romans, countrymen, lend me your ears.'","Whose speech is more persuasive? Why?","Choose three techniques from Antony's speech.")
J("3-8-4","Act 3, Scene 3 and Act 4, Scene 1","The mob kills Cinna the poet by mistake. In Rome, Antony, Octavius and Lepidus agree a list of enemies to be killed.","The shift of power in Rome and the violence that follows Antony's speech.","'Tear him for his bad verses, tear him for his bad verses!'","How has power shifted since Caesar died?","Write a prediction about the conspirators.")
J("3-9-1","Act 4, Scene 2","At Sardis, Brutus accuses Cassius of wronging him. The leaders retire to Brutus's tent to talk in private.","Brutus's leadership and the strain between the allies.","'A hot friend cooling.'","How does Brutus lead? Is he a good leader?","Write one sentence on how the friendship has changed.")
J("3-9-2","Act 4, Scene 3","Brutus and Cassius quarrel over money and corruption. They reconcile. Brutus reveals Portia is dead. Caesar's ghost appears to Brutus and says they will meet again at Philippi.","The quarrel and the reconciliation, and Brutus's grief.","'Thou shalt see me at Philippi.'","What does the quarrel show about the two men?","Write about the effect of the ghost.")
J("3-9-3","Act 5, Scene 1","On the battlefield at Philippi, the armies parley and exchange insults. Cassius is uneasy because of omens, and the leaders say farewell.","The battle plans and the tension between the two sides.","'Forever, and forever, farewell, Cassius!'","What does the farewell suggest?","Predict who will win.")
J("3-9-4","Act 5, Scenes 2 and 3","The battle goes badly for Cassius. Mistaking events, he has his servant Pindarus kill him. Titinius finds him dead and kills himself.","The battle and the death of Cassius, and the role of misunderstanding.","'Caesar, thou art revenged, / Even with the sword that killed thee.'","How does misunderstanding lead to tragedy?","Write one sentence on what Cassius's death means for Brutus.")
J("3-10-1","Act 5, Scene 4","Lucilius pretends to be Brutus and is captured. Antony orders him to be treated with respect.","How Lucilius's capture changes the battle and shows loyalty to Brutus.","'I dare assure thee that no enemy / Shall ever take alive the noble Brutus.'","What does the scene show about loyalty?","Compare Lucilius with another loyal character.")
J("3-10-2","Act 5, Scene 5","Brutus, defeated, asks his friends to kill him, and finally runs onto his sword held by Strato. Antony praises him as 'the noblest Roman of them all'. Octavius promises him an honourable burial.","Brutus's death and the final judgement on him.","'This was the noblest Roman of them all.'","Is Antony's judgement fair? Why?","Write one sentence about whether Brutus was a hero or a villain.")
add("3-10-3",["Introduce the film adaptation of Julius Caesar. Remind students of CAMELS + D and how a director interprets a text through casting, setting and cuts. Today students watch key scenes (the assassination and the funeral speeches) and track how they are staged."],
 ["#Activity 1: watch","Watch key scenes. Record camera, setting, costume and sound in a table.","#Activity 2: discuss","Discuss how the film interprets Brutus and Antony."],
 ["How does the film want us to feel about the assassination?"],["Note one difference from the play."])
add("3-10-4",["Compare the film with the play. Show how to compare: what is kept, changed or cut, and why."],
 ["#Activity 1: compare","Complete a comparison table.","#Activity 2: evaluate","Write a paragraph evaluating the film's interpretation."],
 ["Is the film faithful to the play? Does it matter?"],["Revise the play for next term."])

# ---- Term 4 Weeks 1-5: Julius Caesar essay ----
add("4-1-1",["Recap the plot of Julius Caesar from beginning to end. Use a timeline of the main events, from the Lupercal festival to Philippi."],
 ["#Activity 1: retell","In pairs, retell the plot in ten sentences.","#Activity 2: timeline","Complete a timeline and add a quote for each act."],
 ["Which event was the turning point of the play?"],["Learn the order of the acts."])
add("4-1-2",["Identify the key themes of Julius Caesar: power and ambition, loyalty and betrayal, fate and free will, honour, and persuasion. For each, find a character and a moment."],
 ["#Activity 1: theme grid","Complete a grid with a theme, character, moment and quote.","#Activity 2: discuss","Discuss which theme is most important."],
 ["Which theme matters most to the play? Why?"],["Add a quote to each theme."])
add("4-1-3",["Teach how to develop a contention and arguments for an analytical text response: read the prompt, decide your view, and support it with three arguments. Compare weak and strong contentions."],
 ["#Activity 1: unpack","Underline key words in a prompt.","#Activity 2: contentions","Write contentions and three arguments."],
 ["Is your contention arguable?"],["Choose a prompt to plan."])
add("4-1-4",["Plan an analytical text response essay from a prompt using a planning template: contention, three topic sentences, quotes and techniques."],
 ["#Activity 1: plan","Plan a response to a prompt.","#Activity 2: check","Check that each paragraph links to the contention."],
 ["Is your plan clear enough to write from?"],["Complete your plan."])
add("4-2-1",["Structure the introduction of an analytical essay: a general statement, the text and author, the contention and a preview of the arguments. Model with Julius Caesar."],
 ["#Activity 1: label","Label the parts of a model introduction.","#Activity 2: write","Write an introduction for a prompt."],
 ["Does your introduction state a contention?"],["Rewrite your introduction."])
add("4-2-2",["Structure body paragraphs using What, How and Why. What does Shakespeare show? How (technique and quote)? Why does it matter (theme, link to contention)? Model a paragraph."],
 ["#Activity 1: label","Label What, How and Why in a model.","#Activity 2: write","Write a body paragraph."],
 ["Which of What, How or Why do you find hardest?"],["Write a second body paragraph."])
add("4-2-3",["Write a conclusion that restates and extends the contention: restate, summarise arguments, and finish with a final thought about the play's message."],
 ["#Activity 1: compare","Compare strong and weak conclusions.","#Activity 2: write","Write a conclusion."],
 ["Does your conclusion say something new?"],["Finish a complete essay draft."])
add("4-2-4",["Put the essay structure together and analyse a model essay on Julius Caesar. Mark it against the criteria."],
 ["#Activity 1: annotate","Annotate the model essay.","#Activity 2: compare","Compare it with your draft and list three improvements."],
 ["What will you take from the model?"],["Revise your draft."])
add("4-3-1",["Practise writing an analytical introduction in response to a prompt. Recap the parts."],
 ["#Timed practice","Write an introduction for a new prompt in 10 minutes.","#Peer review","Swap and give feedback."],
 ["What feedback was most useful?"],["Rewrite your introduction."])
add("4-3-2",["Practise writing body paragraphs using What, How and Why."],
 ["#Timed practice","Write two body paragraphs in 20 minutes.","#Self-review","Check each part of What, How and Why."],
 ["Which part needs work?"],["Redraft one paragraph."])
add("4-3-3",["Write a complete timed response to a practice prompt. Remind students of the timing and structure. CAT 3 is a straightforward analytical text response essay on Julius Caesar."],
 ["#Step 1: plan","Plan the response.","#Step 2: write (timed)","Write a complete response."],
 ["What part of the essay was hardest to manage in time?"],["Reflect on your practice."])
add("4-3-4",["Reflect on the practice responses and identify next steps for the CAT. Use the criteria."],
 ["#Activity 1: mark","Mark against the criteria.","#Activity 2: goals","Write three goals."],
 ["What is your top priority for the CAT?"],["Prepare for the CAT."])
add("4-4-1",["CAT 3 lessons. Today students analyse how Shakespeare presents a key theme in the play."],
 ["#Step 1: plan","Choose a theme and plan.","#Step 2: write","Write the opening of the essay under assessment conditions."],
 ["How is your plan working?"],["Do not discuss the prompt."])
add("4-4-2",["Continue the CAT. Students connect evidence from the play to their interpretation in an analytical paragraph."],
 ["#Write","Write body paragraphs under assessment conditions."],
 ["Is your evidence clear?"],["Prepare to finish."])
add("4-4-3",["Continue the CAT. Students structure and refine a complete analytical response."],
 ["#Write","Complete the essay and proofread."],
 ["What would you improve?"],["Hand in your essay."])
add("4-4-4",["Begin revising for the exam, which is a Julius Caesar analytical text response essay. Review CAT feedback and set goals."],
 ["#Activity 1: feedback","Read CAT feedback and set two goals.","#Activity 2: revise","Revise the key themes and quotes."],
 ["What is your most important goal?"],["Learn five quotes."])
add("4-5-1",["Revise the structure of the analytical essay for the exam: introduction, three body paragraphs using What, How and Why, and a conclusion."],
 ["#Activity 1: plan","Plan an essay from a prompt.","#Activity 2: check","Check your plan against the structure."],
 ["Which part of the structure is weakest?"],["Practise a plan."])
add("4-5-2",["Revise the key themes and characters of Julius Caesar. Use quick quizzes and a revision sheet."],
 ["#Activity 1: quiz","Retrieval quiz on the characters and themes.","#Activity 2: revision sheet","Complete a one-page revision sheet."],
 ["Which theme or character needs revision?"],["Learn quotes."])
add("4-5-3",["Practise planning a Julius Caesar essay under exam conditions."],
 ["#Timed planning","Plan two essays in 10 minutes each.","#Peer review","Swap plans and give feedback."],
 ["Did your plan include a clear contention?"],["Revise your weakest topic."])
add("4-5-4",["Reflect on revision and set goals for the exam."],
 ["#Activity 1: reflect","Reflect on what you know and what you do not.","#Activity 2: goals","Set final goals."],
 ["How confident are you for the exam?"],["Final revision."])

# ---- Term 4 Week 7: creative writing ----
add("4-7-1",["Explore the elements of a creative narrative: character, setting, conflict, plot, theme and voice. Use a short story as a model."],
 ["#Activity 1: elements","Identify the elements in a short story.","#Activity 2: brainstorm","Brainstorm ideas for your own story."],
 ["Which element will you focus on?"],["Choose an idea."])
add("4-7-2",["Develop characters and settings that feel real: use specific detail, desire and flaws; use the senses for setting."],
 ["#Activity 1: character profile","Create a character profile.","#Activity 2: setting","Write a short description of the setting using the senses."],
 ["What makes your character feel real?"],["Plan your story."])
add("4-7-3",["Draft a short creative narrative using a strong voice. Remind students of the techniques from the year."],
 ["#Write","Draft the narrative."],
 ["What is distinctive about your voice?"],["Finish your draft."])
add("4-7-4",["Revise and share the creative narrative. Teach revising: cut, add, move and change. Share with a partner."],
 ["#Activity 1: revise","Revise your narrative.","#Activity 2: share","Share a paragraph and give feedback."],
 ["What are you most proud of this year?"],["Finish your final copy."])
add("3-1-1",["Understand the oral presentation task and its criteria: a persuasive speech on an item of the student's choice. Go through the criteria, the time limit and the order of presentations."],
 ["#Activity 1: criteria","Read the criteria and circle the one you find hardest.","#Activity 2: plan","Check your plan against the criteria and write one change."],
 ["Which criterion is your priority?"],["Prepare cue cards."])
