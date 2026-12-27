---
id: affect-heuristic
type: model-card
title: "Affect heuristic"
branch: 5
grade: contested
sources: [finucane-2000-affect-heuristic, efendic-2022-affect-heuristic-replication, sjoberg-2006-meaning-of-affect, slovic-1987-perception-of-risk, gigerenzer-2004-dread-risk, bouwmeester-2017-rrr-time-pressure-cooperation]
related: [heuristics-and-biases, dual-process-thinking, prospect-theory, loss-aversion-model, collective-fear, collective-euphoria, emotional-contagion-appraisal, panic-myth, framing-effects, moral-outrage, narrative-economics]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: bouwmeester-2017 (21 labs, 65.9% missed the limit, a different time-pressure study), slovic-1987 (dread factor read in a typescript, not the printed article; nothing on judged benefit), finucane-2000, efendic-2022 (information experiment only; mood result), sjoberg-2006, gigerenzer-2004 with its two follow-ups. All match; the Efendic abstract re-opened on OpenAlex. Absence lines (no meta-analysis, no ledger claim, scare against undoing not tested) tried by library grep for risk perception, perceived risk and dread, and in ledger/claims: they hold. carryback.py at min-score 3: sheppard-2006 repeats a point the card already makes. Sources all verified and cited; wording check clean.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "grade contested confirmed: the rating pattern is replicated by an independent team, but the claim includes a mechanism that the designs do not test, one cell failed, and no meta-analysis or ledger claim exists"
    - "re-fetched abstracts of finucane-2000 (OpenAlex) and efendic-2022 (Crossref); r = -.74 with its interval, three technologies, the failed low-benefit cell and the mood result match; gigerenzer-2004 details match its verified note"
    - "counter-evidence is fair: Sjoberg's severity account is stated as a rival and the replication authors' cautious wording is reported"
    - "fix: the Slovic sentence claimed a result that the opened abstract does not state; relabelled as background"
    - "fix: 'raising perceived risk moves more than lowering it' is not in the Efendic abstract; replaced with what it says"
    - "request to the ledger: open a claim for the affect heuristic"
last_checked: 2026-12-27
carryback_p8: {date: 2026-12-27, added: [bouwmeester-2017-rrr-time-pressure-cooperation], thin_lines_changed: 0}
glossary:
  affect: "A quick good-or-bad feeling attached to a thing; in this literature often no more than an evaluation."
  risk-benefit inverse relation: "People who judge a thing as high in risk tend to judge it as low in benefit, and the reverse."
  dread risk: "A rare event with very large consequences that people fear beyond its statistical toll."
  incidental mood: "A feeling state that has nothing to do with the thing being judged."
---
## Claim
People judge both the risk and the benefit of a thing partly from one overall good-or-bad impression of it, so the two judgments move in opposite directions; the pattern is replicated, and the claim that an emotion causes it is disputed.

## Mechanism
1. A hazard or technology carries a quick overall impression: good or bad.
2. Asked about risk, the person consults that impression. Asked about benefit, the person consults the same impression.
3. A thing that feels good is judged low in risk and high in benefit. A thing that feels bad gets the reverse.
4. New information about one side shifts the impression and so shifts the other side too. Telling people about risk lowers judged benefit.
5. In a crowd, one vivid event or image gives many people the same impression at once. Their risk and benefit judgments then shift together.

## Boundary conditions
- The link is not symmetric. In the replication, stressing low benefits did not change judged risk, and risk judgments moved more than benefit judgments.
- The relation can depend on incidental mood.
- The studies use ratings of named technologies. They do not measure behaviour, and they do not measure emotion directly.
- The time-pressure part of the original evidence rests on a kind of design with known compliance problems. In a 21-lab repeat of a different time-pressure study, 65.9% of the people put under pressure missed the limit ([[bouwmeester-2017-rrr-time-pressure-cooperation]]; see [[dual-process-thinking]]). The 2022 replication below re-ran the information experiment only.

## Evidence
- [[finucane-2000-affect-heuristic]]: two experiments. Under time pressure the inverse relation between judged risk and judged benefit grew stronger. Information that changed how favourable an item felt, with nuclear power as the named example, changed both judgments.
- [[efendic-2022-affect-heuristic-replication]]: two well-powered studies by an independent team, three technologies, open materials. A strong negative relation between risk and benefit judgments appeared again. The original effect is cited there as r = -.74, interval -0.92 to -0.30. One cell failed, as noted above.
- [[slovic-1987-perception-of-risk]]: review of the survey tradition in which people rate hazards on a set of qualities, by an author of the 2000 paper. A typescript copy, not checked against the printed article, calls dread the most important factor: the more dread a hazard evokes, the higher lay people rate its risk. The note records nothing on judged benefit, so this is background, not support.

Two independent teams and one replication would meet the count for solid on the narrow rating pattern. The card is graded contested because its claim includes a mechanism, the replication is partial, the cause is disputed, no meta-analysis was found, and no ledger claim exists. When unsure, the lower grade stands.

## Best counter-evidence
- [[sjoberg-2006-meaning-of-affect]] argues that "affect" is used so loosely that it means any evaluation. If the word means emotion, the evidence for its role is weak. What drives perceived risk is how severe people judge the consequences to be. Judging severity is thinking, not feeling. This is one author's essay with no new data, but the designs above cannot rule it out.
- The replication authors themselves say only that the pattern is consistent with an affective account. Their mood result is some evidence on the other side: if unrelated mood can alter the link, feeling states may play a part.

## Rival explanations
- Severity of consequences. People reason that a thing with terrible outcomes is not worth having. No feeling is needed.
- Rational updating. If a source says a technology is riskier than believed, it is reasonable to lower trust in claims about its benefit too.
- Independent people responding to the same signal. After a disaster, each person may revise risk upward from the same real evidence, with no shared feeling involved.
- Selection, not influence. People who already dislike a technology attend to its risks and avoid benefit information.

## Real example
After the attacks of 11 September 2001, air travel in the United States fell. Gigerenzer analysed transport data for the next 3 months and estimated that the extra road deaths outnumbered the passengers lost on the hijacked planes ([[gigerenzer-2004-dread-risk]]). A re-analysis described in that note found no significant national rise in driving or road deaths, only a rise in the Northeast, and blamed stress near the attack sites. Gigerenzer and a co-author replied with regional data. The size and cause of the effect are disputed. The data are aggregate; no individual was observed switching from plane to car.

## How to use it
- Risk communication: expect a crowd to underrate the benefits of what it fears and the risks of what it likes. State both sides separately, with numbers.
- Marketing and sales: true evidence of safety tends to raise perceived benefit as well. True evidence of benefit tends to lower perceived risk. False safety claims are out of scope.
- Markets: an asset or sector with a warm story may be judged both high in return and low in risk. In finance the two usually rise together, so that pairing is a warning sign of a shared impression. It says nothing about direction or timing. See [[collective-euphoria]] and [[collective-fear]].

## How it fails or backfires
- Risk judgments respond more to information than benefit judgments do. Whether a scare is easier to start than to undo is not tested in these sources.
- Benefit messages alone may not reduce fear of a dreaded hazard.
- Treating the public as emotion-driven and irrational is the reading Sjoberg warns against; it leads to messages that talk down and are rejected.

## Diagnostic questions
1. Do people rate this thing as both low risk and high benefit, or both high risk and low benefit?
2. Did one piece of news move both judgments at once?
3. Is there a measured emotion, or only a good-bad rating?
4. Would judged severity of the worst outcome explain the ratings as well?
5. Did the crowd share one vivid image or event before the shift?
