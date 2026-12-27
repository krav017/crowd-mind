# Carry-back follow-up: cards-14-twins (branches 1 to 4, plus five branch 5 cards)

Theorist, 2026-12-27. Scope: 72 cards of branches 1 to 4 and conformist-transmission, payoff-biased-learning, prestige-bias, forecasting-and-calibration, mimetic-desire. Question: does any card line still say something that a library note, corrected after the 26 December sweep, no longer says?

## Method

- 112 notes carry a `skeptic_redteam_fix_r1` or `skeptic_redteam_refix_r1` record. 47 of them are cited by cards in scope. Each of the 47 was read next to every card line that links it.
- The scope slugs were looked up in the known-lines list, C1, C2, LA (section 8), LB (twins) and `work/r1-resign-results.md`. The minor fixes made in place there were also searched for in the cards.
- Every fix is written from the note as it stands on 2026-12-27.
- 26 cards cite none of the 47 notes. They were searched for the known wrong facts only and were not opened in this pass: freud-leader-identification, deindividuation-and-side, social-identity-theory, what-died-and-why, informational-conformity, normative-conformity, committed-minorities, dynamic-norms, pluralistic-ignorance, spiral-of-silence-model, engaged-followership, obedience-to-authority, collective-euphoria, collective-narcissism, identity-fusion, ingroup-and-outgroup, charisma, demagoguery, identity-leadership-model, status-seeking, uncertainty-identity, informational-cascades, bass-diffusion-model, bounded-confidence-models, critical-mass, mimetic-desire.
- 39 cards were opened at their citing lines and agree with the notes. Part of them were read in full, the rest only at those lines.

## Changed cards (12)

Line numbers are those of the file after the edit.

| card | line | old fact | new fact | note |
|---|---|---|---|---|
| preference-falsification | 51 | the flip looks inevitable in hindsight | it is easy to explain afterwards | kuran-1995-private-truths |
| preference-falsification | 58 | falsification strongest after a visible sanction and among people with other information | strongest among people with other information who were also exposed to sanctions; a sudden threat is not the only condition | jiang-2016-lying-or-believing |
| preference-falsification | 61 | Kuran 1991 is a threshold model | the abstract states no personal threshold; the book is threshold-style by secondary accounts; the account dates from April 1989 | kuran-1991-now-out-of-never, kuran-1995-private-truths |
| preference-falsification | 62, 65 | an indirect measure of actual support fell by a similar amount; one second measurement in China | the authors' measure fell equally markedly by the abstract, no size given; two list-experiment studies in China | jiang-2016-lying-or-believing |
| preference-falsification | 68, 85 | under 10 points used as the base rate with no limit | number of authoritarian cases in the pool is not in the abstract, so use there is an extrapolation; a measured list gap also raises the rate | blair-2020-sensitivity-bias |
| ellul-total-propaganda | 65 | Huang bullet without design; one extension (Venezuela) | 598 crowdsourced volunteers, protest lower by 0.069 on a 0-to-1 scale, mildest message not significant; extensions in Venezuela, the United States and Turkey | huang-2018-hard-propaganda |
| ellul-total-propaganda | 68 | volume and repetition are weak | that is from accounts of the book; the held truth-effect meta-analysis points the other way on repetition; the news meta-analysis is not arm's length | mercier-2020-not-born-yesterday, dechene-2010-truth-effect-meta, pfander-2025-news-judgements-meta |
| bernays-engineering-consent | 81 | repetition and volume are weak, and a meta-analysis fits this | same correction; the meta-analysis fits the checking claim, not the repetition claim | same three notes |
| feedback-loops | 45, 49 | Glenski 2017 is a conceptual replication; two field experiments, one a replication | another team reused the idea; the note types it as a primary study | glenski-2017-rating-effects-reddit |
| inoculation-theory | 65 | four of the nine sources come from one group | five of the eleven | the five notes with group `cambridge-inoculation` |
| mcphail-critique | 52 | no source here is a meta-analysis | apart from the laboratory meta-analysis cited just above | postmes-1998-deindividuation |
| elaborated-social-identity-model | 75 | the remedy is fragile, no limit given | one operation, small protests (about 40 people at the largest one counted), cannot test escalation; two authors have published with Stott | gorringe-2012-facilitating-ineffective-protest |
| need-to-belong | 88, 100 | accepted applicants; sent to register Black voters; both groups shared the movement's values | applicants; sent to Mississippi; values disposed people to take part, structure mainly separated the groups | mcadam-1986-high-risk-activism |
| hoffer-true-believer | 115 | 241 accepted applicants who stayed home | 241 applicants who withdrew | mcadam-1986-high-risk-activism |
| homophily | 67 | independent analysis of Facebook's public URL data | a separate team's analysis of URL data released to researchers | gonzalez-bailon-2023-ideological-segregation |
| shared-fate | 35 | seeing others help is a second driver | a second predictor, in a survey at one time point | drury-2015-chile-earthquake |
| shared-fate | 47, 48 | two phrases copied from abstracts (7 and 10 tokens) | reworded, no fact changed | drury-2009-everyone-for-themselves, drury-2015-chile-earthquake |
| mcdougall-group-emotion | 47 | the full chain is weakly tested, stated as the book's point | marked as the source note's own judgement | hatfield-1994-emotional-contagion |

One source added to two cards: `dechene-2010-truth-effect-meta` (verified) in ellul-total-propaganda and bernays-engineering-consent. No grade changed. Each card is `draft`, unsigned, with a `twins_14` entry inside its one `carryback_p8` record.

## Grade doubts

- feedback-loops: its narrow step no longer has a source typed as a replication. The card is already `contested`, so nothing moves; it closes one route to `solid`.

## Twins for other owners

- Claim `preference-falsification-and-sudden-cascades`, line 39: "an indirect measure of actual support" and "the one direct measurement in the library". The note says a measure of actual support, and records two more China studies without notes.
- `collective-action-framing` lines 67 and 81, `resource-mobilization` lines 54 and 79: "accepted applicants" and the voter-registration purpose carry only mcadam-1986, whose abstract has neither. Both facts have other held support (the federal report used in `freedom-summer-1964` for the purpose, mcadam-1989 for "accepted" in its own sample), so the cure is a citation or a cut.
- `freedom-summer-1964` line 124, `exam-intervene-ethically` line 97 and `synthesis/unified-model.md` line 131: "accepted applicants", same point.

## Checks

`validate.py`: 0 errors. `wording_check.py --offline --cross` on the 12 cards: 0 prose hits, 0 long quotes. `build_index.py` was not run, as instructed.
