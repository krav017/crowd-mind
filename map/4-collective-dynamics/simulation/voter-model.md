---
id: voter-model
type: model-card
title: Voter model
branch: 4
grade: contested
sources: [holley-1975-voter-model, fernandez-gracia-2014-voter-model-voters, sobkowicz-2009-opinion-physics-reality, flache-2017-models-social-influence, windrum-2007-empirical-validation-abm, efferson-2008-conformists-mavericks, acerbi-2016-conformity-signatures]
related: [agent-based-models, bounded-confidence-models, tarde-imitation, conformist-transmission, homophily, committed-minorities, informational-conformity, echo-chambers]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
r6t_p8: {date: 2026-12-27, changed: "Claim: the absence of an individual-level test scoped to the library, as in the grade paragraph; grade paragraph: search rerun and the matching notes described by type in place of a count; grade untouched"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read: the Claim and the search line of the grade paragraph. Grep rerun on 2026-12-28 UTC (voter model, voter rule, proportional, unbiased or random copying): 6 notes, namely two theory papers (holley-1975, henrich-1998), a book (richerson-2004), two critiques (sobkowicz-2009, windrum-2007) and the aggregate fit (fernandez-gracia-2014); none tests individuals. A wider grep for copying at random adds acerbi-2016, a critique. The Claim is now scoped to the library, as the grade paragraph is. All three leads cured; no count is left to go stale. Grade contested; no ledger claim covers the model, as the card says. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [acerbi-2016-conformity-signatures], thin_lines_changed: 0}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: acerbi-2016 (an S-shaped copying curve can come from random copying; its note judges efferson-2008 less exposed because it classified individuals), efferson-2008 (some learners conform, the rest ignore frequency; no proportions in the abstract), fernandez-gracia-2014 (one fit to aggregates; the later independent fit has no note). All match. Absence line on an individual test of the voter rule tried again: library grep for voter model, voter rule and random, unbiased or proportional copying, and the morgan-2012, muthukrishna-2016, eriksson-2007, mcelreath-2008 and chacoma-2015 notes; none tests it on individuals. carryback.py at min-score 3: nothing missing that bears on the claim. No ledger claim covers the model. Sources all verified and cited; wording check clean.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: grade paragraph changed (absence scoped to the voter rule; the Efferson laboratory study named), the Flache bullet in Best counter-evidence scoped the same way, one source added. Compared with the Method and Key findings of the efferson-2008-conformists-mavericks note (verified) and with the abstract re-fetched at DataCite (doi 10.5167/uzh-3943, 200): social learners saw only the distribution of choices; a subset behaved as a conformity model predicts, the rest did not respond to frequency information; no proportions and no sample size. The line that neither group copied in simple proportion is the card's inference and is worded as one. Search rerun for the absence line: library grep for voter model, voter rule and proportional, unbiased or random copying gives 7 notes, none a test on individuals; the Key findings of mcelreath-2008, morgan-2012 and muthukrishna-2016 test other copying rules. The link to the conformist-transmission card resolves. Grade contested unchanged. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", fix: "The absence line did not end with its search; the search bracket was added in the body from my own rerun. No claim changed.", verdict: minor}
glossary: {voter model: "a model in which each agent holds one of two states and adopts the state of a randomly chosen neighbour", noisy voter model: "a voter model in which agents sometimes pick a state at random instead of copying", dual process: "a second, simpler random process whose behaviour reveals the long-run behaviour of the first", spatial correlation: "how similar two places are as a function of the distance between them"}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. Empirical support is one model-fitting study on aggregate vote shares; no individual-level test, replication or meta-analysis. No ledger claim exists."
    - "Abstracts of Holley and Liggett 1975 and Fernandez-Gracia 2014 re-fetched on OpenAlex; all statements match. The card has no numbers."
    - "Fix: the sentence that a few non-copying agents can dominate the long run had no source in the library. Softened to a pointer to committed-minorities."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: T3-7 (A3464)'
  opened:
  - 'https://api.datacite.org/dois/10.5167/uzh-3943 (200): Efferson abstract (repository copy; OpenAlex serves no abstract for the journal DOI). Note efferson-2008-conformists-mavericks read in full. Key findings of mcelreath-2008-payoff-frequency-strategies, morgan-2012-social-learning and muthukrishna-2016-conformist-transmission read: laboratory tests of copying rules, none of the voter rule.'
  changes:
  - 'Grade paragraph: "no individual-level test of the copying rule" was too wide. It is now scoped to the voter rule itself, and the nearest laboratory test of frequency copying is named: a mix of majority-followers and people who ignored frequency, so no support for proportional copying. Pointer to the conformist-transmission card for the other laboratory tests. Grade unchanged.'
  - 'Best counter-evidence, Flache bullet: "no micro test" scoped the same way (no micro test of its own copying rule in the library), with a pointer to the grade paragraph.'
  sources_added:
  - 'efferson-2008-conformists-mavericks'
  run_check: 'Copied-run check, new sentences, 7 words, against the Efferson abstract: no shared run.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim
If people simply copy a randomly chosen contact, opinion drifts with no pull toward truth or majority, and a version with added noise and commuting is consistent with the geography of United States vote shares, though the library holds no study that tests on individuals whether people change votes this way.

## Mechanism
1. Each agent holds one of two opinions.
2. At each step one agent is picked at random.
3. That agent picks one contact at random and adopts the contact's opinion. There is no persuasion, no evidence and no majority check.
4. Like-minded patches form and their borders wander.
5. In the plain model nothing restores a lost opinion. Pure copying has no memory.
6. The noisy version adds a small chance that an agent decides at random. This keeps both opinions alive.
7. The applied version also lets agents commute between home and work, so copying follows real mobility ([[fernandez-gracia-2014-voter-model-voters]]).

The name is a label chosen by mathematicians. The founding paper makes no claim about human voters ([[holley-1975-voter-model]]).

## Boundary conditions
- The model suits low-information, low-stakes choices where copying is cheap.
- It has no place for conviction, identity, argument or media. Where these dominate, it should fail.
- It differs from [[conformist-transmission]]. A voter-model agent copies one contact in proportion to frequency. A conformist copies the majority more than its share.
- The applied version predicts statistics of many places. It does not predict who wins.

## Evidence
- [[holley-1975-voter-model]]: pure mathematics, no data. A duality theorem links the copying system to a simpler process and gives a complete account of its long-run behaviour.
- [[fernandez-gracia-2014-voter-model-voters]]: a model fitted to observational data. Agents copy, sometimes decide at random, and commute on real population and mobility data. The output matches the stationary spread of county vote shares in United States presidential elections. It also matches spatial correlations that fall off logarithmically with distance. The match holds when counties are merged into districts and states. No direct replication was found. The note records that an independent group later fitted a related influence model to county vote shares from almost a century of the same elections and also reported close agreement; that study has no source note, and it too is a fit to aggregates.

The support is one model-fitting study on aggregate data. It is not a replication, a meta-analysis or a preregistered study. No individual-level test of the voter rule itself is in the library (searched: 2026-12-28, library grep for voter model, voter rule and proportional, unbiased or random copying; the notes that match are two theory papers, a book, two critiques and the one aggregate fit cited above, and none is a test on individuals). The nearest is a laboratory study of copying by frequency: some social learners followed the majority more than its share, as a conformity model predicts, and the rest did not respond to frequency information ([[efferson-2008-conformists-mavericks]], Method and Key findings; the abstract gives no proportions and no sample size). Neither group copied in simple proportion, so that study does not favour the voter rule. A simulation critique shows that an S-shaped copying curve can arise from random copying with no conformist bias; its note judges this study less exposed than most, because it classified individuals ([[acerbi-2016-conformity-signatures]]). Other laboratory tests of copying rules are on the [[conformist-transmission]] card. The grade is contested. No ledger claim covers the voter model.

## Best counter-evidence
- The bare model was not the one that fit. Only the version with noise and commuting matched the data ([[fernandez-gracia-2014-voter-model-voters]]). The pure copying rule is at best one ingredient.
- The fit is to fluctuations and correlations. Other processes could give the same patterns. The study does not observe anyone copying.
- [[sobkowicz-2009-opinion-physics-reality]]: physics-style opinion models are often studied for their own sake and have weak links to observed behaviour.
- [[flache-2017-models-social-influence]]: influence models need tests of both their micro assumptions and their macro predictions. The voter model has a partial macro test and, in the library, no micro test of its own copying rule; the nearest laboratory study is in the grade paragraph above.
- [[windrum-2007-empirical-validation-abm]]: there is no agreed validation method, so "the model fits" has no fixed meaning.

## Rival explanations
- **Independent people responding to the same signal.** Neighbouring counties share an economy, local media and campaign spending. Their votes move together with no copying between residents.
- **Selection, not influence.** People move to places where others resemble them. Spatial correlation then reflects sorting ([[homophily]]), not opinion change.
- **Stable demographics.** Age, religion, income and ethnicity vary smoothly across space and predict votes directly.
- **Majority pressure.** People may follow the local majority, not a random contact. That is [[normative-conformity]] or [[conformist-transmission]], a different rule with different dynamics.

## Real example
United States presidential elections at county level. A research group built a noisy voter model on real commuting data and compared its output with county vote shares. The model reproduced the spread of vote shares and the slow decay of similarity with distance, at county, district and state scale ([[fernandez-gracia-2014-voter-model-voters]]). The number of elections and counties was not on the page the librarian opened, so none is given here.

## How to use it
- Analysis: use the voter model as a null model. It shows how much clustering and drift pure copying plus noise produces. A real pattern that exceeds this baseline needs a further mechanism.
- Marketing: for low-involvement choices, local copying alone can create regional pockets of a brand. Pockets do not prove a product advantage or a campaign effect.
- Markets: a copy-a-contact rule with noise generates swings in the share holding a view with no news at all. This describes a mechanism. It gives no direction or timing.
- Forecasting: the model speaks to the shape of variation across places. It gives no basis for calling a winner.

## How it fails or backfires
- Reading the name as a finding about voters.
- Treating an aggregate fit as proof of an individual rule.
- Applying it to identity-laden issues where people resist contacts instead of copying them. See [[affective-polarization]].
- Ignoring committed agents. The plain model has no one who refuses to copy. For what such people can do, see [[committed-minorities]].

## Diagnostic questions
1. Is the choice low-stakes enough that copying one contact is plausible?
2. Is there individual-level data showing a switch after contact with a holder of the other view?
3. Do shared local conditions explain the spatial pattern without any contact?
4. Did people sort into places before the opinion pattern formed?
5. Does the pattern follow real contact routes, such as commuting, better than plain distance?
6. Does opinion track a random contact or the local majority?
