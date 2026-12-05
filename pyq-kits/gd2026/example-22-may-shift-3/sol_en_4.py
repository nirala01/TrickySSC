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


L(61, r"""-> “Cast pearls before swine” comes from the Bible: pearls (something precious) are thrown to pigs, which cannot value them.
-> It means to offer something valuable to someone who cannot appreciate its worth.
-> Example: "Explaining classical music to him is casting pearls before swine." """,
{"To reveal information": "wrong — that is the meaning of “shed light on”.",
 "To shock, surprise": "wrong — that describes “knock someone for six” or “throw someone for a loop”.",
 "To present something valuable": "correct — pearls (value) given to swine (those who cannot see their worth).",
 "To observe a period": "wrong — that is the meaning of “the calm before the storm”."},
r"Pearls = value, swine = cannot value it.")
L(62, r"""-> “Top-drawer” refers to the top drawer of a chest, where the best and most valuable things are kept.
-> It means of the highest quality, rank or importance.
-> Example: "The conference attracted top-drawer speakers." """,
{"A young woman": "wrong — that is a “hope chest” or “bottom drawer” (trousseau).",
 "Of or having the highest quality": "correct — top-drawer means first-rate.",
 "Pants worn much above": "wrong — such trousers are jokingly called “high-waisters”, nothing to do with this idiom.",
 "Dim-witted": "wrong — that is the meaning of “not the sharpest tool in the shed”."},
r"Top drawer = where the best things are kept.")
L(63, r"""-> The only correctly spelt word is “obsolete” — no longer in use, outdated.
-> The correct forms of the others are “oblique” (slanting), “obdurate” (stubborn) and “obtrusive” (noticeable in an unwelcome way).
-> Watch out for extra letters slipped into otherwise familiar words.""",
{"oblieque": "misspelt — there is no “e” after the “i”; correct: oblique.",
 "obduriate": "misspelt — there is no “i” before “ate”; correct: obdurate.",
 "obsolete": "correct spelling — so this is the answer.",
 "obstrusive": "misspelt — there is no “s” before “t”; correct: obtrusive."},
r"obso-LETE: o, s, o, l, e, t, e.")
L(64, r"""-> “Immense” means extremely large or great in size or degree.
-> Its closest synonym is “huge”.
-> Example: "The project needed an immense / a huge amount of money." """,
{"Tiny": "wrong — tiny is the opposite (antonym) of immense.",
 "Moderate": "wrong — moderate means average, not very large.",
 "short": "wrong — short refers to length or height, not great size.",
 "Huge": "correct — huge means very large, the same as immense."},
r"Immense = immeasurably big = huge.")
L(65, r"""-> The misspelt word is “Youghurt”; the accepted spellings are “yoghurt” or “yogurt”.
-> There is no “u” after the “o”.
-> The other three words are spelt correctly.""",
{"Yield": "correctly spelt — to produce or to give way.",
 "Youghurt": "misspelt — the correct form is “yoghurt”, so this is the answer.",
 "Yawn": "correctly spelt — to open the mouth wide when tired.",
 "Youth": "correctly spelt — the period of being young."},
r"Yo-ghurt, not you-ghurt.")
L(66, r"""-> “Experience” means knowledge or skill gained by doing something over time.
-> Its antonym is “inexperience” — lack of knowledge or skill.
-> The prefix “in-” gives the opposite meaning.""",
{"Practice": "wrong — practice builds experience; close in meaning.",
 "Exposure": "wrong — exposure (having contact with something) is close to experience.",
 "Inexperience": "correct — inexperience is the direct opposite of experience.",
 "knowledge": "wrong — knowledge is gained through experience; not an opposite."},
r"Experience ↔ in-experience.")
L(67, r"""-> The adjective “faithful” takes the preposition “to”: faithful to someone or something.
-> “An employee should be faithful to his duty” means he should be loyal and dedicated to his duty.
-> Similar pairs: loyal to, true to, devoted to.""",
{"on": "wrong — “faithful on” is not idiomatic.",
 "by": "wrong — “faithful by” is not used.",
 "over": "wrong — “faithful over” is not idiomatic in this sense.",
 "to": "correct — faithful to one's duty."},
r"Faithful / loyal / true / devoted → TO.")
L(68, r"""-> To “trivialise” is to make something seem less important or serious than it really is.
-> Example: "Do not trivialise the problem of bullying."
-> Its opposite is to “highlight” or to emphasise.""",
{"Highlight": "wrong — to highlight is to draw attention to something, the opposite idea.",
 "Trivialise": "correct — to represent something as less important.",
 "Emulate": "wrong — to emulate is to copy or try to equal someone.",
 "Manifest": "wrong — to manifest is to show clearly."},
r"Trivial = unimportant → trivialise.")
L(69, r"""-> A “debonair” person is charming, confident and stylish — sophisticated in manner.
-> The word usually describes a man: "a debonair film star".
-> It comes from the French phrase "de bon air" (of good appearance).""",
{"Debonair": "correct — a person with sophisticated charm.",
 "Demagogue": "wrong — a demagogue is a leader who wins support by appealing to people's emotions and prejudices.",
 "Dilettante": "wrong — a dilettante has only a superficial interest in an art or subject.",
 "Diligent": "wrong — diligent means hard-working and careful."},
r"De bon air = of good appearance = debonair.")
L(70, r"""-> The sentence is in the simple present tense, question form: "Do + subject + V1".
-> Passive of simple present: "is/are + V3"; the question begins with Is/Are.
-> The object "the stars" is plural, so: "Are the stars studied by the astronomers through powerful telescopes?" """,
{"Are the stars being studied": "wrong — “are being studied” is present continuous passive.",
 "Is the star studied": "wrong — the plural object “the stars” has become singular.",
 "Have the stars been studied": "wrong — “have been studied” is present perfect passive.",
 "Are the stars studied": "correct — simple present passive with the plural subject “the stars”."},
r"Do + V1 → Is/Are + V3.")
L(71, r"""-> The passive "had been provided" is past perfect passive.
-> In the active voice, past perfect is "had + V3": "The teacher had provided …".
-> The time clause "before the students attempted the experiment" stays the same.""",
{"The teacher provided": "wrong — simple past; the past perfect “had provided” is lost.",
 "The teacher provides": "wrong — simple present, and it clashes with “attempted”.",
 "The teacher had provided": "correct — past perfect active, matching “had been provided”.",
 "The teacher was providing": "wrong — past continuous."},
r"had been + V3 → had + V3.")
L(72, r"""-> "Let the books be arranged" is the passive form of an imperative (a command).
-> The active form simply gives the command with the base verb: "Arrange the books neatly on the shelf."
-> Rule: Let + object + be + V3 → V1 + object.""",
{"You let arrange": "wrong — wrong word order and an unnecessary “let”.",
 "The books be let": "wrong — ungrammatical, and the books cannot arrange themselves.",
 "You must let the books": "wrong — adds “must”, changing the meaning, and is ungrammatical.",
 "Arrange the books": "correct — the plain imperative is the active voice."},
r"Let + obj + be + V3 → V1 + obj.")
L(73, r"""-> The error is in “came in the room”.
-> “Into” is used for movement from outside to inside; “in” shows position. The correct phrase is “came into the room crying”.
-> The other parts are correct (“Rosemerry” is just the name as printed).""",
{"Rosemerry did not see": "no error — correct negative in the simple past.",
 "roses in the garden and": "no error — “in the garden” correctly shows position.",
 "came in the room crying": "error — movement needs “into”: came into the room.",
 "that the roses had lost": "no error — past perfect is correct in reported speech after “complained”."},
r"Movement → into; position → in.")
L(74, r"""-> “Call on” someone means to pay a short formal visit to them.
-> “The club members decided to call on the MLA” means they decided to visit the MLA.
-> Compare: call for (demand / need), call at (a place), call with (not a phrasal verb here).""",
{"with": "wrong — “call with” is not a phrasal verb for visiting.",
 "for": "wrong — “call for” means to demand or require.",
 "at": "wrong — “call at” is used for a place (call at a house), not a person.",
 "on": "correct — call on a person = visit them."},
r"Call on a person, call at a place.")
L(75, r"""-> The result clause "you would be lost now" refers to the present, but the condition (asking for directions) refers to a past action.
-> A past unreal condition takes the past perfect: "If you had asked for directions …".
-> So the underlined part should be replaced by "If you had asked for directions".""",
{"If you had asked": "correct — past perfect for an unreal past condition.",
 "If you would have asked": "wrong — “would have” is never used in the if-clause.",
 "If you ask for directions": "wrong — present tense does not fit the unreal past.",
 "No improvement required": "wrong — “If you asked” does not fit a past condition here."},
r"Never “would have” after “if” — use “had + V3”.")
L(76, r"""-> The first sentence of the passage says nuclear activities generate around 200,000 m³ of radioactive waste every year.
-> The figure 10,000 m³ is only the highly radioactive part that needs deep geological storage.""",
{"Around 20,000": "wrong — this figure is not in the passage.",
 "Around 200,000": "correct — stated in the first sentence.",
 "Around 10,000": "wrong — this is the part that needs deep, long-term storage, not the total.",
 "Around 500,000": "wrong — not mentioned."},
r"Total 200,000 m³; deep storage 10,000 m³.")
L(77, r"""-> The passage says CEBAMA has a lower pH, which is desirable because alkaline water can corrode steel.
-> The waste containers are made of steel, so a lower pH reduces their corrosion.""",
{"It reduces corrosion": "correct — alkaline water corrodes steel; lower pH means less alkaline water.",
 "It prevents cement from hardening": "wrong — setting speed is not mentioned.",
 "It increases the strength": "wrong — strength over time is not mentioned.",
 "It neutralizes radioactive": "wrong — the passage says nothing about neutralising radiation."},
r"Lower pH → less alkaline → less steel corrosion.")
L(78, r"""-> The passage says cement holds waste in place, supports tunnels, and helps slow the movement of radioactive material if groundwater gets in.
-> The correct option combines holding the waste and slowing radioactive movement.""",
{"To produce heat": "wrong — cement is not said to produce heat or reduce radiation.",
 "To hold waste in place": "correct — matches the passage directly.",
 "To take the place of steel": "wrong — cement works with the steel containers, it does not replace them.",
 "To soak up all groundwater": "wrong — it only slows movement if water gets in; it does not stop leaks for good."},
r"Cement = hold waste + support tunnels + slow radioactive movement.")
L(79, r"""-> The last sentence says there are important questions about how CEBAMA will evolve over the centuries.
-> "Evolve" refers to how its chemical and structural properties may change over time.""",
{"Whether it can block radiation": "wrong — blocking radiation is not discussed.",
 "Its potential to fully replace": "wrong — replacing steel containers is not mentioned.",
 "Its evolution chemically": "correct — the concern is how CEBAMA will evolve over centuries.",
 "Its cost relative": "wrong — cost is not mentioned."},
r"Concern = how CEBAMA evolves over centuries.")
L(80, r"""-> The passage describes GDFs as caverns built hundreds of metres underground for deep, long-term geological storage.
-> They store the part of nuclear waste that contains most of the radioactivity.""",
{"To recycle nuclear waste": "wrong — recycling is not mentioned.",
 "To neutralize radiation": "wrong — no chemical treatment is described.",
 "To transport waste": "wrong — transport is not the purpose of a GDF.",
 "To store highly radioactive waste": "correct — deep underground, long-term storage."},
r"GDF = deep underground storage of the most radioactive waste.")
