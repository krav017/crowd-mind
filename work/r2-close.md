# R2 close: last 28 cards, second key (skeptic, 2026-12-27)

## Failed (owner fix owed)

### analyst-herding (key-A)

- Path: `map/6-markets/herding/analyst-herding.md`
- Problem: Over-correction. The new lines on da-2020 state the wrong direction. (1) L55: 'Users of an open forecasting platform lean the other way, toward the public numbers.' The paper runs the chen-2006 style test and finds the same sign as for sell-side analysts: Estimize users on average put too much weight on their private information. Viewing the public numbers shrinks that tilt and does not reverse it. (2) L50 ('on who is forecasting') and L69 ('split by method and by who forecasts') rest on that false contrast. (3) L91, 'The opposite error is to carry those tests over to open platforms', warns against a step the paper itself takes; the average sign does carry over. (4) L67, 'The abstract gives no effect sizes', is behind the open full text. The error started in the skeptic's own correction in work/r2-sign-5to8.md, which said da-2020 finds the opposite; the owner followed it. The other failed points on this card are cured. The card is left draft and unedited.
- Correction: L50: 'Which force wins depends on the task and, within earnings forecasts, on what the forecasters are shown.' L55, second sentence: 'On an open forecasting platform the average user leans the same way, giving private information more than the efficient weight. Users who had opened the page of public numbers showed a smaller tilt, not a reversed one ([[da-2020-harnessing-wisdom-crowds]], full text, section 3.1 and Table 2).' L67: replace 'The abstract gives no effect sizes' with 'The full text runs the same kind of test as [[chen-2006-analysts-weighting]]: the slope of forecast error on distance from the consensus was 0.424 when the public page had not been viewed and 0.150 when it had, both on the side of too much private weight (Table 2, column 1; 30,429 forecasts, 2,516 users). That comparison is observational; the randomized blind arm points the same way.' Keep the lines on better single forecasts, a worse consensus and no replication found. L69: 'Within earnings forecasts the evidence is split by method' (delete 'and by who forecasts'), and limit 'No effect sizes were read in any of these notes' to the other notes. L91: delete the 'opposite error' sentence, or replace it with 'On an open platform the same average sign was found, weaker among users who had seen the others' numbers.' The grade stays contested. The librarian should add the full-text facts to the da-2020 note first or in the same step.
- Source: Da and Huang, Harnessing the Wisdom of Crowds, Management Science (10.1287/mnsc.2019.3294), Articles in Advance PDF opened 2026-12-27 at https://www3.nd.edu/~zda/Crowd.pdf: section 2, p. 4 (average contributor overweights private signals); section 3.1 and Table 2, pp. 7-8 (0.424, reduced by 0.274 to 0.150; 30,429 forecasts, 2,516 users); experiment, p. 12 (blind interaction -0.113); note on strategic antiherding, pp. 19-20. Library note: library/frontier-2020s/da-2020-harnessing-wisdom-crowds.md

## Minor, fixed in place

- key-A: **critical-mass**. Evidence, everall-2025 bullet: 'That share averages 24%' now reads 'Among the results that tipped, that share averages 24%'. The article page (esd.copernicus.org/articles/16/189/2025) gives 24% and 28% for tipping events only, and 21% over all results.
- key-A: **schelling-tipping**. Boundary conditions, shape-of-the-rule bullet: the lead-in 'Mild is not the measured case' is cut and the sentence starts 'The authors also accept that'. The 2009 reply (PMC4214614) says the race-specific Detroit answers together imply high segregation, but the Black respondents' preference for mixed areas, if shared by all, would imply little. The lead-in went further than the source.
- key-A: **conformist-transmission**. Evidence, count paragraph: 'it did not test copying above the majority's share' now reads 'its abstract reports no test of copying above the majority's share'. Only the Molleman 2014 abstract was read.
- key-A: **institutional-herding**. Evidence, career-motive bullet: 'Two held studies test the career motive behind that model' is limited to 'among fund managers and investors'. The library also holds tests on security analysts (hong-2000), cited on the sibling cards, so the unlimited count was wrong.
- key-A: **retail-herding**. Evidence, hsieh-2020 bullet: 'the study tests no later returns' now reads 'it reports no test of later returns'. Only the abstract was read.
- key-B: **sentiment-measures**. Evidence, lee-1991 bullet: 'Both assets are held mostly by individuals' now reads 'Both assets tend to be held by individuals', as the lee-1991-closed-end-fund-puzzle note says. Signed verified.
- key-B: **misinformation-spread**. Three wordings. (1) Repetition bullet: 'Those are trivia, not news in a feed' was false for the 2026 pool (full text PMC13066098: 309 effects from standard statements, 43 from news headlines, 12 from claims). It now reads 'Most of these are trivia and other plain statements, not news in a feed.' (2) Same bullet: the opening is now 'Repetition works against doubt', because the pool finds no moderation by truth status, and the last sentence says 'once they have met it before' in place of 'each time it returns'. (3) Grade bullet: it now names the systematic review (altay-2026) beside the meta-analyses, because no meta-analysis of sharing volume is held. Signed verified.
- key-B: **affective-polarization**. Ranking-as-cause bullet: 'A caveat on the first of these' could be read as the X study. It now reads 'A caveat on the Facebook test'. Signed verified.
- key-loop: **analyst-herding**. All parts of the failed point are cured and not over-corrected. Each new sentence was compared with the Da and Huang full text, opened today at https://www3.nd.edu/~zda/Crowd.pdf, and the changed lines with the library notes. One wording repair made in place, in the first failure line (L91 before my edit, now L92). 'On an open platform the same average sign was found, weaker among users who had seen the others' numbers' came straight after 'gets the average sign wrong' and could be read backwards. It now reads: 'On an open platform the average user also gave private information too much weight, though less when the others' numbers were in view.' Card signed: status verified, reviewer_agent skeptic, record skeptic_carryback_p8 (verdict minor). Grade contested, unchanged. The owner's two refusals are accepted: the reworded L50 fits Table 2 better than my earlier text, and Table 2 gives no user count, so leaving out '2,516 users' is right. After the edit: validate.py 0 errors and 0 warnings, wording_check --offline --cross 0 prose hits, and no 6-word run shared with the full text. File: map/6-markets/herding/analyst-herding.md

## Claims, cases and frontier files behind the card (for R3, R4, R5)

- key-A: library/frontier-2020s/da-2020-harnessing-wisdom-crowds.md, Key findings: lacks the full-text result that users on average overweight private information (slope 0.424 without viewing, 0.150 with; 30,429 forecasts, 2,516 users; no-view consensus closer in 59.24% of 2,127 releases). Open PDF: https://www3.nd.edu/~zda/Crowd.pdf. The missing sign is what led to the false lines on analyst-herding.
- key-A: work/r2-sign-5to8.md:233 (request for R3): asks to add da-2020 to ledger/claims/analysts-herd-for-career-reasons.md as earnings forecasters who lean on public numbers. The direction must be corrected first: on average the sign is the same as in chen-2006-analysts-weighting; held note da-2020-harnessing-wisdom-crowds.
- key-A: ledger/claims/analysts-herd-for-career-reasons.md, Why this grade: da-2020-harnessing-wisdom-crowds is not named. If added, it belongs beside bernhardt-2006 and chen-2006 on the average sign, with the note that seeing others' numbers weakens the tilt.
- key-A: frontier/hypothesis-blind-first-forecast-gain.md:113: 'The note gives no sample or effect sizes' will be stale once the da-2020 note is updated; held note da-2020-harnessing-wisdom-crowds.
- key-A: library/frontier-2020s/chellappoo-2020-rethinking-prestige.md:43: states Cruz y Celis Peniche 2024 in reverse ('reduce to direct payoff bias unless ... highly correlated'). The abstract (10.1163/15685373-12340196, opened 2026-12-27) says the models match direct payoff bias only when cues and payoffs are highly correlated. The cards prestige-bias and payoff-biased-learning now have it right and cite this note.
- key-A: ledger/claims/conformist-and-prestige-biased-learning.md:34: 'Two direct tests are in the library' is stale; brand-2021 is a third. The claim also does not name mcelreath-2008-payoff-frequency-strategies, molleman-2014-learning-strategy-differences or the durkee-2020 note.
- key-A: ledger/claims/committed-minorities-flip-conventions.md:175: 'the critical share can be very small or large' goes past the held note iacopini-2022-critical-mass-groups (L54), which gives only 'very small' when people are slow to change, plus dependence on group size.
- key-A: map/2-social-influence/minority-influence/committed-minorities.md:120: same wording, 'very small or large in [[iacopini-2022-critical-mass-groups]]'; same held note.
- key-A: library/bench/centola-2018-tipping-points.md:108: check the same iacopini-2022 wording there.
- key-A: ledger/claims/forecasting-skill-is-real-and-trainable.md:86: 'The only outside evidence on training is Katsagounos' is stale; held note on benjamin-2023 (already on the R3 list).
- key-A: ledger/claims/crowd-wisdom-needs-independence.md: toyokawa-2019-wisdom-madness-crowds is not named (already on the R3 list).
- key-A: ledger/claims/mass-persuasion-is-easy.md: the held peisakhin-2018 and goldstein-2024 notes are not named (already on the R3 list).
- key-A: methods/simulation.md:87: 'No study has measured individual thresholds in a real crowd beforehand' is wider than the corrected card threshold-models, which says no held study has.
- key-A: library/bench/mcelreath-2008-payoff-frequency-strategies.md:47: 'People can use payoffs first and frequencies second' gives an order; the abstract re-read on 2026-12-27 gives none.
- key-B: ledger/claims/algorithms-drive-polarization.md: behind the card engagement-ranking; does not name bandy-2023, liu-2025-youtube-filter-bubble or ludwig-2023-news-recommender-polarization (grep: 0 lines).
- key-B: ledger/claims/echo-chambers-enclose-most-users.md: behind the card echo-chambers; does not name levy-2021-social-media-news-polarization, liu-2025-youtube-filter-bubble, cookson-2023 or ludwig-2023-news-recommender-polarization (grep: 0 lines).
- key-B: ledger/claims/investor-sentiment-predicts-returns.md: names no text measure (cookson-2024-social-signal, bollen-2011), nor the 2024 re-test of 29 predictors by Goyal, Welch and Zafirov that the huang-2015-sentiment-aligned note records.
- key-B: ledger/claims/prebunking-durability.md: lacks the YouTube field figure h = 0.09 against a registered minimum of 0.10, the one question within 24 hours, the Google Jigsaw funding and design role, and the 2025 re-run by Seabrooke and colleagues; all are in library/frontier-2020s/roozenbeek-2022-inoculation-videos.md.
- key-B: ledger/claims/fake-news-exposure-is-concentrated.md: names neither altay-2026-misinformation-prevalence-review (median 70%, range 37 to 80%, for the top 1%) nor altay-2022-quantifying-infodemic.
- key-B: ledger/claims/false-news-spreads-faster-than-true.md: does not name mosleh-2025, which the card misinformation-spread now carries.
- key-B: ledger/claims/moral-outgroup-content-spreads-further.md, line 101: 'It should get its own claim file' is stale; ledger/claims/us-elite-outparty-posts-draw-more-engagement.md exists.
- key-B: ledger/claims/untrustworthy-source-volume-is-concentrated.md, line 63, last sentence 'It is a preprint' (of dahlke-2026) is stale: the dahlke-2026-ai-untrustworthy-websites-2024 note records publication in Nature Communications, online 2026-12-19, doi 10.1038/s41467-026-80223-2. The same word stands in the 'checked' record in its frontmatter.
- key-B: ledger/claims/collective-effervescence-bonds-ritual-crowds.md, line 43: 'finds a medium effect of synchrony on prosociality ... moderated by experimenter effects' is the same stale line now corrected on festival-crowds and pilgrimage-crowds. The rennung-2016-synchrony-prosociality-meta note gives blinded attitudes g = 0.31 (0.60 unblinded) and blinded behaviour g = 0.07 (-0.19 to 0.33, nine experiments; 0.63 unblinded). Line 53 should say which outcome a blinded test must move.
- key-B: ledger/claims/crowd-crushes-come-from-density-not-panic.md: does not use ventre-1981-crowd-ingress on cause of death (compression, not trampling), which crowd-crush now carries.
- key-B: library/bench/ventre-1981-crowd-ingress.md: does not carry the cause-of-death lines that crowd-crush cites. PDF p. 90 (reprinted magazine report): the coroner's office gave suffocation from compression and also a mob stampede. PDF p. 70 (engineer's paper, p. 10): asphyxia is more typical than trampling. Its Method says only the opening chapters and table 2 were read. Both pages were opened by me on 2026-12-27 at https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir81-2361.pdf.
- key-B: library/bench/newson-2018-football-warriors.md, Replication and critique: it calls the team outside the social identity network, but does not say that co-author Michael D. Buhrmester wrote the 2015 review 'Identity Fusion' with William Swann, founder of the fusion line (OpenAlex search result, doi 10.1177/0963721414551363). This answers the owner's question: no author is shared with swann-2009, but the fan survey is not cleanly independent of the founding line. The card identity-fusion says 'nearest', not 'independent', so it stands; one clause there would help at its next edit.
- key-B: library/*/dechene-2010-truth-effect-meta.md, line 50: lacks the item-type split of the 2026 pool (Ye and colleagues, PMC13066098): standard statements g = 0.41 (0.33 to 0.48, 309 effects), news headlines g = 0.17 (0.01 to 0.34, 43 effects), claims g = 0.47 (0.20 to 0.73, 12 effects), no moderation by truth status. The headline figure is the one misinformation-spread most needs.
- key-B: library note king-2017-news-media-public-expression, line 44: 'not opinion change' rests on the abstract only. The article (p. 4) and supplement (sections 2.3 and 2.4, printed pp. 12-13) report a 2.3-point move toward the articles. The study was not powered for that test, and the move is significant only when five or six days are tested jointly. Copies: https://gking.harvard.edu/files/776.full_.pdf and https://gking.harvard.edu/files/aao1100_king_sm.pdf.
- key-B: 'Cards that depend on it' lines are behind the cards in these library notes: da-costa-2023-collective-behavior-review (collective-action-framing), choi-2025-itaewon-bystander-cpr and ventre-1981-crowd-ingress (crowd-crush), newson-2018-football-warriors (identity-fusion), cookson-2024-social-signal (sentiment-measures), dahlke-2026 and altay-2026 (misinformation-spread), brady-2026 (affective-polarization), bandy-2023 (engagement-ranking).
- key-B: library/bench/mogan-2017-synchrony-meta.md: says of rennung-2016 that its 'abstract was read' and that it 'reports a medium effect and an experimenter effect'. The full text has since been read and the behaviour effect is near zero with blinded experimenters.
- key-B: Advisories on signed cards, not needed for the signature: noise-traders could name the 2024 re-test recorded in the huang-2015 note; echo-chambers could name piccardi-2025-feed-reranking and stray-2026-prosocial-ranking-challenge for step 6; festival-crowds and pilgrimage-crowds could say, as collective-effervescence does, that 4 of the 15 blinded experiments come from two authors of atwood-2022; misinformation-spread: the altay-2026 pool includes grinberg-2019, so it is not an independent leg.
- key-loop: ledger/claims/analysts-herd-for-career-reasons.md, supporting/opposing lists, 'Against' and 'the two tasks point in opposite directions': behind the card. It names none of kim-2023-do-analysts-herd (opposes the two anti-herding tests on the same task), roider-2016-reputational-herding-lab (the motive added little herding; its note records Yan 2025) or da-2020-harnessing-wisdom-crowds. If da-2020 goes in, it belongs beside chen-2006 on the opposing side: platform users overweight private information on average, less so when they see others' numbers.
- key-loop: work/r2-sign-5to8.md, lines 71-72 and 233: the skeptic's own text has the wrong direction for da-2020 ('finds the opposite'; 'earnings forecasters lean on public numbers'). R3 must not copy it into the claim. Held note: da-2020-harnessing-wisdom-crowds; source: full text section 3.1 and Table 2.
- key-loop: library/frontier-2020s/da-2020-harnessing-wisdom-crowds.md (librarian): Thesis 'their private information never reaches the average' is too strong. The Method line saying sample and effect sizes are not given is behind the open full text. Key finding 1 needs the average sign beside it. To add: slope 0.424 without a page view and 0.150 with one (Table 2, column 1; 30,429 forecasts); blind arm 0.670 and -0.113 (Table 5, panel C); blind consensus better in 62 of 103 releases (section 4.1); overall slope 0.18 (note 15); broad use of 'herding' (note 3); sample of 38,115 forecasts and 2,516 users (section 2.4, Table 1). The card's numbers rest on the opened PDF until the note holds them.
- key-loop: frontier/hypothesis-blind-first-forecast-gain.md, line 113 ('The note gives no sample or effect sizes') and line 151 ('the da-2020 note gives no effect size to anchor it'): true today, stale once the da-2020 note is updated.
- key-loop: mind/playbooks/tell-herding-from-common-information.md, line 63: states flatly that analysts 'lean away from consensus in earnings forecasts'. The card now says 'most tests show', with kim-2023 as the exception. Small hedge for the theorist, not a false line.

## Grade doubts and advisories

- key-A: No grade change is asked for. All 14 cards stay contested.
- key-A: trading-apps, the owner's question: the grade paragraph (L61) and mechanism step 1 are enough and the Claim need not be narrowed at contested. The grep over library notes on apps and phones found no held note that reports a phone app raising total trading, so the disclosure is true. Advisory: 'raise risk-taking, and may raise trading' would fit the evidence more closely if the owner edits the card again.
- key-A: advisory, threshold-models: held notes alexander-2022, wan-2025-reach-reinforcement and state-2015 could be named.
- key-A: advisory, epistemic-vigilance: the held levy-2021 result (counter-attitudinal news lowered hostility) could sit beside bail-2018.
- key-A: advisory, wisdom-of-crowds: the reproduction dispute on grossmann-2023 (martinovici-2026) is named on forecasting-and-calibration but not here.
- key-A: advisory, institutional-herding: roider-2016 and drehmann-2005 share an author (Roider), so they are not two fully separate teams.
- key-A: advisory, minsky-kindleberger-anatomy: held notes thompson-2007 and mcclure-2017 offer explanations of the 1637 common-bulb spike and could be named.
- key-loop: No doubt on the grade: contested stands. Da and Huang repeat the Chen test with a second team and find the same average sign, but on platform users. Kim 2023 still opposes on sell-side earnings forecasts, and recommendation herding has no replication or meta-analysis.
- key-loop: Advisory for the card, not a fail: note 7 of Da and Huang says deliberate anti-herding is not prevalent on Estimize because the scoring punishes bold misses. A later edit could add that the platform tilt is an overweight on private information and that the authors do not read it as strategic standing out.
- key-loop: Advisory for the card, not a fail: the blind-arm slope of 0.670 comes from a regression with release fixed effects. The authors compare it with 0.489 (Table 2, column 3), not with 0.424. The card does not compare them, but the two figures sit in one bullet.

## Theorist reply A

All 14 cards are fixed and none failed. No grade was changed: all 14 stay `contested`, `status: draft`, reviewer empty, `last_checked: 2026-12-27`.

- **Record:** `carryback_p8` is extended with a nested `r2_sign5` or `r2_sign6` record. There are no duplicate keys.
- **Checks after the last edit:** `validate.py` gives 0 errors (621 warnings, repo-wide). `wording_check --offline --cross` on all 14 cards gives 0 prose hits and 0 long quotes. An earlier run found one 7-word run in forecasting-and-calibration and one in epistemic-vigilance; both were reworded.
- **Files touched:** only these 14 cards. No git, no build_index, no library notes edited.
- Line numbers below are current. Paths are under `map/`.

## Sign-5 cards

**1. critical-mass** (`4-collective-dynamics/thresholds-tipping/critical-mass.md`). Sources added: everall-2025, onken-2021, chenoweth-2020-future-nonviolent-resistance, ashery-2025.
- L68: "It moves with group size" -> "In a model, it moves with group size" (iacopini note).
- L80, new: Everall review. 86 results from 13 papers, 59 tipped. Average share 24% in models; 27% in experiments by the abstract, 28% in the main text; band 10% to 43%. It counts adopters at take-off, not a committed core (everall note).
- L82: "Three laboratories show that tipping past a critical point occurs" -> three unrelated laboratories show groups tipping, and only the 2018 study brackets a share. The review is named as not a formal meta-analysis, with the 2018 study among its inputs. "No independent replication ... exists" -> "The library holds no independent replication, with people".
- L86: "very small or large in iacopini" -> "sometimes very small in the model of". Added the referee warning on 20% to 25% (everall note) and language-model agents at 2% to 67% (ashery note).
- L88: added falling success of nonviolent campaigns before 2020 (chenoweth future note) and the reply to the recoding (onken note).

**2. schelling-tipping** (same folder). No source added. Written from the 2009 reply (PMC4214614, full text) and the comment's preprint abstract (arXiv 0801.0719v1), both opened today.
- L34: "mild preferences are sufficient" -> they can be enough when people follow a step rule.
- L35: "The shape of the preference rule is not decisive" -> it matters most when preferences are mild. With mild preferences the step rule segregates more. With strong ones both segregate, and the smooth rule gets there faster. The remaining dispute at the strong end and the Detroit survey point are stated.

**3. threshold-models** (same folder). Sources added: beaman-2021, romero-2011, weng-2013.
- L37: added the field experiment in 200 Malawian villages as indirect support for a costly act. Exposures were not randomized and no effect size was read.
- L40: "no study measured" -> "no held study measured".
- L46, new counter-evidence: idioms and viral memes seem to need no second signal.

**4. conformist-transmission** (`5-judgment-uncertainty/cultural-learning/`). Sources added: mcelreath-2008, molleman-2014.
- L54 and L55: two new evidence bullets.
- L57: "five studies form two author clusters" -> six of seven form two clusters. Only Molleman stands outside, and it did not test the strict definition.
- L71 and L88: visible payoffs no longer rule out frequency copying.
- Beyond the list:
  - L69: "samples a few demonstrators at random" -> copies at random from a fixed few (acerbi note).
  - L74: "herding onto a poor option" -> "herding" (Toyokawa abstract, PubMed 30944445, opened today).

**5. payoff-biased-learning** (same folder). No source added.
- L65: the 2024 modelling paper was reversed. Old: models collapse into payoff bias "unless prestige cues and payoffs are highly correlated". New: the two are equivalent, and such copying can be called adaptive, only where cues track payoffs closely (abstract, doi 10.1163/15685373-12340196, opened today).

**6. prestige-bias** (same folder). Source added: durkee-2020.
- L41, Claim: "as a fallback, not as a blanket rule" -> whether it is only a fallback, or also competes with visible success, is not settled.
- L49: the dominance half is marked as disputed, with the defenders' answer (durkee note).
- L53: "Used mainly when direct success information is missing" -> one experiment found that, and the arrowhead experiment does not fit it (brand-2020 and atkisson notes).
- L67: same 2024 correction as card 5.
- L69: "the null comes from inside the same group" -> it shares one author with the Brand studies, so it is not a fully outside test (Crossref 10.3390/g12040089, opened today).

**7. forecasting-and-calibration** (`5-judgment-uncertainty/forecasting-mimesis/`). Source added: karger-2025-forecastbench.
- L91, Claim: "credentials alone do not predict who they are" -> being an expert in the field is not enough on average, although narrow domain expertise, seniority and tested ability each went with better forecasts in at least one study.
- L110, L112, L113, L114: added the predictors held in the himmelstein, mandel, chang and grossmann notes.
- L115, new: Brier 0.096 for 39 superforecasters against 0.121 for 500 members of the public.
- L118, new: these links are correlational.
- L123: wording only.

**8. epistemic-vigilance** (`5-judgment-uncertainty/vigilance-wisdom/`). Sources added: peisakhin-2018, guess-2020, goldstein-2024, bail-2018.
- L45, new: broadcast evidence for step 2 (Nazi radio; Ukraine 2014).
- L49: "two independent meta-analyses" -> the teams are unrelated, but the first is close to the thesis's authors.
- L54: Ukraine added to the propaganda effects.
- L56, new: 8,221 US adults; agreement 24.4% with no article, 47.4% after a real propaganda article, 43.5% after a GPT-3 one.
- L81: "can repel it, as in the radio case" -> repelling is the exception. Bail is set against three null experiments, and the ledger grades backfire-effect dead.

**9. wisdom-of-crowds** (same folder). Sources added: toyokawa-2019, grossmann-2023, godel-2021, karger-2025.
- L64, Claim: adds "and how hard the question is".
- L77 and L78: "Beating the best member or an expert ... is not shown here" -> both comparisons are shown with split results.
- L87: Jayles on underestimation is now a model prediction, not a result (abstract, doi 10.1073/pnas.1703695114, opened today).
- L89, new: Toyokawa bullet.

**10. analyst-herding** (`6-markets/herding/`). Source added: da-2020 (abstract, doi 10.1287/mnsc.2019.3294, opened today).
- L67, new: Estimize bullet.
- L50, L55, L69: the anti-herding result is limited to sell-side analysts.
- L91: "gets the sign wrong" -> gets the average sign wrong for sell-side earnings forecasts. The opposite error is named too.
- L93: "No field study with a note here" -> "No held field study of analysts".

## Sign-6 cards

**11. institutional-herding** (`6-markets/herding/`). Sources added: chevalier-1999, roider-2016.
- L81, new: two held tests of the career motive, which disagree. The fund-manager data fit it. In the laboratory, reputation added little herding.
- L83: "a moving price stops herding" -> "prevented herding", followed by "That limit is not absolute", with Park and Sgroi 2012 as the drehmann note records it. Advisory taken: the 2010 pooled chapter recorded in the bikhchandani note is named, with no weight on the grade.
- L69, beyond the list: "Much stronger in corporate bonds ... in speculative-grade, small, illiquid issues" -> it is the price distortion that is worst in those bonds, not the amount of herding (cai-2019 note, Key findings).
- L100: added that these are past patterns, not rules for buying or selling.
- L106: "Fading institutional demand early" -> "Reading a herd as the sign of an early reversal", so it no longer reads as a trade.

**12. retail-herding** (same folder). Source added: hsieh-2020.
- L71, new: Hsieh bullet with its limits.
- L62: in falling markets, selling herds appear in large firms whose prices drop most (hsieh note).
- L64: "stocks that small trades pushed up" -> "stocks with a high share of signed small trades" (leung note).
- L77: "three teams and two countries" -> four teams, three in two named countries and a fourth whose abstract does not name its market.

**13. minsky-kindleberger-anatomy** (`6-markets/mania-anatomy/`). Sources added: sornette-2003, bree-2013, chang-2006, french-2006, shiller-2015.
- L44: "No source in the library gives a timing rule." -> the model gives none. One group claims a price signature before crashes, and two outside tests give partial support at best (7 of 11 Hang Seng crashes; the 1987 result depends on the information used). Neither note gives a false-alarm rate.
- L60, beyond the list: "have explanations based on fundamentals" -> Garber argues this, and it is disputed. A critic says it leaves the January 1637 spike in common bulbs unexplained, and that Garber concedes this (french note).
- L59, beyond the list: Shiller's opposing view added in one sentence. His ratio is meant for ten to twenty years and dates no crash (shiller note). "tested this" -> "tested Fama's position".

**14. trading-apps** (`6-markets/retail-era/`). Source added: barber-2009 (advisory taken).
- L52: added that the 2002 authors report lower costs, speed and ease did not explain the change, and point to overconfidence. The 401(k) web study is set beside it (trading frequency doubled in 18 months), so the friction evidence is called split (barber-2002 note; both abstracts opened today).
- L37: mechanism step 1 now says it is disputed whether ease alone raises trading.
- L73, lower-cost rival: the 2002 authors did not support this reading for their sample; the 401(k) study fits it.
- L57: added the 2009 week-up, year-down result.
- L61: "Four notes share one research team" -> five. Added that the "raise trading" half of the Claim rests on the move to the web, not on phone apps.
- The Claim text is unchanged. **For the skeptic:** decide whether L61 is enough or the Claim should be narrowed.

## Declined or not taken
- No skeptic correction was wrong against its source, so none is declined.
- Optional items left out:
  - critical-mass: passaro-2026 (machines only, same group as ashery).
  - threshold-models: alexander-2022 (secondary analysis) and miner-2026 (no threshold test).
  - epistemic-vigilance: velez-2026 and altay-2023 (nice to have).
- Carryback candidates at score 3 or more left out on the sign-6 cards:
  - institutional-herding: weizsacker-2010, hung-2001 and hong-2000 (cascade theory and analysts, covered by sibling cards).
  - minsky-kindleberger-anatomy: hoppit-2002 (its note names no specific myth), mackay-1841, mcclure-2017, thompson-2007.
  - retail-herding: da-2011, frey-2014.

## Library note with a wrong line (not edited)
- `library/frontier-2020s/chellappoo-2020-rethinking-prestige.md`, L43. It says prestige and success bias reduce to direct payoff bias "unless prestige cues and payoffs are highly correlated". The abstract says the reverse: the equivalence depends on a high correlation between cues and payoffs.

## Requests to the librarian (studies cited only through another note)
- Cruz y Celis Peniche 2024, doi 10.1163/15685373-12340196.
- Park and Sgroi 2012, doi 10.1016/j.euroecorev.2012.04.006.
- Hachicha and colleagues, 2010 chapter (recorded in the bikhchandani-2000 note).
- Choi, Laibson and Metrick, doi 10.3386/w7878.
- Goetzmann, Manninen and Tyler 2026, doi 10.3386/w34903.

Nothing in this report comes from memory; the memory store was empty.

## Theorist reply B

THEORIST REPORT: r2-sign failed cards (sign-6 part, sign-7, sign-8, fix-B). 14 of 14 cards fixed. 2026-12-27.

All paths are under . Line numbers are the current ones.

**Final checks, run after the last edit**
- `validate.py`: 0 errors, 621 warnings (same count as before my edits).
- `wording_check.py --offline --cross` on all 14 cards: 0 prose hits, 0 long quotes.
- Every card is draft with an empty reviewer, last_checked 2026-12-27 and its grade unchanged. An `r2_sign58` entry sits inside `carryback_p8`.
- Every added source is `verified: true` and linked in the body.

**Pages opened today, beyond the notes**
- King 2017 article PDF and supplement (gking.harvard.edu).
- NIST report nbsir81-2361, PDF pp. 70 and 90; p. 90 also read as an image.
- da Costa 2023 abstract (OpenAlex).

## Per card

**1. map/6-markets/sentiment/noise-traders.md** (+7 sources)
- L73-75, new:
  - Step 2 test: retail trades line up (kumar-2006, separate team dorn-2008). It does not show that the shared part is error. One Kumar author also wrote lee-1991.
  - Robinhood outage test (eaton-2022).
  - Steps 5 and 6 (pontiff-1996), with a pointer to limits-to-arbitrage.
- L79: "None of them tests" -> "None of these three tests"; adds that trades lining up rests on more than one team.
- L82: huang-2015 set against sibley-2016 (advisory taken).
- L87: "the nearest data point against it" -> "the nearest data are mixed". jones-2025 and the Barber studies are against; welch-2022 is on the other side, with overlapping data and a short bull-market window.
- L93: the unmeasured-risk rival now cites the black-1986 note and fama-2014 (advisory taken).
- L96: "Individuals held both" -> "tend to hold both" (lee-1991).
- L104: "The pooled evidence says otherwise" -> "Studies of pooled retail order flow say otherwise".

**2. map/6-markets/sentiment/sentiment-measures.md** (+4)
- L52, new: football-loss event test, -49 basis points after a World Cup elimination, no matching rise reported after wins (edmans-2007).
- L54: "Effect sizes were not verified. Only directions are reported" -> limited to indices, surveys and news columns.
- L62-63, new:
  - Platform tone goes with higher next-day returns, and the link vanished after January 2021 (cookson-2024). Article tone also forecasts earnings surprises (chen-2014).
  - The Twitter-mood claim was not reproduced (bollen-2011 note).
- Declined in part: the skeptic's wording that platform text breaks the pattern at short horizons. A next-day rise can be the first half of the card's own step 6, and the cookson note records no reversal test. The card says that instead.

**3. map/7-media-digital-crowds/attention-ranking/engagement-ranking.md** (+4)
- L75 Claim: "show" -> "usually show".
- L94: states that the results are share of the feed, not number of views.
- L97, new: ranking narrows news from the other side (levy-2021, gonzalez-bailon-2023).
- L103, new: Twitter holdback test (bandy-2023).
  - Share of abusive posts 0.55% ranked against 0.59% time-ordered, but about 19 against about 15 seen a month.
  - Classifier precision 52%, recall 25%. Same experiment as huszar, so one source.
- L105: "Four experiments slanted" -> three slanted; the fourth was a fixed run with no choice (liu-2025). German test added (ludwig-2023).
- L106: "adults" -> "people". "Two audits ... not cited here" -> two audits and a 2024 bot follow-up, as the hosseinmardi-2021 note records them, carrying no weight.
- L119: the unsourced line "Reach bought with hostile or bait content tends to cost trust" -> the milli-2025 result.
- L125: limited to far-left and far-right groups.

**4. map/7-media-digital-crowds/misinformation/misinformation-spread.md** (+5)
- L61 Claim: concentration is in volume; many more people meet false content at least once; readers tell true from false "when asked to judge headlines".
- L68: "Repetition works against this filter."
- L78: about 7% more engagement for lowest-quality links, same user, seven platforms (mosleh-2025).
- L79: top 1% of users hold a median 70%, range 37 to 80%, 5 studies (altay-2026, advisory taken). untrustworthy-source-volume-is-concentrated named as solid.
- L82: grade bullet no longer says there is one meta-analysis. The 2020 Weibo and Twitter Japan study is given as recorded in the altay-2023 note.
- L88-89, new:
  - Meeting it once is common: 44.3% in 2016, 26.2% in 2020, 16.5% in 2024 (moore-2023, dahlke-2026, guess-2020).
  - Repetition raises rated truth (dechene-2010).
- L93: the Altay line of work is four studies, not three.
- Not taken: guess-2019, simon-2021 and budak-2024 (advisory). They add no new point to the card.

**5. map/7-media-digital-crowds/misinformation/prebunking.md** (no new source)
- L56: "The abstract reports immediate effects only" removed.
  - The abstract does not say how soon people were tested; the YouTube question came within 24 hours.
  - h = 0.09, just under the registered 0.10.
  - Google Jigsaw funding, design role and one author stated.
- L57: the null on intention to share false items added, d = -0.35, 95% CI -0.79 to 0.09 (lu-2023).
- L63: Seabrooke 2025, "once the headline sets were counterbalanced".
- L75: "ran five videos" -> made five, ran two on YouTube (0.05 and 0.13; median 18.4 hours; duration not studied).
- L83: "can fade within two days" -> adds "when nobody is tested right after it".

**6. map/7-media-digital-crowds/polarization/affective-polarization.md** (+7)
- L122: users said the hostile posts worsened their view of the other side, by their own report (milli-2025).
- L130:
  - "against steps 4 and 5 as strong short-run causes" -> against step 4, and only for a person's own dislike.
  - Emergency-ranking caveat added (bagchi-2024, freiling-2025).
  - One-session recommender tests added (liu-2025, ludwig-2023; advisory taken).
- L131, new: beliefs about the other side are a separate outcome, and there step 5 has some support (brady-2026, brady-2023; same first author, main text of 2026 not read).
- L134: time-ordered-feed-leaves-affective-polarization-unchanged named as contested.

**7. map/7-media-digital-crowds/polarization/echo-chambers.md** (+3)
- L76: "Step 3 is weak" -> mild support on Facebook, by less than users' own choices; no cited study shows it seals most users in.
- L87: levy-2021 subscription result and the gonzalez-bailon-2023 rise from could-see to did-see to engaged.
- L92: removing ranking did not lower affective polarization (guess-2023, gauthier-2026; advisory taken). The X shift in issue views is stated.
- L93: three of four experiments tilted the videos, not four (liu-2025). ludwig-2023 added.

**8. map/7-media-digital-crowds/propaganda-agenda-framing/agenda-setting.md** (+1)
- L59-60: the false line "No study cited here measures attention and opinion after the same news coverage" removed. New bullet from the King PDFs:
  - Talk rose 62.7% of a day's volume; voiced opinion tilted about 2.3 points toward the articles.
  - Not powered for the second result; significant only over five or six days jointly; no proof that any one person changed their mind.
  - Located at article PDF p. 4 and supplement pp. 12-14.
- L44: "The evidence base ends" -> "The evidence on news coverage ends".
- L48: "First test" -> "Early test"; the mccombs-1972 note says being first is not on the opened page.
- L57: adds that posts are not survey importance and not private opinion.
- L59: peisakhin-2018 added (advisory taken), plus the second team recorded in the dellavigna-2007 note.
- L75: "Do not predict which side they take" -> coverage is a poor guide to side, about 2 points.

**9. map/7-media-digital-crowds/virality/virality-drivers.md** (+2)
- L51: "independent confirmation, but only for US political elites" -> says what the second team confirms, and that the three non-US tests are mixed.
- L54: the word-list doubt also reaches the 67% out-group figure (burton-2021 note).
- L56, new: klinger-2023 (attack posts beat all other posts, not in-party praise) and kyrychenko-2024 (reverses after the 2022 invasion; shares an author with the 67% study).

**10. map/8-movements-physical-crowds/crowd-physics/crowd-crush.md** (+2)
- L50: the false line "No source read covers the medical cause of death" -> where a cause is given, it is loss of breath under pressure.
- L68, new, with limits (ventre-1981, appendix C, PDF pp. 70 and 90; choi-2025):
  - The coroner's office, as told in a reprinted magazine report.
  - One engineer.
  - One hospital team.
- L71: "No meta-analysis ... is in the library" -> limited to what causes crush deaths.
- L78: the pastor-2015 and haghani-2019 door experiments set against each other (advisory taken).
- Declined in part: "The coroner gave asphyxiation" as a plain fact. The source is a magazine reprint, and the same office also used the word stampede. The card says both.

**11. map/8-movements-physical-crowds/mobilization/collective-action-framing.md** (+1)
- L58, new: r = 0.44, largest of eight links, with three limits (da-costa-2023; wording from the abstract).
- L62: "The independent strong evidence concerns issue frames ... not movement frames and turnout" -> two neighbouring points have strong outside evidence; neither shows that a movement's frame brings people out.
- L68: mcadam-1986 set beside r = 0.44, marked as a reading, because everyone in that sample had already applied.

**12. map/8-movements-physical-crowds/ritual-crowds/festival-crowds.md**
- L67: "medium effect on prosocial attitudes and behaviour" -> blinded results (rennung-2016):
  - Attitudes g = 0.31, against 0.60 unblinded.
  - Behaviour g = 0.07 (-0.19 to 0.33, nine experiments), against 0.63 unblinded.
- L72: the same limit set beside the flat generosity result.
- The card now agrees with collective-effervescence.

**13. map/8-movements-physical-crowds/ritual-crowds/pilgrimage-crowds.md**
- L69: same correction; step 2 has laboratory support "only for feelings" (rennung-2016).
- L76: lottery search repeated and re-dated to 2026-12-27; same 10 notes, one on a pilgrimage.

**14. map/3-emotion-identity/identity/identity-fusion.md**
- L53: "Outside review" -> "A pooled figure that is not outside confirmation". By the wolfowicz-2021 note, the r = .52 most likely comes from one 2018 paper on fusion with out-groups, and one of its authors also worked on varmann-2023.
- L57: "one review agrees ... not traced" -> no second voice; the library holds no clearly independent test of the main link, and the fan survey is the nearest.
- L79: "no pooled figure for behaviour was found" -> adds that the review has none and that only the abstract of varmann-2023 was read.

## Library notes to correct (not edited)
- king-2017-news-media-public-expression: abstract only. L44 says the outcome "is not opinion change". It lacks the 2.3-point result and its limits.
- ventre-1981-crowd-ingress: lacks the cause of death (PDF pp. 70 and 90).
- da-costa-2023-collective-behavior-review: gives r = 0.44 for "agreement with goals"; the abstract says positive attitudes, expectations, or agreement with goals or collective motive.
- mogan-2017-synchrony-meta: still describes rennung-2016 as abstract-read with a medium effect; the blinded null on behaviour is missing.
- "Cards that depend on it" lines now out of date: altay-2026, cookson-2024, dahlke-2026, brady-2026, bandy-2023.

## Grade doubts (nothing changed)
- identity-fusion: contested now rests on an in-house line, one team on a different outcome and one cross-sectional fan survey. Please also check whether newson-2018 shares authors with the founding line; I did not check it.
- No other grade doubts on these cards.

## Twins for other owners
All were already in work/r2-sign-5to8.md L229-288. Two touch these fixes directly:
- ledger claim collective-effervescence-bonds-ritual-crowds, L43: rennung-2016 without the blinded result.
- ledger claim crowd-crushes-come-from-density-not-panic: does not use ventre-1981 on cause of death.

## Requests to the librarian
- Source notes for:
  - Kunst 2018 (10.1371/journal.pone.0190639)
  - Neuman 2014 (10.1111/jcom.12088)
  - Martin and Yurukoglu 2017 (10.1257/aer.20160812)
  - Heimbach and Hinz 2016 (10.1016/j.ijresmar.2016.02.004)
  - Pennycook 2024 on inoculation and accuracy prompts
- A forensic or autopsy source on crush deaths; none is held.
- Read the two errata to guess-2023-feed-algorithms and the 2026 Carriere replication report on brady-2023. Three cards cite guess-2023 with the errata unread.


## Theorist reply, loop

## analyst-herding (map/6-markets/herding/analyst-herding.md)

The failed point is fixed and the whole card re-swept. Status is draft, reviewer empty, last_checked 2026-12-27, grade contested (unchanged). `carryback_p8` is extended with `r2_sign5_fulltext`, no duplicate key.

**Checks**
- `validate.py`: 0 errors, 15 warnings. The one check that listed them, run before my edits, showed all 15 as verified files linking this draft card.
- `wording_check --offline --cross`: 0 prose hits. It first flagged 7 words on L67, which I reworded.
- My own 6-word comparison of the card body with the Da and Huang full text found no shared run. I ran it before two last small rewordings (L50, L67).

**Pages opened today**
- Da and Huang PDF, https://www3.nd.edu/~zda/Crowd.pdf (redirects to academicweb.nd.edu; Articles in Advance, 21 pp.): sections 2, 3.1 and 4.1, Tables 1, 2 and 5, notes 3, 7 and 15.
- OpenAlex abstracts of 10.1287/mnsc.2019.3294, 10.1093/rfs/hhj007 and 10.1287/stsc.2023.0116.

The skeptic's main point is confirmed. The slope is positive with and without a page view, and in the blind arm too.

### Changed for the failed point
"D&H" is the Da and Huang full text.

| Line | Old | New | Source |
|---|---|---|---|
| L50 | Winner depends on "who is forecasting and what they are shown" | Depends on the task and, in earnings forecasts, on the side: below the consensus the lean away shrinks and may flip. Seeing others' numbers weakens the lean and did not reverse it on the platform | chen-2006 note and abstract; D&H Table 2 |
| L55 | Platform users "lean the other way" | The average user leans the same way; those who opened the public page show a smaller tilt, not a reversed one | D&H 3.1, Table 2 |
| L67 | "The abstract gives no effect sizes" | See the list below | D&H |
| L69 | "No effect sizes … in any of these notes"; "split by method and by who forecasts" | Limited to the other notes; "split by method" | D&H |
| L73 | (nothing) | The platform study repeats the Chen test and finds the same average sign. Its authors call their overall slope, 0.18, similar to the sell-side value in Chen | D&H note 15 |
| L91 | "The opposite error is to carry those tests over to open platforms" | Same average sign on an open platform, weaker among users who had seen the numbers | D&H |

L67 now gives:
- Slope 0.424 without a view and 0.150 with one (30,429 forecasts), marked observational.
- Randomized arm: 0.670 for blind forecasts, 0.113 less for matched forecasts with the page available (Table 5, panel C).
- The blind consensus was more accurate in 62 of 103 company-quarters.
- About 6% of users were sell-side analysts.
- The authors use "herding" for any positive weight on others' numbers (note 3).
- The lines on better single forecasts, a worse consensus and no replication found are kept.

### Changed in the sweep of the rest of the card
- **L42, Claim.** Old: the average analyst leans away, and herding "holds for one task and not the other". New: "most tests show" the lean, and herding "is doubtful for the other". Reason: kim-2023 opposes on the same task.
- **L49.** Old: the payoff was not read. New: limited to sell-side analysts. Added that the platform's points reward bold forecasts that prove right and punish those that prove wrong (D&H section 2, p. 4).
- **L51.** The "understates the spread" result is limited to tasks where herding wins. As worded it contradicted the anti-herding evidence.
- **L55.** Sell-side half now says "two of the three held tests of direction", with kim-2023 as the exception.
- **L58.** The 2025 award study is worded as "the roider-2016 note records", with no note of its own.
- **L66, L72.** "The note found no replication" and "the note also records".
- **L69.** "on most tests the two tasks point in opposite directions".
- **L92.** Old: "strategic attention-seeking", which is in no note. New: analysts overshoot what their private information justifies (bernhardt-2006 and chen-2006 notes).
- **L93.** Old: the laboratory test "saw little of it" (the motive). New: the motive "added little herding" (roider-2016 note).

### Declined
- **Skeptic's L50 wording** ("depends on … what the forecasters are shown"). Against the source: the private tilt stays positive whether or not the page was seen. Sight of others' numbers changes the size of the tilt, not which force wins.
- **"2,516 users" beside the Table 2 regression.** That count belongs to the full sample of 38,115 forecasts (section 2.4, Table 1). Table 2 gives 30,429 observations and no user count, so I left it out.
- **Advisories.** None in work/r2-sign-5to8.md names a change for this card.
- **Carryback candidates.** becker-2019, bikhchandani-2000 and griffin-2011 do not bear on the card's statements. The Ottaviani and Sørensen comment is already on reputational-herding, which this card links.

### Library note for the librarian (not edited)
library/frontier-2020s/da-2020-harnessing-wisdom-crowds.md
- **Thesis:** "their private information never reaches the average" is too strong. Users overweight private information on average, even after viewing the page.
- **Method:** "Sample sizes and effect sizes are not in the abstract, so none are given here" is behind the open full text.
- **Key findings:** "leaned less on what they knew privately" is right but needs the average sign beside it, or readers will repeat this error.
- **To add:** the L67 figures, the 0.18 slope and the broad use of "herding". The card's numbers now rest on the opened PDF until the note holds them.

### Twins for other owners
- **work/r2-sign-5to8.md:233** (routed to R3) says "earnings forecasters lean on public numbers" for ledger/claims/analysts-herd-for-career-reasons.md. Same wrong direction. If da-2020 goes into that claim, it belongs beside chen-2006 on the opposing side.
- **frontier/hypothesis-blind-first-forecast-gain.md:113**, "The note gives no sample or effect sizes", goes stale once the note is updated.
- **map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md:97** is consistent with the full text. No fix needed.

### For the skeptic
No grade change is proposed. D&H gives the Chen test a second author team with the same average sign, on platform users. That strengthens the anti-herding side for earnings forecasts, while kim-2023 still opposes it.

