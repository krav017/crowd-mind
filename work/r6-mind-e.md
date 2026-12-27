# R6 owner report, theorist, mind group E (three playbooks)

Date: 2026-12-27. Base for "has the linked file changed": 81371a7. Skeptic's diff base for these files: e38ced7.

Files (all three changed, all now `status: draft`, `reviewer_agent:` empty, `last_checked: 2026-12-27`, one new `r6_p8` record each, no duplicate YAML key):

- `mind/playbooks/detect-synthetic-consensus.md`
- `mind/playbooks/explain-a-viral-event.md`
- `mind/playbooks/assess-a-claim-of-mass-panic.md`

No grade label changed in any of the three. No other repo file was touched. `tools/build_index.py` was not run. No git write was run.

## 1. mind/playbooks/detect-synthetic-consensus.md

### Audit finding (work/redteam-r1-M1.md, fail, JC, W48 with W49): applied

Finding: When to use said the nearest tests are two experiments and that neither varied the number of fake accounts, while the hypothesis file counts more, and two held experiments planted bots and varied their number, one of them in the field.

Applied, written from the notes, following section 8 of `synthesis/unified-model.md` as signed:

- The two one-sitting experiments are now scoped to "the belief steps of its chain" and cited. Lewandowsky 2019: ten comments under ten invented names, readers' estimate of the agreeing share higher after an agreeing thread than after an opposing one, no group without comments (note Method and Key findings). Go 2026: planted AI comments moved private agreement, coordination added nothing on average, no perceived-majority result (note Key findings).
- New paragraph: two held experiments that did plant bots and vary their number, with outcomes other than belief. `ye-2021-inertia-trend-seeking`: 12 seats, 2, 3 or 4 bots, 16 of 20 groups, no rise with more bots, some switches did not last. `monsted-2017-twitter-bots`: field experiment on Twitter, number of sources controlled, a model with sharing dependent on the number of sources fitted better (abstract only, so no number). Neither measured belief or perceived majority.
- Link added to `frontier/hypothesis-synthetic-majority-perception.md` for the list of near tests and the missing test. I do not restate its count (it says six today), so the playbook cannot go stale on that number.

### Leads

`work/r6-leads.md` and `work/r6-o3-leads.md`: no lead names this file (grep for the path in both).

### Step 3, file against the repo today

- Grade labels: synthetic-consensus `hypothesis`; ai-persuasion, social-proof, homophily, fandoms, pile-ons, troll-farms-shift-opinion `contested`; untrustworthy-source-volume-is-concentrated `solid`; mass-persuasion-is-easy `dead`. All match the files today.
- Diffs read since 81371a7 (body lines): `map/7-media-digital-crowds/ai/synthetic-consensus.md`, `map/7-media-digital-crowds/ai/ai-persuasion.md`, `map/2-social-influence/persuasion/social-proof.md`, `map/4-collective-dynamics/networks/homophily.md`, `map/7-media-digital-crowds/online-collectives/fandoms.md`, `map/7-media-digital-crowds/online-collectives/pile-ons.md`, `ledger/claims/troll-farms-shift-opinion.md`, `ledger/claims/untrustworthy-source-volume-is-concentrated.md`, `ledger/claims/mass-persuasion-is-easy.md`, plus `frontier/hypothesis-synthetic-majority-perception.md` and `frontier/review.md` section 6 as they stand.
- Step 8 (changed): the card now carries two studies of people telling AI text from human text at or near chance. Added with both notes (`jakesch-2023-ai-language-heuristics`: 50 to 52% against a chance of 50% in the note; I state "at or near chance" without the figure. `go-2026-coordinated-llm-comments`: near chance without labels).
- Step 11 (changed): the solid claim's scope is now the claim sentence's own (United States, 2016 and 2020, exposure; on Twitter also sharing). Its parent `fake-news-exposure-is-concentrated` (`contested`) is named.
- Common errors, "Trusting one detector" (changed): `rauchfleisch-2020-bot-detection-false-positives` added (cut-off, 15% bot share, about 41% of flagged accounts human, about 80% of bots missed; one team; tool version and interface of 2019). All four figures re-read in the note's Key findings.

### Step 4, absence and thinness lines

- "No measured AI swarm attack is documented in its sources": kept. Tried: grep "swarm" over library, map, ledger/claims, cases, frontier. The only held note on swarms (`schroeder-2026-ai-swarms`) reports no measured attack.
- "neither varied the number of fake accounts": kept for the two belief experiments, and the two experiments that did vary bots now follow it (the audit finding).
- "Volume in other venues may be skewed too, but that is not graded": rewritten with its search. Tried: grep of ledger/claims for concentrat, skew, small share, most active. Eleven files match a word; only the two concentration claims grade a volume skew, both for untrustworthy news sources.
- Worked example, "Whether the reviews moved sales is not known": kept. It is a statement about an invented example, not about the literature.
- `tools/absence_check.py` (run to scratch, not to the repo): one statement in this file (line 92, the invented example), two weak candidates, neither relevant.

### Step 6, the nine checks of work/brief-mind-final.md

Grades match. No sentence contradicts the synthesis; When to use now follows synthesis section 8 on this hypothesis. Case procedure: no case cited as fact; the worked example is marked invented. Frontier: the hypothesis file is now linked. Forecasting: step 13 sends the reader to `05-forecasting-protocol`; no track record is claimed. Phase 8 tools: none named; not useful in a detection playbook. Rules: detection only, no method for producing fake support, no trading line. Numbers: all re-read (12; 2, 3, 4; 16 of 20; 15%; 41%; 80%; 2016; 2020).

## 2. mind/playbooks/explain-a-viral-event.md

### Audit findings

`work/redteam-r1-M1.md`: no finding or observation names this file.

### Leads

- `work/r6-o3-leads.md:71` (explain-a-viral-event.md:65, the engagement-ranking line): "read, no change". Agreed after reading the card diff: the line states the grade and the exposure-against-attitude split, and names neither YouTube nor the audits. Already done; no edit.
- `work/r6-leads.md`: no lead names this file.

### Step 3, file against the repo today

- Grade labels: every card and claim named is `contested` today, except synthetic-consensus `hypothesis` and mass-persuasion-is-easy `dead`. All match.
- Diffs read since 81371a7: structural-virality, virality-drivers, engagement-ranking, cumulative-advantage, feedback-loops, threshold-models, homophily, network-degree-and-hubs, simple-versus-complex-contagion, digital-emotion-contagion, moral-outrage, need-to-belong, status-seeking, synthetic-consensus (cards); complex-contagion, emotional-contagion-through-feeds, false-news-spreads-faster-than-true, influencers-start-cascades, moral-outgroup-content-spreads-further, social-influence-makes-hits-unpredictable, mass-persuasion-is-easy (claims).
- Step 2 (changed): "Most large events are mostly broadcast" stated a contested card as a general fact. Now scoped to the largest dataset held (a billion events on Twitter, `goel-2016-structural-virality`), with chains and mixes named, as the synthesis and `methods/networks.md` word it.
- Step 4 (changed): the cards now carry a held study in which the main sources of one class of content were named in advance (`deverna-2024-superspreaders-low-credibility`: 10% sample, 1,000 accounts, two months, 73 to 78%, next eight months; retweets, not cascades) and the follower-count caution (`cha-2010-million-follower-fallacy`). Both added with limits.
- Step 6 (changed): "rests mainly on one lab" was thinner than the card and the synthesis today. Now: reinforcement has support from several teams for cheap one-off acts; the clustering half rests on one experiment from one lab; two outside studies point to the variety of contacts, not their number (`ugander-2012-structural-diversity`, `aral-2017-exercise-contagion`).
- Checks (changed): "None is called solid" reworded so it is scoped to the cards and claims named in the steps.
- Common errors, emotion transfer (changed): "Whether feelings shift is not shown" no longer matched the card, which now holds one experiment that asked about feeling. Now: not settled; the tone result counted words and a later test found word counts did not track felt mood (`kross-2019-counting-emotion-words`); one preregistered experiment on X lowered reported anger and sadness inside the feed with no significant change in the survey after (`piccardi-2025-feed-reranking`). I give direction only, not the point estimates.
- Worked example (changed): the Answer said reinforcement "inside clustered friend groups". The source note (`state-2015-equal-sign`) records no clustering test, and the same-platform joining study points to separate clusters. Reworded to "reinforcement from several friends" with that caveat. A method caution from `st-onge-2023-nonlinear-bias` is added to the rivals (model result, not a reanalysis of these data).
- Left as they are, after reading the linked diffs: step 1, step 3, step 5, step 7 (matches the virality-drivers card and the moral-outgroup claim today), step 8, step 9, steps 10 to 12, and the "false news spreads faster" common error (grade and scope match the claim today).

### Step 4, absence and thinness lines

- "Early luck cannot be scored: no card compares this campaign with similar ones that stayed small": kept, widened to card, claim or case, and given its search. Tried: grep for equals sign, equal sign, equal-sign and state-2015 over map, ledger/claims, cases, frontier, library. Hits: the card simple-versus-complex-contagion, the claim complex-contagion, and the notes state-2015-equal-sign, st-onge-2023-nonlinear-bias and centola-2010-online-network-experiment. None compares the campaign with ones that stayed small.
- "Whether feelings shift is not shown": rewritten (see above).
- `tools/absence_check.py`: two statements in this file (Checks lines 75 and 76); both are instructions to the reader, not claims about the literature.

### Step 6, the nine checks

Grades match. Synthesis followed where narrower (link 6 and the prescribe table row on clustered seeding; section 3 on emotion). No case is cited; the worked example reads from a card and its note. Frontier: synthetic-consensus stays `hypothesis` with its playbook link. Forecasting: step 12 sends the reader to `write-a-forecast`; no track record is claimed. Phase 8 tools: none named. Rules: no trading line; step 8 asks for inauthentic amplification to be checked, not produced. Numbers: 3 million (state-2015 note, per the earlier review record), a billion, 10%, 1,000, 73 to 78%, two months, eight months, 7 days: all re-read in the notes.

## 3. mind/playbooks/assess-a-claim-of-mass-panic.md

### Audit findings

`work/redteam-r1-M1.md`: no finding names this file. (The R1 finding on the case `hillsborough-1989` reached this file in R5; see leads.)

### Leads (work/r6-leads.md, eight lines; also work/r5-close.md:491 and :543): already done

All eight are one point: the worked example said the pages read show no official use of the word panic; nine officers' statements lost the word (panel report pp. 326-327) and the gate story began the same afternoon (p. 99); old search scopes. The R5 carryback applied this and the skeptic signed it (`carryback_p8`, `skeptic_twin_r7`). Checked again today against the case as it stands: p. 99 para 2.2.91; pp. 326-327 paras 2.11.83 to 2.11.90; search scope pp. 3-58 plus word search; 96 dead at p. 27 para 1.5; HSE p. 17 para 81; alcohol p. 15 para 72 and p. 26 para 153; jury p. 43 para 2.17; submission p. 16 paras 76-77; Federation meeting p. 360 paras 2.12.152-2.12.153. All match. No edit needed for the leads.

`work/r6-o3-leads.md`: no lead names this file.

### Step 3, file against the repo today

- Grade labels: mass-panic-in-disasters-is-rare, panic-myth, crowd-crushes-come-from-density-not-panic, crowd-crush, collective-fear, collective-resilience, crowd-density-and-flow, crowd-safety-engineering, what-died-and-why `contested`; dense-crowds-move-collectively-without-intent `solid`; the-group-mind, le-bon-group-mind, war-of-the-worlds-mass-panic `dead`. All match.
- Diffs read since 81371a7: panic-myth, crowd-crush, collective-fear, collective-resilience, crowd-density-and-flow, crowd-safety-engineering, le-bon-group-mind (cards); mass-panic-in-disasters-is-rare, crowd-crushes-come-from-density-not-panic, dense-crowds-move-collectively-without-intent, the-group-mind, war-of-the-worlds-mass-panic (claims); `cases/physical/hillsborough-1989.md`; the panel report's source note.
- When to use (changed): "none is a replication or a meta-analysis" was short of the claim and card today, which also say no large preregistered study and no rate of panic. Added, with the nearest held dataset (`van-der-wal-2021-incident-videos`: 126 videos, 107 incidents, running in 48%, delay in 35% on the composite measure, no code for panic or helping). The solid claim is now worded as its claim sentence ("waves or swings that no one intends or controls").
- Step 8 (changed): the old last sentence said the cards concede that very short time raises competitive behaviour. The collective-fear card now says "may raise" and "the evidence on both is split". Rewritten: Bataclan interviews (`dezecache-2021-mass-shooting`: more supportive acts reported where people could not get out); two ships fit the time claim and 18 wrecks do not (`frey-2010-titanic-lusitania`, `elinder-2012-maritime-disasters`); both ship studies count survival, not conduct.
- Checks (changed): the Seoul study's panic is marked as inferred from calls to the police (`liang-2024-seoul-crowd-crush`, Replication and critique; same caveat in the claim).
- Worked example, step 3 (changed): the panel note and the claim crowd-crushes-come-from-density-not-panic record survivors recalling panic in the pens among people who could not move (p. 38, paras 1.82 to 1.89; claim cites para 1.84). The example lacked it. Added, marked as from the source note and not from the case, and read against the playbook's own definition: fear without flight.
- Worked example, Strongest counter-account (changed): the case now lists three narrower dissents. The one that blames fan conduct (2000 trial, defence counsel, panel p. 57 para 1.268) is added with the trial's outcome (p. 28, paras 1.15-1.17) and a note that it concerns a surge, not flight.
- Graded answer: unchanged.

### Step 4, absence and thinness lines

- "none gives a rate of panic" (new wording): tried by grep for rate, frequency, per cent of incidents in panic-myth, the claim and the notes it cites; the card (line 63) and the claim (follow-up search of 2026-12-13) say the same. The nearest held dataset is named in the same sentence.
- "The panel found no evidence that alcohol played a part ... nothing in the disclosed documents": kept. It is the panel's finding, located in the case (p. 15 para 72; p. 26 para 153), and the next sentence gives the reach of the search.
- The R5 absence lines (searched: pp. 3-58 and word search; word search of the Jones report): kept, match the case today.
- `tools/absence_check.py`: two statements (lines 77 and 100); line 77 is an instruction, line 100 is the panel finding above.

### Step 6, the nine checks

Grades match. Synthesis sections on physical crowds and the dead list read; nothing in the playbook contradicts them. Case procedure 2: every fact in the worked example carries its page, the one line taken from the source note says so, absence lines carry their search. Frontier: none cited. Forecasting: none claimed. Phase 8 tools: none named. Rules: classic theory stays history and `dead`; no trading line. Numbers re-read: 96; 126, 107, 48%, 35%; 18 wrecks; two ships; every page and paragraph number listed above.

## 4. Four places (work/brief-carryback.md)

- Carryback tool: `python3 tools/carryback.py --unit <slug> --min-score 3` returns no candidates for any of the three (playbooks cite cards, so the link walk finds nothing). I therefore read "Replication and critique" by hand in each note I cite: lewandowsky-2019, go-2026, ye-2021, monsted-2017, jakesch-2023, rauchfleisch-2020, goel-2016, deverna-2024, cha-2010, ugander-2012, aral-2017, kross-2019, piccardi-2025, st-onge-2023, van-der-wal-2021, dezecache-2021, frey-2010, elinder-2012, liang-2024, the panel report.
- Sibling files: each card against its claim, the hypothesis file, the case; results above.
- Absence lines: above, per file.

## 5. Twins in files outside my list (advisory; I did not edit them)

- `cases/physical/hillsborough-1989.md:78`: the panic-myth paragraph does not carry the panel's own record that survivors recalled panic among people who could not move in the pens (p. 38, paras 1.82 to 1.89). The source note and the claim crowd-crushes-come-from-density-not-panic (line 113, para 1.84) both have it.
- `applications/marketing/crowd-patterns-in-marketing.md:101` and `applications/sales/crowd-patterns-in-sales.md:134`: both advise seeding densely inside one community or team and caveat only that the network half "rests mainly on one lab". Neither file mentions the two outside studies (ugander-2012, aral-2017) that the synthesis prescribe table (line 233) sets beside clustered seeding: variety of contacts, not their number, predicted joining or influence.
- `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md:53`: the Claim line says "rests mainly on one lab"; the card's own Evidence and the synthesis say one experiment from one lab. Same meaning, looser wording.
- `map/7-media-digital-crowds/ai/synthetic-consensus.md`: does not cite `rauchfleisch-2020-bot-detection-false-positives`, a held and verified test of bot-score cut-offs that bears on its detection step.

## 6. Declined

None. The M1 finding is applied. The eight leads for the panic playbook were already done in R5 and re-checked. The one o3 lead says "no change" and I agree.

## 7. Unsettled

- Lewandowsky 2019 has no group without comments, so "comments raise the perceived majority" is a contrast between agreeing and opposing threads. The playbook now says so. Whether planted comments raise the estimate above no comments at all is not shown by any held note.
- The outcome of the 2000 trial for the match commander in person is not stated in the playbook; the case gives only "one acquitted, jury could not agree on the other" (p. 28, paras 1.15-1.17), and I kept to that.
- The 73 to 78% figure (deverna-2024) comes from one team and one 10% sample; the playbook states it as one study.

## 8. Checks run

- `python3 tools/wording_check.py --offline --cross --paths <each of the three files>`: files scanned 3; prose hits 0; long quotes 0.
- Frontmatter parsed with PyYAML for each file: `status: draft`, `reviewer_agent` empty, `last_checked: 2026-12-27`, `r6_p8` present, no duplicate keys.
- Every library note cited in the three files: `verified: true`, `status: verified`.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"`:

```
validate: 0 error(s), 0 warning(s)
```

(Before my first edit the validator showed one error from another agent's folder, `work/scratch-r6-mind-c/` without a README. It was gone by the time I finished. Not mine; my scratch files are outside the repo.)

Nothing from memory was used for this task.
