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


L(61, r"""-> "Under close scrutiny" means being watched or examined very carefully, usually to find faults.
-> "Scrutiny" itself means a close and critical examination.
-> Example: "The new policy came under close scrutiny from the media." """,
{"Being watched or examined closely": "correct — this is exactly what the idiom means.",
 "Not being watched": "wrong — it is the opposite of the idiom.",
 "Go unnoticed": "wrong — under scrutiny, nothing goes unnoticed.",
 "Being taught carefully": "wrong — scrutiny is about examining, not teaching."},
r"Scrutiny = close examination → being watched closely.")
L(62, r"""-> "Rapid" means happening or moving very fast.
-> Its closest synonym is "quick".
-> Example: "The patient made a rapid / quick recovery." """,
{"slow": "wrong — slow is the opposite of rapid.",
 "late": "wrong — late means after the expected time, not fast.",
 "Weak": "wrong — weak is about strength, not speed.",
 "quick": "correct — quick means fast, the same as rapid."},
r"Rapid = quick (fast).")
L(63, r"""-> The correct spelling is "rigorous" (very strict and thorough).
-> The noun is "rigour" in British English, but the adjective drops the "u": rigour → rigorous (like humour → humorous, vigour → vigorous).
-> The other three words are spelt correctly.""",
{"Rhapsodic": "correctly spelt — full of great enthusiasm.",
 "Rapacious": "correctly spelt — very greedy.",
 "Resourceful": "correctly spelt — good at finding ways to solve problems.",
 "Rigourous": "misspelt — the correct form is “rigorous”, so this is the answer."},
r"vigour → vigorous, humour → humorous, rigour → rigorous (no u).")
L(64, r"""-> "Permit" (verb) means to allow something.
-> Its antonym is "forbid", which means to refuse to allow.
-> Example: "The rules permit / forbid photography inside the museum." """,
{"Allow": "wrong — allow is a synonym of permit.",
 "Authorize": "wrong — authorize means to give official permission, a synonym.",
 "Forbid": "correct — forbid means not to allow, the opposite of permit.",
 "Approve": "wrong — approve also means to agree to or allow."},
r"Permit ↔ forbid.")
L(65, r"""-> "Nervous" means worried, anxious or easily frightened.
-> Its antonym is "calm" — peaceful and free from worry.
-> Example: "She was nervous before the interview but calm during it." """,
{"Anxious": "wrong — anxious is a synonym of nervous.",
 "Calm": "correct — calm is the opposite of nervous.",
 "Uneasy": "wrong — uneasy also means worried, a synonym.",
 "Tense": "wrong — tense means nervous and unable to relax."},
r"Nervous ↔ calm.")
L(66, r"""-> A thing that comes before another thing of the same kind and leads to it is a "precursor".
-> It comes from Latin "praecurrere", to run before.
-> Example: "The abacus was a precursor of the modern calculator." """,
{"Adage": "wrong — an adage is an old saying or proverb.",
 "Umbrage": "wrong — umbrage means offence or annoyance.",
 "Precursor": "correct — a forerunner of something of the same kind.",
 "Proximity": "wrong — proximity means nearness in place or time."},
r"Pre (before) + cursor (runner) = precursor.")
L(67, r"""-> With the perfect continuous tense ("had been waiting"), "for" is used with a length of time and "since" with a point of time.
-> "Two hours" is a period of time, so the correct preposition is "for".
-> Correct sentence: "Rishita said that she had been waiting at the gate for two hours." """,
{"since": "wrong — since needs a point of time (since 10 o'clock), not a period.",
 "by": "wrong — by shows a deadline (by 5 pm), not a duration.",
 "from": "wrong — from needs a starting point and usually “to/till”.",
 "for": "correct — for + a period of time (for two hours)."},
r"For + period (two hours); since + point (since morning).")
L(68, r"""-> The active sentence is in the simple future: will + V1 (will fire).
-> In the passive, simple future becomes will be + V3: "will be fired".
-> The object "the underperforming employees" becomes the subject, and the subject "the manager" goes after "by".""",
{"The underperforming employees must": "wrong — “must” changes the meaning to an obligation.",
 "The underperforming employees will fire": "wrong — this changes the meaning; the employees become the doers.",
 "The underperforming employees will be": "correct — will be + fired keeps the future tense.",
 "The underperforming employees are": "wrong — “are fired” is simple present, not future."},
r"Will + V1 → will be + V3.")
L(69, r"""-> The active sentence is in the simple past: "discovered".
-> In the passive, simple past becomes was/were + V3; the subject "a hidden cave" is singular, so "was discovered".
-> "A hidden cave was discovered by the explorer behind the waterfall" keeps the tense and the meaning.""",
{"A hidden cave behind the waterfall were": "wrong — “were” does not agree with the singular “cave”.",
 "A hidden cave is": "wrong — “is discovered” is present tense.",
 "A hidden cave behind the waterfall has": "wrong — “has been discovered” is present perfect.",
 "A hidden cave was": "correct — was + discovered, simple past passive."},
r"Simple past → was/were + V3; singular cave → was.")
L(70, r"""-> The passive sentence "The books are read by the students every evening" is in the simple present.
-> In the active voice, the doer "the students" becomes the subject and the verb stays in the simple present: "read".
-> "Every evening" shows a habit, which also needs the simple present.""",
{"The students read": "correct — simple present, same meaning and tense.",
 "The students have read": "wrong — present perfect changes the tense.",
 "The students are reading": "wrong — present continuous changes the tense.",
 "The students will read": "wrong — simple future changes the tense."},
r"Are + V3 (passive) → V1 (active), simple present.")
L(71, r"""-> The main verb "clarified" is in the past tense, so the reported clause should also move into the past: "were disbursed".
-> "Judiciously" (an adverb) correctly describes how the funds were disbursed.
-> Correct sentence: "The minister clarified that the funds allocated for the scheme were disbursed judiciously and not misused as it has been alleged." """,
{"were disbursed judiciously": "correct — past tense to match “clarified”, with the adverb “judiciously”.",
 "were disbursed with judiciousness": "wrong — “with judiciousness” is clumsy and wordy.",
 "were not misused and had been disbursed in judiciously": "wrong — “in judiciously” is ungrammatical.",
 "No improvement required": "wrong — “are disbursed” does not match the past-tense “clarified”."},
r"Past reporting verb (clarified) → past in the clause (were disbursed).")
L(72, r"""-> The verb "dream" takes the preposition "of" (or "about") before the thing imagined.
-> "Dream of + V-ing" means to imagine or wish for doing something.
-> Correct sentence: "The children dreamed of going to the water park with their superhero." """,
{"for": "wrong — “dream for” is not idiomatic English.",
 "at": "wrong — “at” is used for a point or place, not with dream.",
 "of": "correct — dream of + going.",
 "in": "wrong — “dream in” is used for a language or colour (dream in English), not for a wish."},
r"Dream of / dream about something.")
L(73, r"""-> S1: the officer orders the soldiers to bind Aksionov and put him in the cart. C follows naturally: they tie his feet and fling him into the cart.
-> A comes next: his money and goods are taken and he is imprisoned in the nearest town. B: inquiries about his character are made in Vladimir. D gives the result of those inquiries (the merchants' opinion).
-> The order C-A-B-D leads to S2, the trial.""",
{"DCAB": "wrong — D (the merchants' opinion) cannot come before the inquiry in B.",
 "CBDA": "wrong — he is imprisoned (A) before inquiries are made (B).",
 "ABDC": "wrong — C (tying him into the cart) must follow S1 directly.",
 "CABD": "correct — cart → prison → inquiry → result of the inquiry."},
r"Bind (S1) → cart (C) → prison (A) → inquiry (B) → its result (D) → trial (S2).")
L(74, r"""-> S1 says silence reigned in the house. D explains this silence ("It was not stillness … it was silence").
-> A ("So thought Father Ignatius each time he entered his wife's chamber") and C ("So thought he, examining his daughter's music sheets … and her portrait") continue his thoughts; C ends with the portrait.
-> B describes how he scrutinised the portrait and the wound on Vera's cheek, which leads to S2 (his reasoning about its cause). So the order is D-A-C-B.""",
{"CADB": "wrong — C cannot open the paragraph; D must explain the silence first.",
 "BDAC": "wrong — B (the portrait) needs C, which introduces the portrait.",
 "ADBC": "wrong — A's “So thought…” needs D's thought before it.",
 "DACB": "correct — silence → wife's chamber → daughter's things and portrait → the portrait in detail."},
r"Silence (S1) → D explains it → A, C “So thought…” → B portrait → S2.")
L(75, r"""-> "Merge" already means to join together, so "merge together" is redundant (a tautology).
-> Dropping "together" gives the correct, concise sentence.
-> Correct sentence: "The brothers decided to merge their individual businesses to form one large company." """,
{"decided to together merge": "wrong — still redundant, and “to together merge” splits the infinitive awkwardly.",
 "decided to merge their individual businesses": "correct — removes the redundant “together”.",
 "decided to merge their individual businesses together": "wrong — the redundancy is only moved to the end.",
 "No improvement required": "wrong — the underlined part contains the redundancy “merge together”."},
r"Merge = join together → never “merge together”.")
L(76, r"""-> The passage says crops that can handle drought, heat and higher CO₂ levels are important.
-> It links this to climate change and to future climates that may be warmer, wetter or drier.
-> So such crops matter because they can adapt to future climate conditions.""",
{"They reduce the need": "wrong — irrigation is not mentioned.",
 "They increase pesticide": "wrong — pesticides are not mentioned.",
 "They eliminate genetic": "wrong — the passage wants to protect genetic diversity.",
 "They adapt to future": "correct — they can survive the changing climate."},
r"Drought/heat-tolerant crops → ready for future climates.")
L(77, r"""-> The passage says private companies and farmers "often choose crop types that work well now".
-> They prefer these over crops that would do well in future climates.
-> So the primary reason is that the crops work well under present conditions.""",
{"They are cheaper": "wrong — cost is not mentioned.",
 "They work well under present": "correct — the passage says they work well now.",
 "They guarantee future": "wrong — the passage says the opposite; they may not suit future climates.",
 "They require less": "wrong — genetic diversity is not given as a reason."},
r"“Work well now” = present conditions.")
L(78, r"""-> The passage says that to better protect genetic diversity, "we should accelerate breeding programs for current crops, breeds, and their wild relatives".
-> Accelerating breeding programs means improving crops and breeds faster.
-> So genetic diversity is protected by accelerating crop and breed improvement.""",
{"By reducing breeding": "wrong — the passage asks to speed up breeding, not reduce it.",
 "By avoiding ecosystem": "wrong — the passage asks for more active management.",
 "By accelerating crop and breed": "correct — this matches “accelerate breeding programs”.",
 "By limiting the use": "wrong — wild relatives are to be included, not limited."},
r"Accelerate breeding programs = accelerate crop and breed improvement.")
L(79, r"""-> Forests, mangroves and wetlands "can help reduce the effects of climate change".
-> But they are themselves at risk as the climate changes, so they need active and adaptive management.
-> The rationale is therefore that they help reduce climate change impacts.""",
{"They are immune": "wrong — the passage says they are at risk.",
 "They increase greenhouse": "wrong — not stated; they reduce climate effects.",
 "They prevent species": "wrong — the passage wants species to move, through corridors.",
 "They help reduce climate": "correct — this is the reason given in the passage."},
r"Healthy ecosystems reduce climate effects → manage them actively.")
L(80, r"""-> The last sentence says that connecting natural areas, for example by creating migration corridors, "can help species move as their environments shift".
-> So corridors exist to let species relocate when their habitats change.
-> They do not stop movement, connect cities or reduce diversity.""",
{"To prevent the movement": "wrong — corridors help movement.",
 "To connect urban": "wrong — they connect natural areas, not urban areas.",
 "To reduce ecosystem": "wrong — they help protect diversity.",
 "To help species relocate": "correct — this matches the last sentence of the passage."},
r"Migration corridor = path for species to move as environments shift.")
