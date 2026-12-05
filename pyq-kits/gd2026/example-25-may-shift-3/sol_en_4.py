from base import opt_bullets as ob, Q_EN
S = {}
def L(n, ctx, opt, trick):
    # keys may be the full option text or a unique prefix of it
    texts = [Q_EN[n][x] for x in "ABCD"]
    full = {}
    for k, v in opt.items():
        hits = [t for t in texts if t == k] or [t for t in texts if t.startswith(k)]
        assert len(hits) == 1, (n, k, hits)
        full[hits[0]] = v
    S[n] = dict(raw=ctx.strip() + "\n" + ob(n, full), trick=trick)


L(61, r"""-> "Eat an elephant one bite at a time" means doing a huge task by breaking it into small parts and finishing them one by one.
-> The idea: something too big to tackle at once becomes possible when done step by step.
-> Example: "Writing a thesis feels impossible, but eat the elephant one bite at a time — one chapter a week." """,
{"To have seen or experienced": "wrong — this is the meaning of \"to have had enough\" or \"to be fed up\".",
 "To accomplish a large goal": "correct — small, steady tasks add up to the big goal.",
 "An extremely obvious": "wrong — this describes \"the elephant in the room\" or \"as plain as day\".",
 "To recover from a drinking bout": "wrong — this is about getting over a hangover, unrelated to the idiom."},
r"One bite at a time = big goal through small steps.")
L(62, r"""-> "Diversity" means the state of having many different kinds or forms.
-> Its closest synonym is "variety".
-> Example: "India is known for its diversity / variety of languages." """,
{"Sameness": "wrong — sameness is the opposite of diversity.",
 "Uniformity": "wrong — uniformity means everything is alike, an antonym.",
 "Variety": "correct — variety means many different kinds, the same as diversity.",
 "simplicity": "wrong — simplicity means being plain or easy, not varied."},
r"Diversity = variety; sameness / uniformity are antonyms.")
L(63, r"""-> Check each underlined word against its standard spelling.
-> "Deforestation" (cutting down forests) has a single r: de + forest + ation.
-> The other three underlined words are spelt correctly.""",
{"deforrestation": "misspelt — the correct spelling is \"deforestation\" (one r); this is the answer.",
 "accelerate": "correctly spelt — double c, single l.",
 "biodiversity": "correctly spelt — bio + diversity.",
 "degradation": "correctly spelt — degrade + ation."},
r"Forest has one r → deforestation, not deforrestation.")
L(64, r"""-> Three of the words are spelt correctly; one has a wrong vowel.
-> "Quicksilver" (an old name for mercury) is made of quick + silver, and silver ends in -er.
-> So "Quicksilvar" is the misspelt word.""",
{"Quantitative": "correctly spelt — quantit + ative.",
 "Quarantine": "correctly spelt — quaran + tine.",
 "Questionable": "correctly spelt — question + able.",
 "Quicksilvar": "misspelt — the correct spelling is \"Quicksilver\" (silver ends in -er); this is the answer."},
r"Quick + silver → Quicksilver, never -var.")
L(65, r"""-> "Sensible" means showing good judgement and common sense.
-> Its antonym is a word meaning lacking good sense — "foolish".
-> Example: "Saving money is sensible; spending it all at once is foolish." """,
{"Rational": "wrong — rational means based on reason, a synonym.",
 "Wise": "wrong — wise is a synonym of sensible.",
 "Judicious": "wrong — judicious means having good judgement, a synonym.",
 "Foolish": "correct — foolish means lacking sense, the opposite of sensible."},
r"Sensible ↔ foolish; rational, wise, judicious are synonyms.")
L(66, r"""-> The sentence contrasts "nearly destroyed" with "luckily it was not ____", so the blank needs a word meaning destroyed or spoiled.
-> "Ruined" means badly damaged or destroyed.
-> The other options are words that sound or look similar but mean something else.""",
{"reined": "wrong — reined means controlled (a horse) with reins.",
 "ruined": "correct — the painting was nearly destroyed but luckily not ruined.",
 "reined in": "wrong — reined in means brought under control.",
 "rained": "wrong — rained means water fell from the sky."},
r"Nearly destroyed … not ruined.")
L(67, r"""-> A small roofed structure standing by itself, usually in a garden or park and open on the sides, is a "gazebo".
-> People sit in a gazebo to enjoy the view or the shade.
-> Example: "We had tea in the gazebo at the end of the lawn." """,
{"Gizmo": "wrong — a gizmo is a small gadget or device.",
 "Glabella": "wrong — the glabella is the smooth part of the forehead between the eyebrows.",
 "Gossamer": "wrong — gossamer is a fine, light, filmy material such as a spider's web.",
 "Gazebo": "correct — a freestanding roofed structure open on the sides."},
r"Garden pavilion open on the sides → gazebo.")
L(68, r"""-> "Some people still think that the Earth is flat" has a reporting verb "think" in the present tense with a that-clause.
-> Such sentences become passive as "Subject of the clause + is/are + thought + to + infinitive (+ by agent)": "The Earth is still thought to be flat by some people!"
-> The tense (present) and the exclamation must stay the same.""",
{"The Earth is still thought to be flat": "correct — present tense kept, \"is thought to be\" pattern, agent and exclamation kept.",
 "It was thought by some people still": "wrong — \"was\" changes the tense to the past and \"still\" is misplaced.",
 "Earth is thought flat": "wrong — \"thought flat\" drops \"to be\", the article is missing, and \"still\" is misplaced.",
 "The Earth is thought of as being flat": "wrong — it drops \"still\", changes the structure to \"thought of as\" and loses the exclamation."},
r"They think that X is Y → X is thought to be Y.")
L(69, r"""-> "They allege that the man is a cheat" has a reporting verb "allege" in the present tense with a that-clause.
-> One passive form is "It + is + alleged + that-clause": "It is alleged that the man is a cheat."
-> The tense must stay present and the meaning must not change.""",
{"The man was alleged to be a cheat.": "wrong — \"was\" changes the present tense to the past.",
 "The man was a cheat they alleged.": "wrong — this is not a passive sentence and changes the tense.",
 "It is alleged that the man is a cheat.": "correct — present tense kept with the \"It is alleged that\" pattern.",
 "The man is alleged to have cheated.": "wrong — \"to have cheated\" refers to one past act, not to his being a cheat."},
r"They allege that … → It is alleged that ….")
L(70, r"""-> Fruit growing on a tree is said to be "on" the tree.
-> We say "apples on the tree", "leaves on the branch" — "on" shows something attached to the surface.
-> So: "There had been a large number of oranges on the tree last year." """,
{"at": "wrong — \"at\" shows a point or place (at the gate), not fruit on a tree.",
 "on": "correct — fruit hangs on a tree.",
 "in": "wrong — \"in the tree\" is used for something hidden among the branches, like a bird, not fruit growing on it.",
 "with": "wrong — \"with\" shows company or an instrument and does not fit here."},
r"Fruit grows ON the tree.")
L(71, r"""-> "Yesterday" shows a finished action at a definite past time, so the simple past is needed.
-> The present perfect ("has/have arrested") cannot be used with a definite past time word like "yesterday".
-> So: "The police arrested the thief along with his accomplices yesterday." """,
{"have arrested the thief along with": "wrong — the present perfect still clashes with \"yesterday\".",
 "had arrested the thief along with": "wrong — the past perfect needs another past action to come before.",
 "arrested the thief along with": "correct — the simple past fits the definite time \"yesterday\".",
 "No improvement required": "wrong — \"has arrested … yesterday\" is a tense error."},
r"Definite past time (yesterday) → simple past.")
L(72, r"""-> S1 ends with a black cloud hurrying across the sky and hiding the stars.
-> A continues the description of that cloud (the black mass sweeping northward); D says a confused sound of voices came from the cloud; C says the listener fancied he could tell the voices of his townspeople; B says the next moment he doubted whether he had heard anything but the forest.
-> S2 then brings "a stronger swell of those familiar tones", which follows the doubt in B. The order is A D C B.""",
{"BDCA": "wrong — B's doubt about the sounds cannot come before the sounds are introduced in D.",
 "BCDA": "wrong — it begins with B, which needs D before it.",
 "ADCB": "correct — cloud (A) → voices from the cloud (D) → familiar voices (C) → doubt (B) → stronger swell (S2).",
 "ACDB": "wrong — C (\"the accents\") needs the voices of D first."},
r"Cloud → voices → familiar voices → doubt → stronger swell: ADCB.")
L(73, r"""-> S1: the bell rings and the waiting room becomes a scene of confusion.
-> C describes that confusion (people seizing luggage, the porter stormed with questions); A sums it up (bustle and noise everywhere); D brings the narrator into the carriage where the student is sitting; B explains how the student came to be there (his friend put him into the seat and urged him to take comfort).
-> S2 ("It did not come easy to him") follows B's "urging him to take comfort". The order is C A D B.""",
{"ADBC": "wrong — A's summary needs C's details first.",
 "CADB": "correct — confusion (C) → noise everywhere (A) → narrator enters the carriage (D) → the friend's comfort (B) → S2.",
 "CBAD": "wrong — B mentions \"it\" (the carriage) before D introduces it.",
 "DCBA": "wrong — the narrator boards before the confusion is described."},
r"Confusion → noise → entering the carriage → friend's comfort: CADB.")
L(74, r"""-> The underlined part lists three actions after "needs to": address, provide and increase.
-> Items in a list must be parallel — here all three are base verbs (address … provide … increase).
-> The sentence is already parallel, so no change is needed.""",
{"address environmental concerns, providing": "wrong — \"providing\" breaks the parallel base-verb pattern.",
 "addressing environmental concerns": "wrong — \"addressing\" breaks the parallel base-verb pattern.",
 "address environmental concerns, provide financial support, and increasing": "wrong — \"increasing\" breaks the parallel base-verb pattern.",
 "No improvement required": "correct — address, provide and increase are already parallel."},
r"needs to + address / provide / increase — already parallel.")
L(75, r"""-> The fixed expression is "no small feat", meaning a great achievement.
-> "Feat" means an achievement; "feet" is the plural of foot.
-> So: "Climbing Mount Everest is no small feat." """,
{"is not small feet": "wrong — \"feet\" is the wrong word and the idiom uses \"no\".",
 "is not a small feet": "wrong — \"a … feet\" mixes singular and plural, and \"feet\" is the wrong word.",
 "is no small feat": "correct — this is the fixed idiom for a great achievement.",
 "No improvement required": "wrong — \"is not small feat\" lacks the idiomatic \"no\"."},
r"Great achievement → no small feat (feat, not feet).")
L(76, r"""-> The passage opens by saying a curriculum is "usually a prescribed course of study that schools are expected to follow".
-> So what a curriculum mainly prescribes is a course of study.
-> Assessment, recruitment and seating are not mentioned as what a curriculum prescribes.""",
{"Student assessment methods": "wrong — the passage does not say the curriculum mainly prescribes assessment.",
 "A course of study": "correct — stated in the first sentence of the passage.",
 "Teacher recruitment policies": "wrong — not mentioned in the passage.",
 "Classroom seating arrangements": "wrong — not mentioned in the passage."},
r"First line: curriculum = prescribed course of study.")
L(77, r"""-> The passage calls curriculum engagement a dynamic interaction in which students actively try to understand, question and apply what they learn.
-> So it is described as an active process.
-> Options about passive listening, teacher-only instruction or textbook-only learning say the opposite.""",
{"Curriculum engagement is depicted as involving passive": "wrong — the passage stresses active learning, not rote memory.",
 "Curriculum engagement is characterized as relying": "wrong — the passage stresses student participation and creativity.",
 "Curriculum engagement is described as reducing": "wrong — the passage says students find practical uses for their knowledge.",
 "Curriculum engagement is described as an active process": "correct — it matches \"understand, question, and apply\"."},
r"Engagement = active: understand, question, apply.")
L(78, r"""-> The passage says deep engagement builds critical thinking, creativity and lasting understanding.
-> So students who are highly involved develop these qualities.
-> The wrong options talk about memorising for exams, depending on the teacher or limiting exploration — the opposite of the passage.""",
{"Emphasises memorising": "wrong — the passage does not link engagement with rote memorising.",
 "Encourages dependence": "wrong — engaged students take ownership of their learning.",
 "Fosters a high level": "correct — critical thinking, creativity and understanding are named in the passage.",
 "Limits opportunities": "wrong — engaged students explore topics beyond class."},
r"Deep engagement → critical thinking, creativity, understanding.")
L(79, r"""-> The last lines say deeply engaged students take ownership of their learning and become co-creators of knowledge.
-> They explore topics beyond class and look for resources to understand more.
-> So they take ownership and co-create knowledge.""",
{"Rely only on teacher guidance": "wrong — they take ownership instead of relying only on teachers.",
 "Take ownership and co-create knowledge": "correct — stated in the passage.",
 "Avoid topics beyond textbooks": "wrong — they explore topics beyond class.",
 "Complete work without a deeper understanding": "wrong — they seek a deeper understanding."},
r"Engaged students = owners and co-creators of knowledge.")
L(80, r"""-> The passage says that although curriculum makers set objectives in documents, the school is the actual site of curriculum implementation and engagement.
-> So the school is where curriculum objectives turn into real learning.
-> The wrong options say schools have no impact, apply directives mechanically, or are secondary — none of which the passage suggests.""",
{"A school is the primary setting": "correct — matches \"the school … is the actual site of any curriculum implementation\".",
 "Mechanical implementation": "wrong — the passage describes engagement as dynamic, not mechanical.",
 "A school has no impact": "wrong — the passage gives the school the central role.",
 "Schools are secondary": "wrong — the passage puts the school at the centre of implementation."},
r"School = actual site of curriculum implementation.")
