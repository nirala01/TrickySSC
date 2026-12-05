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

CL = r"""-> The passage is advice for a job interview: show your strengths, prepare beforehand, dress well, answer carefully and follow up politely."""
L(61, CL + r"""
-> Blank (1): an interview gives candidates a chance to "show their ___" to the employer.""",
{"salary": "wrong — candidates do not show their salary; salary is offered by the company.",
 "skills": "correct — an interview lets candidates show their skills and abilities; this is the answer.",
 "mistakes": "wrong — no one goes to an interview to show mistakes.",
 "office": "wrong — candidates do not have an office to show."},
r"Interview = a chance to show your skills.")
L(62, CL + r"""
-> Blank (2): before the interview it is important to ___ the company's background and prepare answers.""",
{"clean": "wrong — you cannot clean a company's background.",
 "ask": "wrong — 'ask the company's background' is not idiomatic; you ask about something.",
 "research": "correct — to research the company's background means to find out about it; this is the answer.",
 "write": "wrong — candidates do not write the company's background."},
r"Research the company before the interview.")
L(63, CL + r"""
-> Blank (3): dressing ___ creates a good first impression, so the word must describe a good way of dressing.""",
{"poorly": "wrong — dressing poorly creates a bad impression.",
 "casually": "wrong — casual dress is not the usual choice for making a good impression at an interview.",
 "professionally": "correct — dressing professionally creates a good first impression; this is the answer.",
 "quietly": "wrong — 'quietly' describes sound, not the way one dresses."},
r"Dress professionally for a good first impression.")
L(64, CL + r"""
-> Blank (4): candidates should speak clearly, stay calm and ___ the interviewer's questions carefully.
-> The adverb "carefully" goes naturally with paying attention to the questions before replying.""",
{"ignore": "wrong — ignoring questions is the opposite of good interview behaviour.",
 "answer": "wrong — answering is also expected, but 'carefully' with the questions points to attention first; the official key is 'listen to'.",
 "guess": "wrong — candidates do not guess the questions.",
 "listen to": "correct — listen to the questions carefully before replying; this is the answer."},
r"Listen to the questions carefully.")
L(65, CL + r"""
-> Blank (5): a thank-you email afterwards shows ___ and professionalism — a positive quality is needed.""",
{"interest": "correct — a follow-up email shows continued interest in the job; this is the answer.",
 "boredom": "wrong — a thank-you note does not show boredom.",
 "fear": "wrong — it does not show fear.",
 "silence": "wrong — sending an email is the opposite of silence."},
r"Thank-you email = interest + professionalism.")
L(66, r"""
-> We need the one word spelt correctly.
-> Ulterior means hidden or beyond what is obvious (as in "an ulterior motive").""",
{"Umberage": "wrong — the correct spelling is 'umbrage' (offence).",
 "Unduliate": "wrong — the correct spelling is 'undulate' (to move in waves).",
 "Uncooth": "wrong — the correct spelling is 'uncouth' (rude, lacking manners).",
 "Ulterior": "correct — spelt correctly; this is the answer."},
r"Umbrage, undulate, uncouth, ulterior.")
L(67, r"""
-> The sentence has four underlined words; one of them is misspelt.
-> "Consensus" (general agreement) comes from "consent" — it is spelt with an s, never with a c in the middle.""",
{"emphasised": "wrong — 'emphasised' is the correct British spelling (American: emphasized).",
 "reconciliation": "wrong — 'reconciliation' is spelt correctly.",
 "concensus": "correct — misspelt; the right spelling is 'consensus'. This is the answer.",
 "constitutional": "wrong — 'constitutional' is spelt correctly."},
r"Consensus — think 'consent', two s's, no c.")
L(68, r"""
-> "Certain" means sure or definite, with no doubt.
-> Its opposite is a word that means uncertain.""",
{"Definite": "wrong — a synonym of certain.",
 "Doubtful": "correct — doubtful means not certain; this is the antonym.",
 "Positive": "wrong — 'positive' (sure) is a synonym here.",
 "Sure": "wrong — a synonym of certain."},
r"Certain ↔ doubtful.")
L(69, r"""
-> The active sentence is in the past perfect tense: had + V3 (had finished).
-> Past perfect passive: object + had been + V3 + by + subject → The renovation project had been finished by them before the grand opening.""",
{"The renovation project has been finished": "wrong — 'has been' is present perfect; the tense changes.",
 "The renovation project was finished": "wrong — 'was finished' is simple past; the tense changes.",
 "The renovation project had been finishing": "wrong — passive needs the past participle 'finished', not 'finishing'.",
 "The renovation project had been finished": "correct — had been + V3 keeps the past perfect; this is the answer."},
r"Past perfect passive: had been + V3.")
L(70, r"""
-> "Did they miss …?" is a simple past question.
-> Simple past passive question: Was/Were + object + V3 + by + subject? "The last train" is singular, so "Was".""",
{"Had the last train missed": "wrong — wrong tense, and the passive needs 'been'.",
 "Were the last train missed": "wrong — 'train' is singular, so 'was', not 'were'.",
 "Is the last train missed": "wrong — 'is' is present tense.",
 "Was the last train missed": "correct — was + V3 for a singular subject in the past; this is the answer."},
r"Did + V1 → Was/Were + V3.")
L(71, r"""
-> "Learn by heart" is a fixed phrase meaning to memorise.
-> So the teacher advised them to learn the poem by heart.""",
{"in": "wrong — 'learn in heart' is not used.",
 "by": "correct — 'by heart' means from memory; this is the answer.",
 "for": "wrong — 'learn for heart' is not English.",
 "about": "wrong — 'about heart' changes the meaning."},
r"Learn by heart = memorise.")
L(72, r"""
-> After "insist that", "suggest that", "demand that", formal English uses the base form of the verb (the subjunctive), with no "is" or "should" needed.
-> So: "The manager insisted that the report be submitted by tomorrow." "By" (not "on") is used with a deadline.""",
{"to be submitted by": "wrong — 'that the report to be submitted' has no proper verb.",
 "be submitted by": "correct — subjunctive 'be' after 'insisted that'; this is the answer.",
 "is submitted on": "wrong — still uses 'is', and 'on tomorrow' is wrong.",
 "No improvement required": "wrong — 'is to be' is not the subjunctive form needed after 'insisted that'."},
r"Insist/suggest/demand that + base verb (be).")
L(73, r"""
-> We say "work on a farm" (and "live on a farm").
-> "On" is used because a farm is an open area of land, like "on a field".""",
{"in": "wrong — 'in a farm' is not the standard usage.",
 "by": "wrong — 'by a farm' means beside a farm, not working there.",
 "on": "correct — 'on a farm' is the fixed usage; this is the answer.",
 "under": "wrong — 'under a farm' makes no sense."},
r"Work/live ON a farm.")
L(74, r"""
-> The explanation "made it comprehensible" even to students who usually struggle — so it must have been clear, not obscure.
-> "Obscure" (unclear) contradicts the result; we need a word meaning clear and easy to understand.""",
{"lucid explanation of the complex theory": "correct — 'lucid' means clear, which fits 'made it comprehensible'; this is the answer.",
 "stodgy explanation of the complicated theory": "wrong — stodgy means dull and heavy, which would not make it easy.",
 "equivocal explanation of the confusing theory": "wrong — equivocal means vague or ambiguous.",
 "No improvement required": "wrong — 'obscure' contradicts the rest of the sentence."},
r"Made it comprehensible → lucid (clear).")
L(75, r"""
-> In "look forward to", the word "to" is a preposition, not part of an infinitive.
-> A preposition is followed by a gerund (-ing form), so it should be "looking forward to meeting my colleagues".""",
{"looking forward": "wrong — 'am looking forward' is correct.",
 "to meet": "correct — the error is here; it should be 'to meeting'. This is the answer.",
 "my colleagues": "wrong — 'my colleagues' is correct.",
 "No error": "wrong — there is an error in 'to meet'."},
r"Look forward to + -ing.")
L(76, r"""
-> "Capable" takes "of" + gerund: capable of doing something.
-> So the sentence should read "She is capable of handling this difficult task." ("Able to" takes the infinitive.)""",
{"is": "wrong — 'is' is correct.",
 "capable": "wrong — 'capable' itself is fine; the problem is the word after it.",
 "to handle": "correct — should be 'of handling'; this is the answer.",
 "this difficult task": "wrong — this part is correct."},
r"Capable of + -ing; able to + verb.")
L(77, r"""
-> The suffix "-cide" means killing; the first part names who is killed.
-> Frater (Latin) means brother, so killing one's own brother is fratricide.""",
{"Patricide": "wrong — killing one's father.",
 "Homicide": "wrong — killing any human being.",
 "Fratricide": "correct — killing one's brother; this is the answer.",
 "Suicide": "wrong — killing oneself."},
r"Frater = brother → fratricide.")
L(78, r"""
-> "Avaricious" means greedy for money or wealth.
-> Its antonym is a word meaning generous.""",
{"Petty": "wrong — petty means small-minded; not the opposite of greedy.",
 "Magnanimous": "correct — magnanimous means generous and big-hearted; this is the antonym.",
 "Selfish": "wrong — close in meaning to avaricious.",
 "Vindictive": "wrong — vindictive means wanting revenge."},
r"Avaricious (greedy) ↔ magnanimous (generous).")
L(79, r"""
-> Sentence 1 says a beggar lives a hard, lonely life; S explains why (no home, food or clothes).
-> R tells how he survives each day (asking for coins or food), and P tells how people respond to his asking.
-> Q (nights in the open, hoping for tomorrow) closes his day before the lesson in sentence 6 — order S R P Q.""",
{"SRPQ": "correct — hardship → daily begging → people's response → nights; this is the answer.",
 "PRQS": "wrong — 'ignore him' in P needs his begging (R) before it.",
 "PQRS": "wrong — starts with people ignoring him before we know he begs.",
 "SRQP": "wrong — P (people's response to his begging) should follow R directly."},
r"No home (S) → begs (R) → people respond (P) → nights (Q).")
L(80, r"""
-> Sentence 1 defines biodiversity; P ("It includes plants, animals …") explains what it covers.
-> S ("These species …") follows P, because "these species" refers to the plants and animals in P.
-> Q gives places with rich biodiversity, R gives the threats, and sentence 6 calls for protection — order P S Q R.""",
{"PSQR": "correct — definition → what it includes → how species depend on each other → where it is rich → threats; this is the answer.",
 "PQSR": "wrong — 'these species' (S) must follow P, not the places in Q.",
 "RQPS": "wrong — threats cannot come before biodiversity is explained.",
 "SRPQ": "wrong — 'these species' has nothing to refer to at the start."},
r"Define → includes (P) → these species (S) → places (Q) → threats (R).")
