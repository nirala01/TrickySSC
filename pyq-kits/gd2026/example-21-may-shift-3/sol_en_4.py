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


L(61, r"""-> “More power to your elbow” is an informal British expression used to wish someone success or to encourage them in what they are doing.
-> It is said when you approve of someone's effort: "You're starting your own business? More power to your elbow!"
-> It has nothing to do with drinking or pushing; the elbow here simply stands for the effort of working.""",
{"To drink alcohol": "wrong — this is the meaning of “bend the elbow” / “lift the elbow”.",
 "To interact or mingle": "wrong — this is “rub elbows (shoulders) with”.",
 "May you find success": "correct — it is a wish for success and encouragement.",
 "To force one's way": "wrong — this describes “elbow one's way through” a crowd."},
r"More power to your elbow = best of luck, keep going!")
L(62, r"""-> “Sequence” means a set of things that follow one another in a particular order.
-> Its closest synonym is “series” — a number of similar things coming one after another.
-> Example: "a sequence of events" = "a series of events".""",
{"Disorder": "wrong — this is the opposite: lack of order.",
 "Choice": "wrong — it means selecting between options.",
 "series": "correct — things arranged one after another, same as a sequence.",
 "Mixture": "wrong — things mixed together without any order."},
r"Sequence = series = order one after another.")
L(63, r"""-> The misspelt word is “soliloqey”; the correct spelling is “soliloquy” (a speech in which a character speaks his thoughts aloud, alone on stage).
-> Note the “-quy” ending, as in “colloquy”: q is always followed by u.
-> The other three words are spelt correctly.""",
{"Sagacious": "spelt correctly — wise, showing good judgement.",
 "scrupulous": "spelt correctly — very careful to do what is honest and right.",
 "sedentary": "spelt correctly — involving much sitting and little exercise.",
 "soliloqey": "misspelt — the correct form is “soliloquy”, so this is the answer."},
r"Q is always followed by U: soliloQUy.")
L(64, r"""-> “Ordinary” means normal, common, with nothing special about it.
-> Its antonym is “extraordinary” — very unusual or remarkable.
-> Note how the prefix “extra-” (beyond) turns “ordinary” into its opposite.""",
{"common": "wrong — a synonym of ordinary.",
 "Usual": "wrong — a synonym of ordinary.",
 "Normal": "wrong — a synonym of ordinary.",
 "Extraordinary": "correct — beyond the ordinary, the exact opposite."},
r"Extra + ordinary = beyond ordinary → antonym.")
L(65, r"""-> “Friendly” means kind and pleasant, behaving like a friend.
-> Its antonym is “hostile” — unfriendly and aggressive, showing opposition.
-> The other options are all words of the same, friendly meaning.""",
{"Amiable": "wrong — pleasant and friendly, a synonym.",
 "Affable": "wrong — easy to talk to and friendly, a synonym.",
 "Kind": "wrong — gentle and caring, close to friendly.",
 "Hostile": "correct — unfriendly and aggressive, the opposite of friendly."},
r"Friendly ↔ hostile.")
L(66, r"""-> The verb “lead” takes the preposition “to” when it means “go towards / result in”.
-> “All religions lead to one truth” = all religions take you to the same truth.
-> Other examples: "This road leads to the station", "Hard work leads to success".""",
{"by": "wrong — “lead by” is used for leading by example or by a margin.",
 "for": "wrong — “lead for” is not used in this sense.",
 "to": "correct — “lead to” means to go towards or result in.",
 "in": "wrong — “lead in” means to be ahead in a contest."},
r"Lead TO a place / a result.")
L(67, r"""-> “Zenith” means the time at which someone or something is most powerful or successful — the highest point.
-> Example: "At the zenith of his career, he ruled the film industry."
-> Its opposite is “nadir”, the lowest point.""",
{"Nadir": "wrong — the lowest point, the opposite of the required meaning.",
 "zenith": "correct — the peak of power or success.",
 "Pablum": "wrong — bland, simplistic writing or ideas.",
 "Hubris": "wrong — excessive pride or self-confidence."},
r"Zenith = top; nadir = bottom.")
L(68, r"""-> The sentence is in the future perfect tense and is a question: “Will + subject + have + V3”.
-> Passive of a future perfect question: Will + object + have been + V3 + by + subject?
-> So: "Will the plans have been finalised by them by the end of this week?" """,
{"The plans will be finalised by them": "wrong — simple future, and a statement instead of a question.",
 "Will the plans be finalised": "wrong — simple future passive; the perfect “have been” is missing.",
 "They will have finalised the plans": "wrong — still in the active voice.",
 "Will the plans have been finalised": "correct — future perfect passive question."},
r"Will have + V3 → will have been + V3.")
L(69, r"""-> The sentence is in the simple present tense and is a question with “Does”.
-> Passive: Is/Are + object + V3 + by + subject? The object “the flags” is plural, so “Are” is needed.
-> So: "Are the flags waved by the guard at every passing train?" """,
{"Is the flags waved": "wrong — “Is” does not agree with the plural “flags”.",
 "Did the flags waved": "wrong — past tense, and “did” cannot form a passive with V3.",
 "Are the flags waved": "correct — plural “Are” + V3 “waved”, simple present passive.",
 "Do the flags waved": "wrong — “do” cannot form a passive with V3."},
r"Does + V1 → is/are + V3 (match the new subject).")
L(70, r"""-> The passive sentence “was delivered” is in the simple past tense.
-> Active: subject (the courier) + V2 (delivered) + object (a secret message).
-> The time word “yesterday” also confirms the simple past.""",
{"The courier delivers": "wrong — present tense does not match “yesterday”.",
 "The courier was delivering": "wrong — past continuous; the passive would be “was being delivered”.",
 "The courier delivered": "correct — simple past active.",
 "The courier had delivered": "wrong — past perfect; the passive would be “had been delivered”."},
r"Was + V3 → V2 in the active.")
L(71, r"""-> Adjectives that judge a person's behaviour (kind, good, silly, odd, wise, foolish) take “of” before the person: "It was kind of you to help."
-> So: "It was very odd of the man to give advice to his master."
-> “For” is used when something is odd or difficult FOR someone to experience, not when we judge their action.""",
{"of": "correct — “odd of someone to do something” judges that person's action.",
 "about": "wrong — “odd about” refers to a feature of something (“something odd about him”).",
 "in": "wrong — not used with this construction.",
 "for": "wrong — judging a person's conduct needs “of”, not “for”."},
r"It was kind / silly / odd OF him to …")
L(72, r"""-> The idiom is “call a spade a spade”: to speak plainly and honestly, without softening the truth.
-> The fixed form needs the article “a” before both nouns.
-> “Must” also fits the activist's strong demand ("insisted that … must call a spade a spade").""",
{"the people need to call spades": "wrong — breaks the fixed idiom (plural “spades”, article missing).",
 "the people must call a spade a spade": "correct — complete idiom with the article “a”.",
 "the people have to call spades a spade": "wrong — “spades” in plural breaks the idiom.",
 "No improvement required": "wrong — the original lacks “a” and repeats “spade” wrongly."},
r"Fixed idiom: call A spade A spade.")
L(73, r"""-> S1: Lawson sees old Brevald in the bar. D follows: because he was Ethel's father, Lawson went in and offered him a drink.
-> B: they chatted, and the Norwegian studied him slyly. A: “His manner was not agreeable.” C then explains that manner: “It was sycophantic …”.
-> S2 continues with what Lawson remembered about the old man's past. Order: D B A C.""",
{"BDAC": "wrong — they cannot chat (B) before Lawson invites him (D).",
 "DBAC": "correct — invitation → chat → manner → explanation of the manner.",
 "CBAD": "wrong — “It” in C has nothing to refer to at the start.",
 "DACB": "wrong — A and C describe his manner only after the chat in B."},
r"“It was sycophantic” (C) must follow “His manner” (A).")
L(74, r"""-> S1 introduces “the boy … his only son”. B gives his name (Nicholas, Nicky), then D his age (eighteen).
-> A brings in the two daughters and says the father's greater affection went to his son.
-> C follows: kind to his daughters, but he doted on Nicky — leading to S2 “Nothing was too good for him”. Order: B D A C.""",
{"DACB": "wrong — “He was eighteen” before the boy is named breaks the flow.",
 "BDAC": "correct — name → age → daughters and affection → doting on Nicky.",
 "CBDA": "wrong — C mentions Nicky before he has been named.",
 "BDCA": "wrong — C (“his daughters”) needs A to introduce the daughters first."},
r"Name (B) → age (D) → daughters (A) → doted on Nicky (C).")
L(75, r"""-> The correct idiom is “for all intents and purposes”, meaning “in effect, in practice”.
-> The sentence: the project is complete in practice, though a few touches remain.
-> “Intends”, “intensive” and “intense” are common mishearings of “intents”.""",
{"for all intensive purposes": "wrong — a common error (eggcorn) for the idiom.",
 "for all intense and purposes": "wrong — “intense” is an adjective and does not fit.",
 "for all intents and purposes": "correct — the standard idiom.",
 "No improvement required": "wrong — “intends” is a verb; the idiom needs the noun “intents”."},
r"Intents (nouns) and purposes.")
L(76, r"""-> The first sentence says the Himalayas are fragile because of geological instability, increasing anthropogenic (human) pressures and climate change.
-> The question asks which option sums up these difficulties.""",
{"Geological instability": "correct — the three factors named in the passage.",
 "Soil fertility": "wrong — none of these is mentioned as a difficulty.",
 "High rainfall": "wrong — not mentioned; biodiversity is what is threatened, not a threat.",
 "Tourism growth": "wrong — not mentioned in the passage."},
r"Read the first sentence: geology, humans, climate.")
L(77, r"""-> The passage says protecting isolated locations is not enough to conserve indigenous species.
-> It then explains that species can migrate and adjust to rising temperatures only if protected areas are connected — so isolated reserves block this movement.""",
{"They disregard": "wrong — the passage says nothing about ignoring the role of species.",
 "They hinder species": "correct — isolated areas stop species from migrating and adapting to warming.",
 "They eliminate": "wrong — the passage calls for more government action, not less.",
 "They decrease": "wrong — not stated in the passage."},
r"Isolation blocks migration → connectivity is needed.")
L(78, r"""-> The passage recommends that protected areas be connected at the landscape level so that species can move and adapt.
-> It also calls for broader conservation activities to build resilience.""",
{"Limiting conservation": "wrong — the passage wants governments, communities and stakeholders together.",
 "Establishing isolated reserves": "wrong — this is exactly what the passage says is not enough.",
 "Creating landscape-level linkages": "correct — connecting protected areas at the landscape level.",
 "Reducing government": "wrong — the passage asks for government action."},
r"Landscape-level connectivity = the recommended approach.")
L(79, r"""-> The last sentence says immediate, coordinated action from governments, communities and stakeholders is essential to secure the region's future.
-> So the steps must be quick (“immediate”) and joint (“coordinated”), involving several groups, not one.""",
{"Relying solely on technology": "wrong — technology is not mentioned.",
 "Outright forbidding": "wrong — the passage does not ask to ban human activity.",
 "Cutting back": "wrong — the passage asks for more conservation, not less.",
 "Quick, well-coordinated": "correct — “immediate, coordinated action” by several stakeholders."},
r"Last line: immediate + coordinated + all stakeholders.")
L(80, r"""-> The strategy aims to conserve the region's unique biodiversity and the ecosystems on which millions of people downstream depend.
-> Its goal is to make the Himalayas and their biodiversity more resilient and secure their future.""",
{"Prioritize tourism": "wrong — tourism is not mentioned; care for the environment is the aim.",
 "Reduce species numbers": "wrong — the opposite of conservation.",
 "Protect the Himalayan region": "correct — protecting the region and its vital ecosystem is the goal.",
 "Maintain biodiversity hotspots without": "wrong — the passage insists on ecological links."},
r"Goal = protect the Himalayas and their ecosystem.")
