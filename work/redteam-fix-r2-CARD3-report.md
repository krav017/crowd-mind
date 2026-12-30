# Red-team round 2, fix part CARD3: owner's report (theorist, 2026-12-30)

All 21 listed files changed: 20 cards and one frontier file. The last three were added to the list during the work. Each entry repeated a fact corrected today in a library note or a case; each new sentence was written from the source named below. No grade touched, no `sources` line changed. Each file is `draft`, `reviewer_agent` empty, with one `redteam_fix_r2` record. No entry declined.

## Per unit

Line numbers are the ones in the work list; the new record line moves the text down by one.

| card (line) | what changed | source it was written from |
|---|---|---|
| `agenda-setting` (56) | 36 national outlets and their lead over legislators and public samples added; upward reading kept to politicians; authors call it descriptive | `barbera-2019-who-leads-who-follows`, Method, Replication and critique |
| `conformist-transmission` (65) | result of Wakano and Aoki 2007: agrees on social learning, contradicts on the strength of the bias | `henrich-1998-conformist-transmission`, Replication and critique |
| `elaboration-likelihood-model` (69) | Kitchen credited with the call for a clearer definition only; circularity marked as the library's own reading | `carpenter-2014-elm-argument-quality-meta`, Replication and critique; `kitchen-2014-elm-review-critique` |
| `engaged-followership` (69) | legitimacy ran against expectation, is not seen in the simple comparison, and may be unreliable | `haslam-2014-meta-milgram`, Key findings |
| `obedience-to-authority` (57) | direction of all eight predictors; the unstable legitimacy result; the confounding limit | same |
| `deindividuation-and-side` (91) | absence line scoped to direct replications, with search and date; two close 1979 studies named, not weighed | `diener-1976-halloween-deindividuation`; OpenAlex abstracts 10.2466/pr0.1979.44.2.422 and 10.1037/0022-3514.37.10.1835, opened today |
| `tarde-imitation` (54) | only the third experiment (Study 2) tested pursuit of the goal | `corcoran-2020-goal-contagion-null`, Method |
| `emotional-contagion-appraisal` (44, 53) | the check on 49 decisions, its correlations and its nulls. One null bears on this card directly: the other person's own ratings did not go with the participant's appraisals | `parkinson-2009-affecting-others`, Replication and critique |
| `mcdougall-group-emotion` (52) | the same check, with the null for anxiety at the second time point | same |
| `festival-crowds` (63) | sample sizes; questionnaire link only through closeness, total effects not significant | `neville-2011-experience-collective-participation`, Method, Key findings |
| `collective-euphoria` (50) | questionnaire separated from the interviews, same limit | same |
| `riot-escalation` (61) | situations can override motives; motives not ruled out | `nassauer-2019-situational-breakdowns`; OpenAlex abstract re-opened |
| `social-identity-model-of-crowds` (92) | the book compares factors and its abstract does not rank them | same |
| `panic-myth` (43) | "unannounced" removed; what the paper says about forewarning added | `proulx-1991-underground-evacuation-messages`, Method |
| `collective-fear` (62, 71, 92) | behaviour alone: d = 0.27 (0.13 to 0.42), I-squared 92%, self-reports included; the critique still stands; drills as above | `tannenbaum-2015-fear-appeals-meta`; `proulx-1991-underground-evacuation-messages` |
| `ai-persuasion` (211) | parity tied to Studies 1 and 2 | `bai-2025-llm-messages-policy`, Method |
| `sport-crowds` (61) | design role not confirmed; co-authorship and funder given | `stott-2008-tackling-hooliganism`, Replication and critique |
| `ellul-total-propaganda` (34, 49) | German exposure given as school, Hitler Youth and state media | OpenAlex abstract 10.1073/pnas.1414822112, re-opened today; `voigtlander-2015-nazi-indoctrination` |
| `pilgrimage-crowds` (76) | origin of each later toll: agency tallies for the letter, no named issuer for the clinical paper; that both papers are by Iranian teams is kept as a fact, not as the reason for the dispute | Salamati letter, references 3 and 4, in the round 2 auditor's saved copy of PMC5038153 (Europe PMC gave no article text today); OpenAlex abstract 10.32592/ircmj.2021.23.3.92, opened today |
| `frontier-movements-and-mobilization` (226) | "coalition" replaced by formal organization, with its name | Cheng full text, saved copy, p. 639 and the passage on the two June rallies |
| `collective-effervescence` (53) | the expectancy critique is disputed, not unanswered; the 2023 reply named and given no weight | OpenAlex abstract 10.1162/opmi_a_00103, opened today; the body was not opened |

The rest of each file was searched for the same fact. No diagnostic question, use line or glossary entry repeated one.

## Twins not on any round 2 list

- `map/5-judgment-uncertainty/forecasting-mimesis/mimetic-desire.md`:72 gives "three experiments, 840 students" as the base for not adopting the goal. Only Study 2 tested pursuit (`corcoran-2020-goal-contagion-null`).
- `map/3-emotion-identity/collective-emotion/collective-effervescence.md`:63 counts the festival survey as fitting the shared-identity reading without the limit: linked only through relatedness, total effects not significant (`neville-2011-experience-collective-participation`). Incomplete more than wrong.
- `frontier/review.md`:888 says "a formal coalition" ran the June marches in Hong Kong. The source says formal organization (Cheng, p. 639).

Other twins met (the claims on AI persuasion, policing and panic; two frontier files; the WTC case; `fieldwork`) are already on the CLAIMS, SYNFRONT, CASES and METH lists.

## Unsettled

- `engaged-followership`: the pooled Milgram data show lower obedience with a non-directive experimenter (B = -2.79). That sits awkwardly with the model's claim that bare orders lower compliance. The entry asked only for legitimacy, so the card points to `obedience-to-authority` for the directions and does not discuss this.
- `voigtlander-2015-nazi-indoctrination`, Replication and critique, says the exposure was "schooling and youth organization, not media alone". The abstract also names radio, print and film. Not wrong, but it invites the reading corrected here.

## Outside finds

Miller and Rowold 1979 and Beaman and colleagues 1979 (DOIs above), already listed by the LIB1 owner. Tunçgenç and colleagues 2023, already listed by the CLAIMS owner.

## Grade doubts

None raised by these corrections.

## Checks

`tools/validate.py`: 0 errors. `tools/wording_check.py --offline --cross` on all 21 files: one hit, `panic-myth` line 84 (8 tokens, mostly names, the Station nightclub fire), in a line not changed here.

## Second key (skeptic, 2026-12-30)

All 23 files signed: 20 pass, 3 minor, 0 fail. Every changed sentence was read against its library note. Opened again today on OpenAlex: Miller and Rowold 1979, Beaman and colleagues 1979, Tunçgenç and colleagues 2023, Voigtländer and Voth 2015, Mehrvarz and colleagues 2021. The Salamati letter was read in the saved full text; its references 3 and 4 are an Associated Press and a Reuters count, as the card says. No correction was over-applied and no grade changed.

Minor, fixed in place:

- `collective-effervescence`, Rival explanations: the festival survey's limit added (98 people, link only through closeness, total effects not significant), from `neville-2011-experience-collective-participation`, Key findings.
- `panic-myth`, Real example: first sentence reworded; the wording hit is gone.
- `pilgrimage-crowds`, Mina 2015 bullet: "official" is credited to the clinical paper's abstract, the only part read.

`review` (frontier) already carried a `skeptic_redteam_r2` record from today; the later edit was added to that record.

Twins not in the owner's report, both incomplete more than wrong:

- `map/1-foundations-history/mass-society-propaganda/lippmann-pseudo-environment.md`:55 gives the legislator result of `barbera-2019-who-leads-who-follows` without the media result: in the same models 36 news outlets led legislators and every public sample. The LIB1 owner's report already names this line.
- `ledger/claims/network-contagion-of-obesity-and-happiness.md`:31 says the diary in `parkinson-2009-affecting-others` sets feeling against the other person's emotion as the diarist saw it. For 49 decisions the other person rated their own emotion in private, and the link held, except for anxiety at the second time point.

Open point, seconded from the owner's "Unsettled": `engaged-followership` says bare orders lower compliance, while the pooled Milgram data show lower obedience with a non-directive experimenter (B = -2.79, `haslam-2014-meta-milgram`, Key findings). The card only links to the list of directions. One clause under Best counter-evidence would state it in the open. Not part of this list, so not added.

A second open point, also not edited: the Markets line of `obedience-to-authority` says the model predicts weaker following when a voice looks inconsistent or its legitimacy is questioned. It is worded as a prediction and stands, but the pooled data in the corrected bullet back only the inconsistency half (B = -2.01); the legitimacy result ran the other way and may be unreliable.
