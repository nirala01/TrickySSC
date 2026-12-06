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
-> The sentence says "the ability to work well in a team is considered a valuable ____".
-> An ability that a person has learnt and can use at work is a "skill"; "a valuable skill" is the natural phrase.""",
{"weakness": "wrong — a weakness cannot be 'valuable'; it contradicts the sentence.",
 "hobby": "wrong — a hobby is a leisure activity, not an ability valued at work.",
 "habit": "wrong — an ability is not a habit (a regular practice).",
 "skill": "correct — teamwork is a valuable workplace skill; this is the answer."},
r"Ability valued at work → skill.")
L(62, r"""
-> The sentence lists what effective teamwork lets members do with "ideas".
-> In a team, members "share ideas" — tell them to one another — so that work gets done well.""",
{"share": "correct — teamwork lets members share ideas; this is the answer.",
 "protect": "wrong — members do not need to protect ideas from each other in a team.",
 "change": "wrong — 'change ideas' does not describe collaboration.",
 "hide": "wrong — hiding ideas is the opposite of teamwork."},
r"Teamwork → share ideas.")
L(63, r"""
-> Good communication and respect are needed "to build ____ among team members".
-> "Build trust" is the standard collocation; trust grows when people talk openly and respect each other.""",
{"distance": "wrong — communication and respect reduce distance, they do not build it.",
 "trust": "correct — communication and respect build trust; this is the answer.",
 "silence": "wrong — communication is the opposite of silence.",
 "control": "wrong — control is not built among equal team members by respect."},
r"Build trust (not distance).")
L(64, r"""
-> Leaders should "encourage cooperation and ensure that everyone feels ____".
-> In a cooperative team, every member should feel included and part of the work, i.e. "involved".""",
{"lonely": "wrong — leaders try to prevent members from feeling lonely.",
 "tired": "wrong — tiredness is not a goal of good leadership.",
 "involved": "correct — everyone should feel included and involved; this is the answer.",
 "clever": "wrong — feeling clever is not linked to cooperation."},
r"Cooperation → everyone feels involved.")
L(65, r"""
-> When members trust and listen to each other, productivity and job satisfaction "usually ____".
-> The result of trust is positive, so the verb must mean "get better" — "improve".""",
{"drop": "wrong — a fall in productivity is a negative result.",
 "improve": "correct — trust and listening make productivity improve; this is the answer.",
 "suffer": "wrong — 'suffer' is negative; it contradicts the sentence.",
 "delay": "wrong — productivity does not 'delay'."},
r"Trust and listening → things improve.")
L(66, r"""
-> "Ask for the moon" means to ask for something that is very difficult or impossible to get.
-> Asking for five Rolls-Royce cars as a birthday gift is an unreasonable demand.""",
{"asking for the sky": "wrong — not the standard idiom.",
 "asking for the earth": "wrong — not an English idiom.",
 "asking for the moon": "correct — demanding something unreasonable or impossible; this is the answer.",
 "asking for the mountain": "wrong — not an English idiom."},
r"Ask for the moon = demand the impossible.")
L(67, r"""
-> "Clever" means quick to understand and learn; having a sharp mind.
-> "Intelligent" has the same meaning.""",
{"Foolish": "wrong — foolish is the opposite of clever.",
 "Intelligent": "correct — intelligent = clever; this is the answer.",
 "Naive": "wrong — naive means innocent and lacking experience.",
 "Clumsy": "wrong — clumsy means awkward in movement."},
r"Clever ≈ intelligent, smart, bright.")
L(68, r"""
-> "Expand" means to make or become larger.
-> Its opposite is "reduce" — to make smaller.""",
{"Increase": "wrong — increase is a synonym of expand.",
 "Enlarge": "wrong — enlarge is a synonym of expand.",
 "Reduce": "correct — reduce = make smaller, the opposite of expand; this is the answer.",
 "Stretch": "wrong — stretch means to make longer or wider, close to expand."},
r"Expand ↔ reduce (contract).")
L(69, r"""
-> "Sorting" means putting things into groups or order.
-> The opposite is "mixing" — putting things together without any order.""",
{"Arranging": "wrong — arranging is close in meaning to sorting.",
 "Organizing": "wrong — organizing is a synonym of sorting.",
 "Mixing": "correct — mixing is the opposite of sorting; this is the answer.",
 "Classifying": "wrong — classifying means sorting into classes."},
r"Sort ↔ mix (jumble).")
L(70, r"""
-> The sentence is a future perfect question: "Will you have finished her portrait …?"
-> Passive of future perfect: will + object + have been + past participle + by + subject.
-> The time clause "before she leaves" stays in the present tense.""",
{"Has her portrait been": "wrong — present perfect and 'left' change the tense.",
 "Will her portrait have been": "correct — will + have been + finished, with 'before she leaves' unchanged; this is the answer.",
 "Is the portrait to be": "wrong — changes the meaning and drops 'her'.",
 "Will the portrait have finished": "wrong — 'have finished' is active, and 'left' changes the tense."},
r"Will have + V3 → will have been + V3.")
L(71, r"""
-> The sentence is a simple past passive question: "Was the emergency meeting called by the chairman …?"
-> In the active voice a simple past question uses "Did + subject + base verb": "Did the chairman call …?"
-> The phrase "after the incident" stays as it is.""",
{"Did the chairman call": "correct — simple past active question; this is the answer.",
 "Has the chairman called": "wrong — present perfect, a change of tense.",
 "Does the chairman call": "wrong — simple present, a change of tense.",
 "Was the chairman calling": "wrong — past continuous, a change of tense."},
r"Was + V3 (passive) → Did + V1 (active).")
L(72, r"""
-> The verb "remind" takes the preposition "of" when we mean "make someone remember someone or something".
-> "This village reminds me of my childhood" = the village makes me remember my childhood.""",
{"about": "wrong — 'remind about' is used for a task to be done (remind me about the meeting), not for a memory brought back.",
 "with": "wrong — 'remind with' is not used.",
 "of": "correct — remind someone of something; this is the answer.",
 "for": "wrong — 'remind for' is not idiomatic."},
r"Remind someone OF something.")
L(73, r"""
-> The fixed phrase is "in letter and spirit" — following both the exact words and the real purpose of a rule.
-> Repeating "in" before "spirit" is wordy; the standard form uses one "in" for both nouns.""",
{"in letter as well as spirit": "wrong — breaks the fixed phrase.",
 "in letter and spirit": "correct — the standard idiom; this is the answer.",
 "in letters and in spirits": "wrong — the nouns are not made plural in this phrase.",
 "No improvement required": "wrong — the underlined part needs the standard form."},
r"Implement a rule 'in letter and spirit'.")
L(74, r"""
-> "Inundate" means to flood or overwhelm.
-> It is used with "with": to be inundated with letters, requests or people.""",
{"with": "correct — inundated with = flooded with; this is the answer.",
 "of": "wrong — 'inundated of' is not used.",
 "about": "wrong — 'inundated about' is not used.",
 "over": "wrong — 'inundated over' is not used."},
r"Inundated / flooded / swamped WITH.")
L(75, r"""
-> "Which" refers to "their original plans", a plural noun, so the verb must be "were", not "was".
-> The pronoun for "plans" must also be plural: "their potential long-term consequences", not "its".""",
{"which was formed without taking their": "wrong — the verb 'was' is still singular.",
 "which were formed without taking their": "correct — plural verb and plural pronoun for 'plans'; this is the answer.",
 "which were formed without taking its": "wrong — 'its' is still singular.",
 "No improvement required": "wrong — both 'was' and 'its' disagree with 'plans'."},
r"Plans → which WERE … THEIR.")
L(76, r"""
-> A person who cannot hear is called "deaf".
-> The other words describe other conditions.""",
{"Blind": "wrong — a blind person cannot see.",
 "Deaf": "correct — unable to hear; this is the answer.",
 "Dumb": "wrong — an old word for a person unable to speak.",
 "Mute": "wrong — a mute person cannot speak."},
r"Cannot see = blind; cannot hear = deaf; cannot speak = mute.")
L(77, r"""
-> A person who fits and repairs water pipes, taps and bathroom fittings is a "plumber".
-> The other words name other trades.""",
{"Electrician": "wrong — an electrician works with electrical wiring.",
 "Plumber": "correct — repairs taps and pipes; this is the answer.",
 "Mason": "wrong — a mason builds with stone or bricks.",
 "Carpenter": "wrong — a carpenter works with wood."},
r"Pipes and taps → plumber.")
L(78, r"""
-> "Sit tight" means to wait patiently and not take any action until something happens.
-> Example: "Sit tight — the doctor will see you soon." """,
{"To ignore someone": "wrong — not the meaning of the idiom.",
 "To forgive someone": "wrong — not related to the idiom.",
 "To waste time": "wrong — the idiom means waiting, not wasting time.",
 "To wait patiently": "correct — stay where you are and wait; this is the answer."},
r"Sit tight = wait patiently.")
L(79, r"""
-> Sentence 1: choose fresh flowers. Sentence 6: finally sprinkle water on the bouquet.
-> First the flowers are prepared: remove leaves and cut the stems (P), then arranged in the hand (S).
-> The arranged stems are then tied (Q), and finally decorated with leaves or paper (R).
-> So the order is P, S, Q, R.""",
{"PSQR": "correct — prepare, arrange, tie, decorate; this is the answer.",
 "PRQS": "wrong — decoration (R) cannot come before arranging (S) and tying (Q).",
 "PSRQ": "wrong — the stems must be tied (Q) before the bouquet is decorated (R).",
 "QPSR": "wrong — the stems cannot be tied (Q) before they are cut and arranged."},
r"Cut → arrange → tie → decorate → sprinkle.")
L(80, r"""
-> Sentence 1 defines biodiversity; sentence 6 says protecting nature saves it.
-> P (it includes plants, animals and microorganisms) explains the definition, and Q (forests are rich in it) gives an example.
-> R (each species has an important role) shows why it matters, and S (human activities are reducing it) states the threat that leads to sentence 6.
-> So the order is P, Q, R, S.""",
{"PQRS": "correct — definition, example, importance, threat; this is the answer.",
 "RSPQ": "wrong — 'it includes' (P) must come right after the definition.",
 "PQSR": "wrong — the threat (S) should lead into protection in sentence 6.",
 "QPSR": "wrong — 'It includes' (P) must follow sentence 1 directly."},
r"Define → example → importance → threat → protect.")
