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

L(61, r"""-> The idiom “the world is your oyster” means that you have many opportunities in front of you and are free to do whatever you want or go wherever you want.
-> It comes from Shakespeare's The Merry Wives of Windsor: an oyster may hold a pearl, so the whole world is like a shell waiting to be opened.
-> Example: "You have just graduated with top marks — the world is your oyster." """,
{"One's entire outlook": "wrong — this describes a life turned upside down, usually for the worse.",
 "To drastically": "wrong — this is the meaning of “turn one's world upside down”.",
 "Said to acknowledge": "wrong — this describes a warning about a likely bad result, as in “famous last words”.",
 "You have a world of opportunities": "correct — it matches the idiom: endless opportunities and the freedom to use them."},
r"Oyster holds a pearl → the world holds chances for you.")
L(62, r"""-> “Renew” means to make something new or fresh again, or to extend it for a further period (renew a licence).
-> “Refresh” also means to give new strength or freshness to something, so it is the closest synonym.
-> The other options mean ending or damaging something, which is close to the opposite.""",
{"Cancel": "wrong — to cancel is to end something, the opposite of renewing it.",
 "Destroy": "wrong — to destroy is to ruin completely.",
 "Refresh": "correct — to make fresh or new again, like renew.",
 "Break": "wrong — to break is to damage or interrupt, not to renew."},
r"Renew = re + new = make fresh again = refresh.")
L(63, r"""-> The sentence has four underlined words; only one is spelt wrongly.
-> The correct spelling is “electricity”: e-lec-tri-ci-ty, with a c (not an s) before the -ity ending.
-> Words ending in -ic keep the c before -ity: electric → electricity, public → publicity.""",
{"electrisity": "misspelt — the correct form is “electricity”.",
 "gridlock": "correctly spelt — a total jam that stops movement.",
 "threaten": "correctly spelt — to put at risk.",
 "ability": "correctly spelt — power or skill to do something."},
r"electric + ity = electricity — the c stays.")
L(64, r"""-> The task is to find the word that is spelt wrongly.
-> The correct spelling is “quiver” (a case for arrows, or to tremble); English words do not use “w” after “qui-” in this word.
-> The other three words are spelt correctly.""",
{"Quiwer": "misspelt — the correct spelling is “quiver”.",
 "quarter": "correctly spelt — one of four equal parts.",
 "Query": "correctly spelt — a question.",
 "quench": "correctly spelt — to satisfy thirst or put out a fire."},
r"An archer's arrows go in a quiver (v, not w).")
L(65, r"""-> “Recognize” means to identify someone or something you have seen before, or to accept and acknowledge something.
-> Its antonym should mean to pay no attention to or refuse to notice.
-> “Ignore” means exactly that, so it is the opposite.""",
{"Identify": "wrong — a synonym of recognize.",
 "Ignore": "correct — to deliberately not notice, the opposite of recognize.",
 "Acknowledge": "wrong — a synonym in the sense of accepting or admitting.",
 "Know": "wrong — close in meaning to recognize, not opposite."},
r"Recognize = notice/accept ↔ Ignore = refuse to notice.")
L(66, r"""-> Homonyms are words with the same spelling or sound but different meanings.
-> “Rose” can be a noun (the flower) or the past tense of the verb “rise” (got up, went up, increased).
-> Only a sentence where “rose” is something that grows in a garden and has a smell uses the flower meaning.""",
{"She rose early": "wrong — “rose” here means got up (past tense of rise).",
 "The rose in the garden": "correct — a rose that smells sweet in a garden is the flower.",
 "His courage rose": "wrong — “rose” here means increased.",
 "The crowd rose": "wrong — “rose” here means stood up or rebelled."},
r"Rose with “the … smells” = flower; rose after a subject as a verb = rise in the past.")
L(67, r"""-> The phrase describes practical good sense together with the drive to take action.
-> “Gumption” means shrewd common sense and initiative (resourcefulness).
-> Example: "She had the gumption to fix the leak herself instead of waiting for help." """,
{"Contrition": "wrong — deep regret for doing something wrong.",
 "Equanimity": "wrong — calmness of mind, especially under stress.",
 "Gumption": "correct — shrewd common sense and initiative.",
 "Travesty": "wrong — a ridiculous or shocking misrepresentation of something."},
r"Gumption = guts + good sense.")
L(68, r"""-> The active sentence has a reporting verb (believe) followed by a that-clause (she will marry soon).
-> Such sentences are made passive impersonally: “It + is/are + past participle + that …”, keeping the tense of the reporting verb (present “believe” → “is believed”).
-> The that-clause keeps its own tense: “she will marry soon”. The personal form would be “She is believed to be marrying soon”.""",
{"She is believed to be marry": "wrong — “to be marry” is ungrammatical.",
 "It is believed that she will marry": "correct — present tense kept, that-clause unchanged.",
 "It was believed": "wrong — the tense changes to past, and “would” replaces “will”.",
 "She will marry soon people": "wrong — this only reorders the active sentence; it is not passive."},
r"People believe that … → It is believed that …")
L(69, r"""-> The active question is in the simple past: How (Wh-word) + did + subject (Iago) + verb (manipulate) + object (Othello)?
-> In the passive, the object becomes the subject: How + was + Othello + manipulated + by Iago?
-> “Did” in the past becomes “was” with a singular subject, followed by the past participle.""",
{"How was Iago manipulated by Othello": "wrong — the roles are reversed; Iago is the doer.",
 "How was Othello manipulated by Iago": "correct — the object becomes the subject, past tense kept.",
 "How is Othello manipulated by Iago": "wrong — the tense changes to the present.",
 "How did Othello manipulate Iago": "wrong — still active, and the roles are reversed."},
r"Did + V (past) → was/were + V3; object first, “by” + doer last.")
L(70, r"""-> The fixed phrase is “in love with someone”.
-> The sentence is a relative clause with the preposition at the end: “the woman (whom) Pruthwiraj was in love with”.
-> So the blank needs “with”.""",
{"of": "wrong — “in love of” is not idiomatic.",
 "for": "wrong — “in love for” is not used; “love for someone” works only without “in”.",
 "in": "wrong — “in love in” makes no sense.",
 "with": "correct — “be in love with someone”."},
r"Fall in love WITH, be in love WITH.")
L(71, r"""-> The verb “translate” takes the preposition “into” when something is changed into another form: translated into action, into English.
-> “For the welfare of society” is the correct phrase for the purpose.
-> So the underlined part needs only “in” changed to “into”.""",
{"translated to practical application in": "wrong — “translated to” and “in the welfare” are both unidiomatic.",
 "translated as practical application for welfare of the": "wrong — “translated as” changes the meaning and “welfare of the society” is unidiomatic.",
 "translated into practical application for the welfare": "correct — “translated into” plus “for the welfare of society”.",
 "No improvement required": "wrong — “translated in” is an error."},
r"Translate INTO (a form/language); welfare OF society, FOR its benefit.")
L(72, r"""-> S1 shows Ratan bringing the hookah; B follows because “Taking it from her” refers to the hookah, and the postmaster asks about her mother.
-> C (she had lots to tell him) answers that question; A then says she remembered her father more, and D describes the father's evening returns.
-> S2 (“As she talked …”) closes the story, so the order is B, C, A, D.""",
{"ADBC": "wrong — A talks about her father before any question about her family.",
 "BDAC": "wrong — D's “He” would refer to the postmaster, not her father.",
 "CABD": "wrong — C has nothing to answer before B's question.",
 "BCAD": "correct — hookah taken (B), she talks (C), father loved her more (A), his evening returns (D)."},
r"Find the link words: “it” (hookah) → B after S1; “He” in D needs A's father first.")
L(73, r"""-> S1 says the Chief came to inspect the line; C gives the reason — important personages were coming in three days.
-> A explains that they were conducting an inquiry, so everything had to be put in order; D lists the repair work done.
-> B (the neighbour's wife sent her old man out to weed) adds one more preparation, and S2 sums up that Semyon worked for a whole week: C, A, D, B.""",
{"ACBD": "wrong — A's “They” has no antecedent before C names the personages.",
 "BCAD": "wrong — the neighbour's weeding cannot come before the reason for the work.",
 "CADB": "correct — reason (C), inquiry (A), repairs (D), neighbour's weeding (B).",
 "DACB": "wrong — the repairs (D) cannot come before the reason (C)."},
r"Reason → purpose → work done → extra detail → summary.")
L(74, r"""-> The underlined part “were already difficult, became even more complicated” is grammatical and clear.
-> “Already” shows the negotiations were difficult before, and “even more complicated” is the correct comparative.
-> None of the options improves it.""",
{"were so difficult became more complexed": "wrong — “complexed” is not a word and the comma is missing.",
 "were already difficult, got complicated more and more": "wrong — “more and more” is misplaced and unidiomatic here.",
 "were now complicated, felt more difficult": "wrong — it changes the meaning and is awkward.",
 "No improvement required": "correct — the original part is already correct."},
r"Already + even more = correct comparison; leave it.")
L(75, r"""-> The idiom is “make do with something”: to manage with whatever is available.
-> “Make up with” means to become friends again after a quarrel, which does not fit fixing a repair without tools.
-> “Make due” is a common misspelling of the idiom.""",
{"they had to make it with": "wrong — “make it with” is not the idiom.",
 "they had to make due with": "wrong — “due” is a spelling error for “do”.",
 "they had to make do with": "correct — manage with what is available.",
 "No improvement required": "wrong — “make up with” has a different meaning."},
r"Make DO with = manage with what you have.")
L(76, r"""-> The passage says India's economic impact is still smaller than that of the US, the EU or China.
-> It adds that India can learn from other countries but also needs to find solutions that work for its own situation.
-> So the main challenge is finding context-specific solutions.""",
{"Need for context-specific": "correct — “solutions that work for its own situation”.",
 "Dependence on foreign": "wrong — foreign investment is not mentioned.",
 "Absence of global": "wrong — the passage says global competition is fierce.",
 "Lack of population": "wrong — India has a large population."},
r"“Solutions that work for its own situation” = context-specific.")
L(77, r"""-> The passage says India would benefit from a long-term regulatory framework that encourages collaboration.
-> It contrasts this with relying on a top-down model.
-> So a long-term collaborative framework is suggested.""",
{"Strict top-down model": "wrong — the passage advises against relying on it.",
 "Long-term collaborative framework": "correct — matches the passage word for word.",
 "Complete removal of regulations": "wrong — the passage wants better regulation, not none.",
 "Short-term political framework": "wrong — it asks for a long-term framework and criticises political agendas."},
r"Long-term + collaboration, not top-down.")
L(78, r"""-> The second paragraph says regulations are meant to achieve positive results but are often used to support political agendas.
-> It also says they often ignore their effect on jobs and growth.
-> So the commonly associated problem is serving political agendas.""",
{"They always boost economic growth": "wrong — the passage says they often ignore growth.",
 "They eliminate market protection": "wrong — the passage says they sometimes protect local markets.",
 "They often serve political agendas": "correct — “often used to support political agendas”.",
 "They guarantee job creation": "wrong — they often do not consider their effect on jobs."},
r"Paragraph 2, line 1: regulations → political agendas.")
L(79, r"""-> The passage says regulations sometimes protect local markets but can limit future prosperity for more people.
-> It adds that regulations tend to create unexpected problems.
-> So the unintended consequence it stresses is limiting future prosperity for more people.""",
{"Increased global competitiveness": "wrong — not described as a consequence of regulation.",
 "Complete elimination of local markets": "wrong — the passage says they protect local markets.",
 "Guaranteed environmental progress": "wrong — this is what regulations should aim for, not a consequence.",
 "Limiting future prosperity": "correct — “can limit future prosperity for more people”."},
r"Protect local markets today → limit prosperity tomorrow.")
L(80, r"""-> The last paragraph says regulations should act as catalysts for genuine social and environmental progress.
-> They should also empower citizens to build better economic futures.
-> So their main objective is to help improve society and the environment.""",
{"To limit trade": "wrong — trade limits are not mentioned as a goal.",
 "To keep control over politics": "wrong — the passage criticises political use of regulation.",
 "To help improve society": "correct — “catalysts for genuine social and environmental progress”.",
 "To reduce people participation": "wrong — they should empower citizens, not reduce participation."},
r"Last paragraph: catalysts for social and environmental progress.")
