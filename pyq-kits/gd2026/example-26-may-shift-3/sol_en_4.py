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

CL = r"""-> The passage is about protecting the environment: people are more worried about environmental issues, campaigns spread knowledge, and small eco-friendly steps by many people make a big difference."""
L(61, CL + r"""
-> Blank (1) follows "a growing … of environmental issues"; the sentence describes rising worry across the globe.""",
{"concern": "correct — 'a growing concern' is the standard phrase for rising worry about an issue; this is the answer.",
 "understanding": "wrong — understanding is possible, but the passage goes on to campaigns that raise awareness, so people are worried rather than already understanding.",
 "problem": "wrong — 'a growing problem of environmental issues' repeats the idea of issues and is unidiomatic.",
 "damage": "wrong — 'a growing damage of issues' makes no sense; damage is done to nature, not to issues."},
r"A growing concern about/of an issue.")
L(62, CL + r"""
-> Blank (2) is what campaigns "raise" among the public about protecting nature.""",
{"panic": "wrong — campaigns aim to inform people, not to frighten them.",
 "awareness": "correct — 'raise public awareness' is the fixed collocation for campaigns; this is the answer.",
 "curiosity": "wrong — 'raise curiosity about the importance' does not fit a public campaign.",
 "interest": "wrong — 'raise interest' is weaker and not the usual collocation with 'public … about the importance'."},
r"Campaigns raise public awareness.")
L(63, CL + r"""
-> Blank (3) describes energy sources that people are encouraged to adopt along with saving water and reducing waste.""",
{"renewable": "correct — 'renewable energy sources' (solar, wind) is the standard eco-friendly term; this is the answer.",
 "clean": "wrong — 'clean energy' is close, but 'renewable energy sources' is the set phrase used with 'sources'.",
 "toxic": "wrong — toxic energy sources harm nature, the opposite of the message.",
 "expensive": "wrong — cost is not the point of the advice."},
r"Adopt renewable energy sources.")
L(64, CL + r"""
-> Blank (4): small steps, when adopted by many, can have a significant … — a positive result.""",
{"effect": "correct — 'have a significant effect' is the natural collocation; this is the answer.",
 "reaction": "wrong — steps do not 'have a reaction'; reaction is a response to something.",
 "loss": "wrong — loss is negative and contradicts the encouraging tone.",
 "waste": "wrong — the steps reduce waste; 'a significant waste' reverses the meaning."},
r"Have a significant effect (impact).")
L(65, CL + r"""
-> Blank (5): "It is crucial that we all … responsibility for preserving our planet" — a duty to accept.""",
{"take": "correct — 'take responsibility' is the fixed phrase for accepting a duty; this is the answer.",
 "avoid": "wrong — avoiding responsibility contradicts 'it is crucial'.",
 "blame": "wrong — one blames a person, not 'blames responsibility'.",
 "shift": "wrong — shifting responsibility means passing it to others, the opposite of the message."},
r"Take responsibility.")
L(66, r"""
-> After a hectic month, Sohan wants to relax completely and do nothing during the vacation.
-> The informal idiom "veg out" means to relax lazily and do nothing much (like a vegetable).""",
{"log out": "wrong — log out means to exit a computer account.",
 "try out": "wrong — try out means to test something or compete for a place.",
 "meat out": "wrong — this is not an English idiom.",
 "veg out": "correct — veg out = relax and do nothing; this is the answer."},
r"Veg out = relax completely, do nothing.")
L(67, r"""
-> The buzzing of the mosquito began to annoy everyone — "annoy" means to make someone slightly angry or impatient.
-> Its synonym is "irritate"; the other options are opposites or unrelated.""",
{"Please": "wrong — please means to make happy, the opposite of annoy.",
 "comfort": "wrong — comfort means to ease someone's worry or pain.",
 "irritate": "correct — irritate means to annoy; this is the answer.",
 "Soothe": "wrong — soothe means to calm, the opposite of annoy."},
r"Annoy = irritate (opposites: please, soothe).")
L(68, r"""
-> "Frigid" means very cold (also cold and unfriendly in manner).
-> The closest synonym is "icy".""",
{"Warm": "wrong — warm is the opposite of frigid.",
 "spicy": "wrong — spicy describes the taste of food.",
 "Mild": "wrong — mild means gentle or not extreme, not very cold.",
 "Icy": "correct — icy means extremely cold, the same as frigid; this is the answer."},
r"Frigid = icy, freezing.")
L(69, r"""
-> The four underlined words are multilateral, cooperation, pressing and terorism.
-> The correct spelling of the last word is "terrorism", with double r (from "terror").""",
{"multilateral": "correct spelling — multi + lateral (involving many countries).",
 "cooperation": "correct spelling — co + operation.",
 "pressing": "correct spelling — pressing means urgent.",
 "terorism": "misspelt — the correct form is 'terrorism' with rr; this is the answer."},
r"Terror → terrorism (double r).")
L(70, r"""
-> "Victory" means success in a contest or battle.
-> Its antonym is "defeat"; the other options are synonyms of victory.""",
{"Achievement": "wrong — achievement is close in meaning to victory.",
 "Defeat": "correct — defeat is the opposite of victory; this is the answer.",
 "Win": "wrong — win is a synonym of victory.",
 "success": "wrong — success is a synonym of victory."},
r"Victory × defeat.")
L(71, r"""
-> The sentence "She knows the secret hiding place of the treasure" is in the simple present tense.
-> Passive of simple present: object + is/am/are + V3 + by + subject. The subject "the secret hiding place" is singular, so "is known by her".""",
{"She is believed": "wrong — this adds 'is believed' and changes the meaning and tense.",
 "The secret hiding place of the treasure is known": "correct — is + known (V3) + by her keeps the simple present; this is the answer.",
 "The secret hiding place of the treasure was known": "wrong — 'was' changes the tense to past.",
 "The secret hiding place of the treasure were known": "wrong — 'were' is past and plural; the subject 'place' is singular."},
r"Simple present passive → is/am/are + V3.")
L(72, r"""
-> The passive "A detailed account … was written by the explorer" is in the simple past tense (was + V3).
-> In active voice the doer comes first and the verb goes into the simple past: "The explorer wrote …".""",
{"The explorer has written": "wrong — 'has written' is present perfect, not simple past.",
 "The explorer wrote": "correct — simple past 'wrote' matches 'was written'; this is the answer.",
 "The explorer writes": "wrong — 'writes' is simple present.",
 "The explorer was writing": "wrong — 'was writing' is past continuous; the passive would be 'was being written'."},
r"was + V3 → V2 (was written → wrote).")
L(73, r"""
-> The sentence means the house was very luxurious as a place to stay.
-> We live in a house (inside a building or place), so the preposition is "in".""",
{"out": "wrong — 'live out' means to live away from one's workplace or to spend the rest of a period.",
 "in": "correct — one lives in a house; this is the answer.",
 "on": "wrong — 'live on' refers to food or money (live on rice, on a salary).",
 "at": "wrong — 'live at' is used with an exact address, not 'to live at' a house in this sense."},
r"Live in a house; live at an address; live on food/money.")
L(74, r"""
-> The phrasal verb is "look forward to" + noun or -ing: "We are looking forward to your visit".
-> "Looking forward for" is wrong, so the sentence needs improvement.""",
{"looking forward at": "wrong — 'forward at' is not used with look.",
 "looking forward to": "correct — look forward to + noun; this is the answer.",
 "looked forward towards": "wrong — wrong tense after 'are' and wrong preposition.",
 "No improvement": "wrong — 'looking forward for' is incorrect."},
r"Look forward TO (+ noun/-ing).")
L(75, r"""
-> Parole is the early release of a prisoner on conditions of good behaviour.
-> The fixed expression is "on parole" (also on bail, on probation).""",
{"in": "wrong — 'in parole' is not used.",
 "on": "correct — a prisoner is out on parole; this is the answer.",
 "by": "wrong — 'by parole' is not idiomatic here.",
 "for": "wrong — one may apply for parole, but once released one is on parole."},
r"On parole, on bail, on probation.")
L(76, r"""
-> The second half says everyone appreciates her kindness, so her kindness is noticed.
-> "Does not go noticed" says the opposite; the idiom is "go unnoticed" (not be seen) — her kindness does not go unnoticed.""",
{"Her kindness does not go unnoticed": "correct — 'does not go unnoticed' fits 'everyone appreciates'; this is the answer.",
 "Her kindness do not go unnoticed": "wrong — 'kindness' is singular, so 'does', not 'do'.",
 "Her kindness does not need notice": "wrong — it changes the meaning; the point is that people notice it.",
 "No improvement": "wrong — 'does not go noticed' is unidiomatic and contradicts the sentence."},
r"Go unnoticed = not be seen; 'does not go unnoticed' = is noticed.")
L(77, r"""
-> The definition: a person who sings songs, professionally or as a hobby.
-> The one-word substitute is "singer".""",
{"Dancer": "wrong — a dancer performs dance.",
 "Poet": "wrong — a poet writes poems.",
 "Singer": "correct — a singer sings songs; this is the answer.",
 "Actor": "wrong — an actor performs roles in plays or films."},
r"One who sings → singer.")
L(78, r"""
-> The definition: a person (or animal) active at night and sleeping during the day.
-> The one-word substitute is "nocturnal" (opposite: diurnal).""",
{"Nocturnal": "correct — active at night; this is the answer.",
 "Lazy": "wrong — lazy means unwilling to work.",
 "Vampire": "wrong — a mythical blood-sucking creature, not the general term.",
 "sleepwalker": "wrong — a person who walks while asleep."},
r"Nocturnal (night) × diurnal (day).")
L(79, r"""
-> "A pig in a poke" means something bought or accepted without being seen or checked first.
-> A "poke" is an old word for a bag; buying a pig in a closed bag meant you could be cheated.""",
{"Someone who is very funny.": "wrong — this describes a comedian, not the idiom.",
 "A kindred spirit.": "wrong — a kindred spirit is a person with similar interests.",
 "A commodity that is bought without first examining it.": "correct — exactly the meaning of 'a pig in a poke'; this is the answer.",
 "A risky situation": "wrong — this describes a gamble or 'high stakes'."},
r"Pig in a poke = buying without checking.")
L(80, r"""
-> Sentence 1 begins with "First" and sentence 6 with "Finally"; P, Q, R and S each start with a sequence word.
-> The steps go from protecting what exists to restoring nature: stop cutting forests → protect habitats → reduce pollution → save endangered species → plant more trees → educate people.
-> "Next" (S) best follows "First", "Then" (Q) follows it, "After that" (P) comes next and "Later" (R) leads into "Finally" — order S Q P R.""",
{"SQPR": "correct — Next, Then, After that, Later; this is the answer.",
 "QPRS": "wrong — it pushes 'Next' (S) to the end, just before 'Finally'.",
 "RQSP": "wrong — 'Later' cannot come straight after 'First'.",
 "PQRS": "wrong — 'After that' straight after 'First' skips the habitat step and leaves 'Next' last."},
r"First → Next → Then → After that → Later → Finally.")
