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
-> The sentence lists what libraries offer free of cost — "books, resources, and ____ for people of all ages".
-> A library is a place of knowledge, so the third item must be something people come there to get — "information".""",
{"food": "wrong — libraries do not offer food.",
 "games": "wrong — games are not what a library mainly gives access to, and they do not go with 'books' and 'resources'.",
 "information": "correct — libraries give free access to books, resources and information; this is the answer.",
 "money": "wrong — libraries do not give money."},
r"Books, resources and … information (what a library is for).")
L(62, r"""
-> The sentence says libraries are places where people can "read, learn, and ____ quietly".
-> The verb must go with reading and learning and with the adverb "quietly" — people "study quietly" in a library.""",
{"sleep": "wrong — a library is not meant for sleeping, and it does not go with 'read, learn'.",
 "study": "correct — read, learn and study quietly; this is the answer.",
 "shop": "wrong — nobody shops in a library.",
 "meet": "wrong — meeting people is not a quiet activity like reading and learning."},
r"Read, learn and study — all quiet library activities.")
L(63, r"""
-> The blank follows "job" — "helping users with research and job ____". A noun is needed to complete the phrase.
-> "Job applications" is a standard phrase; library computers and internet help users fill in and send them.""",
{"hunted": "wrong — 'hunted' is a past form of the verb; 'job hunted' is not a phrase.",
 "searched": "wrong — 'searched' is a past form of the verb; 'job searched' is not a phrase.",
 "looking": "wrong — 'job looking' is not an English expression.",
 "applications": "correct — 'job applications' is the standard phrase; this is the answer."},
r"Job + applications (a noun phrase); verb forms cannot follow 'job' here.")
L(64, r"""
-> Librarians "often ____ workshops or reading programs". The verb must mean to organise or conduct.
-> "Run a workshop / run a programme" is the usual collocation.""",
{"run": "correct — to run a workshop means to organise and conduct it; this is the answer.",
 "hide": "wrong — librarians do not hide workshops.",
 "open": "wrong — 'open workshops' is not the usual expression for conducting them.",
 "fix": "wrong — 'fix' means to repair, which does not fit workshops."},
r"Run a workshop = conduct it.")
L(65, r"""
-> "Play a vital role in something" is a fixed expression meaning to be very important in it.
-> The sentence says libraries still "play a vital ____ in learning and community development".""",
{"building": "wrong — 'play a vital building' has no meaning.",
 "house": "wrong — 'play a house' is not an expression.",
 "role": "correct — play a vital role; this is the answer.",
 "rule": "wrong — 'rule' looks like 'role' but 'play a rule' is not an expression."},
r"Play a role (not rule).")
L(66, r"""
-> "Vitiate" (V-I-T-I-A-T-E) means to spoil or weaken the quality or legal force of something. It is spelt correctly.
-> The other three words have a wrong letter each.""",
{"Vitiate": "correct — properly spelt; this is the answer.",
 "Veraicity": "wrong — the correct spelling is 'Veracity' (truthfulness); there is no 'i' after 'a'.",
 "Vermelion": "wrong — the correct spelling is 'Vermilion' (a bright red colour).",
 "Varmine": "wrong — the correct spelling is 'Vermin' (harmful small animals or insects)."},
r"Vitiate ✓; Veracity, Vermilion, Vermin are the right forms of the others.")
L(67, r"""
-> The correct spelling is "sacrifice" — it ends in "-fice", with a "c".
-> In the sentence it is written as "sacrifise" (with an "s"), which is wrong.""",
{"dedication": "wrong — correctly spelt.",
 "sacrifise": "correct — misspelt; it should be 'sacrifice'; this is the answer.",
 "relentless": "wrong — correctly spelt.",
 "pandemic": "wrong — correctly spelt."},
r"Sacrifice ends in -fice (like office), not -fise.")
L(68, r"""
-> "Challenging" means difficult in a way that tests one's ability.
-> Its opposite is "simple" — easy to do or understand.""",
{"Onerous": "wrong — onerous means heavy and difficult, a synonym.",
 "Simple": "correct — simple = easy, the opposite of challenging; this is the answer.",
 "Taxing": "wrong — taxing means tiring and demanding, a synonym.",
 "Formidable": "wrong — formidable means very difficult to deal with, a synonym."},
r"Challenging ↔ simple (easy).")
L(69, r"""
-> The active sentence is a question in the present perfect — "Have + subject + past participle".
-> Passive pattern — "Has/Have + object + been + past participle + by + agent?" The helping verb agrees with the new subject.
-> "The vaccine" is singular, so "Has" is used — "Has the vaccine been administered …?" """,
{"Were the vaccine": "wrong — the tense is changed to simple past, and 'were' does not agree with 'the vaccine'.",
 "Have the vaccine": "wrong — 'have' does not agree with the singular subject 'the vaccine'.",
 "Has the vaccine": "correct — present perfect passive with a singular subject; this is the answer.",
 "The vaccine has": "wrong — it has statement word order, not question order."},
r"Have/Has + object + been + V3; singular 'vaccine' → Has.")
L(70, r"""
-> The active sentence is a question in the past continuous — "Were + subject + verb-ing".
-> Passive pattern — "Was/Were + object + being + past participle + by + agent?"
-> "Prayers" is plural, so "Were prayers being chanted by the monks …?" """,
{"Were prayers being chanted": "correct — past continuous passive; this is the answer.",
 "Were prayers chanted": "wrong — this is simple past passive; 'being' is missing.",
 "Had prayers been chanted": "wrong — this is past perfect passive.",
 "Are prayers being chanted": "wrong — this is present continuous passive."},
r"Past continuous passive = was/were + being + V3.")
L(71, r"""
-> The noun "attempt" takes the preposition "at" before the thing one is trying to achieve — "an attempt at something".
-> "Deepak made several attempts at the world record" means he tried several times to reach it.""",
{"for": "wrong — 'attempt for' is not the standard pattern.",
 "at": "correct — 'an attempt at the record' is the standard pattern; this is the answer.",
 "in": "wrong — 'attempts in the world record' is not used.",
 "about": "wrong — 'about' means concerning; it does not follow 'attempt'."},
r"Attempt at (a record, a target).")
L(72, r"""
-> The idiom is "to drag one's feet" — to delay doing something on purpose.
-> It always takes the plural "feet" and no preposition between "drag" and "their".""",
{"drag in their foot": "wrong — an extra 'in' and the singular 'foot'.",
 "drag with their feet": "wrong — the idiom has no 'with'.",
 "drag their feet": "correct — the standard form of the idiom; this is the answer.",
 "No improvement required": "wrong — 'drag their foot' is not the idiom."},
r"Drag one's feet = delay deliberately (always 'feet').")
L(73, r"""
-> "And they make a very good team" shows that the chairman and the officers agree with each other.
-> "In accord with" means in agreement or harmony with.""",
{"in conflict": "wrong — 'in conflict with' means disagreeing, the opposite of a good team.",
 "in doubt": "wrong — 'in doubt' is not followed by 'with the officers' and does not suit a good team.",
 "away": "wrong — 'away with' does not give any sensible meaning here.",
 "in accord": "correct — in accord with = in agreement with; this is the answer."},
r"Good team → in accord (agreement) with.")
L(74, r"""
-> A fraction is written with a plural denominator when the numerator is more than one — "three-fourths", not "three-fourth".
-> With a fraction the verb agrees with the noun after "of" — "the cake" is singular, so "has" is correct.""",
{"Three-fourth of the cake have": "wrong — 'three-fourth' is not corrected and 'have' does not agree with 'cake'.",
 "Three-fourths of the cake has": "correct — plural fraction and singular verb for 'the cake'; this is the answer.",
 "Three-fourths of the cake have": "wrong — the verb should be 'has' because 'cake' is singular.",
 "No improvement required": "wrong — 'three-fourth' needs to be corrected."},
r"Three-fourths (plural); verb follows the noun after 'of' → cake has.")
L(75, r"""
-> A modal verb (will, shall, can, may, must …) is always followed by the base form of the verb.
-> So "will comes" is wrong; it should be "will come" — "He will come to the office next week." """,
{"will": "wrong — 'will' is correctly used for a future action.",
 "comes": "correct — after 'will' the base form 'come' is needed; the error is here; this is the answer.",
 "to the office": "wrong — this part has no error.",
 "next week": "wrong — this part has no error."},
r"Modal + base verb: will come, never will comes.")
L(76, r"""
-> The verb "prefer" takes "to", not "than" — "prefer A to B".
-> Correct sentence — "I prefer reading to watching TV in the evenings." """,
{"prefer": "wrong — the verb itself is correctly used.",
 "reading": "wrong — the gerund 'reading' is correct after 'prefer'.",
 "than": "correct — 'than' should be 'to'; the error is here; this is the answer.",
 "watching TV": "wrong — the gerund 'watching' correctly matches 'reading'."},
r"Prefer … to … (never than).")
L(77, r"""
-> A person who watches an event without taking part in it is a "spectator".
-> The word comes from the Latin "spectare", to look at; "onlooker" has the same meaning.""",
{"Helper": "wrong — a helper takes part by assisting.",
 "Spectator": "correct — one who only looks on; this is the answer.",
 "Leader": "wrong — a leader guides others and takes part.",
 "Fighter": "wrong — a fighter takes part in the action."},
r"Spectator = one who only watches (spectacles help you see).")
L(78, r"""
-> "Arcane" means known or understood by very few people; mysterious or secret.
-> Its opposite is something known to everybody — "common".""",
{"Rare": "wrong — rare means not often found, close in sense to arcane.",
 "Uncommon": "wrong — uncommon means unusual, not the opposite.",
 "Common": "correct — common = known to all, the opposite of arcane; this is the answer.",
 "Exceptional": "wrong — exceptional means unusual or outstanding."},
r"Arcane (known to few) ↔ common (known to all).")
L(79, r"""
-> Sentence 1 introduces the Moon as the Earth's only natural satellite. P ("It reflects sunlight …") uses "It" for the Moon and follows first; R ("It moves around the Earth …") also uses "It" and continues.
-> S comes next — the phases are seen because the Moon moves around the Earth. Q (it controls the tides) is the last fact before the closing sentence 6. Order — P R S Q.""",
{"PQRS": "wrong — R (the Moon's movement) should come before S and Q, not between them.",
 "PRSQ": "correct — light, movement, phases, then tides; this is the answer.",
 "PQSR": "wrong — R with 'It' is left to the end, away from P.",
 "SRPQ": "wrong — S repeats 'The Moon' and cannot come straight after sentence 1 before the 'It' sentences."},
r"'It' sentences (P, R) follow sentence 1; phases (S) follow movement (R).")
L(80, r"""
-> Sentence 1 says a sniffer dog is trained. S ("It starts training when it is very young") follows at once, and P says what it learns in training.
-> Q tells where the trained dog works and R what it does there (alerts officers), leading to sentence 6. Order — S P Q R.""",
{"SPQR": "correct — training starts, what it learns, where it works, what it does; this is the answer.",
 "PRSQ": "wrong — the start of training (S) cannot come after the dog is already alerting officers (R).",
 "RPSQ": "wrong — R (alerting officers) cannot come before the training is described.",
 "QRSP": "wrong — the workplace (Q) cannot come before the training (S, P)."},
r"Training first (S, P), then work (Q, R).")
