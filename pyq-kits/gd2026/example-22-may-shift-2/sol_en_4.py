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


L(61, r"""-> “Dicey” is an informal word meaning risky or uncertain, like a throw of dice.
-> “Be a little dicey” means to carry some degree of risk or danger.
-> Example: "Driving on that mountain road at night can be a little dicey." """,
{"Very favourable": "wrong — a favourable situation is the opposite of a risky one.",
 "To carry a certain": "correct — dicey means risky or uncertain.",
 "Very awkward": "wrong — that describes something “creepy” or “eerie”, not risky.",
 "Be very lucrative": "wrong — lucrative means profitable, which has nothing to do with risk."},
r"Dicey = like dice = risky.")
L(62, r"""-> “Vanish” means to disappear suddenly and completely.
-> Among the options, “fade” (to disappear gradually, grow faint) is the closest in meaning.
-> Example: "The ghost faded / vanished into the darkness." """,
{"Appear": "wrong — appear is the opposite (antonym) of vanish.",
 "Fade": "correct — fade means to disappear from sight, close to vanish.",
 "Reappear": "wrong — reappear means to come back into view.",
 "stay": "wrong — stay means to remain, the opposite idea."},
r"Vanish = disappear = fade away.")
L(63, r"""-> The misspelt word is “Resplendant”; the correct spelling is “Resplendent” (shining brilliantly, splendid).
-> The ending is -ent, as in “splendent”, not -ant.
-> The other three words are spelt correctly.""",
{"Resplendant": "misspelt — the correct form is “resplendent”, so this is the answer.",
 "Repentance": "correctly spelt — regret for a wrong done.",
 "Recalcitrant": "correctly spelt — stubbornly disobedient.",
 "Retaliation": "correctly spelt — hitting back in return."},
r"Resplendent ends in -ent (like splendid → splendent).")
L(64, r"""-> “Peaceful” means calm, free from disturbance or fighting.
-> Its antonym is “violent” — using force, causing harm.
-> Example: "The peaceful protest turned violent." """,
{"Calm": "wrong — calm is a synonym of peaceful.",
 "Quiet": "wrong — quiet is close in meaning to peaceful.",
 "violent": "correct — violent is the opposite of peaceful.",
 "Gentle": "wrong — gentle is also close in meaning to peaceful."},
r"Peaceful ↔ violent.")
L(65, r"""-> “Leisure” is free time when one is not working.
-> Its antonym is “work”.
-> Example: "He spends his leisure reading, but weekdays are for work." """,
{"Relaxation": "wrong — relaxation is what one does in leisure; a synonym-like word.",
 "Free time": "wrong — free time means the same as leisure.",
 "Work": "correct — work is the opposite of leisure.",
 "Idleness": "wrong — idleness (doing nothing) is closer to leisure than opposite to it."},
r"Leisure ↔ work.")
L(66, r"""-> With an illness or pain, the verb “complain” takes the preposition “of”.
-> “Complain of a headache / of pain” = say that one suffers from it.
-> “Complain about” is used for a grievance (complain about the noise), not for symptoms.""",
{"for": "wrong — “complain for” is not idiomatic.",
 "about": "wrong — “complain about” is for grievances, not for a pain one suffers.",
 "in": "wrong — “complain in” is not used with a symptom.",
 "of": "correct — “complained of severe left-sided abdominal pain”."},
r"Complain OF a symptom; complain ABOUT a grievance.")
L(67, r"""-> A dilettante is a person who dabbles in an art or field of interest without real commitment or deep knowledge.
-> The word comes from Italian “dilettare” (to delight) — one who does it only for pleasure.
-> Example: "He is a dilettante who paints only when he feels like it." """,
{"Hedonist": "wrong — a hedonist lives for pleasure in general.",
 "Dilettante": "correct — an amateur who dabbles without commitment.",
 "Connoisseur": "wrong — a connoisseur is an expert judge of art, food or wine.",
 "Philistine": "wrong — a philistine is hostile or indifferent to art and culture."},
r"Dabbler without commitment = dilettante.")
L(68, r"""-> Active: “Will they release the new season next month?” — a future simple question.
-> Passive pattern: Will + object + be + past participle (+ by agent)?
-> The agent “they” is vague, so it is usually dropped: “Will the new season be released next month?” """,
{"Will the new season be released next": "correct — will + be + released, vague agent dropped.",
 "Will the new season be release by": "wrong — the base form “release” must be the past participle “released”.",
 "Will the new season be releasing": "wrong — “be releasing” is continuous active, not passive.",
 "Will the new season released": "wrong — “be” is missing after “will … season”."},
r"Future passive question: Will + object + be + V3?")
L(69, r"""-> Active: “I will have completed my internship” — future perfect tense.
-> Future perfect passive: will have been + past participle.
-> Object “my internship” becomes the subject: “my internship will have been completed”.""",
{"By the end of the year, my internship will have completed": "wrong — “been” is missing, so it is not passive.",
 "By the end of the year, my internship will have been": "correct — will have been completed.",
 "By the end of the year, my internship has": "wrong — present perfect, the tense has changed.",
 "By the end of the year, my internship will be": "wrong — future simple, the perfect aspect is lost."},
r"Future perfect passive = will have been + V3.")
L(70, r"""-> Passive: “The castle had been visited by thousands of tourists” — past perfect passive.
-> In the active, the agent “thousands of tourists” becomes the subject and the tense stays past perfect.
-> Active: “Thousands of tourists had visited the castle before the storm.” """,
{"Thousands of tourists visited": "wrong — past simple, the perfect tense is lost.",
 "Thousands of tourists were visiting": "wrong — past continuous, the tense has changed.",
 "Thousands of tourists had visited": "correct — had + V3 keeps the past perfect.",
 "Thousands of tourists will visit": "wrong — future tense."},
r"had been + V3 (passive) → had + V3 (active).")
L(71, r"""-> “Depressed” takes “about” (or “over”) for the cause of sadness: depressed about a loss, a failure, a separation.
-> “Reeta was very much depressed about her separation from her family.”
-> “Depressed at” is used for news or a sudden event, which does not fit an ongoing separation as well.""",
{"for": "wrong — “depressed for” is not idiomatic.",
 "at": "less suitable — “at” goes with news or a sudden event, not an ongoing state.",
 "about": "correct — depressed about her separation.",
 "in": "wrong — “depressed in” refers to a place or period, not a cause."},
r"Depressed ABOUT / OVER the cause.")
L(72, r"""-> The idiom is “fish in troubled waters” — to take advantage of a confused or difficult situation for one's own gain.
-> The underlined part wrongly uses “into”; the idiom always uses “in”.
-> “An attempt to fish in troubled waters” keeps the rest of the sentence correct.""",
{"an attempt for fishing out": "wrong — “for fishing out” changes the idiom.",
 "the attempt to fish under": "wrong — “under” is not the idiom, and “the attempt” is unsuitable here.",
 "an attempt to fish in": "correct — the idiom is “fish in troubled waters”.",
 "No improvement": "wrong — “fish into troubled waters” is incorrect."},
r"Fish IN troubled waters = profit from confusion.")
L(73, r"""-> S1 tells us about the postman Thanappa's long round. B continues about him: he got mixed up with the fortunes of the people he carried letters to.
-> A then introduces one such person — the man at No. 13, Kabir Street who came halfway up the road for a letter every day; C describes how Thanappa watched him grow grey hoping for a crossword prize.
-> D (“'No prize yet,' he announced to him every day”) leads straight into S2 (“'But don't be disheartened.'”). Order: B A C D.""",
{"DCAB": "wrong — D cannot come first; “him” and the prize are not yet introduced.",
 "BDCA": "wrong — D needs the crossword prize from C before it.",
 "BACD": "correct — B (general), A (the man), C (his hope), D (the daily reply) → S2.",
 "ACDB": "wrong — B, the general remark about Thanappa, must come before the example in A."},
r"General (B) → the man (A) → his hope (C) → the reply (D) → S2.")
L(74, r"""-> In S1 the girl begins to talk about Pashka; B introduces him — a baker with red moustaches who played the banjo.
-> D tells how he came to see her and pleased her with his merry nature and clean clothes; A adds the detail of his costly vest and boots.
-> C (“For these reasons she had fallen in love with him, and he became her creditor”) sums up and leads to S2, which begins with “when he became her creditor”. Order: B D A C.""",
{"ADBC": "wrong — “He” in A has no introduction before B.",
 "BDAC": "correct — introduction, visit, clothes, “for these reasons” → S2.",
 "CDBA": "wrong — C (“for these reasons”) must come after the reasons.",
 "CDAB": "wrong — C cannot open the paragraph."},
r"“For these reasons” (C) comes last, just before S2.")
L(75, r"""-> The correct expression is “a moot point” — a matter that is no longer worth discussing because it makes no practical difference.
-> “Mute point” is a common mistake (mute means silent).
-> Here, since they are already behind schedule, the choice of flight hardly matters — it is a moot point.""",
{"is a muted point": "wrong — “muted” means softened or quiet.",
 "is a moot point": "correct — the standard phrase for an irrelevant question.",
 "is a meet point": "wrong — there is no such expression.",
 "No improvement": "wrong — “mute point” is a malapropism for “moot point”."},
r"Moot point (not mute point) = no longer relevant.")
L(76, r"""-> The passage says the term "orientalism" now carries a negative connotation, linked to Edward Said's view of how the West regards the East.
-> Said argues the West built a system of knowledge to tell the Orient that its way of thinking was inferior and uncivilized.""",
{"Western portrayal": "correct — today the term means the West's portrayal of the East as inferior.",
 "Study of Eastern": "wrong — this is the original, neutral meaning, not what it mainly refers to today.",
 "Creation of fictional": "wrong — fictional characters are only an example (Rushdie), not the meaning.",
 "Artistic representation": "wrong — the passage stresses domination, not neutral art."},
r"Today orientalism = West portraying the East as inferior.")
L(77, r"""-> The passage says Europeans wanted to learn Eastern culture and history so that they could mold it.
-> They wanted to create a system of knowledge telling the Orient that its thinking was inferior — that is, to shape Eastern knowledge and assert Western superiority.""",
{"To safeguard": "wrong — the aim was to mold, not to protect.",
 "To influence Eastern knowledge": "correct — to mold Eastern knowledge and show Western superiority.",
 "To foster cultural respect": "wrong — the passage describes the opposite of respect.",
 "To encourage peaceful": "wrong — the aim was to rule and conquer."},
r"Study → mold → declare the East inferior.")
L(78, r"""-> The second paragraph says the British established the image of the Orient as a 'threatening inferior' and an 'uncivilized other'.
-> This was a style of thought in literary studies that supported imperial rule.""",
{"A progressive society": "wrong — the image was of an inferior society.",
 "A region of intellectual": "wrong — equality is the opposite of what was promoted.",
 "A threatening, inferior": "correct — the passage's own words.",
 "A peaceful region": "wrong — the image was of a threat, not a peaceful region."},
r"British image of the Orient = threatening, inferior, uncivilized other.")
L(79, r"""-> Rushdie wrote of a 'false Orient of cruel-lipped princes and dusky slim-hipped maidens'.
-> That is a fantasy world of cruel princes and exotic maidens, created to justify imperialism.""",
{"A land of scholars": "wrong — scholars and monarchs are not in Rushdie's phrase.",
 "A region supportive": "wrong — technology is not mentioned.",
 "A society without Western": "wrong — the passage is about Western domination, not its absence.",
 "A fantasy world": "correct — cruel princes and exotic maidens, as Rushdie described."},
r"Rushdie's false Orient = cruel princes + exotic maidens.")
L(80, r"""-> The passage ends by saying the false portrait was created to provide a moral, cultural and artistic justification for British imperialism.
-> So the main purpose of Orientalism for Western powers was to justify imperialism.""",
{"Promote cultural": "wrong — exchange between equals was not the aim.",
 "Justify imperialism": "correct — the passage says this in its last sentence.",
 "Encourage equality": "wrong — the East was shown as inferior.",
 "Remove stereotypes": "wrong — Orientalism created stereotypes."},
r"Orientalism → justification for imperialism.")
