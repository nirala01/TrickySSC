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



L(61, r"""-> “Under the thumb of someone” means being completely controlled or dominated by that person.
-> Example: "He is completely under the thumb of his manager and cannot decide anything himself."
-> The image is of someone pressed down under another person's thumb, unable to move freely.""",
{"under another's": "correct — under someone's authoritarian control, always made to obey.",
 "To be viewed with suspicion": "wrong — this is “under a cloud”.",
 "To come under the protection": "wrong — this is “under the wing of someone”.",
 "To be controlled or afflicted": "wrong — this is “under a spell”."},
r"Under someone's thumb = fully controlled by them.")
L(62, r"""-> “Treat (someone) like dirt” means to treat a person very badly, without any respect.
-> Example: "The new owner treated his workers like dirt."
-> Dirt is something worthless that people walk on — hence the idea of contempt.""",
{"To discuss very private": "wrong — this is “wash one's dirty linen in public”.",
 "To find negative information": "wrong — this is “dig up dirt (on someone)”.",
 "Behave badly": "correct — to behave badly towards someone and show contempt.",
 "To discover or come upon": "wrong — this is “strike gold” / “hit pay dirt”."},
r"Treat like dirt = treat with contempt.")
L(63, r"""-> The only correctly spelt word is “Nemesis” — an arch-enemy, or an agent of someone's downfall.
-> Watch the vowels: Ne-me-sis, with e in the first two syllables.
-> The other three words drop or swap letters.""",
{"Nasient": "misspelt — the correct form is “nascent” (just beginning to develop).",
 "Nieche": "misspelt — the correct form is “niche” (a suitable place or position).",
 "Nuence": "misspelt — the correct form is “nuance” (a fine shade of meaning).",
 "Nemesis": "correctly spelt, so this is the answer."},
r"Nascent, niche, nuance, nemesis — only nemesis is spelt right here.")
L(64, r"""-> “Find” means to discover something by searching or by chance.
-> Its closest synonym is “discover”.
-> Example: "She found / discovered the key under the mat." """,
{"lose": "wrong — this is the opposite of find.",
 "Discover": "correct — to find something, often for the first time.",
 "Hide": "wrong — to put something out of sight, the opposite idea.",
 "Forget": "wrong — to fail to remember."},
r"Find = discover; lose/hide = opposite.")
L(65, r"""-> The misspelt word is “Zeastfu”; the correct spelling is “zestful” (full of energy and enthusiasm).
-> It comes from “zest” + the suffix “-ful”: z-e-s-t-f-u-l.
-> The other three words are spelt correctly.""",
{"Zeastfu": "misspelt — the correct form is “zestful”, so this is the answer.",
 "Zealously": "spelt correctly — with great energy or eagerness.",
 "Zoologist": "spelt correctly — a scientist who studies animals.",
 "zodiac": "spelt correctly — the band of twelve star signs."},
r"Zest + ful = zestful.")
L(66, r"""-> “Exhausted” means extremely tired, with no energy left.
-> Its antonym is “energetic” — full of energy.
-> Tired, fatigued and weary are all synonyms of exhausted.""",
{"Tired": "wrong — a synonym of exhausted.",
 "Fatigued": "wrong — a synonym of exhausted.",
 "Weary": "wrong — a synonym of exhausted.",
 "Energetic": "correct — full of energy, the opposite of exhausted."},
r"Exhausted ↔ energetic.")
L(67, r"""-> A “cosmopolitan” is a person who regards the whole world as his or her country — a citizen of the world.
-> It comes from Greek “kosmos” (world) + “polites” (citizen).
-> As an adjective it also describes a place with people from many countries, e.g. "a cosmopolitan city".""",
{"Convalescent": "wrong — a person recovering from an illness.",
 "Cosmopolitan": "correct — a citizen of the world.",
 "Cynosure": "wrong — the centre of attention or admiration.",
 "Contemporary": "wrong — a person living at the same time as another."},
r"Cosmos = world, polites = citizen → cosmopolitan.")
L(68, r"""-> A “stoic” is a person who stays calm and unaffected by pain or pleasure, and bears hardship without complaint.
-> The word comes from the Stoic school of Greek philosophy, which taught indifference to pleasure and pain.
-> Example: "He bore the loss with stoic calm." """,
{"Epicure": "wrong — a person who takes special pleasure in fine food and drink.",
 "stoic": "correct — indifferent to the pains and pleasures of life.",
 "Fatalist": "wrong — one who believes all events are decided by fate.",
 "Coquette": "wrong — a woman who flirts."},
r"Stoic = no reaction to pain or pleasure.")
L(69, r"""-> The verb “comply” is always followed by the preposition “with”: comply with a rule, law or request.
-> So the correct sentence is: "Citizens ought to comply with the law of the land."
-> The noun takes the same preposition: compliance with the rules.""",
{"to": "wrong — “comply to” is not standard English.",
 "with": "correct — comply with (the law).",
 "by": "wrong — we “abide by” a law, but we “comply with” it.",
 "for": "wrong — “comply for” is not used."},
r"Comply WITH, abide BY.")
L(70, r"""-> The active sentence is in the present perfect tense: "The board has approved the new strategic plan."
-> Present perfect passive = has/have + been + past participle, so: "The new strategic plan for the company has been approved by the board."
-> The object becomes the subject; the singular subject “plan” takes “has”.""",
{"The new strategic plan for the company had been": "wrong — past perfect; the tense is changed.",
 "The new strategic plan for the company was": "wrong — simple past; the tense is changed.",
 "The new strategic plan for the company has been": "correct — present perfect passive (has been approved).",
 "The new strategic plan for the company is being": "wrong — present continuous passive."},
r"has + V3 → has been + V3.")
L(71, r"""-> The passive sentence is in the past continuous tense: "was being conducted".
-> Past continuous active = was/were + verb-ing, so: "The director was conducting the final rehearsal when the chief guest unexpectedly arrived."
-> The doer “the director” becomes the subject; the second clause stays unchanged.""",
{"The director conducted": "wrong — simple past; the continuous sense is lost.",
 "The director was conducting": "correct — past continuous active.",
 "The director had conducted": "wrong — past perfect; the tense is changed.",
 "The director will conduct": "wrong — future tense, which does not fit “arrived”."},
r"was being + V3 → was + V-ing.")
L(72, r"""-> “It is being expected that …” is an impersonal passive in the present continuous tense with no agent named.
-> In the active voice we supply a general subject such as “people”: "People are expecting that the meeting will finish by 5 p.m."
-> The tense (present continuous) and the that-clause stay the same.""",
{"People are expecting": "correct — present continuous active; the clause is unchanged.",
 "People expected": "wrong — simple past; the tense is changed.",
 "People expects": "wrong — “people” is plural, so “expects” is wrong, and the tense is changed.",
 "People will expect": "wrong — future tense, and the clause is wrongly changed to “finished”."},
r"is being + V3 → are + V-ing (People are expecting).")
L(73, r"""-> Part (D) “the train is going to come to the station within five minutes” has the error.
-> It needlessly repeats “five minutes” (already said in part C), and for a scheduled arrival the natural verb is “arrive at”: "… and the train will arrive at the station in five minutes."
-> “Is going to come … within five minutes” is wordy and unidiomatic for a timetable event; parts A, B and C are correct.""",
{"It is 14:25": "no error — the time is stated correctly.",
 "time of the train": "no error — “the arrival time of the train is 14:30 hours” is correct.",
 "have to wait": "no error — “five more minutes” is correct (plural).",
 "the train is going": "error — should be “the train will arrive at the station” (in five minutes), so this is the answer."},
r"Trains arrive at a station; avoid repeating what is already said.")
L(74, r"""-> The verb “acquit” takes the preposition “of”: a person is acquitted of a charge (declared not guilty).
-> So the correct sentence is: "The millionaire was acquitted of all charges against him."
-> Compare: accused of, convicted of, acquitted of.""",
{"of": "correct — acquitted of all charges.",
 "from": "wrong — we are “freed from” something, but “acquitted of” a charge.",
 "away": "wrong — “acquitted away” has no meaning.",
 "out": "wrong — “acquitted out” is not used."},
r"Accused of → convicted of / acquitted of.")
L(75, r"""-> The main clause “its metabolism inevitably degrades” is in the simple present, stating a general fact.
-> In such a zero conditional, the if-clause also takes the simple present: "If an organism consistently fails to synthesise adequate amino acids, its metabolism inevitably degrades."
-> “Failed” (past) does not match the present main verb, so the sentence needs improvement.""",
{"will consistently fail": "wrong — “will” is not used in the if-clause of a conditional.",
 "consistently fails": "correct — simple present in the if-clause matches “degrades”.",
 "would consistently fail": "wrong — “would” belongs in the main clause of a hypothetical conditional.",
 "No improvement required": "wrong — “failed” (past) clashes with the present “degrades”."},
r"Zero conditional: If + present, present.")
L(76, r"""-> The first sentence of the passage says tribals may feel alienated if a specific model of development is imposed on them without their consent.
-> So the cause of alienation is imposition without consent, not any unwillingness on their part.""",
{"Because they are unwilling": "wrong — the passage does not say tribals refuse technology.",
 "Because they prefer living": "wrong — urban living is not mentioned.",
 "Because development is imposed": "correct — the very first sentence says this.",
 "Because they reject": "wrong — the passage does not say they reject governance."},
r"Alienation = development imposed without consent.")
L(77, r"""-> The passage says that for centuries tribals have had a natural coexistence with their natural habitat, i.e. forests.
-> Forests were their source of livelihood — they lived in harmony with them.""",
{"Tribals have exploited": "wrong — commercial exploitation is not mentioned.",
 "The tribals have had": "correct — “natural coexistence” with forests is the passage's phrase.",
 "Tribals avoided forests": "wrong — they lived in and depended on forests.",
 "Tribals depended on urban": "wrong — their livelihood came from forests."},
r"Tribals + forests = natural coexistence.")
L(78, r"""-> The passage names the Forest Act, 1927 and the Forest Conservation Act, 1980, and then says: "The most important being the Forest Conservation Act, 1980."
-> Under this Act, their traditional rights have been curtailed.""",
{"The Forest Act, 1927": "wrong — mentioned, but not called the most important.",
 "The Wildlife Protection Act": "wrong — not mentioned in the passage.",
 "The Forest Conservation Act": "correct — called the most important; it curtailed traditional rights.",
 "The Environment Protection Act": "wrong — not mentioned in the passage."},
r"“The most important being the Forest Conservation Act, 1980.”")
L(79, r"""-> According to the passage, modern legislation and governance altered the age-old relationship and took away the sources of tribals' basic livelihood.
-> Their traditional rights were curtailed, so they can no longer earn a living from the forests.""",
{"They have restricted": "correct — traditional access to forests has been curtailed.",
 "They have provided": "wrong — the passage says the opposite.",
 "They have strengthened": "wrong — rights were curtailed, not strengthened.",
 "They have encouraged": "wrong — migration abroad is not mentioned."},
r"Laws curtailed traditional rights → restricted forest access.")
L(80, r"""-> The passage lists the developmental activities as mining, power projects and industrialisation.
-> Organic farming is not mentioned anywhere in the passage.""",
{"Mining projects": "mentioned — so not the answer.",
 "Power projects": "mentioned — so not the answer.",
 "Industrialisation": "mentioned — so not the answer.",
 "Organic farming": "NOT mentioned, so this is the answer."},
r"Listed: mining, power, industrialisation — not organic farming.")
