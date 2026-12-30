---
id: conformist-transmission
type: model-card
title: Conformist transmission
branch: 5
grade: contested
sources: [henrich-1998-conformist-transmission, efferson-2008-conformists-mavericks, muthukrishna-2016-conformist-transmission, deffner-2020-dynamic-social-learning, toyokawa-2019-wisdom-madness-crowds, morgan-2012-social-learning, eriksson-2007-conformist-critique, acerbi-2016-conformity-signatures, mcelreath-2008-payoff-frequency-strategies, molleman-2014-learning-strategy-differences]
related: [informational-conformity, normative-conformity, social-proof, informational-cascades, payoff-biased-learning, prestige-bias, wisdom-of-crowds, descriptive-and-injunctive-norms, threshold-models]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Best counter-evidence, last bullet: the result of the 2007 re-examination given from its abstract, agreement on social learning and contradiction on the strength of the bias"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "last counter-evidence bullet against the Henrich note, Replication and critique: agreement on social learning, contradiction on bias strength, abstract-only status: match. No grade word or absence line made stale", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-5 fail cured. Abstracts of McElreath 2008 (OpenAlex), Molleman 2014 and Toyokawa 2019 (Europe PMC) opened today and compared with the two new bullets, the Real example, the payoff rival and question 3. Author overlap behind the cluster count checked in the notes' author lists (McElreath, Morgan, Laland). acerbi-2016 line matches its note. Carryback at score 3 and the claim conformist-and-prestige-biased-learning (contested) read. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["Evidence, count paragraph: 'it did not test copying above the majority's share' now reads 'its abstract reports no test of' it; only the Molleman abstract was read."]}
glossary:
  conformist transmission: Copying the most common behaviour with a probability higher than its share of the population.
  proportional copying: Copying a behaviour with a probability equal to its share; also called unbiased or random copying.
  maverick: A learner who does not respond to information about how common a behaviour is.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches ledger claim conformist-and-prestige-biased-learning. No replication, meta-analysis or large preregistered study; four of five empirical sources share authors."
    - "Abstracts of Deffner 2020 (Crossref, OpenAlex) and Toyokawa 2019 (PubMed) re-fetched. 237, 699, preregistered, and the 2-option group-size limit all trace to verified notes."
    - "Fix: the real example said participants chose repeatedly among options with uncertain rewards. That design detail is not in the opened abstract. Replaced with what the abstract states."
    - "Counter-evidence is fair. Not in the library yet: Watson et al. 2021 (DOI 10.3390/g12040089) found no conformity in a social dilemma game. Request to librarian for a source note; the theorist should then add it."
    - "Red-team re-audit 2026-12-13, verdict minor, two fixes. (1) The independence sentence said four studies share authors with one school; the opened records show two separate author clusters. Reworded. (2) The Watson 2021 null result, already in two cited notes, was missing from the counter-evidence. Added after re-opening its abstract on OpenAlex. Abstracts of Deffner, Toyokawa, Muthukrishna, Efferson, Morgan, Eriksson and Acerbi re-fetched; all other statements match."
    - "Red-team re-audit 2026-12-13, same verdict, two more fixes. (3) Two Morgan 2012 statements gave a direction and a conformity reading that the opened abstract does not state; reworded to social information use in general. (4) The 2019 counting critique recorded in the Henrich note was missing from the counter-evidence; added. Grade contested unchanged."
    - "No text close to a source abstract on a 5-word overlap check. No buy or sell instruction. Fake counts named only as out of scope."
carryback_p8: {date: 2026-12-26, added: [], thin_lines_changed: 1, r2_sign5: {date: 2026-12-27, added: [mcelreath-2008-payoff-frequency-strategies, molleman-2014-learning-strategy-differences], thin_lines_changed: 1, changed: "two held tests of frequency and payoff copying carried in; visible payoffs no longer read as ruling out frequency copying; author clusters recounted; herding line held to the abstract"}}
---
## Claim
Some learners adopt the most common behaviour around them with a probability higher than that behaviour's share, and this disproportionate copying is conditional on uncertainty, not a fixed human trait.

## Mechanism
1. A learner faces a choice and is unsure which option is best.
2. The learner sees how many others chose each option. Payoffs are hidden or noisy.
3. The learner treats the count as evidence: many people chose it, so it probably works here.
4. The learner picks the majority option more often than its share alone would predict. If 60% chose A, a conformist picks A with a probability above 60%.
5. Across a group, this pushes the common option toward 100% and removes rare options.
6. Groups become uniform inside and different from each other. This is the outcome the founding model set out to explain [[henrich-1998-conformist-transmission]].

## Boundary conditions
- The strict definition matters. Following a majority is not enough. The copying must exceed the majority's share [[efferson-2008-conformists-mavericks]].
- Stronger with more options, higher stakes and more faithful transmission. Group size raised it only with 2 options [[muthukrishna-2016-conformist-transmission]].
- Stronger when the task is hard [[toyokawa-2019-wisdom-madness-crowds]]. Task difficulty and the learner's confidence also changed how much people used social information of any kind [[morgan-2012-social-learning]]; that abstract does not isolate conformist copying.
- Stronger for newcomers. People leaned on it more after moving to a new place than after the world changed for everyone [[deffner-2020-dynamic-social-learning]].
- Not universal. A share of people ignore frequency information altogether [[efferson-2008-conformists-mavericks]].

## Evidence
- [[efferson-2008-conformists-mavericks]]: laboratory experiment, two technologies with random payoffs. A subset of social learners behaved as the conformity model predicts. The rest did not respond to frequencies. No proportions are in the abstract.
- [[muthukrishna-2016-conformist-transmission]]: laboratory experiments varying options, stakes, fidelity and group size. Conformist strength moved in the predicted directions. The authors call the bias ubiquitous.
- [[morgan-2012-social-learning]]: use of social information depended on the number of demonstrators and on their agreement, in the direction that pays. The abstract reports social information use in general, not copying above the majority's share.
- [[deffner-2020-dynamic-social-learning]]: preregistered, 237 participants. Individual-level model estimates showed conformity toward the behaviour typical of the group.
- [[toyokawa-2019-wisdom-madness-crowds]]: online experiment, 699 participants. Harder tasks drew more conformity; copying rose with group size.
- [[mcelreath-2008-payoff-frequency-strategies]]: group experiment in which people learned from each other's own choices. Most participants fitted a layered rule that used both how well options had paid, on average, and how many people chose them. So frequency copying ran alongside payoff copying. The abstract does not say whether copying went above the majority's share.
- [[molleman-2014-learning-strategy-differences]]: laboratory experiments from an unrelated team. One type of learner disregarded payoffs and attended only to what peers had done; another type followed success. The abstract gives no shares of each type and does not test the strict definition.

None of these is a replication, a meta-analysis or a large preregistered study. Six of the seven studies form two author clusters, not six independent teams. The Efferson, McElreath and Deffner papers share an author (McElreath). Muthukrishna shares an author with Morgan (Morgan), and Toyokawa shares one with Morgan (Laland). Only the Molleman team stands outside both, and its abstract reports no test of copying above the majority's share. No effect sizes are verified. The ledger claim [[conformist-and-prestige-biased-learning]] is graded contested; this card matches it.

## Best counter-evidence
- [[eriksson-2007-conformist-critique]]: two models drop assumptions such as every person knowing all variants. Random copying then beats conforming unless cultural change is very slow. The paper's review found no strong evidence or theory for a general conformist bias.
- [[acerbi-2016-conformity-signatures]]: the S-shaped curve used as the fingerprint of conformity appears in simulations where no agent has a conformist bias.
- An empirical null. In an online social dilemma experiment, contributions fitted payoff-biased copying better than conformity (Watson and colleagues 2021, recorded in the replication section of [[deffner-2020-dynamic-social-learning]]; no source note yet). The effect may not carry over to cooperation tasks.
- Measurement. A 2019 model shows the majority can be counted by people or by instances of a behaviour, and the two counts can disagree. It is recorded in the replication section of [[henrich-1998-conformist-transmission]]. A test must say which count it used.
- The founding paper was confirmed by record only. Its model details were not read, so the card cites it for definition and origin. The same note records a 2007 theory paper by Wakano and Aoki, which has no note of its own and was read in abstract only. With a modified version of the model it agrees that reliance on social learning rises as the environment changes less often. It contradicts the 1998 result on the strength of the bias: conformist bias does not grow stronger as changes become rarer.

## Rival explanations
- Independent people responding to the same signal. Everyone sees the same price, weather or review and picks the same option. No copying occurs.
- Selection, not influence. People who already prefer A join groups where A is common. The group looks uniform because of who entered.
- Proportional copying from a small subset. Each learner copies at random, but only from a fixed few demonstrators. The population curve looks conformist [[acerbi-2016-conformity-signatures]].
- Normative pressure: people follow the majority to avoid disapproval, not to learn. See [[normative-conformity]].
- Payoff tracking: the majority option is common because it pays, and learners respond to the payoff. The two are not exclusive, since most participants in one experiment used both cues ([[mcelreath-2008-payoff-frequency-strategies]]). See [[payoff-biased-learning]].

## Real example
In the 2019 interactive online experiment by Toyokawa and colleagues, 699 participants made choices while the experimenters varied group size and task uncertainty. Large groups facing uncertain tasks had a high probability of herding. Small groups copied less, and on easier tasks what others did was more often right, so the group did well [[toyokawa-2019-wisdom-madness-crowds]].

## How to use it
- Marketing and sales: true counts of adopters carry most weight with newcomers who face many options and cannot judge quality. Use real figures only. Expect little effect on experienced buyers and on people who ignore frequencies.
- Trading: this is a mechanism for crowding, not a signal. When many participants are uncertain and can see what others hold, positions can concentrate beyond what private information supports. See [[positioning-and-crowding]] and [[informational-cascades]]. It says nothing about direction or timing.

## How it fails or backfires
- Herding. Large groups under uncertainty can lock onto a bad option [[toyokawa-2019-wisdom-madness-crowds]].
- Lost variety. Rare but better options are removed before they are tested [[eriksson-2007-conformist-critique]].
- A visible majority built from fake counts is fabricated social proof. It is out of scope and, once exposed, destroys the cue.

## Diagnostic questions
1. Could people see what others chose before they chose? If not, it is not copying.
2. Is the majority option adopted at a rate above its share, measured per individual and not only as a population curve?
3. Were payoffs visible? If so, payoff tracking is a strong rival, but it does not rule out frequency copying: many people combine the two. Compare options with equal payoffs and unequal counts.
4. Did the people face a common outside signal that would produce the same choice without any copying?
5. Are the learners newcomers, uncertain, or facing many options? Those are the conditions where the model predicts the effect.
