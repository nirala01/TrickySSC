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


L(61, r"""-> A dog's breakfast is an informal British idiom for a mess.
-> It describes something that is badly organised, badly done or very untidy — like a dog's bowl of mixed-up scraps.
-> Example: "The new timetable is a complete dog's breakfast." """,
{"An establishment": "wrong — that describes a guest house or a bed and breakfast.",
 "A mattress": "wrong — that is a straw mattress (a pallet).",
 "Something that is badly": "correct — a dog's breakfast is a muddle or mess.",
 "Across a wide area": "wrong — that is the meaning of “far and wide”."},
r"Dog's breakfast = a mixed-up mess.")
L(62, r"""-> “Escape” means to get away from danger, a place or a person.
-> Its closest synonym is “flee”, which means to run away.
-> Example: "The prisoners tried to escape / flee at night." """,
{"Capture": "wrong — capture is the opposite (to catch).",
 "Flee": "correct — flee means to run away, the same as escape.",
 "Remain": "wrong — remain means to stay, the opposite of escape.",
 "Enter": "wrong — enter means to go in, not to get away."},
r"Escape = flee (run away).")
L(63, r"""-> The underlined words are journalists, censorship, narratives and broadcastes.
-> The plural of “broadcast” is “broadcasts” — there is no “e” before the “s”.
-> The other three underlined words are spelt correctly.""",
{"journalists": "correctly spelt — people who write or report news.",
 "censorship": "correctly spelt — official control of what may be published.",
 "narratives": "correctly spelt — stories or accounts of events.",
 "broadcastes": "misspelt — the correct form is “broadcasts”, so this is the answer."},
r"broadcast + s = broadcasts (no extra e).")
L(64, r"""-> The misspelt word is “Quintilion”; the correct spelling is “quintillion” with a double “l”.
-> It follows million, billion, trillion, quadrillion — all with “ll”.
-> The other three words are spelt correctly.""",
{"Querulous": "correctly spelt — complaining in an irritable way.",
 "Quotation": "correctly spelt — words repeated from a speaker or writer.",
 "Quintilion": "misspelt — the correct form is “quintillion”, so this is the answer.",
 "Quizzical": "correctly spelt — showing mild or amused puzzlement."},
r"million, billion … quintillion — always double l.")
L(65, r"""-> “Reliable” means that can be trusted or depended on.
-> Its antonym is “untrustworthy”, which means that cannot be trusted.
-> Example: "He is a reliable friend" ↔ "He is an untrustworthy friend." """,
{"Untrustworthy": "correct — it is the opposite of reliable.",
 "steady": "wrong — steady is close in meaning to reliable, not opposite.",
 "Dependable": "wrong — dependable is a synonym of reliable.",
 "Trustworthy": "wrong — trustworthy is also a synonym of reliable."},
r"Reliable = trustworthy, so the antonym is untrustworthy.")
L(66, r"""-> “Current” as an adjective means present or happening now.
-> “Current” as a noun means a flow of water, air or electricity in one direction.
-> The question asks for the sentence where it means the flow of water.""",
{"This is the current edition": "wrong — here current means latest or present.",
 "The current in the river": "correct — a river's current is the flow of its water.",
 "She keeps herself updated": "wrong — current affairs means present-day events.",
 "Current trends": "wrong — here current means present or recent."},
r"River + current = flow of water.")
L(67, r"""-> “Juxtaposition” is the act or state of placing two things close together, side by side, often to compare or contrast them.
-> It comes from Latin “juxta” (next to) + “position”.
-> Example: "The juxtaposition of old and new buildings is striking." """,
{"kerfuffle": "wrong — a kerfuffle is a commotion or fuss.",
 "Juxtaposition": "correct — placing things side by side.",
 "Oxymoron": "wrong — an oxymoron joins two contradictory words, such as “deafening silence”.",
 "Contraposition": "wrong — contraposition is a term in logic for a reversed and negated statement."},
r"Juxta = next to → juxtaposition = side by side.")
L(68, r"""-> With verbs of knowing, thinking or saying followed by a that-clause, the passive is made in two ways: “It is known that he is hardworking” or “He is known to be hardworking”.
-> The tense stays simple present (know → is known), and the clause “is hardworking” becomes “to be hardworking”.
-> The agent “by them” is usually dropped because it is general.""",
{"He is known to be": "correct — present tense kept and the that-clause turned into “to be”.",
 "He was known being": "wrong — the tense changes to past and “being” is wrong after known.",
 "It is known he was": "wrong — the clause tense changes to past and “that” is missing.",
 "He was known to be hardworking by them": "wrong — the tense changes to past."},
r"They know that he is … → He is known to be …")
L(69, r"""-> “People considered him a genius” is simple past, so the passive uses “was considered”.
-> The object “him” becomes the subject “He”, and “to be a genius” is the natural complement.
-> The agent “by people” is dropped because it is general.""",
{"He is considered being": "wrong — tense changes to present and “being” is wrong.",
 "It was considered he is": "wrong — mixed tenses and the article “a” is missing.",
 "Genius was considered": "wrong — the subject and complement are reversed, which changes the meaning.",
 "He was considered to be a genius": "correct — simple past passive with the complement kept."},
r"considered (past) → was considered; him → He.")
L(70, r"""-> The adjective “interested” always takes the preposition “in”.
-> Correct: "Saikrupa is very much interested in horror movies."
-> Similar fixed pairs: keen on, fond of, good at.""",
{"for": "wrong — “interested for” is not used.",
 "at": "wrong — “at” goes with “good at”, “surprised at”, not with interested.",
 "on": "wrong — “on” goes with “keen on”, not with interested.",
 "in": "correct — interested in."},
r"Interested IN, keen ON, fond OF.")
L(71, r"""-> To show purpose, English normally uses the to-infinitive: “to increase efficiency”.
-> “For increasing the efficiency” is wordy and less natural after “ordered … software”, and the article “the” is not needed.
-> So the best replacement is “to increase efficiency”.""",
{"for increased the efficiency": "wrong — “for increased” is ungrammatical.",
 "to increase efficiency": "correct — the to-infinitive shows the purpose clearly.",
 "for to increase efficiency": "wrong — “for to” is never used in standard English.",
 "No improvement required": "wrong — the original can be improved."},
r"Purpose → to + verb: to increase efficiency.")
L(72, r"""-> S1: the statue says he lived in the Palace of Sans-Souci where sorrow was not allowed.
-> D describes his daily life there (playing in the garden, dancing in the Great Hall); B follows with the wall round that garden; A sums it up (they called me the Happy Prince); C closes his life (So I lived, and so I died), which leads to S2 (now that I am dead).
-> So the order is D, B, A, C.""",
{"DACB": "wrong — A (the summary) cannot come before the garden wall in B.",
 "DBAC": "correct — daily life → garden wall → Happy Prince → so I died.",
 "BACD": "wrong — B mentions “the garden” before D introduces it.",
 "DABC": "wrong — C must come last, just before S2 about being dead."},
r"Garden (D) → its wall (B) → called Happy Prince (A) → so I died (C).")
L(73, r"""-> S1: the lighthouse keeper disappeared without a trace.
-> C explains the guess (he was swept away by a wave in a storm); B supports “this supposition” (his boat was missing); D concludes that the post was vacant; A says it had to be filled quickly.
-> So the order is C, B, D, A.""",
{"CBDA": "correct — guess → its support → post vacant → must be filled.",
 "BDCA": "wrong — B refers to “this supposition” before C makes it.",
 "CDBA": "wrong — B (the support for the guess) must follow C directly.",
 "DCBA": "wrong — the vacancy (D) follows the explanation, not before it."},
r"“This supposition” (B) must follow the supposition (C).")
L(74, r"""-> The sentence says the journey had challenges: unpredictable weather and steep terrain.
-> “Not without its challenges” (a double negative used for emphasis) means it did have challenges.
-> “Was not with its challenges” is unidiomatic and says the opposite.""",
{"was not without its challenges": "correct — means it had its challenges, matching the rest of the sentence.",
 "was nothing with its challenges": "wrong — ungrammatical and meaningless.",
 "was without its challenges": "wrong — says there were no challenges, which contradicts “including …”.",
 "No improvement required": "wrong — the underlined part is unidiomatic."},
r"Not without = with (some) → challenges listed after it.")
L(75, r"""-> “Not without merit” means the proposal had some merit — correct and idiomatic.
-> It fits the reason that follows (it addressed several key issues) and the contrast (though some aspects needed refinement).
-> So no change is needed.""",
{"His proposal was not with merit": "wrong — unidiomatic; “not with” does not mean “without”.",
 "His proposal was never without merit": "wrong — “never” makes an overstatement not supported by the sentence.",
 "His proposal was nothing without merit": "wrong — meaningless.",
 "No improvement required": "correct — the sentence is already right."},
r"Not without merit = had some merit → already correct.")
L(76, r"""-> The first paragraph calls the Amazon the “lungs of the Earth”.
-> It explains that the trees absorb carbon dioxide and release oxygen, keeping the planet's oxygen and carbon levels in balance.""",
{"It absorbs carbon dioxide": "correct — this is the reason the passage gives.",
 "It produces most of the world's oxygen": "wrong — the passage does not say “most of the world's oxygen”.",
 "It covers most of the South American": "wrong — it covers parts of several nations, not most of the continent.",
 "It is a very large": "wrong — size alone is not why it is called the lungs."},
r"Lungs = take in CO₂, give out O₂.")
L(77, r"""-> The second paragraph lists the causes of deforestation: large-scale logging, farming and illegal mining.
-> Only one option appears in that list.""",
{"Overpopulation": "wrong — not mentioned in the passage.",
 "Large-scale logging": "correct — named as a cause in the passage.",
 "Excessive rainfall": "wrong — not mentioned.",
 "Natural wildfires": "wrong — not mentioned."},
r"Causes in the passage: logging, farming, illegal mining.")
L(78, r"""-> The second paragraph says clearing the forest destroys habitats, raises greenhouse gas emissions and endangers indigenous communities.
-> The option that matches these effects is the destruction of habitats and harm to indigenous communities.""",
{"Increase in oxygen levels": "wrong — fewer trees means less oxygen, not more.",
 "Decrease in greenhouse gas": "wrong — the passage says emissions rise.",
 "Destruction of habitats": "correct — matches the passage.",
 "Expansion of protected areas": "wrong — that is a solution, not a consequence of deforestation."},
r"Consequences: habitats destroyed, emissions up, communities endangered.")
L(79, r"""-> The third paragraph lists the efforts: creating protected areas, strengthening logging rules and promoting sustainable land use.
-> Only one option is in that list.""",
{"Supporting more urban development": "wrong — not mentioned and would harm the forest.",
 "Increasing logging activities": "wrong — logging is a cause of the problem.",
 "Creating protected areas": "correct — both are named in the passage.",
 "Decreasing public awareness": "wrong — the passage praises awareness campaigns."},
r"Solutions: protected areas + stronger logging rules + sustainable land use.")
L(80, r"""-> The third paragraph says governments, NGOs and indigenous peoples, with local and international groups, work together to protect the forest.
-> Mining appears only as a cause of deforestation (illegal mining), not as a protector.""",
{"Indigenous communities": "wrong — indigenous peoples are named among the protectors.",
 "Mining corporations": "correct — they are not mentioned among those protecting the Amazon.",
 "International organizations": "wrong — international groups are mentioned.",
 "Governments": "wrong — governments are mentioned."},
r"Mining = a cause, not a protector.")
