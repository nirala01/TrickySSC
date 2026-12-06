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

L(61, r"""
-> The sentence says lack of sleep can "negatively ____ our mood, memory, and physical health".
-> We need a verb meaning "to have an influence on"; "negatively affect" is the standard collocation.""",
{"affect": "correct — to affect = to influence; 'negatively affect our mood' fits; this is the answer.",
 "destroy": "wrong — 'negatively destroy' is illogical; destroy is already completely negative.",
 "damage": "wrong — 'negatively damage' repeats the idea, and damage does not suit 'mood'.",
 "reflect": "wrong — to reflect means to show or mirror; it does not fit the meaning."},
r"Affect (verb) = influence; effect (noun) = result.")
L(62, r"""
-> The sentence gives a general health guideline: "at least seven to eight hours of sleep for ____ adults".
-> "Average adults" means typical, ordinary adults — the usual phrase in such advice.""",
{"partial": "wrong — 'partial adults' makes no sense.",
 "common": "wrong — 'common adults' is not idiomatic; common here would suggest 'ordinary in a low sense'.",
 "average": "correct — 'the average adult' needs seven to eight hours; this is the answer.",
 "sudden": "wrong — 'sudden' describes events, not people."},
r"Health advice → 'the average adult'.")
L(63, r"""
-> The sentence describes what the brain does with the day's information during sleep.
-> The brain sorts and organises — i.e. "processes" — information while we sleep.""",
{"earns": "wrong — the brain does not 'earn' information.",
 "saves": "wrong — 'saves' alone does not express sorting and organising; 'processes' is the precise verb.",
 "processes": "correct — the brain processes the day's information during sleep; this is the answer.",
 "forgets": "wrong — the sentence is about the benefits of sleep, not forgetting."},
r"During sleep the brain processes information.")
L(64, r"""
-> People with irregular sleep schedules find it hard to perform normally during the day.
-> "Function" means to work or perform properly — exactly the idea needed.""",
{"function": "correct — 'difficult to function during the day' = difficult to perform normally; this is the answer.",
 "relax": "wrong — lack of sleep makes it hard to stay alert, not to relax.",
 "wake": "wrong — 'wake during the day' does not fit; one wakes in the morning.",
 "speak": "wrong — speaking has nothing to do with the context."},
r"Poor sleep → hard to function.")
L(65, r"""
-> A consistent bedtime routine helps develop good habits.
-> "Build better sleep habits" is the natural phrase: to build = to develop step by step.""",
{"build": "correct — a routine helps build better habits; this is the answer.",
 "cure": "wrong — we cure an illness, not habits.",
 "break": "wrong — we break bad habits, not better ones.",
 "test": "wrong — a routine does not test habits."},
r"Build good habits; break bad ones.")
L(66, r"""
-> "Asleep at the switch" means not paying attention to one's duty, so that problems go unnoticed.
-> The sentence blames the bureaucracy for being careless while the youth struggle.""",
{"asleep at the light": "wrong — not an English idiom.",
 "asleep at the board": "wrong — not an English idiom.",
 "asleep at the switch": "correct — careless or inattentive in one's job; this is the answer.",
 "asleep at the cut-out": "wrong — not an English idiom."},
r"Asleep at the switch (= at the wheel) → negligent on duty.")
L(67, r"""
-> "Pulled" means drew something towards oneself with force.
-> "Dragged" also means pulled along with effort.""",
{"Dragged": "correct — dragged = pulled along; this is the answer.",
 "Pushed": "wrong — pushed is the opposite (away from oneself).",
 "Stopped": "wrong — stopped means brought to a halt.",
 "Rejected": "wrong — rejected means refused."},
r"Pull ≈ drag; push is its opposite.")
L(68, r"""
-> To "deceive" is to make someone believe something false.
-> "Trick" has the same meaning.""",
{"Help": "wrong — help means to assist.",
 "Guide": "wrong — guide means to show the way.",
 "Support": "wrong — support means to back or hold up.",
 "Trick": "correct — to trick = to deceive; this is the answer."},
r"Deceive = trick, cheat, mislead.")
L(69, r"""
-> Four words are underlined; one of them is misspelt.
-> The noun meaning "the quality of changing rapidly" is spelt "volatility" — one l before -ity.""",
{"dividend": "spelt correctly — a share of profit paid to shareholders.",
 "shareholders": "spelt correctly — owners of shares in a company.",
 "remarkable": "spelt correctly — worth noticing.",
 "volatillity": "misspelt — the correct spelling is 'volatility'; this is the answer."},
r"Volatile → volati-l-ity (single l).")
L(70, r"""
-> "Genuine" means real, true, not fake.
-> Its opposite is "false".""",
{"Real": "wrong — real is a synonym of genuine.",
 "Honest": "wrong — honest is close in meaning to genuine.",
 "Original": "wrong — original is close in meaning to genuine.",
 "False": "correct — false is the opposite of genuine; this is the answer."},
r"Genuine ↔ false/fake.")
L(71, r"""
-> "They say that …" is an impersonal statement in the simple present.
-> Its passive is "It is said that …" (or "Honesty is said to be the best policy").""",
{"It is said that honesty is the best policy.": "correct — impersonal passive in the present tense; this is the answer.",
 "Honesty said to be": "wrong — the helping verb 'is' is missing.",
 "They are said honesty": "wrong — 'they' cannot be the subject of the passive.",
 "Honesty was said": "wrong — 'was' changes the present tense to the past."},
r"They say that … → It is said that …")
L(72, r"""
-> The passive question "Is … provided by the insurance company every year?" is in the simple present.
-> The active simple present question uses "Does + subject + V1": "Does the insurance company provide …?".""",
{"Does the insurance company provide": "correct — keeps the simple present; this is the answer.",
 "Is the insurance company providing": "wrong — present continuous changes the tense.",
 "Did the insurance company provide": "wrong — simple past changes the tense.",
 "Has the insurance company provided": "wrong — present perfect changes the tense."},
r"Is + V3 (passive) → Does + V1 (active).")
L(73, r"""
-> We live "in" a house, a room or a town — inside an enclosed space.
-> So the sentence reads: The poor family lives in a small house near the forest of Similipal.""",
{"in": "correct — 'lives in a house'; this is the answer.",
 "on": "wrong — 'on' is used for surfaces or streets (on Main Road).",
 "at": "wrong — 'at' is used for an exact address (at 12 MG Road), not 'at a small house'.",
 "by": "wrong — 'by' means beside; it changes the meaning."},
r"Live IN a house, ON a street, AT an address.")
L(74, r"""
-> "Look into" means to investigate or examine.
-> A committee is asked to investigate financial irregularities, so "look into the matter" is correct.""",
{"look over the matter": "wrong — look over means to read through quickly.",
 "look after the matter": "wrong — look after means to take care of.",
 "look into the matter": "correct — look into = investigate; this is the answer.",
 "No improvement required": "wrong — 'look onto' is not used for investigating."},
r"Look into = investigate; look after = take care of.")
L(75, r"""
-> "At the instance of" means at the request or suggestion of someone.
-> The book was published at the request of the president of the literary committee.""",
{"due to": "wrong — 'due to' gives a cause; 'published due to the president' is awkward.",
 "subsequent to": "wrong — subsequent to means after; it gives no sense with a person.",
 "at the instance of": "correct — at the request of; this is the answer.",
 "in accordance with": "wrong — used with rules or wishes, not directly with a person."},
r"At the instance of = at the request of.")
L(76, r"""
-> Two past actions: the director arrived; the decisions were made before that.
-> The earlier action takes the past perfect: "several key decisions had been made by the time …".""",
{"several key decisions had been made": "correct — past perfect passive for the earlier action; this is the answer.",
 "several keys decision were made": "wrong — 'keys decision' is ungrammatical.",
 "several keen decisions was made": "wrong — 'keen' changes the meaning and 'was' does not agree with 'decisions'.",
 "No improvement required": "wrong — 'by the time' needs the past perfect."},
r"By the time + past simple → had + V3 for the earlier action.")
L(77, r"""
-> A person who flies an aircraft is a "pilot".
-> The other words name other jobs or people.""",
{"Driver": "wrong — a driver drives a road vehicle.",
 "Pilot": "correct — a pilot flies an aircraft; this is the answer.",
 "Mechanic": "wrong — a mechanic repairs machines.",
 "Captain": "wrong — captain is a rank (the senior pilot or a ship's commander), not the general word."},
r"Flies an aircraft → pilot.")
L(78, r"""
-> Anthropology is the study of human beings, their origin, development and societies.
-> A person who studies the origin and development of human societies is an anthropologist.""",
{"Archaeologist": "wrong — an archaeologist studies the past through remains and artefacts.",
 "Sociologist": "wrong — a sociologist studies present-day social behaviour and institutions.",
 "Historian": "wrong — a historian studies past events from records.",
 "Anthropologist": "correct — studies the origin and development of human societies; this is the answer."},
r"Anthropo = man → anthropologist.")
L(79, r"""
-> "A square peg in a round hole" describes someone in a role that does not suit them.
-> Just as a square peg cannot fit a round hole, the person does not fit the position.""",
{"A person who secretly dislikes": "wrong — the idiom has nothing to do with dislike.",
 "A person who is physically awkward": "wrong — it is about suitability, not clumsiness.",
 "A person who is unsuited": "correct — unsuited for a position or situation; this is the answer.",
 "A person who is stubborn": "wrong — stubbornness is not the meaning."},
r"Square peg, round hole → misfit.")
L(80, r"""
-> Sentence 1: the mother loves her son from birth. Sentence 6: her love stays strong when he becomes an adult.
-> The parts must follow his growing up: as he grows (P) → protects him and teaches values (R) → supports him in school (Q) → guides him in difficult times (S).""",
{"PRQS": "correct — follows the son's life from birth to adulthood; this is the answer.",
 "QPRS": "wrong — school (Q) cannot come before 'as he grows' (P).",
 "RPQS": "wrong — P ('as he grows') must follow birth directly.",
 "PSQR": "wrong — difficult times (S) before school (Q) breaks the order."},
r"Birth → growing (P) → values (R) → school (Q) → hard times (S) → adult.")
