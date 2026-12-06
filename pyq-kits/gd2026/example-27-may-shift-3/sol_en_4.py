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
-> We need the one word spelt correctly.
-> A yoke is the wooden bar that joins two oxen; figuratively it means a burden or bond ("the yoke of slavery").
-> The other three break the spelling of common words that also begin with "y".""",
{"Yeild": "wrong — the correct spelling is 'yield' (i before e).",
 "Yaern": "wrong — the correct spelling is 'yearn' (to long for).",
 "Yoke": "correct — 'yoke' is spelt correctly; this is the answer.",
 "Yiest": "wrong — the correct spelling is 'yeast'."},
r"Yield, yearn, yeast, yoke — only 'Yoke' is spelt right.")
L(62, r"""
-> Four words are underlined; one of them is misspelt.
-> The adjective meaning "absolutely necessary" is spelt "indispensable" — it ends in -able, not -ible.""",
{"indispensible": "misspelt — the correct form is 'indispensable'; this is the answer.",
 "transformative": "spelt correctly — able to cause a big change.",
 "strategic": "spelt correctly — relating to a long-term plan.",
 "premature": "spelt correctly — happening too early."},
r"Indispens-ABLE (like 'dispensable').")
L(63, r"""
-> "Confirm" means to show that something is true.
-> Its opposite is to prove that something is false — "refute".""",
{"Corroborate": "wrong — it means to confirm with evidence; a synonym.",
 "Substantiate": "wrong — it means to prove with evidence; a synonym.",
 "Refute": "correct — to refute is to prove false, the opposite of confirm; this is the answer.",
 "Validate": "wrong — it means to confirm or approve; a synonym."},
r"Confirm ↔ refute.")
L(64, r"""
-> The active sentence is in the simple present tense ("issues") with a habitual phrase "every year".
-> Simple present passive = am/is/are + past participle: "New guidelines are issued by the health minister …".""",
{"New guidelines are issued": "correct — simple present passive keeps the tense of 'issues'; this is the answer.",
 "New guidelines have been issued": "wrong — present perfect passive changes the tense.",
 "New guidelines are being issued": "wrong — present continuous passive changes the tense.",
 "New guidelines were issued": "wrong — simple past passive changes the tense."},
r"Simple present 'issues' → are issued.")
L(65, r"""
-> The active sentence is in the past perfect tense ("had finished").
-> Past perfect passive = had been + past participle: "Her homework had been finished by her before dinner".""",
{"Her homework had finished by her": "wrong — 'been' is missing, so it is not passive.",
 "Her homework was finished before dinner.": "wrong — simple past passive; the tense changes.",
 "Her homework had been finished by her": "correct — had been + finished keeps the past perfect; this is the answer.",
 "Her homework has been finished": "wrong — present perfect passive; the tense changes."},
r"Had + V3 → had been + V3.")
L(66, r"""
-> The phrasal verb "put up with" means to tolerate or bear.
-> Harish could not tolerate his younger brother's misbehaviour, so "put up with" fits.""",
{"in": "wrong — 'put in with' is not a phrasal verb meaning tolerate.",
 "up": "correct — 'put up with' = tolerate; this is the answer.",
 "for": "wrong — 'put for with' is not English.",
 "out": "wrong — 'put out' means to extinguish or inconvenience; 'put out with' does not mean tolerate."},
r"Put up with = tolerate.")
L(67, r"""
-> "Held back" means kept from moving forward or restrained, used for people or feelings.
-> For an event being delayed, the phrasal verb is "held up": the talks were delayed for several hours.""",
{"held up for several hours": "correct — 'held up' = delayed; this is the answer.",
 "held on for several hours": "wrong — 'hold on' means to wait or to grip.",
 "held behind for several hours": "wrong — 'held behind' is not a standard phrasal verb.",
 "No improvement required": "wrong — 'held back' does not mean delayed, so the sentence needs improvement."},
r"Delayed = held up.")
L(68, r"""
-> "Appeal against" is used for asking a higher court to change a decision.
-> The convict asked the court to cancel the death sentence, so he appealed against it.""",
{"for": "wrong — 'appeal for' means to ask for something (appeal for help).",
 "by": "wrong — 'appealed by the death sentence' makes no sense.",
 "against": "correct — one appeals against a sentence or verdict; this is the answer.",
 "after": "wrong — 'after' shows time, not the object of the appeal."},
r"Appeal against a decision; appeal for help.")
L(69, r"""
-> In "look forward to", "to" is a preposition, so it is followed by a gerund (-ing form).
-> "Looked forward to perform" is wrong; the correct form is "looked forward to performing".""",
{"eagerly looked forward for performing": "wrong — the phrase is 'look forward to', not 'for'.",
 "eagerly looked forward to performing": "correct — to + gerund after 'look forward'; this is the answer.",
 "was eagerly looking forward to perform": "wrong — the base verb 'perform' is still wrong after 'to'.",
 "No improvement required": "wrong — 'to perform' is an error."},
r"Look forward to + V-ing.")
CL = r"""-> The passage describes the variety of flowers — orchids, lilies, lotus and carnations — and what each is admired for."""
L(70, CL + r"""
-> Blank (A): flowers "in their astounding diversity" show the peak of nature's ___ — a word for complex detail is needed.""",
{"intricacy": "correct — intricacy means detailed complexity, matching 'astounding diversity'; this is the answer.",
 "simplicity": "wrong — diversity and specialised mechanisms do not show simplicity.",
 "uniformity": "wrong — uniformity is the opposite of diversity.",
 "fragility": "wrong — the sentence is about variety, not weakness."},
r"Astounding diversity → intricacy.")
L(71, CL + r"""
-> Blank (B): flowers are grown for "aesthetic and ___ purposes" — the word should contrast with beauty (practical use).""",
{"decorative": "wrong — decorative means the same as aesthetic, so the pair would repeat itself.",
 "addictive": "wrong — flowers are not grown for addictive purposes.",
 "therapeutic": "wrong — possible, but the pair 'aesthetic and ___' contrasts beauty with usefulness in general.",
 "utilitarian": "correct — utilitarian means practical, contrasting with aesthetic; this is the answer."},
r"Aesthetic (beauty) vs utilitarian (use).")
L(72, CL + r"""
-> Blank (C): orchids are a subject of fascination ___ botanists and horticulturists "alike" — a preposition for a group is needed.""",
{"on": "wrong — 'fascination on' is not idiomatic.",
 "by": "wrong — 'fascination by botanists' is not correct English.",
 "among": "correct — 'among' is used for a group of people; this is the answer.",
 "to": "wrong — 'fascination to botanists' is not idiomatic."},
r"A subject of fascination among a group.")
L(73, CL + r"""
-> At (D) the lily is known for its elegance and symbolism — it stands for ideas such as purity and is used in religious contexts.""",
{"Practical use": "wrong — symbolism is not about practical use.",
 "Representation of ideas or qualities": "correct — symbolism is the use of something to represent ideas or qualities; this is the answer.",
 "Physical appearance": "wrong — appearance is covered by 'elegance', not symbolism.",
 "Scientific classification": "wrong — that is taxonomy, not symbolism."},
r"Symbolism = something standing for an idea.")
L(74, CL + r"""
-> At (E) the lotus is renowned for blooming unscathed through muddy waters — it is widely known for this.""",
{"Ignored": "wrong — ignored is the opposite of renowned.",
 "Disputed": "wrong — disputed means argued about.",
 "Famous": "correct — renowned means famous or celebrated; this is the answer.",
 "Neglected": "wrong — neglected is opposite in sense."},
r"Renowned = famous.")
L(75, r"""
-> The sentence has "yesterday", which fixes a definite past time.
-> The present perfect ("have visited") cannot be used with a definite past time; the simple past is needed: "I visited my friend yesterday".""",
{"have": "error — 'have' makes it present perfect, which cannot go with 'yesterday'; this is the answer.",
 "visited": "no error — 'visited' is the correct simple past form once 'have' is removed.",
 "my friend": "no error — the object is correct.",
 "yesterday": "no error — the time word is fine; it is the tense that must change."},
r"Yesterday / last week / ago → simple past, never present perfect.")
L(76, r"""
-> We need one word for a person who talks too much, especially about trivial things.
-> "Garrulous" means excessively talkative, especially on unimportant matters.""",
{"Verbose": "wrong — verbose means using more words than needed, usually in writing or speech style, not chattering about trivia.",
 "Repetitive": "wrong — repetitive means repeating the same thing; it is not a word for a talkative person.",
 "Loquacious": "wrong — loquacious means talkative, but without the sense of trivial chatter.",
 "Garrulous": "correct — garrulous = talking too much about trivial things; this is the answer."},
r"Garrulous = chatterbox about trivial things.")
L(77, r"""
-> "Diaphanous" describes fabric so fine and light that it is almost see-through.
-> Its antonym is something that does not let light pass — "opaque".""",
{"Clear": "wrong — clear is close to diaphanous in meaning.",
 "Opaque": "correct — opaque means not see-through, the opposite of diaphanous; this is the answer.",
 "Transparent": "wrong — transparent is a synonym.",
 "Translucent": "wrong — translucent (letting some light through) is close in meaning."},
r"Diaphanous (see-through) ↔ opaque.")
L(78, r"""
-> The article depends on the sound that follows: "an" before a vowel sound, "a" before a consonant sound.
-> "Effective" begins with a vowel sound, so "a effective one" must be "an effective one".""",
{"The committee was": "no error — a collective noun acting as one body takes 'was'.",
 "unable to decide": "no error — correct verb phrase.",
 "whether the plan was": "no error — 'decide whether' is the correct form.",
 "a effective one": "error — it should be 'an effective one'; this is the answer."},
r"An before a vowel sound: an effective, an hour.")
L(79, r"""
-> Sentence 1 introduces Raju as a poor village boy; sentence 6 says poverty cannot stop learning.
-> P (walked many miles to school) begins his school story; Q (no shoes, never missed a class) adds to the hardship of P.
-> S (studied hard, listened to teachers) follows his attendance, and R (made everyone proud) is the result before the conclusion.
-> So the order is P, Q, S, R.""",
{"PQSR": "correct — journey, hardship, effort, result; this is the answer.",
 "PRSQ": "wrong — R (everyone proud) cannot come before his effort in S.",
 "QRSP": "wrong — Q's 'never missed a single class' needs P's school journey first.",
 "QPRS": "wrong — R before S puts the result before the effort."},
r"Journey → hardship → study → pride.")
L(80, r"""
-> Sentence 1 says health issues start with small symptoms; sentence 6 says early care can stop them.
-> P (if ignored, symptoms grow stronger) follows directly from the small symptoms.
-> Q (the body loses energy and balance) and R (daily activities become difficult) show the worsening, and S (serious illness when treatment is delayed) is the final stage.
-> So the order is P, Q, R, S.""",
{"PQRS": "correct — symptoms grow, body weakens, daily life suffers, illness develops; this is the answer.",
 "RQPS": "wrong — R cannot come before P; the symptoms must grow first.",
 "QRPS": "wrong — 'then' in Q needs P before it.",
 "PRSQ": "wrong — Q (body losing energy) cannot come after serious illness in S."},
r"Ignore → weaker → daily life hit → serious illness.")
