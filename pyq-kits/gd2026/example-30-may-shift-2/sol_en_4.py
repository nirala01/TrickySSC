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
-> The sentence lists what a new language "opens up": opportunities for communication and for one more activity that needs another language.
-> The next sentence talks about connecting with people from different cultures, so the blank needs an activity that takes us to other places and people.
-> "Opportunities for communication and travel" is a natural, meaningful pair.""",
{"travel": "correct — knowing a language makes travelling to other countries easier; this is the answer.",
 "fashion": "wrong — learning a language does not open opportunities for fashion.",
 "cooking": "wrong — has no link with learning a language.",
 "fitness": "wrong — has no link with learning a language."},
r"Language → communication + travel.")
L(62, r"""
-> The sentence says we connect with people from different cultures and understand their ____ better.
-> What we understand about a culture are its ways of life — its customs and traditions.
-> "Understand their customs better" fits both the meaning and the plural form.""",
{"customs": "correct — the traditions and ways of a culture; this is the answer.",
 "computers": "wrong — machines have nothing to do with understanding a culture.",
 "clothes": "wrong — too narrow and not something a language helps us understand.",
 "seasons": "wrong — seasons are natural, not cultural."},
r"Cultures → customs.")
L(63, r"""
-> "Regular ____ and practice can lead to fluency" — the blank must be a good study habit that goes with practice.
-> Going over what has been learnt again and again — revision — builds fluency.
-> The word must be positive, because it leads to fluency.""",
{"noise": "wrong — noise disturbs learning.",
 "revision": "correct — regular revision with practice leads to fluency; this is the answer.",
 "mistakes": "wrong — regular mistakes do not lead to fluency.",
 "translation": "wrong — possible, but 'revision and practice' is the natural pair of study habits; translation alone does not build fluency."},
r"Fluency ← regular revision + practice.")
L(64, r"""
-> Apps, movies and talking with native speakers are described as "some ____ ways to improve".
-> The blank needs a positive adjective meaning "that work well".
-> "Effective" means producing the desired result — exactly what a way to improve should be.""",
{"boring": "wrong — negative; the sentence recommends these ways.",
 "active": "wrong — 'active ways to improve' is not the usual sense; the point is that they work.",
 "effective": "correct — ways that give good results; this is the answer.",
 "common": "wrong — says nothing about whether they help one improve."},
r"Ways to improve → effective (they work).")
L(65, r"""
-> "Over time, language learning becomes both fun and ____" — the word pairs with "fun", so it must be positive.
-> The passage ends on a happy note: effort brings benefits.
-> "Rewarding" means giving satisfaction or benefit.""",
{"rewarding": "correct — positive and pairs well with 'fun'; this is the answer.",
 "tiring": "wrong — negative; does not fit 'both fun and …'.",
 "expensive": "wrong — negative and off the point of the passage.",
 "lonely": "wrong — the passage is about connecting with people."},
r"Fun and … → a positive word → rewarding.")
L(66, r"""
-> The full idiom is "as I live and breathe".
-> It is used to stress how strongly the speaker feels, or to show surprise — as sure as I am alive.
-> The other three are not English idioms; only "breathe" completes the fixed phrase.""",
{"as I live and eat": "wrong — not an idiom.",
 "as I live and grow": "wrong — not an idiom.",
 "as I live and breathe": "correct — the fixed idiom; this is the answer.",
 "as I live and die": "wrong — not an idiom."},
r"Fixed phrase: as I live and breathe.")
L(67, r"""
-> "Devote" means to give one's time, energy or effort fully to something.
-> Example: She devoted her life to teaching.
-> The closest synonym is "dedicate".""",
{"Waste": "wrong — to use carelessly; almost the opposite.",
 "Dedicate": "correct — to give fully to a purpose; this is the answer.",
 "Ignore": "wrong — to pay no attention; an antonym.",
 "Delay": "wrong — to put off; unrelated."},
r"Devote = dedicate.")
L(68, r"""
-> "Optimistic" means hopeful and expecting good things to happen.
-> Its opposite is "pessimistic" — expecting the worst.
-> Cheerful, confident and hopeful are all close in meaning to optimistic.""",
{"Cheerful": "wrong — similar in meaning, not opposite.",
 "Pessimistic": "correct — expecting bad results; this is the answer.",
 "Confident": "wrong — similar in meaning, not opposite.",
 "Hopeful": "wrong — a synonym of optimistic."},
r"Optimist ↔ pessimist.")
L(69, r"""
-> "Streaming" means flowing continuously, like water in a stream.
-> The opposite of flowing water is still water that does not move — "stagnant".
-> Flowing and pouring are synonyms; draining is water moving out, which is still movement.""",
{"Flowing": "wrong — a synonym of streaming.",
 "Stagnant": "correct — not flowing, still; this is the answer.",
 "Draining": "wrong — still a kind of flowing (out).",
 "Pouring": "wrong — also means flowing."},
r"Streaming (moving) ↔ stagnant (still).")
L(70, r"""
-> The active sentence is a simple future question: "Will + subject + V1 + object?"
-> Simple future passive question: Will + object + be + V3 + by + subject?
-> So: "Will the desert be visited by the tourists during summer?" (simple future passive).""",
{"Has the desert been": "wrong — present perfect tense.",
 "Is the desert visited": "wrong — simple present tense.",
 "Was the desert visited": "wrong — simple past tense.",
 "Will the desert be visited": "correct — will + be + V3, tense kept; this is the answer."},
r"Will + V1 → will + be + V3.")
L(71, r"""
-> "Were being served" is the past continuous passive (was/were + being + V3).
-> In active voice it becomes the past continuous: subject + was/were + V-ing.
-> The doer "the hotel staff" becomes the subject: "The hotel staff were serving refreshments to the guests when the programme began" (past continuous).""",
{"The hotel staff served": "wrong — simple past; the continuous sense is lost.",
 "The hotel staff were serving": "correct — past continuous kept; this is the answer.",
 "The hotel staff had served": "wrong — past perfect; changes the time relation.",
 "The hotel staff serve refreshments": "wrong — simple present tense."},
r"Were being + V3 → were + V-ing.")
L(72, r"""
-> To give the reason or cause for an action we use "for": for several reasons, for this reason.
-> "The CEO decided to quit the job for several reasons" is the correct expression.
-> "About", "with" and "of" do not express a reason in this sentence.""",
{"about": "wrong — means 'concerning', not a reason.",
 "with": "wrong — shows company or means, not a reason.",
 "of": "wrong — 'of several reasons' is not used to give a cause here.",
 "for": "correct — 'for … reasons' gives the cause; this is the answer."},
r"Reason → for (for several reasons).")
L(73, r"""
-> The verb is "cope with" (to deal successfully with a difficulty); "cope up with" is a common error.
-> So "unable to cope up with" should be "unable to cope with".
-> "Unable" is followed by "to + verb", not "for + -ing".""",
{"unable to cope with": "correct — removes the extra 'up'; this is the answer.",
 "not able to cope up with": "wrong — still has the wrong 'up'.",
 "unable for coping with": "wrong — 'unable' takes 'to + verb', not 'for + -ing'.",
 "No improvement required": "wrong — 'cope up with' is incorrect."},
r"Cope with — never 'cope up with'.")
L(74, r"""
-> The fixed phrase is "on the spur of the moment" — suddenly, without planning.
-> The sentence means she acted suddenly, though she is normally calm.
-> No other preposition is used with this phrase.""",
{"in": "wrong — 'in the spur of the moment' is not idiomatic.",
 "on": "correct — on the spur of the moment; this is the answer.",
 "by": "wrong — not used with this phrase.",
 "for": "wrong — not used with this phrase."},
r"On the spur of the moment = suddenly.")
L(75, r"""
-> "Facile promises" are promises made too easily, without real thought — which fits "unlikely to ever be fulfilled".
-> "Appease the crowds" means to calm or satisfy them, which is what such a speech tries to do.
-> The underlined part is already correct and meaningful, so no improvement is needed.""",
{"aggravating promises that seemed to placate": "wrong — 'aggravating' (annoying) does not fit promises meant to please.",
 "frugal promises that seemed to facilitate": "wrong — 'frugal' (thrifty) and 'facilitate the crowds' make no sense.",
 "fervent promises that seemed to enervate": "wrong — 'enervate' means to weaken, the opposite of appease.",
 "No improvement required": "correct — 'facile … appease' already fits the meaning; this is the answer."},
r"Easy, empty promises (facile) to calm the crowd (appease) → no change.")
L(76, r"""
-> "Bilingual" describes a person who can speak two languages (bi = two, lingua = tongue).
-> A person who speaks many languages is a "multilingual" or "polyglot".
-> A linguist studies language; a translator and an interpreter change one language into another.""",
{"Bilingual": "correct — speaks two languages; this is the answer.",
 "Linguist": "wrong — a person who studies language scientifically.",
 "Translator": "wrong — changes written text from one language to another.",
 "Interpreter": "wrong — changes spoken words from one language to another."},
r"Bi = two → bilingual.")
L(77, r"""
-> A person who believes anything easily and is easily fooled is "gullible".
-> Example: The gullible man believed the fake message and lost money.
-> Its opposite is "skeptical" (doubting).""",
{"Clever": "wrong — clever people are not easily fooled.",
 "Gullible": "correct — easily believes anything; this is the answer.",
 "Skeptical": "wrong — doubting; the opposite.",
 "Sensible": "wrong — showing good judgement."},
r"Easily fooled = gullible.")
L(78, r"""
-> "Salt of the earth" describes a very good, honest and dependable person.
-> The phrase comes from the Bible (Sermon on the Mount), where good people are called the salt of the earth.
-> Example: Our village teacher is the salt of the earth.""",
{"A very good and honest person": "correct — the meaning of the idiom; this is the answer.",
 "To plan ahead": "wrong — unrelated.",
 "To travel far": "wrong — unrelated.",
 "To speak indirectly": "wrong — that is 'to beat around the bush'."},
r"Salt of the earth = a good, honest person.")
L(79, r"""
-> Sentence 1 says the Sun gives light and warmth. P ("It helps plants grow …") follows naturally — the first use of its light.
-> Q widens it: "It gives energy to all living things".
-> R adds the Sun's control of weather and seasons, and S sums up: without the Sun life cannot exist — leading to 6, "the source of life". Order: PQRS.""",
{"PSRQ": "wrong — S is a summing-up line and cannot come second.",
 "PQRS": "correct — plants → all living things → weather → no life without it; this is the answer.",
 "QPRS": "wrong — plants (a specific case) should come before 'all living things'.",
 "PSQR": "wrong — S cannot come before Q and R."},
r"Plants (P) → all life (Q) → weather (R) → no life without the Sun (S).")
L(80, r"""
-> Sentence 1 says discipline "first" helps build good habits. P continues with how: managing time and avoiding laziness.
-> Q (staying focused on goals) and R (being responsible) add more benefits.
-> S (better performance in studies, work and life) is the result that leads to 6, "Finally, it leads us to success". Order: PQRS.""",
{"PQRS": "correct — habits → time → focus → responsibility → performance → success; this is the answer.",
 "PSRQ": "wrong — S is the result and should come just before 6.",
 "PQSR": "wrong — S must come last, before 'Finally'.",
 "QRPS": "wrong — P, about daily habits and time, follows sentence 1 directly."},
r"Time (P) → focus (Q) → responsibility (R) → performance (S) → success (6).")
