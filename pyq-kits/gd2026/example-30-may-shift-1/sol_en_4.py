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
-> "Xanthic" (X-A-N-T-H-I-C) means yellowish or relating to a yellow colour. It is spelt correctly.
-> The other three words each have a wrong or extra letter.""",
{"Xenolithe": "wrong — the correct spelling is 'Xenolith' (a rock fragment enclosed in another rock); there is no final 'e'.",
 "Xanthic": "correct — properly spelt; this is the answer.",
 "Xenniel": "wrong — not an English word; the word meaning hospitable to guests is 'Xenial'.",
 "Xierophyte": "wrong — the correct spelling is 'Xerophyte' (a plant that grows in dry conditions); there is no 'i' after 'X'."},
r"Xanthic ✓; xenolith, xenial, xerophyte are the right forms.")
L(62, r"""
-> The correct spelling is "embezzlement" (E-M-B-E-Z-Z-L-E-M-E-N-T) — stealing money placed in one's care.
-> There is no "e" between "zz" and "l"; the word is built on the verb "embezzle".""",
{"accountability": "spelt correctly — being responsible for one's actions.",
 "falsified": "spelt correctly — changed in order to deceive.",
 "embezzelment": "misspelt — the correct form is 'embezzlement'; this is the answer.",
 "corruption": "spelt correctly — dishonest conduct by people in power."},
r"Embezzle + ment = embezzlement (no 'e' after zz).")
L(63, r"""
-> "Consider" means to think carefully about something before deciding.
-> Its opposite is to refuse to think about it at all — to "dismiss" it.""",
{"Dismiss": "correct — to put something aside as not worth thinking about; this is the answer.",
 "Contemplate": "wrong — a synonym: to think deeply about.",
 "Reflect": "wrong — a synonym: to think carefully.",
 "Ponder": "wrong — a synonym: to think over."},
r"Consider / ponder / reflect / contemplate ↔ dismiss.")
L(64, r"""
-> The active sentence is in the future perfect tense: "will have completed".
-> Future perfect passive = object + will have been + past participle (+ by agent): "will have been completed by them".""",
{"The construction of the new bridge is completed": "wrong — present tense; the time 'by the end of this year' needs the future perfect.",
 "The construction of the new bridge will be completed": "wrong — simple future passive; 'have been' is missing.",
 "The construction of the new bridge will have completed": "wrong — 'been' is missing, so the sentence is not passive.",
 "The construction of the new bridge will have been completed": "correct — will have been + completed; this is the answer."},
r"Will have + V3 → will have been + V3.")
L(65, r"""
-> The active verb "missed" is in the simple past, so the passive uses "was + past participle": "The deer was missed by the hunter".
-> The phrase "despite aiming carefully" stays as it is at the end.""",
{"The deer was aimed carefully": "wrong — changes the meaning; the hunter aimed at the deer, the deer was not 'aimed'.",
 "The deer was missed by the hunter despite": "correct — simple past passive with the phrase kept; this is the answer.",
 "The deer is missed": "wrong — present tense instead of past.",
 "The deer will be missed": "wrong — future tense instead of past."},
r"Missed (past) → was missed.")
L(66, r"""
-> "Shy of" means short of or just before (a number, time or event).
-> "Just a few days shy of his marriage anniversary" = a few days before it.""",
{"for": "wrong — 'shy for' is not used.",
 "of": "correct — 'shy of' = short of; this is the answer.",
 "by": "wrong — 'shy by' is not used for 'short of'.",
 "to": "wrong — 'shy to' is not the expression."},
r"A few days shy OF = a few days short of.")
L(67, r"""
-> The members resigned together, as a group — the adverb for this is "collectively".
-> "Cooperatively" means by working together on a task, which does not suit an act of resigning in protest.""",
{"collectively resigned": "correct — resigned together as a group; this is the answer.",
 "communally resigned": "wrong — 'communally' means relating to a community or religious group.",
 "cohesively resigned": "wrong — 'cohesively' means sticking together as a united whole; it is not used for a joint action like resigning.",
 "No improvement required": "wrong — 'cooperatively' is the wrong adverb here."},
r"Acting together as a group → collectively.")
L(68, r"""
-> "At length" is a fixed phrase meaning in great detail or for a long time.
-> "Talk at length about something" = talk about it in detail.""",
{"for": "wrong — 'talk for length' is not an expression.",
 "about": "wrong — 'about' already follows 'length'; 'about length about' is wrong.",
 "at": "correct — 'at length' = in detail; this is the answer.",
 "in": "wrong — 'in length' refers to measurement (10 m in length), not to speaking in detail."},
r"Speak / talk AT length = in detail.")
L(69, r"""
-> The pattern is "so + adjective + that + result": "so intricate and captivating that it was impossible …".
-> Without "that", two clauses are joined only by a comma, which is an error.""",
{"that it was impossible": "correct — completes the 'so … that' pattern; this is the answer.",
 "so it was impossible": "wrong — 'so … so' is not the pattern; 'that' is needed.",
 "as to not be possible": "wrong — 'so … as to' is followed by a verb (so foolish as to believe) and this phrase leaves no subject; it is clumsy.",
 "No improvement required": "wrong — the comma alone cannot join the result clause."},
r"So + adjective + THAT + result.")
L(70, r"""
-> A satirist is a person who uses sharp sarcasm, irony and biting wit to ridicule the faults of people or society.
-> The blank needs a noun for a person ("is a …"), so adjectives cannot fit.""",
{"Satirist": "correct — a writer or speaker who ridicules faults with biting wit; this is the answer.",
 "Ironist": "wrong — a person who uses irony (saying the opposite of what is meant); the word does not stress sharp, biting ridicule.",
 "Vitriolic": "wrong — an adjective (full of bitter criticism), not a person.",
 "Scathing": "wrong — an adjective (severely critical), not a person."},
r"Person who mocks with biting wit → satirist (vitriolic and scathing are adjectives).")
L(71, r"""
-> "Auspicious" means showing signs of future success; lucky.
-> Its opposite is "ominous" — giving the feeling that something bad will happen.""",
{"Favourable": "wrong — a synonym: promising good results.",
 "Promising": "wrong — a synonym: showing signs of future success.",
 "Ominous": "correct — threatening, a sign of bad luck; this is the answer.",
 "Hopeful": "wrong — close in meaning to auspicious."},
r"Auspicious (good sign) ↔ ominous (bad sign).")
L(72, r"""
-> In "with a view to", the word "to" is a preposition, so it is followed by a gerund (-ing form), not the base verb.
-> Correct sentence: I went to my school with a view to meeting the principal.""",
{"I went to my school": "no error.",
 "with a view to": "no error — the phrase itself is correct.",
 "meet": "error — it should be 'meeting'; this is the answer.",
 "the principal.": "no error."},
r"With a view to / looking forward to / used to (habit) + -ING.")
L(73, r"""
-> This is a third conditional (an unreal past): If + had + past participle, … would have + past participle.
-> Correct sentence: If you had told me earlier, I would have helped you.""",
{"If you had told": "no error — correct past perfect in the if-clause.",
 "me earlier,": "no error.",
 "I will have": "error — it should be 'I would have'; this is the answer.",
 "helped you": "no error."},
r"If + had V3 → would have V3 (never 'will have').")
L(74, r"""
-> The sentence says that memorization instead of analysis "often limit[s] creativity and ____".
-> The blank needs a quality close to creativity that analysis encourages — curiosity, the wish to question and find out.""",
{"discipline": "wrong — memorization does not limit discipline; it does not pair with creativity.",
 "curiosity": "correct — creativity and curiosity go together and both suffer from rote learning; this is the answer.",
 "confidence": "wrong — not the point of the passage, which is about questioning and analysing.",
 "obedience": "wrong — memorization tends to encourage obedience, not limit it."},
r"Rote learning limits creativity and curiosity.")
L(75, r"""
-> "Employers value this skill because it leads to innovation and ____".
-> The blank needs a good result for a workplace, paired with innovation — productivity.""",
{"productivity": "correct — innovation and productivity are what employers want; this is the answer.",
 "rebellion": "wrong — employers do not value rebellion.",
 "confusion": "wrong — a negative result.",
 "delay": "wrong — a negative result."},
r"Employers value innovation and productivity.")
L(76, r"""
-> "They become more responsible voters and informed ____" — the people described are members of a democracy.
-> "Informed citizens" is the natural pair with "responsible voters".""",
{"citizens": "correct — voters and informed citizens; this is the answer.",
 "inventors": "wrong — the sentence is about public life, not invention.",
 "artists": "wrong — does not fit with 'voters'.",
 "teachers": "wrong — does not fit with 'voters'."},
r"Responsible voters + informed citizens.")
L(77, r"""
-> "A society guided by logic and fairness can resist misinformation and build ____".
-> The blank needs something good that a fair, logical society builds — stability.""",
{"stability": "correct — a steady, secure society; this is the answer.",
 "revenge": "wrong — a negative idea.",
 "ignorance": "wrong — the opposite of what critical thinking builds.",
 "wealth": "wrong — the passage is not about money."},
r"Logic and fairness → stability.")
L(78, r"""
-> "Fostering critical thinking is … a foundation of (5) ____ democracy" — the blank needs a positive adjective for a strong democracy.
-> "Vibrant democracy" (lively, active and healthy) is the usual phrase.""",
{"vibrant": "correct — a lively, healthy democracy; this is the answer.",
 "theoretical": "wrong — the passage speaks of real citizens and voters, not theory.",
 "fragile": "wrong — critical thinking makes democracy strong, not weak.",
 "uncertain": "wrong — a negative idea that does not fit 'foundation'."},
r"Critical thinking → a vibrant democracy.")
L(79, r"""
-> Sentence 1 says the farmer works hard every day. P starts his day — he wakes up early and goes to the field.
-> S says what he does there (ploughs, sows, waters); Q adds that he works through sun and rain; R gives the result after many months — a good harvest, leading to sentence 6. Order — P S Q R.""",
{"PSRQ": "wrong — the harvest (R) cannot come before the hard work in sun and rain (Q).",
 "QPSR": "wrong — he must go to the field (P) before working under the sun (Q).",
 "PSQR": "correct — morning, field work, hardships, harvest; this is the answer.",
 "PRQS": "wrong — the harvest (R) cannot come before ploughing and sowing (S)."},
r"Daily routine → work → hardship → result (harvest).")
L(80, r"""
-> The steps of making a table follow a natural order: measure (P), cut the parts (S), smooth the edges (Q, "Then"), join the legs (R, "Next").
-> Sentence 6 ("Finally, he polished the surface") ends the process. Order — P S Q R.""",
{"PRSQ": "wrong — he cannot join the legs (R) before cutting the parts (S).",
 "PSQR": "correct — measure, cut, then smooth, next join, finally polish; this is the answer.",
 "PQRS": "wrong — he cannot smooth the edges (Q) before cutting the parts (S).",
 "SPRQ": "wrong — the wood must be measured (P) before it is cut (S)."},
r"Measure → cut → then smooth → next join → finally polish.")
