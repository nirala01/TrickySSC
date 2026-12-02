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


L(61, r"""-> The idiom “turn on the waterworks” means to start crying heavily, sometimes for real and sometimes on purpose to win sympathy or attention.
-> “Waterworks” is a humorous word for tears, as if a tap of tears has been turned on.
-> Example: "When she was refused the toy, she turned on the waterworks." """,
{"To provide comfort": "wrong — comforting someone is the opposite situation; the idiom is about the person who cries.",
 "To listen sympathetically": "wrong — this is “lend a sympathetic ear”, not crying.",
 "To start crying profusely": "correct — it gives exactly the meaning of the idiom: to burst into tears, genuinely or for attention.",
 "To change in one's opinion": "wrong — this is the meaning of “have a change of heart”."},
r"Waterworks = tears → turn them on = start crying.")
L(62, r"""-> The idiom “twist of fate” means an unexpected and often coincidental event that changes the course of someone's life.
-> It can be good or bad; what matters is that nobody could have predicted it and it matters for the future.
-> Example: "By a twist of fate, the two old friends ended up on the same train." """,
{"Decide what will become of one": "wrong — this is “seal one's fate”.",
 "Risk or something dangerous": "wrong — this is “tempt fate” or “a dangerous game”.",
 "A highly undesirable occurrence": "wrong — this is “a stroke of bad luck”; a twist of fate need not be bad.",
 "A highly unexpected or coincidental event": "correct — an unexpected turn of events that shapes the future."},
r"Twist = sudden turn → an unexpected turn in one's fortune.")
L(63, r"""-> The correctly spelt word is “maudlin”, meaning foolishly sentimental or tearful, often after drinking.
-> The other three are misspellings of macabre, maelstrom and malaise.
-> Note the vowel pairs: mAElstrom and malAIse, and the ending of macaBRE.""",
{"Macaber": "wrong — the correct spelling is “macabre” (gruesome, connected with death).",
 "Mealstorm": "wrong — the correct spelling is “maelstrom” (a powerful whirlpool; a confused situation).",
 "Maliase": "wrong — the correct spelling is “malaise” (a general feeling of illness or unease).",
 "Maudlin": "correct — spelt correctly."},
r"maudlin, macaBRE, mAElstrom, malAIse.")
L(64, r"""-> “Appealing” means attractive or interesting, pleasing to look at or think about.
-> Its closest synonym is “attractive”.
-> Example: "The offer was very appealing" = the offer was very attractive.""",
{"Attractive": "correct — same meaning: pleasing and interesting.",
 "Boring": "wrong — this is close to the opposite of appealing.",
 "confusing": "wrong — means hard to understand; unrelated.",
 "Annoying": "wrong — means irritating, nearly the opposite."},
r"Appealing → it appeals to you → attractive.")
L(65, r"""-> The misspelt word is “supercede”; the correct spelling is “supersede”, meaning to take the place of something older.
-> It comes from Latin “supersedere” (to sit above), so it ends in -sede, not -cede like precede or concede.
-> The other three words are spelt correctly.""",
{"supercede": "misspelt — the correct form is “supersede”.",
 "Consensus": "spelt correctly — general agreement (note -sen-, not -cen-).",
 "Guarantee": "spelt correctly — a formal promise (note the silent u).",
 "Threshold": "spelt correctly — a doorway or starting point (only one h in the middle)."},
r"Supersede is the only English word ending in -sede.")
L(66, r"""-> “Exhibit” means to show something publicly or to display it.
-> The antonym is “conceal”, meaning to hide or keep out of sight.
-> Example: "The museum exhibits rare coins" ↔ "The thief concealed the coins." """,
{"Display": "wrong — a synonym of exhibit.",
 "Present": "wrong — also a synonym (to show or offer).",
 "show": "wrong — a synonym of exhibit.",
 "Conceal": "correct — means to hide, the opposite of exhibit."},
r"Exhibit = show ↔ conceal = hide.")
L(67, r"""-> “Attend to” means to give attention to someone or something, to listen carefully or deal with it.
-> The sentence says the children were listening carefully to the teacher, so “attending to what the teacher was saying” is the correct phrase.
-> Without “to”, “attend” means to be present at (attend a class).""",
{"through": "wrong — “attend through” is not an English phrase.",
 "out": "wrong — “attend out” is not used.",
 "by": "wrong — “attend by” does not mean pay attention.",
 "to": "correct — “attend to” = pay attention to."},
r"Attend a class (be present); attend TO a speaker (listen).")
L(68, r"""-> A person concerned only with making money, even at the cost of principles, is called “mercenary”.
-> It is also used for a soldier who fights for any country that pays him.
-> Example: "His mercenary attitude put profit above his friends." """,
{"Highbrow": "wrong — a person with refined intellectual or cultural tastes.",
 "Iconoclast": "wrong — a person who attacks established beliefs or customs.",
 "Mercenary": "correct — one who works only for money.",
 "Fastidious": "wrong — very fussy about details or cleanliness."},
r"Merc- → merchant → money-minded → mercenary.")
L(69, r"""-> A small, close group of people who share interests and do not readily let others join is a “clique”.
-> It suggests exclusiveness: members stick together and keep outsiders away.
-> Example: "The new student found it hard to break into the clique." """,
{"Caucus": "wrong — a meeting or group of members of a political party.",
 "claque": "wrong — a group of people paid to clap at a performance.",
 "clique": "correct — a small exclusive group.",
 "Cortege": "wrong — a funeral procession."},
r"Clique = closed group; claque = paid clappers.")
L(70, r"""-> The active sentence is a present continuous question: Are + subject + producing + object?
-> In the passive, the object becomes the subject and the verb becomes is/are + being + past participle: “Is a new science fiction film being produced by them?”
-> “A film” is singular, so the helping verb is “is”, and “this year” stays at the end.""",
{"Has a new science fiction film being produced": "wrong — “has … being produced” mixes the present perfect and the continuous.",
 "Is a new science fiction film been produced": "wrong — the continuous passive needs “being”, not “been”.",
 "Is a new science fiction film being produced": "correct — is + being + produced keeps the present continuous tense.",
 "Is a new science fiction film producing": "wrong — this is active in form; the passive needs “being produced”."},
r"Present continuous passive: is/are + being + V3.")
L(71, r"""-> The passive sentence is a past simple question: Was + object + given + by the reviewers?
-> In the active voice, the doer (the reviewers) becomes the subject and “was … given” becomes “did … give”.
-> So the active form is “Did the reviewers give constructive feedback on the revised version of the research paper?” """,
{"Did the reviewers give": "correct — past simple active question: Did + subject + V1.",
 "Have the reviewers given": "wrong — present perfect; the tense changes.",
 "Are the reviewers giving": "wrong — present continuous; the tense changes.",
 "Do the reviewers give": "wrong — present simple; the tense changes."},
r"Was … given (passive) ↔ Did … give (active).")
L(72, r"""-> “Let + object + be + V3” is the passive form of a command (imperative).
-> In the active voice the command is given directly with the base verb: “Post the letter without fail.”
-> The meaning and the tone of an order must stay the same.""",
{"Don't post the letter": "wrong — it turns the order into a prohibition.",
 "You must not fail to post": "wrong — the meaning is close, but it is a statement with “must”, not the active form of the command.",
 "Post the letter without fail.": "correct — the direct imperative with the base verb.",
 "You don't fail to be posting": "wrong — ungrammatical and changes the form."},
r"Let it be done → Do it.")
L(73, r"""-> We say a story is published “in” a newspaper, magazine or book, not “on” it.
-> So the error is in the part “published on the newspaper”; it should read “published in the newspaper”.
-> Corrected sentence: "I read a great story that was published in the newspaper, but unfortunately, I do not remember the complete plot of the story." """,
{"I read a great story that was": "no error — correct relative clause.",
 "published on the newspaper": "error — “on the newspaper” should be “in the newspaper”.",
 "I do not remember": "no error — correct present simple negative.",
 "the complete plot of the story.": "no error — correct noun phrase."},
r"In the newspaper / in a magazine; on TV / on the radio / on a website.")
L(74, r"""-> “Of humble origin” is a fixed expression meaning born into a poor or ordinary family.
-> The preposition “of” shows origin or background (a man of noble birth, a boy of humble origin).
-> Baji Rout, a 12-year-old boatman from Odisha, was killed by British police in 1938 and is remembered as one of India's youngest martyrs.""",
{"of": "correct — “of humble origin” is the standard phrase.",
 "from": "wrong — we say “from a humble background”, but not “a boy from humble origin”.",
 "Off": "wrong — “off” shows movement away from something.",
 "in": "wrong — “in humble origin” is not idiomatic."},
r"A person OF humble origin / OF noble birth.")
L(75, r"""-> The sentence talks about an imaginary past situation and its imaginary past result: a third conditional.
-> Third conditional: If + past perfect (had + V3), … would have + V3.
-> “If the government had taken stronger action earlier, the economy would have been …” already follows this pattern, so no improvement is required.""",
{"took stronger action earlier": "wrong — past simple belongs to the second conditional and clashes with “would have been”.",
 "would have taken stronger action earlier": "wrong — “would have” is never used in the if-clause.",
 "was taking stronger action earlier": "wrong — past continuous does not fit a third conditional.",
 "No improvement required": "correct — had + V3 … would have + V3 is already right."},
r"If + had + V3, would have + V3.")
L(76, r"""-> The passage describes two educational philosophies.
-> One side wants students to study only subjects that help their future careers; the other wants a broad curriculum with both specialised and general knowledge.
-> So the main disagreement is whether education should focus only on career-specific subjects.""",
{"Whether education should focus only on career-specific subjects": "correct — this is exactly the point the two sides argue about.",
 "Whether students should avoid general knowledge entirely": "wrong — nobody in the passage says general knowledge should be avoided entirely.",
 "Whether teaching should prioritize empathy over expertise": "wrong — empathy is mentioned only as a possible loss, not as the central debate.",
 "Whether schools should eliminate all specialized courses": "wrong — the broad-curriculum side still wants specialised expertise."},
r"Main debate: career-only subjects vs broad curriculum.")
L(77, r"""-> The passage says that advocates of specialisation claim highly skilled people in their fields make the greatest contributions to civilisation.
-> This is the only argument given for the specialisation side.
-> The option that restates it is about highly skilled individuals contributing the most to society.""",
{"Broad education ensures empathy": "wrong — this is the broad-education side's argument.",
 "Highly skilled individuals make the greatest contributions": "correct — restates the specialists' claim.",
 "General knowledge is more important": "wrong — the opposite of what specialists claim.",
 "Specialization limits progress": "wrong — specialists argue the reverse."},
r"Specialists: skilled experts contribute the most.")
L(78, r"""-> Supporters of a broad education warn that experts without a well-rounded background may develop a narrow perspective.
-> They also say such experts may lack empathy and a more complete understanding.
-> So their criticism is that narrow specialisation can lead to a limited outlook and a lack of empathy.""",
{"It guarantees success only in technical careers": "wrong — the passage says nothing about guaranteed success.",
 "It prevents students from gaining any practical skills": "wrong — specialisation gives practical, career skills.",
 "It may lead to a limited perspective": "correct — narrow perspective and lack of empathy, as stated.",
 "It eliminates the need for cultural": "wrong — not claimed in the passage."},
r"Broad-education side: narrow view + less empathy.")
L(79, r"""-> The passage presents the debate between career-focused study and a broad curriculum that combines career skills with general knowledge.
-> The question it raises is how far students should combine the two.
-> So it asks whether students should balance career skills and knowledge.""",
{"Should schools remove cultural education entirely?": "wrong — no one proposes removing it.",
 "Should teachers exclude empathy and social values?": "wrong — not raised.",
 "Should universities teach only vocational skills?": "wrong — too narrow; the passage is about balancing, not teaching only skills.",
 "Should students balance career skills and knowledge?": "correct — the central question of the debate."},
r"Underlying question: career skills + general knowledge — how to balance?")
L(80, r"""-> Both sides care about the same outcome: people who contribute well to society.
-> Specialists think deep skill gives the greatest contribution; broad-education supporters think well-rounded knowledge and empathy are needed for it.
-> So the issue linking the views is how education shapes individuals' contributions to society.""",
{"How education shapes individuals' societal contributions": "correct — the common concern behind both views.",
 "Whether schools can eliminate traditional learning": "wrong — not discussed.",
 "If technology could fully replace classroom teachers": "wrong — technology is not mentioned.",
 "How students may avoid unrelated courses": "wrong — only part of one side's view, not the link between them."},
r"Both sides ask: which education makes people contribute most?")
