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

CL = r"""-> The passage is about time management: planning tasks and setting goals makes people efficient, lowers stress and leaves time for enjoyable activities."""
L(61, CL + r"""
-> Blank (1) is joined to "efficient" by "and", so it must be another positive result of good time management.""",
{"patient": "wrong — patience is not what time management produces here.",
 "lazy": "wrong — lazy is negative and contradicts 'efficient'.",
 "successful": "correct — efficient and successful are two positive results; this is the answer.",
 "worried": "wrong — the passage says time management reduces stress, not causes worry."},
r"Efficient and successful — two positive results.")
L(62, CL + r"""
-> Blank (2) describes how people use their time when they plan tasks and set goals — sensibly.""",
{"wisely": "correct — planned people use their time wisely; this is the answer.",
 "sadly": "wrong — the manner of use is not about feelings.",
 "slowly": "wrong — planning makes use of time better, not slower.",
 "randomly": "wrong — random use is the opposite of planning."},
r"Plan and set goals → use time wisely.")
L(63, CL + r"""
-> Blank (3) is followed by "of tasks", so it must name something that holds tasks — a daily list.""",
{"list": "correct — 'a daily list of tasks' (a to-do list) is the classic technique; this is the answer.",
 "game": "wrong — 'a daily game of tasks' makes no sense.",
 "hour": "wrong — 'a daily hour of tasks' is not a planning technique.",
 "friend": "wrong — a friend cannot hold tasks."},
r"Daily list of tasks = to-do list.")
L(64, CL + r"""
-> Blank (4) pairs with "reducing stress": good planning also helps in achieving deadlines on time.""",
{"meeting": "correct — 'meeting deadlines' is the standard collocation; this is the answer.",
 "missing": "wrong — missing deadlines is the opposite of what time management does.",
 "making": "wrong — we 'set' deadlines; 'making deadlines' does not fit 'helps in'.",
 "drawing": "wrong — deadlines are not drawn."},
r"Collocation: meet a deadline.")
L(65, CL + r"""
-> Blank (5) describes activities done in free time along with "leisure", so it must be pleasant.""",
{"fun": "correct — 'leisure and fun activities' fits the positive ending; this is the answer.",
 "stressful": "wrong — the passage says time management reduces stress.",
 "risky": "wrong — nothing in the passage is about risk.",
 "expensive": "wrong — cost is not the point of the sentence."},
r"Leisure and fun — both pleasant.")
L(66, r"""-> Only one of the four words is spelt correctly.
-> "Taciturn" means reserved, saying very little.""",
{"Taciturn": "correct spelling — t-a-c-i-t-u-r-n; this is the answer.",
 "Trencate": "misspelt — the correct word is 'Truncate' (to cut short).",
 "Temirity": "misspelt — the correct word is 'Temerity' (rash boldness).",
 "Tireade": "misspelt — the correct word is 'Tirade' (a long angry speech)."},
r"Taciturn ✓; Truncate, Temerity, Tirade are the correct forms of the others.")
L(67, r"""-> Four words are underlined; exactly one is misspelt.
-> "Cost overruns" means costs going above the budget; "overrun" is over + run, so it has a double r.""",
{"infrastructure": "spelt correctly — basic facilities such as roads and power.",
 "stipulated": "spelt correctly — fixed or laid down in an agreement.",
 "opposition": "spelt correctly — the parties against the government.",
 "overuns": "misspelt — the correct spelling is 'overruns' (over + runs); this is the answer."},
r"over + run = overrun (double r).")
L(68, r"""-> "Accept" means to agree to take or receive something.
-> Its opposite is to say no — to refuse.""",
{"Agree": "wrong — agree is close in meaning to accept.",
 "Approve": "wrong — approve is also close to accept.",
 "Refuse": "correct — refuse is the opposite of accept; this is the answer.",
 "Welcome": "wrong — welcome is a synonym, not an antonym."},
r"Accept ↔ Refuse (also reject, decline).")
L(69, r"""-> "Stylish" means fashionable and elegant in appearance.
-> Its opposite describes something without style or charm — unattractive.""",
{"Elegant": "wrong — elegant is a synonym of stylish.",
 "Fashionable": "wrong — fashionable is also a synonym.",
 "Trendy": "wrong — trendy means in fashion, again a synonym.",
 "Unattractive": "correct — the only option with the opposite sense; this is the answer."},
r"Three synonyms + one opposite → Unattractive.")
L(70, r"""-> The active sentence "The team has developed …" is in the present perfect tense.
-> Present perfect passive: object + has/have been + past participle + by + subject → "A cutting-edge software … has been developed by the team".""",
{"A cutting-edge software for data analysis is developed": "wrong — simple present passive; the tense changes.",
 "A cutting-edge software for data analysis was developed": "wrong — simple past passive.",
 "A cutting-edge software for data analysis has been developed": "correct — present perfect passive (has been + developed); this is the answer.",
 "A cutting-edge software for data analysis had been developed": "wrong — past perfect passive."},
r"has + V3 → has been + V3.")
L(71, r"""-> "Will have harvested" is the future perfect tense.
-> Future perfect passive: will have been + past participle → "The crops will have been harvested by the farmers by next month".""",
{"The crops will have been harvested": "correct — future perfect passive, with 'by next month' kept; this is the answer.",
 "The crops are been harvested": "wrong — 'are been' is ungrammatical.",
 "The crops will be harvested": "wrong — simple future passive, and 'by' before next month is dropped.",
 "The crops will being harvested": "wrong — 'will being' is ungrammatical."},
r"will have + V3 → will have been + V3.")
L(72, r"""-> We say a person appears "on television" (also on the radio, on TV).
-> "On" is the fixed preposition with television as a medium of broadcast.""",
{"on": "correct — appearing on television; this is the answer.",
 "in": "wrong — 'in television' means working in the TV industry, not appearing on a programme.",
 "to": "wrong — 'to television' does not fit 'appearing'.",
 "with": "wrong — 'with television' makes no sense here."},
r"On TV, on the radio, on the phone.")
L(73, r"""-> The idiom is "to get one's fingers burnt" — to suffer a loss because of a risky act.
-> The sentence is in the past (the crash of 2008), so "got their fingers burnt" is right.""",
{"got their fingers burnt": "correct — the exact idiom in the past tense; this is the answer.",
 "got burning fingers": "wrong — this changes the idiom.",
 "get their fingers burnt": "wrong — present tense does not suit the 2008 crash.",
 "No improvement": "wrong — 'got burns on their fingers' is a literal, non-idiomatic phrase."},
r"Idiom: get one's fingers burnt = lose money in a risky venture.")
L(74, r"""-> "Bent on" means determined to do something; it is followed by a gerund (bent on buying).
-> So "The child is bent on buying the toy helicopter" is correct.""",
{"in": "wrong — 'bent in' is not used in this sense.",
 "for": "wrong — 'bent for' is not the fixed phrase.",
 "on": "correct — bent on = determined to; this is the answer.",
 "about": "wrong — 'bent about' is not used."},
r"Bent on doing = determined to do.")
L(75, r"""-> In direct speech, a person spoken to (my dear) is set off by commas, and "Yes" at the start is followed by a comma.
-> The adjective "latest" (most recent) and the possessive "sister's" (one sister) must stay.""",
{"Yes, my dear your sisters' late novel": "wrong — comma after 'dear' missing, 'sisters'' is plural and 'late' changes the meaning.",
 "Yes my dear, your sister's last novel": "wrong — comma after 'Yes' missing and 'last' changes the meaning.",
 "Yes, my dear, your sister's latest novel": "correct — commas on both sides of 'my dear'; this is the answer.",
 "No improvement": "wrong — the original has no commas at all."},
r"Yes, + name/term of address set off by commas.")
L(76, r"""-> "Insist" is followed by "on" + gerund, or by a that-clause — not by an object + to-infinitive.
-> Correct sentence: "She insisted on my participating in the competition" (or "insisted that I participate").""",
{"insisted": "no error — the verb itself is fine.",
 "me to participate": "error — 'insist me to' is wrong; it should be 'on my participating'; this is the answer.",
 "in the": "no error.",
 "competition": "no error."},
r"Insist on + -ing, never insist + object + to.")
L(77, r"""-> "Neither of" + plural noun takes a singular verb, because "neither" means not one of the two.
-> Correct sentence: "Neither of the solutions is correct."
""",
{"Neither": "no error.",
 "of the solutions": "no error — the plural noun is right after 'of'.",
 "are": "error — it should be 'is'; this is the answer.",
 "correct": "no error."},
r"Neither / Either / Each of + plural noun → singular verb.")
L(78, r"""-> A person who does not eat meat or fish is a vegetarian.
-> The word comes from "vegetable"; such a person lives on plant food (and often milk products).""",
{"Non Vegetarian": "wrong — a non-vegetarian eats meat or fish.",
 "Vegetarian": "correct — this is the answer.",
 "Carnivore": "wrong — a carnivore eats meat.",
 "Omnivore": "wrong — an omnivore eats both plants and meat."},
r"Vegetarian (no meat/fish); vegan (no animal products at all).")
L(79, r"""-> Sentence 1: Mr. Rao prepares his lessons; the next step is teaching them — P ("He taught his students …").
-> R (encouraging slow learners) continues the classroom teaching, Q (extra time after school) goes beyond class, and S (students respected him because he cared) sums up and leads to 6 (he felt happy seeing them succeed).
-> Order: 1-P-R-Q-S-6.""",
{"PRQS": "correct — prepare → teach → encourage → extra help → respect; this is the answer.",
 "RPSQ": "wrong — encouraging slow learners cannot come before he teaches.",
 "PQRS": "wrong — after-school help is placed before the classroom encouragement.",
 "RQSP": "wrong — P (teaching) cannot come last."},
r"Prepare → teach (P) → encourage (R) → extra help (Q) → respect (S).")
L(80, r"""-> Sentence 1 introduces Mother's Day; P ("It is celebrated every year …") uses "It" for Mother's Day and must come next.
-> Q (children give gifts), then R (families spend time together), then S (schools and communities hold programmes) move from the child to the wider community before 6.
-> Order: 1-P-Q-R-S-6.""",
{"PQRS": "correct — the pronoun 'It' links P to sentence 1, then child → family → community; this is the answer.",
 "PSQR": "wrong — the community programmes come before the children and families.",
 "QRSP": "wrong — P, which explains the day, cannot come at the end.",
 "QPRS": "wrong — Q cannot come before P, which links to sentence 1."},
r"'It' in P points back to Mother's Day in sentence 1.")
