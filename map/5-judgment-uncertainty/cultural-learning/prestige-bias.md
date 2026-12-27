---
id: prestige-bias
type: model-card
title: Prestige-biased learning
branch: 5
grade: contested
sources: [henrich-2001-evolution-of-prestige, brand-2020-prestige-online, brand-2021-domain-specific-prestige, atkisson-2012-prestige-arrowheads, chellappoo-2020-rethinking-prestige, jimenez-2019-prestige-bias-review, durkee-2020-status-allocation]
related: [payoff-biased-learning, conformist-transmission, source-credibility, status-seeking, cumulative-advantage, social-proof, parasocial-bonds, finfluencers, epistemic-vigilance, charisma]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-5 fail cured: the Cruz y Celis Peniche 2024 abstract opened today and the card gives its direction. The reworded Claim (fallback or rival to visible success, not settled) follows from brand-2020 (cue used when success was not visible) against atkisson-2012 (both cues used equally). durkee-2020 line matches its note and the sibling card status-seeking. Watson 2021 authors opened at OpenAlex: one author shared with both Brand papers (Morgan). Carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Evidence, Brand bullet, last sentence); listed in work/fix-theorist-4-handoffs.md as a departure from the triage text (two when-clauses, not two joint conditions). Compared with the Key findings of the brand-2020-prestige-online note (verified): the cue was used when it indirectly signalled success, and also when people had no direct view of who was succeeding; the note lists them as two findings, so the card's wording is the faithful one. 269 participants and the copied-count definition unchanged. Grade labels beside links equal the linked grades (validate.py: no label warning). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  prestige: Status that others give freely, shown by attention and deference, as opposed to status taken by force.
  dominance: Status that rests on force or threat.
  prestige cue: An indirect sign of success, such as how many people watch, copy or defer to a person.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches ledger claim conformist-and-prestige-biased-learning. All three experiments and the review share one author; none is a replication."
    - "Abstracts of Brand 2021 and Atkisson 2012 re-fetched on Crossref and OpenAlex; Jimenez and Mesoudi 2019 on OpenAlex. 397, 269 and 'almost 20 years' trace to opened abstracts."
    - "Fix: one boundary bullet said prestige cues are used more by people doing badly. Atkisson's abstract says this of social learning in general. Sentence corrected."
    - "Counter-evidence is fair and leads with the outside critique. Not in the library yet: Watson et al. 2021 (DOI 10.3390/g12040089), no prestige bias in a social dilemma game, and Cruz y Celis Peniche 2024 (DOI 10.1163/15685373-12340196). Request to librarian for source notes."
    - "Henrich and Gil-White 2001 is framed as founding theory with no experiment. No text close to a source abstract. Bought followers named only for detection."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): prestige-bias, 1 row (reword)'
  opened:
  - 'Note brand-2020-prestige-online read (Thesis; Method; Key findings).'
  changes:
  - 'Evidence, Brand bullet: the last sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [], thin_lines_changed: 0, r2_sign5: {date: 2026-12-27, added: [durkee-2020-status-allocation], thin_lines_changed: 2, changed: "direction of the 2024 modelling paper corrected from its abstract (10.1163/15685373-12340196, opened 2026-12-27); fallback reading marked as unsettled in the Claim; overlap behind the empirical null stated as one shared author; challenge to the dominance half added"}}
---
## Claim
When people cannot see who is skilled, they copy those who already receive attention and deference from others; whether this is only a fallback, or also competes with visible success, is not settled.

## Mechanism
1. A learner wants to copy a skilled person but cannot observe skill or results directly.
2. Other learners have already picked models. They watch them, defer to them and stay near them.
3. That attention is visible. The learner reads it as a second-hand sign of skill.
4. The learner copies the person who draws the most attention.
5. Copying adds to that person's attention, so the cue grows. This links to [[cumulative-advantage]].
6. The founding theory adds an exchange: learners pay skilled models with deference to gain access, which gives the models status without force [[henrich-2001-evolution-of-prestige]]. Prestige is freely given; dominance is taken. The dominance half is disputed: in one rating study, readiness to impose costs added little to status once readiness to give benefits was counted. Defenders of the two-route model answer that the predictors overlap too much to separate [[durkee-2020-status-allocation]].

## Boundary conditions
- Works as a guide only when prestige tracks real competence in the relevant field. The main review treats this as an assumption to test, not a fact [[jimenez-2019-prestige-bias-review]].
- One quiz experiment found it used when direct success information was missing [[brand-2020-prestige-online]]. The arrowhead experiment from the same research group does not fit a pure fallback: with both cues on show, people leaned on prestige as much as on success [[atkisson-2012-prestige-arrowheads]].
- Domain-bound. People prefer prestige earned on the same kind of problem. Prestige from another field beats a random label and loses to relevant expertise [[brand-2021-domain-specific-prestige]].
- Social learning of any kind was used most by people who were doing badly; the abstract does not say this held for prestige cues in particular [[atkisson-2012-prestige-arrowheads]].
- The predicted rise after an environmental shift did not appear [[atkisson-2012-prestige-arrowheads]].

## Evidence
- [[henrich-2001-evolution-of-prestige]]: theory paper. It builds the argument and checks it against published findings. No new experiment.
- [[atkisson-2012-prestige-arrowheads]]: laboratory task, designing arrowheads. Prestige was the time others spent looking at a model. Participants preferred prestigious models and used the prestige cue as much as the success cue.
- [[brand-2020-prestige-online]]: online quiz, 269 participants. Prestige was the number of times a player had been copied. It arose from the players' own behaviour. Players relied on it when the cue pointed to success, and when they could not see directly who was succeeding.
- [[brand-2021-domain-specific-prestige]]: online quiz, 397 participants. Offered same-topic and cross-topic prestige cues, players overwhelmingly chose same-topic cues.

All three experiments and the review share one author and count as one research group. None is a replication, a meta-analysis or a large preregistered study. No effect sizes are verified. The ledger claim [[conformist-and-prestige-biased-learning]] is graded contested; this card matches it.

## Best counter-evidence
- [[chellappoo-2020-rethinking-prestige]]: a philosophical critique from outside the cultural-evolution labs. It argues that a goal-directed agent who reasons about whom to copy explains the data as well as a special bias does. It also argues that looking time and copy counts are not prestige in the ordinary sense. Its note records a 2024 modelling paper that adds a formal doubt (Cruz y Celis Peniche, doi 10.1163/15685373-12340196; abstract opened 2026-12-27; no source note yet). It argues that existing models of prestige and success bias carry assumptions that make them act like copying payoffs directly. The two are equivalent, and prestige copying can be called adaptive, only where the cues track the model's payoffs closely.
- [[atkisson-2012-prestige-arrowheads]]: participants used the prestige cue as much as the success cue although prestige was the less useful cue in that task. That shows pull, and it shows misuse. The authors' own prediction about environmental change failed.
- An empirical null. An online social dilemma game found no support for prestige-biased copying; contributions fitted payoff bias better (Watson and colleagues 2021, recorded in the replication sections of [[brand-2021-domain-specific-prestige]] and [[atkisson-2012-prestige-arrowheads]]; no source note yet). It shares one author with the Brand studies, so it is not a fully outside test. The ledger claim carries it too.
- [[jimenez-2019-prestige-bias-review]]: almost 20 years after the theory, a review still had to weigh evidence for and against. Its abstract states no verdict.

## Rival explanations
- Reasoned choice of informants. People infer that a much-copied person probably knows something and choose on that basis. No dedicated bias is needed [[chellappoo-2020-rethinking-prestige]]. The domain-specific result fits this reading [[brand-2021-domain-specific-prestige]].
- Success copying in disguise. Prestige and results are correlated, and learners respond to the results. See [[payoff-biased-learning]].
- Independent people responding to the same signal. Many people judge the same person skilled from the same visible work. Their agreement looks like deference to prestige.
- Selection, not influence. People who already share a taste or goal follow the same figure. They resemble the figure before any copying.
- Popularity copying. Learners follow the count, not the person. See [[conformist-transmission]] and [[social-proof]].

## Real example
In the 2021 online quiz experiment by Brand and colleagues, 397 participants answered questions across several topics and could copy each other. Nobody was assigned prestige. It built up from who had been copied before. Given a choice, players overwhelmingly picked someone copied often on the same topic, even though that cue rested on fewer observations. Only when no relevant cue existed did general prestige win, and cross-topic prestige still beat a random player ID [[brand-2021-domain-specific-prestige]].

## How to use it
- Marketing: an endorsement carries more when the endorser's standing was earned in the product's own field. Cross-field fame is a weaker cue. Use real endorsements and real follower or usage counts only.
- Sales: when the buyer can inspect results, show results. Prestige cues matter most when the buyer cannot judge quality directly.
- Trading: this is a mechanism behind copy-following of well-known investors and [[finfluencers]]. Attention to a figure is evidence of attention, not of skill. It gives no direction or timing.

## How it fails or backfires
- The cue detaches from skill. Attention feeds on itself, so a person can be much copied for being much copied.
- Domain spill. A reputation from one field is applied to another where it carries little information.
- Manufactured prestige. Bought followers and staged deference are fabricated social proof. They are out of scope here and are described so they can be detected.

## Diagnostic questions
1. Could the followers see the model's actual results? If yes, test success copying first.
2. What exactly signals prestige here: attention, copy counts, titles, deference?
3. Was the prestige earned in the same domain as the behaviour being copied?
4. Did the followers resemble the model before they followed?
5. Can the attention count be bought or faked on this platform?
