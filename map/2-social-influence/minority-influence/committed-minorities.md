---
id: committed-minorities
type: model-card
title: Committed minorities and tipping of conventions
branch: 2
grade: contested
sources: [centola-2018-tipping-points, xie-2011-committed-minorities, andreoni-2021-social-tipping, mlakar-2026-consistent-minorities-tipping, ye-2021-inertia-trend-seeking, iacopini-2022-critical-mass-groups, efferson-2019-harmful-traditions, ashery-2025-llm-conventions, barrie-2025-llm-data-leakage, passaro-2026-network-llm-tipping, chenoweth-2020-three-point-five-rule, lucchini-2022-reddit-committed-minorities, ehret-2022-group-identities-tipping]
related: [minority-influence-and-conversion, critical-mass, threshold-models, schelling-tipping, simple-versus-complex-contagion, descriptive-and-injunctive-norms, dynamic-norms, preference-falsification, synthetic-consensus, voter-model, agent-based-models]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the changed line against the iacopini-2022 note and its OpenAlex abstract: the critical mass can be very small when the propensity to change views is limited; nothing there says large, so the cut is right. Grade unchanged; sources verified and cited; carryback.py at score 5 lists no candidate. wording_check --cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, Mlakar bullet: the bot counts are given for each arm, from the note's Method and the paper's section on the consistency manipulation (PMC13032008, opened); counts of tipped groups and grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Mlakar bullet against the note (Method) and the full text PMC13032008 re-opened by NCBI efetch, consistency manipulation: 9 people and 3 bots, or 8 people and 4 bots of which 2 fixed and 2 random, average support 25% in both. Counts of tipped groups unchanged and right", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, every changed sentence, against the ehret-2022-group-identities-tipping note: a payoff change for about half of each group, not a planted minority; no effect sizes recorded. The three shares, 3 of 7 and 37 of 56 re-read in the ye-2021 note. Candidates: anisin-2020 attacks the campaign dataset, not tipping; mehdizadeh-2026 holds no committed-minority test; everall-2025 is named in the card's search record. Linked claims committed-minorities-flip-conventions (contested) and the-3-5-percent-rule (dead) carry the labels the card gives; the first also names ehret-2022.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body bullet changed (How to use it, Markets) and one source added. Compared with the lucchini-2022-reddit-committed-minorities note (verified; Key findings, Replication and critique) and with the abstract re-fetched at OpenAlex (doi 10.1098/rsos.211488, 200, not retracted): commitment rose before the first price surge; observational, one event, posts not trades, timing does not show cause; author overlap with four of this card's sources is recorded in the note. The open full text was also read at Europe PMC (PMC8984357): it counts commitment events and the users behind them, states no share of committed users and tests no threshold. Search rerun for the absence line: 7 library notes on committed minorities, critical mass or tipping carry market terms; none tests a threshold among traders (card-2008-tipping-segregation estimates a tipping point for neighbourhoods). The new source is not counted as support and the grade stays contested. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", fix: "Two in-place fixes, no new claim. (1) The absence line did not end with its search; the bracket was added from my own rerun. (2) The clause that the study measured no committed share was credited to the note's Replication and critique section, which does not hold it; it is narrowed to what the note holds (the abstract gives no counts) and given its true locator, Key findings. The full-text reading is left for the librarian to add to the note (work/recheck-r4-cards-A-fails.md).", verdict: minor}
glossary: {committed minority: "a subgroup that uses the new behaviour every time and never switches back", convention: "a behaviour people follow mainly because they expect others to follow it", naming game: "a coordination task in which paired players are rewarded only for choosing the same name", critical share: "the committed fraction above which a group tips to the new convention in a given setting"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "grade contested confirmed and equal to ledger claim committed-minorities-flip-conventions: one lab carries the human committed-minority result; Andreoni 2021 and Mlakar 2026 are independent but do not replicate the design"
    - "abstracts of centola-2018 (plus the editor's summary in Crossref) and andreoni-2021 re-opened; roughly 25%, 96%, about 10% and more than 6% all trace to verified notes"
    - "How it fails: 'reads as extremism and hardens the majority' went beyond the source; softened and linked to mlakar-2026"
    - "How to use it, Markets: unsourced statement about trader conventions softened from 'can' to 'might' and flagged as untested"
redteam_round2_fix:
  date: 2026-12-14
  agent: theorist
  changed: "Evidence, ashery line: now gives the 2% to 67% range by model and its full-text location, keeps 'machines' and the shared author (Baronchelli), adds the Barrie preprint reply (convergence may be recall, not emergence; tipping not tested separately) and marks the line as context, not support. Best counter-evidence, thresholds bullet: adds 2% to 67% across four LLMs (ashery) and medians of 3% to 35% by network position (passaro, same group). How to use it, Detection: adds that hub placement needed the smallest share, about a sixth of random placement, in machine simulations (passaro). sources gains barrie-2025-llm-data-leakage and passaro-2026-network-llm-tipping, both verified. Grade stays contested: the human result still rests on one lab, and the machine lines add nothing to it."
  why: "ashery-2025-llm-conventions failed gate 5 red-team round 2 for an unrecorded data-leakage critique and was fixed and re-signed; its dependent-cards section asks this card to carry the leakage caveat and the model-dependent range."
  resolved: "2026-12-14, skeptic: minor, verified. Sources list: all ten notes verified: true; barrie-2025 and passaro-2026 are each cited in the body. Evidence line (51) matches ashery Key findings (2% to 67%, 67% not a minority per the authors, Baronchelli shared) and barrie (Thesis; tipping not tested separately). Counter-evidence (59) and Detection (74) match passaro Key findings (3%, 16%, 35%, about a sixth). Fixed in place: both passaro statements now say they hold on the most uneven network, as the abstract and note state. Grade contested stands: the human result rests on one lab and the machine lines are marked context. No 7-word run shared with the ashery, barrie or passaro abstracts. YAML parses."
skeptic_routed_fix:
  - date: 2026-12-14
    agent: theorist
    where: "Evidence, andreoni-2021 line"
    changed: "'no planted confederates' was stated as fact; the paper does not say this. Now reads that the paper describes none and a full-text search for 'confederate' and 'deception' found none, as the source note records. The 96% sentence now says the model correctly predicted whether a group would drop a harmful norm, matching the note's Key findings."
    why: "Skeptic-routed: the claim went beyond what the source note supports."
    resolved: "2026-12-14, skeptic: pass, verified. Europe PMC REST fullTextXML for PMC8072257 re-opened (an earlier call returned an HTML error page; the retry returned the JATS article). Full-text search for confederate, deception, planted, robot, automated and programmed found no hits; the only computer mention is that subjects used computer terminals, so the paper describing no planted confederates holds and matches the andreoni-2021 note (Replication and critique). The 96% sentence matches the note Key findings and the full text (Results, Fig. 4 discussion: 23 of 24 societies). No 5-word run shared with the abstract or full text. Frontmatter parses with no duplicate keys."
theorist_fix_r6:
  date: 2026-12-20
  agent: theorist
  changes:
    - "Evidence, Centola line (g3 F6-2 twin). Old: minorities above a critical size overturned the convention; roughly 25% from the editor's summary. New: 194 people, 10 groups of 20 to 30, five paired trials; below 25% about 6% switched; 25% to 31% reached a majority in all five; largest failure 21%, smallest success 25%; rests on 10 groups; not universal. Note centola-2018-tipping-points, Method (pp. 4-5), Key findings (pp. 5, 6, 9, 22)."
    - "Evidence, Mlakar line (g3 F6-1; L4; line 58). Old: an independent group experiment; did not test a 25% share. New: unrelated to Centola's lab but the same group as Ye; fixed 25% share with bots in groups of 12; 37 of 56 vs 28 of 56 (main), 30 of 56 vs 22 of 56 (preregistered); a success rate, not a threshold. Ye per-count 6 of 7, 4 of 6, 6 of 7, with 3 of 7 two-bot groups reversing or splitting. Notes mlakar-2026-consistent-minorities-tipping (Method, Key findings, Replication and critique) and ye-2021-inertia-trend-seeking (Key findings). ye-2021 added to sources."
    - "Evidence, closing line. Old: one lab carries the human result. New: two research groups, neither repeating the other's design; no meta-analysis in the library (searched record added)."
    - "Best counter-evidence, Mlakar line (line 66): the confidence path and the net total effect (37 vs 28 of 56, interval touches zero) added. Note mlakar-2026, Key findings."
    - "How it fails, Mlakar line (line 86): net effect small, cost offset by confidence."
recheck_r6:
  date: 2026-12-20
  agent: skeptic
  verdict: minor
  checked:
    - "Findings handled: sweep g3 F6-1 and F6-2 twins (card lines 58, 66, 86 of the old text). Grade contested unchanged and equal to the ledger claim committed-minorities-flip-conventions (contested). ye-2021-inertia-trend-seeking added to sources; verified true, status verified, cited in the body."
    - "Centola line against centola-2018-tipping-points: 194 people, 10 groups of 20 to 30, five paired trials (pp. 4-5); 6% below 25%; majority in all five at 25% to 31%; 21% and 25% (pp. 5, 9, 22); not universal (p. 6). Match."
    - "Mlakar line against mlakar-2026-consistent-minorities-tipping: lab unrelated to Centola's; 3 bots of 12 at 25% fixed; invented names; 24 rounds; 56 per arm; 37/56 and 28/56; 30/56 and 22/56; success rate, not threshold; same game and authors as Ye. Ye counts 6 of 7, 4 of 6, 6 of 7; 3 of 7 two-bot groups switched back or ended split (ye note, Key findings). Match."
    - "Best counter-evidence and How it fails, Mlakar: confidence path helped, uncompromising path hurt, total effect 0.17 (-0.01 to 0.36), interval touching zero. Match."
    - "Closing paragraph: two research groups, neither repeating the other's design. Absence 'no meta-analysis of committed-minority experiments' was wider than its search (cited notes only); the search record was extended (see below) and the statement holds."
    - "Own words: no 7-token run shared with the OpenAlex abstracts of centola-2018, ye-2021 and mlakar-2026 (script, whole body)."
  opened:
    - "https://api.openalex.org/works/doi:10.1126/science.aas8827 (200)"
    - "https://api.openalex.org/works/doi:10.1038/s41467-021-25953-1 (200)"
    - "https://api.openalex.org/works/doi:10.1038/s41598-026-39481-9 (200)"
    - "Library notes centola-2018, ye-2021, mlakar-2026, everall-2025, wood-1994"
  fixed_in_place:
    - "Evidence, closing paragraph, searched record: added the skeptic's library grep (notes that mention committed minorities, committed shares or tipping points with meta-analysis: wood-1994, a meta-analysis of individual answers; everall-2025, a review its note says is not a formal meta-analysis; two primary studies), so the absence is no wider than its search. Search record only; claim unchanged."
second_key_r6:
  date: 2026-12-20
  agent: theorist
  items:
    - "Evidence, closing paragraph, 'the library holds no meta-analysis of committed-minority experiments' with the widened search record: re-ran the library grep (notes naming committed minorities, committed shares or tipping points, and meta-analysis): four hits, wood-1994-minority-influence-meta-analysis, everall-2025-pareto-tipping, moscovici-1969-consistent-minority and mlakar-2026-consistent-minorities-tipping, the last two typed primary-study. The record's count matches."
    - "wood-1994 note (Method, Key findings): a meta-analysis of 97 minority-influence experiments comparing public, private-direct and private-indirect measures of the people influenced; no group convention or tipping outcome. The mlakar-2026 note says the same in its own words (wood-1994 measured individual answers, not group tipping). The record's gloss holds."
    - "everall-2025 note (typed review; Replication and critique, third paragraph): not a formal meta-analysis, no weighted effect sizes, five experimental datasets, and the threshold is the adopter share at take-off, not the size of a committed minority. The record's gloss holds."
    - "So the sentence holds against both notes. Observation, no edit: wood-1994 pools experiments with consistent minorities, so the sentence rests on reading 'committed-minority experiments' as experiments on group tipping; the gloss in the same parenthesis makes that reading explicit."
  verdict: pass
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: T3-9 (A3356)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1098/rsos.211488 (200): Lucchini abstract. Note lucchini-2022-reddit-committed-minorities read in full (verified true, note status draft; shares authors with ashery-2025, passaro-2026, iacopini-2022 and centola-2018, all cited by this card).'
  changes:
  - 'How to use it, Markets bullet: "no source tests this in markets" scoped to a threshold test, and the nearest library study is named with its limits (observational, one event, overlapping team, no committed share, posts not trades). It is not counted as support for the threshold claim. Grade unchanged.'
  sources_added:
  - 'lucchini-2022-reddit-committed-minorities'
  run_check: 'Copied-run check, new sentences, 7 words, against the Lucchini abstract: no shared run.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [ehret-2022-group-identities-tipping], thin_lines_changed: 0, late_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "iacopini-2022 line: the critical size can be very small, 'or large' removed; grade untouched"}, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "How to use it, Markets: order of commitment and price corrected, and the count of events and users given, from the full-text reading in the lucchini-2022 note; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Markets bullet against the lucchini-2022 note and the full text PMC8984357: tenfold rise on the day of the first price jump, only the second surge clearly led, 36,128 events by 30,133 users. Rule 7 holds; contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
---
## Claim
A minority that never abandons a new behaviour can flip an established convention once its share passes a critical size, but that size depends on payoffs, group structure and who the minority are, so no fixed percentage holds.

## Mechanism
1. A group follows a convention. Each person keeps to it because matching others pays.
2. A subgroup adopts an alternative and uses it in every interaction.
3. Ordinary members meet committed members. Each failed match gives them a reason to try the alternative next time.
4. When the committed share is small, these trials die out.
5. Past a critical share, people who try the alternative meet it again before they revert. Adoption feeds itself.
6. The group tips abruptly, the signature of a threshold process. See [[threshold-models]] and [[critical-mass]].

## Boundary conditions
- The mechanism fits pure coordination: the only goal is to match others. It weakens when the old norm carries identity, sanctions or material payoffs.
- The critical share moves with the cost of deviating first ([[andreoni-2021-social-tipping]]).
- It moves with group size and with how readily people change ([[iacopini-2022-critical-mass-groups]]).
- It depends on who the committed are. A minority drawn from the easiest converts may leave the resistant majority untouched ([[efferson-2019-harmful-traditions]]).
- The minority must interact with the rest. A sealed-off cluster tips nobody.

## Evidence
- [[centola-2018-tipping-points]]: an online experiment. 194 people in 10 groups of 20 to 30 settled on a naming convention. Confederates who always used a different name were then added, in five trials that each paired a group below 25% with a group at 25% to 31% (Method, pp. 4-5). Below 25%, on average 6% of the other players had switched by the last round. From 25% to 31%, the new name reached a majority in all five groups. The largest share that failed was 21% and the smallest that worked was 25% (Key findings, pp. 5, 9, 22). So the roughly 25% figure rests on 10 groups, and the authors say it should not be read as a universal value (Key findings, p. 6).
- [[xie-2011-committed-minorities]]: a model with no human data. It gives a critical committed fraction of about 10%.
- [[andreoni-2021-social-tipping]]: an independent laboratory experiment with real payoffs. The paper describes no planted confederates; a search of its full text for "confederate" and "deception" found none (same note, Replication and critique). A threshold model correctly predicted, in 96% of instances, whether a group would drop a harmful norm. It confirms threshold dynamics but does not replicate the committed-minority design.
- [[mlakar-2026-consistent-minorities-tipping]]: a group experiment from a lab unrelated to Centola's. It held average minority support at 25% in groups of 12. The consistent arm had 3 bots that always chose the alternative. The inconsistent arm had 4 bots, 2 that always chose it and 2 that switched at random. There were two invented product names, up to 24 rounds and 56 groups per arm (Method). On the main outcome, 37 of 56 groups with a consistent minority tipped (66%), against 28 of 56 with an inconsistent one (50%). On the preregistered outcome, full conversion only, the counts were 30 of 56 (54%) and 22 of 56 (39%) (Key findings). So a 25% share tipped about two groups in three, or one in two on the stricter outcome. A fixed share gives a success rate, not a threshold. It uses the game of [[ye-2021-inertia-trend-seeking]] and shares its authors, so the two are one line of evidence (Replication and critique). In Ye, with 2, 3 or 4 bots of 12, the regular players all chose the alternative at some round in 6 of 7, 4 of 6 and 6 of 7 groups; 3 of the 7 two-bot groups later switched back or ended split (Ye note, Key findings).
- [[ashery-2025-llm-conventions]]: in a naming game played only by language-model agents, a block of agents that never switched moved a population that agreed on one name onto its own name. The share needed ran from 2% of agents with one model to 67% with another, a share the authors note is not a minority (Key findings, full-text section on tipping points). These are machines, not people, and the paper shares an author, Baronchelli, with the 2018 experiment. A reply, posted as a preprint, argues that the agents' convergence may reflect recall of coordination games from the models' training data, so emergence is not shown; it does not test the tipping result on its own ([[barrie-2025-llm-data-leakage]], Thesis and Replication and critique). This line is context for the mechanism, not support for the human claim.

The ledger claim [[committed-minorities-flip-conventions]] is graded contested, and this card matches it. Two research groups carry the human result: Centola's lab, which located the threshold in one naming game, and one group whose two bot experiments measured success rates near 25% in another game. Neither repeats the other's design, and the library holds no meta-analysis of committed-minority experiments (searched: library notes cited on this card and their Replication and critique sections, 2026-12-20; skeptic recheck 2026-12-20, library grep for notes that mention committed minorities, committed shares or tipping points together with meta-analysis, four hits: wood-1994-minority-influence-meta-analysis, a meta-analysis of individual answers, not group tipping; everall-2025-pareto-tipping, a review of take-off shares that its note says is not a formal meta-analysis; and two primary studies).

## Best counter-evidence
- In [[andreoni-2021-social-tipping]] harmful norms persisted widely. Deviating first cost too much, even when people set that cost themselves. Payoffs did the work, not a fixed share.
- [[ehret-2022-group-identities-tipping]]: an experiment from the lab behind the Efferson model, independent of the 2018 naming game. Control groups moved to a new norm rapidly after an intervention. Groups in which the choice was tied to a group identity stayed in costly disagreement; the abstract says that link destroyed tipping entirely. The trigger was a payoff change for about half of each group, not a planted minority, so it limits tipping in general and does not test a critical share. No effect sizes are in the abstract.
- [[efferson-2019-harmful-traditions]] shows in models that spillovers from a converted seed group range from negligible to decisive, even when conformity drives every choice.
- [[mlakar-2026-consistent-minorities-tipping]] found that never giving way also made the minority look uncompromising, and that perception impeded tipping. It also made the minority look confident, which helped. The two paths roughly cancelled: the consistent arm still tipped more groups, 37 against 28 of 56, a total effect whose interval touches zero (Key findings).
- The reported thresholds disagree: about 10% in one model, roughly 25% in one experiment, and, in the group model of [[iacopini-2022-critical-mass-groups]], a size that can be very small when people are only a little inclined to change. Machine agents spread wider still: 2% to 67% across four language models in one study ([[ashery-2025-llm-conventions]], Key findings), and medians of 3% to 35% by network position on the most uneven network in simulations from the same group ([[passaro-2026-network-llm-tipping]], Key findings).
- The 2018 experiment had minimal stakes, and its confederates could not be worn down. Real members can be.

## Rival explanations
- **Independent people responding to the same signal.** A convention can flip because a law, a price or a technology changed for everyone at once. The minority were only the earliest responders.
- **Selection, not influence.** The "committed" share may grow because people who already preferred the alternative reveal it once it looks safe. That is unmasking, as in [[preference-falsification]], not conversion.
- **Payoff change.** The alternative became better, and adoption would occur with no committed core.
- **Elite cue.** An authority endorsed the change, and followers matched that cue.

## Real example
Bahrain, 2011 to 2014. The author of the 3.5% rule records that this campaign reached more than 6% of the population at its peak and still failed ([[chenoweth-2020-three-point-five-rule]]). The contest was over power and coercion, not coordination. The related claim [[the-3-5-percent-rule]] is graded dead. Thresholds from naming games do not transfer to settings with strong sanctions.

## How to use it
- Marketing and sales: for products whose value lies in matching others, such as standards, formats and shared tools, track the share of users who never revert inside one interacting group. Use real adopters only.
- Markets: conventions among traders, such as which metric or venue counts, might shift abruptly once enough participants hold to the alternative. No source in the library tests a threshold in markets (searched: skeptic, 2026-12-26, library grep for committed minorit, critical mass and tipping among notes with market terms, 7 notes, none a threshold test among traders). The nearest is observational and comes from a team that overlaps with this card's sources: commitment posts on a Reddit forum rose tenfold on the day of the first GameStop price spike, not before it, and clearly led only the second surge ([[lucchini-2022-reddit-committed-minorities]], Key findings). The study counts 36,128 commitment events by 30,133 users, not a committed share (same note, Method). It observed posts, not trades, and its authors say that they do not formally test any hypothesis (same note, Replication and critique). This gives no threshold, timing or direction.
- Detection: a block of coordinated accounts or agents that never yields is the manipulation form of this mechanism ([[ashery-2025-llm-conventions]]). In machine simulations, a block placed on hubs needed the smallest share, on the most uneven network about a sixth of what random placement needed ([[passaro-2026-network-llm-tipping]], Key findings), so central accounts are the first place to look. That result is from model-driven agents, not people. Fabricating one is out of scope. See [[synthetic-consensus]].

## How it fails or backfires
- The minority stalls below the critical share and burns out.
- Rigid consistency can read as refusal to compromise, which impeded tipping in [[mlakar-2026-consistent-minorities-tipping]]. In that study the cost was offset by a look of confidence, so the net effect was small.
- The old convention marks identity, so each failed match strengthens it.
- A fake committed block is exposed and discredits the alternative.

## Diagnostic questions
1. Is this a convention, kept mainly because others keep it, or does the old behaviour carry its own payoff or sanction?
2. What share of the interacting group uses the alternative every time and never reverts?
3. What does the first deviation cost an ordinary member?
4. Are the committed typical of the group or drawn from its easiest converts?
5. Did an outside change in law, price or technology hit everyone in the same period?
6. Was the switch abrupt, as a threshold process predicts, or gradual?
