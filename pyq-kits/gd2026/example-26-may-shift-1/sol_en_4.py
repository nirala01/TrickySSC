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

CL = r"""-> The passage is about social media: it makes communication instant and easy, but overuse can hurt privacy and mental health, so it should be used with limits."""
L(61, CL + r"""
-> Blank (1) follows "With just a few clicks, users can … messages, photos, and videos instantly" — the verb must describe sharing.""",
{"send": "correct — users send messages, photos and videos instantly; this fits the idea of easier communication.",
 "delete": "wrong — deleting does not show how social media changed communication.",
 "hide": "wrong — hiding messages has nothing to do with staying in touch.",
 "move": "wrong — messages are not \"moved\" instantly; the natural verb is send."},
r"Communicate instantly → send messages.")
L(62, CL + r"""
-> Blank (2) names a concern raised by social media, paired with "mental health".
-> Privacy (the safety of personal information) is the classic worry about sharing on social media.""",
{"privacy": "correct — sharing personal photos and data online raises privacy concerns; this is the answer.",
 "safety": "wrong — too general; the passage talks about personal data and well-being, not physical safety.",
 "distance": "wrong — social media reduces distance, it does not raise concern about it.",
 "addiction": "wrong — the passage deals with overuse later (\"spend hours scrolling\"); in this pair the standard concern is privacy, as per the key."},
r"Concerns about privacy and mental health.")
L(63, CL + r"""
-> Blank (3) is joined to "isolated" by "or", so it must be another negative feeling caused by others' posts.""",
{"ignored": "wrong — one is ignored by people, not \"by others' posts\".",
 "inspired": "wrong — inspired is a positive feeling and does not match \"isolated\".",
 "depressed": "correct — isolated or depressed by others' posts; both are negative mental-health effects.",
 "cheated": "wrong — posts do not cheat a reader; the word does not fit."},
r"Isolated or depressed — two negative feelings.")
L(64, CL + r"""
-> Blank (4) describes how to use social media, followed by "and take breaks when needed" — sensible, balanced use.""",
{"wisely": "correct — use social media wisely (sensibly) and take breaks; this is the answer.",
 "rarely": "wrong — the passage advises limits, not almost never using it.",
 "quickly": "wrong — speed of use is not the point.",
 "easily": "wrong — ease of use is not advice about healthy use."},
r"Use it wisely and take breaks.")
L(65, CL + r"""
-> Blank (5) completes the fixed phrase "a healthy … between online and offline life".""",
{"routine": "wrong — we do not say \"a routine between\" two things.",
 "boundary": "wrong — a boundary separates; \"a healthy boundary between\" is not the natural phrase here.",
 "contrast": "wrong — a contrast is a difference, not something to maintain.",
 "balance": "correct — \"maintain a healthy balance between A and B\" is the standard collocation; this is the answer."},
r"Maintain a healthy balance between work and life.")
L(66, r"""-> "Turn the corner" means to pass the most difficult or dangerous point of an illness or problem and start to get better.
-> The sentence says the patient was seriously ill but has improved after surgery, so "turned the corner" fits.""",
{"turned the angle": "wrong — not an English idiom.",
 "turned the key": "wrong — a literal phrase (to unlock something), not an idiom for recovery.",
 "turned the corner": "correct — means he has passed the worst stage and is recovering.",
 "turned the wood": "wrong — not an English idiom."},
r"Turn the corner = start to recover after the worst stage.")
L(67, r"""-> "Make someone famous" takes "by" to show the cause or means: "made famous by his roles".
-> The passive "was made famous" is followed by "by" + the thing that caused the fame.""",
{"for": "wrong — we say \"famous for\" (He is famous for his roles), but \"made famous\" takes \"by\".",
 "in": "wrong — \"made famous in his roles\" does not show the cause.",
 "about": "wrong — \"famous about\" is not used.",
 "by": "correct — his romantic roles made him famous → was made famous by his romantic roles."},
r"Famous for, but made famous by.")
L(68, r"""-> "Sophisticated" means refined, cultured and experienced in worldly matters (or, for machines, complex and advanced).
-> Its closest synonym is "refined".""",
{"simple": "wrong — simple is opposite in meaning.",
 "Refined": "correct — refined means polished and cultured, the same as sophisticated.",
 "Naive": "wrong — naive (innocent, inexperienced) is an antonym.",
 "Uncultured": "wrong — uncultured is an antonym."},
r"Sophisticated = refined; naive and uncultured are antonyms.")
L(69, r"""-> "Seize" means to take hold of something suddenly and firmly.
-> Its closest synonym is "grab".""",
{"Release": "wrong — release (let go) is the opposite.",
 "Grab": "correct — grab means to take hold quickly, the same as seize.",
 "Avoid": "wrong — avoid means to keep away from.",
 "Drop": "wrong — drop means to let fall, the opposite of holding."},
r"Seize = grab; release and drop are antonyms.")
L(70, r"""-> Check each underlined word against its standard spelling.
-> "Prudence" (careful good judgement) ends in -ence, like "prudent" → "prudence".
-> The other three underlined words are spelt correctly.""",
{"stressed": "correctly spelt — stress + ed.",
 "prudance": "misspelt — the correct spelling is \"prudence\" (-ence, from prudent); this is the answer.",
 "fiscal": "correctly spelt — fiscal means related to government revenue.",
 "currency": "correctly spelt — curr + ency."},
r"Prudent → prudence (-ence), not prudance.")
L(71, r"""-> "Include" means to make something part of a group or whole.
-> Its antonym is "exclude" — to leave out or keep out.""",
{"Add": "wrong — add is close to include, not opposite.",
 "Contain": "wrong — contain is a synonym of include.",
 "Accept": "wrong — accept means to receive or agree; it is not the opposite of include.",
 "Exclude": "correct — exclude (leave out) is the exact opposite of include."},
r"In-clude ↔ ex-clude.")
L(72, r"""-> The active sentence is in the present perfect tense: "has reported".
-> Passive of present perfect: object + has/have been + past participle (V3) + by + subject.
-> "A huge profit" is singular, so "has been reported"; "this year" stays unchanged.""",
{"A huge profit had": "wrong — \"had been\" changes the tense to past perfect.",
 "A huge profit was": "wrong — \"was reported\" is simple past, and \"that year\" changes the time word.",
 "A huge profit has reported": "wrong — \"been\" is missing, so it is not passive.",
 "A huge profit has been": "correct — present perfect passive: has been reported by the company this year."},
r"Has + V3 → has been + V3.")
L(73, r"""-> The passive sentence is in the past perfect tense: "had been recovered".
-> In the active voice the doer comes first and the tense stays past perfect: subject + had + V3 + object.
-> The second clause "before the case went to trial" stays unchanged.""",
{"The police have": "wrong — \"have recovered\" is present perfect, which does not match \"went\".",
 "The police were": "wrong — \"were recovering\" is past continuous.",
 "The police had": "correct — had been recovered → had recovered; the tense is kept.",
 "The police recovered": "wrong — simple past loses the past perfect tense of the original."},
r"Had been + V3 → had + V3.")
L(74, r"""-> The verb "approve" (meaning to think something is good or right) takes the preposition "of".
-> Correct phrase: "approve of such careless behaviour".""",
{"Off": "wrong — \"approve off\" is not English.",
 "about": "wrong — \"approve about\" is not used.",
 "of": "correct — approve of = to think well of; this is the answer.",
 "with": "wrong — \"approve with\" is not idiomatic."},
r"Approve of / disapprove of.")
L(75, r"""-> The verb "criticise" takes "for" to give the reason: "criticise someone/something for doing something".
-> "Criticised to being" is wrong; it should be "criticised for being excessively verbose" (using too many words).""",
{"criticised for": "correct — criticised for + -ing gives the reason; \"verbose\" keeps the meaning.",
 "criticised of": "wrong — \"criticised of\" is not idiomatic, and \"verbal\" changes the meaning.",
 "criticised as": "wrong — \"criticised as being\" is awkward, and \"vocal\" (outspoken) changes the meaning.",
 "No improvement required": "wrong — \"criticised to being\" is an error, so improvement is needed."},
r"Criticise someone for (doing) something.")
L(76, r"""-> The fixed idiom is "no laughing matter", meaning something serious that should not be joked about.
-> "Not laughing matter" drops the needed article/form; the correct phrase is "is no laughing matter".""",
{"is no laughing matter": "correct — the standard idiom: \"The safety of passengers is no laughing matter.\"",
 "is not for laughing": "wrong — changes the fixed idiom and sounds unnatural.",
 "is not laughing material": "wrong — \"laughing material\" is not the idiom.",
 "No improvement required": "wrong — \"is not laughing matter\" is ungrammatical, so it must be improved."},
r"Serious thing = no laughing matter.")
L(77, r"""-> A person whose job is to make, cut and sew clothes is a tailor.
-> One-word substitution: maker of clothes → tailor.""",
{"cobbler": "wrong — a cobbler mends shoes.",
 "Tailor": "correct — a tailor cuts and stitches clothes for others.",
 "Barber": "wrong — a barber cuts hair.",
 "Washerman": "wrong — a washerman washes clothes; he does not make them."},
r"Clothes → tailor; shoes → cobbler; hair → barber.")
L(78, r"""-> A person who cannot be corrected or reformed is called incorrigible.
-> It comes from in- (not) + corrigible (able to be corrected).""",
{"Criminal": "wrong — a criminal is a person who commits a crime; he may still be reformed.",
 "Incorrigible": "correct — incorrigible means beyond correction or reform.",
 "Reckless": "wrong — reckless means careless about danger.",
 "Unlawful": "wrong — unlawful describes an act that is against the law, not a person beyond reform."},
r"In + corrigible = cannot be corrected.")
L(79, r"""-> "A miss is as good as a mile" means that failing by a small margin is still failing — a narrow miss counts the same as a big one.
-> It is often said to someone who just missed a target or a pass mark.""",
{"A situation": "wrong — this is the meaning of \"a close shave\" or \"a narrow escape\".",
 "Act as": "wrong — this describes being someone's agent (\"a cat's paw\"), unrelated to the idiom.",
 "A feast": "wrong — this describes an immovable feast or fixed holiday, unrelated to the idiom.",
 "Missing narrowly": "correct — a narrow miss is still a failure."},
r"Missed by an inch or a mile — still a miss.")
L(80, r"""-> Sentence 1 says the climate was once stable; sentence 6 says climate change began affecting all living beings — so the middle shows a chain of cause and effect.
-> P gives the cause (human pollution) → Q the first effect (temperature rising) → R the result of heat (ice melting) → S the wider effect (extreme weather).
-> So the order is PQRS.""",
{"PQRS": "correct — cause (P) → warming (Q) → melting (R) → extreme weather (S) → sentence 6.",
 "PRSQ": "wrong — ice cannot melt (R) before the temperature starts rising (Q).",
 "QPRS": "wrong — the temperature rise (Q) cannot come before its cause, human pollution (P).",
 "RPQS": "wrong — melting (R) cannot come first, before the cause and the warming."},
r"Cause → warming → melting → extreme weather.")
