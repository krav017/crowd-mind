---
id: hypothesis-fresh-falsehood-discernment-gap
type: note
title: "Hypothesis: discernment of fresh articles is under half that of the same articles two months later"
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-19
review:
  verdict: minor
  date: 2026-12-13
  notes:
    - "Cited notes opened: pfander-2025, costello-2026-unfolding-conspiracies, dechene-2010. Abstract of pfander-2025 re-fetched on OpenAlex: 194,438 participants, d = 1.12, fact-checked false items only. All match."
    - "The 'what would count against it' threshold (50%) disagreed with the refutation rule (75%). Aligned to the refutation rule and the gap named as inconclusive."
    - "The reasons why fact-checked items may be easier are the author's; now labelled as untested."
    - "The hypothesis is falsifiable and the within-subject test can refute it. Card and claim grades stated correctly. No close wording. Debrief covers the ethics of showing unresolved claims."
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  scope: "phase 5 reopen re-audit, from scratch"
  defects:
    - "Untested status: the fresh-item protocol has already been run, and the file does not know it. Godel and colleagues 2021, Journal of Online Trust and Safety (doi 10.54501/jots.v1i1.15; abstract read at OpenAlex): 135 popular stories judged by lay raters and by a professional fact-checker panel no more than 72 hours after they appeared, 12,883 ratings; crowd-based methods did not reach professional accuracy at spotting false stories. Aslett and colleagues 2024, Nature (doi 10.1038/s41586-023-06883-y; abstract at OpenAlex, full text at nature.com): five experiments, preregistered article pipeline, popular articles shown within 48 or 72 hours of publication, truth set by six professional fact-checkers at the same time. Neither compares fresh with old fact-checked items in the same readers, so the ratio is still untested, but fresh-item discernment has been measured, and the design must build on and be compared with these studies."
    - "Decision rule: Confirms (below 50% with upper bound under 65%, and discrimination falls) and Refutes (75% or more) are not complements. Unclassified: 50% to 75%; a point estimate below 50% with an upper bound of 65% or more; a fall in bias only. Refutes carries no interval condition."
    - "No precondition for 'test not run': for example a minimum number of resolved fresh false claims, and old-item discernment clearly above zero so the ratio is defined."
    - "Power not addressed: the number of distinct fresh claims per wave is not stated. With 8 fresh items per person, item variance, not the 4,000 readers, sets precision."
  reasons:
    - "Theorist: add a 'What is already tested' section with Godel 2021 and Aslett 2024; re-state the test so Refutes is every result that does not confirm; add a not-run precondition and a power statement based on the number of distinct claims."
    - "Librarian: source notes for doi 10.54501/jots.v1i1.15 and doi 10.1038/s41586-023-06883-y (same NYU group; count as one), including the control-group accuracy ratings of fresh true and false articles if the full text reports them."
  notes:
    - "All 8 wikilinks opened; grade labels match (debunking solid; epistemic-vigilance and misinformation-spread contested; mass-persuasion-is-easy dead). pfander-2025: 194,438 participants and d = 1.12, all false items fact-checked; the card's limit line on survey ratings of checked items is present. OpenAlex is_retracted false for the three sources."
    - "Fixed in place: the file said costello-2026 recruited people 'in that window', the first days after a shock. The note gives no timing, only that the experiments ran after each event. Sentence narrowed to what the note says."
    - "Searched (OpenAlex, from 2020 or 2021): 'online searches evaluate misinformation increase perceived veracity'; 'real-time crowdsourced fact-checking fresh news articles 48 hours'; 'belief in false news immediately after publication before fact-check'; 'truth discernment breaking news unverified claims experiment'; 'news discernment recently published articles versus fact-checked headlines'; 'measuring receptivity to misinformation at scale'; 'discernment of novel news articles low-credibility sources representative sample evaluation'; 'fact-checked headlines overestimate discernment item selection'. arXiv API: abstracts with discernment, misinformation and fact-checked, newest first."
    - "No 7-word run shared with the cited abstracts; no trading advice; no manipulation recipe."
    - "theorist fix 2026-12-13: added What is already tested (pfander-2025, godel-2021, aslett-2023, located; Godel and Aslett counted as one group; Aslett year 2023; Study 3 described as a search-effect test in other people). Re-scoped: fresh (within 72 hours, no published check) against the same pipeline's articles at 60 to 66 days, each article shown fresh to one set of readers and old to another, every reader rating both ages in one session; the window is in the Hypothesis. Confirms is a one-sided contrast C = D_fresh - 0.5 D_old below zero at alpha 0.025 plus a d' point-estimate check; Refutes is every other result; no inconclusive zone. Not-run precondition added (90 false and 90 true kept articles, drop share, ratings per article, D_old above zero). Power based on distinct articles with labelled assumptions: about 272 kept articles, SE of C about 0.112 points, power 0.80 if fresh discernment is at most 29% of old. Searched section added."
    - "skeptic recheck 2026-12-13: minor, verified. All four red-team defects fixed. What is already tested names pfander-2025, godel-2021 and aslett-2023, counts the last two as one group, and locates each; Godel figures (135 articles, 12,883 evaluations, 57.4% to 61.5% against 72.8%, 57 false and 20 unresolved) re-checked in the journal PDF and Aslett figures (0.057, windows, Study 3 at 3 to 5 months with new respondents) in PMC10794132. The re-scoped claim (same readers, same pipeline's articles at under 72 hours and at 60 to 66 days) is untested in the library and in the skeptic's searches (Searched). Window in the Hypothesis. Confirms is a one-sided contrast plus a d' point-estimate check; Refutes is every other result; precondition (a) to (c) defines a test not run. Power recomputed from the stated assumptions: article variance 1 + 1.8^2/62 = 1.052; weight 1/109 + 1/163 = 0.0153; Var(D) = 0.0161 at each age; covariance 0.5 x 0.0153 = 0.0077; Var(C) = 0.0161 + 0.25 x 0.0161 - 0.0077 = 0.0125, SE 0.112. Power 0.92 at 25%, 0.805 at 29%, 0.77 at 30%, as stated. 340 x 0.8 = 272 kept, 40% false = 109; 154 readers x 8 / 20 articles = 61.6 ratings per article per age. Fix in place: the Task drew old articles from the set 9 weeks earlier, which allows ages of about 57 to 69 days; it now limits them to 60 to 66 days on the session day, as the Hypothesis says (ratings per article unchanged). A 7-word run with the Godel abstract in this block's own defect text reworded. All 10 wikilinks open; grade labels match. No other 7-word run with the cited abstracts; no trading advice; no manipulation recipe; the debrief covers the ethics of showing unresolved claims."
crossfile_fix:
  - date: 2026-12-14
    agent: theorist
    where: "Searched"
    changed: "Added Shevchenko, Buchanan and Reips 2026 (doi 10.1038/s41598-026-39555-8, abstract opened at OpenAlex, no note) with its reason: fresh items only, no fresh-versus-old contrast, researcher-made false items. Untested status unchanged."
    why: "Skeptic cross-file absence check, item 10 (optional): a study recorded in the misinformation theme file was missing from this file's Searched list."
    resolved: "2026-12-14, skeptic recheck (set B): pass; status verified. Shevchenko, Buchanan and Reips 2026 (Scientific Reports, doi 10.1038/s41598-026-39555-8, W7128695752) abstract re-opened at OpenAlex: 110 participants, headlines rated on smartphones for two weeks as outlets published them, false variants generated on the fly by a GPT-4 model, discernment lower under time constraint. The Searched bullet states this fairly; the item streams only fresh items with no fresh-versus-old contrast and uses researcher-made false items, so it is not a test, and the untested status stands. No 7-word run with the abstract. Frontmatter parses with a duplicate-key-rejecting loader."
redteam_r6:
  date: 2026-12-19
  auditor: skeptic
  part: gate 5 red-team round 6, part B
  verdict: fail
  reasons:
  - sentence: The Aslett Study 2 and Study 3 pair (same false articles, within 48 hours and 3 to 5 months after publication, different people) is the nearest; it shows false articles only, so it gives no discernment (full text, PMC10794132, opened through NCBI efetch).
    section: Searched, skeptic recheck of 2026-12-13
    contradicted_by: 'Aslett and colleagues 2023, Nature 625, 548-556, full text PMC10794132 (re-opened through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10794132). Results, section ''Search effect on belief in true news'': Study 2 has 6,046 evaluations of true news and Study 3 has 5,908 (the Fig. 4a caption prints 5,098), beside 2,020 and 1,964 evaluations of false or misleading articles. Methods, Study 2: participants first rated articles without being asked to search, then rated again after searching. Methods, Study 3: the same materials and procedure, run 16 March to 28 April 2020, 3 to 5 months after publication. Data availability: all data and scripts are public.'
    why_fail: False statement about a source, and it is the ground on which the nearest test is set aside. Studies 2 and 3 hold pre-search ratings of both true and false articles, for the same articles at two ages, in different readers. That is the within-article half of this file's own design, at 3 to 5 months in place of 60 to 66 days. The paper does not report a discernment contrast between the two ages, but its public data can give one.
  - sentence: Study 3 showed the same articles again 3 to 5 months later, but it measured the search effect, in different people, not discernment (same note, section Method and What it changes in the map).
    section: What is already tested, third bullet; also re-scope point 2 and 'No direct test was found'
    contradicted_by: Same full text, same places.
    why_fail: True as far as it goes, but with the false sentence above it tells the reader that existing data cannot speak to fresh against old discernment. They can.
  fix_needed:
  - 'Librarian: add to aslett-2023-online-search-misinformation that Studies 2 and 3 include true articles (evaluation counts above) and pre-search ratings, and that data and code are public. Consider a note for the same group''s extended abstract ''Measuring Belief in Fake News in Real-Time'' (MISINFO 2021, CEUR-WS Vol-2890, opened): false or misleading articles were rated true 33.2% of the time within 24 to 48 hours.'
  - 'Theorist: correct the Searched sentence and the tested section. Say what the Study 2 and Study 3 pair changes: a same-article, two-age contrast in different readers already exists as unanalysed public data. Then either make reanalysis of those pre-search ratings the first step of the Proposed test (with the caveats that Study 3 has no preregistration, that the ages are 48 hours and 3 to 5 months, and that mainstream streams are mixed in), or explain why it cannot serve. State what the new study adds beyond it (same readers at both ages, 60 to 66 days, truth set at 60 days).'
  - 'Twin: frontier/frontier-misinformation-and-correction.md line 187 gives the same partial account of Study 3.'
  opened:
  - 'Notes read at the places cited: pfander-2025-news-judgements-meta, godel-2021-crowdsourced-fact-checking, aslett-2023-online-search-misinformation, costello-2026-unfolding-conspiracies. The numbers in the file match the notes (194,438; d 1.12; 135; 12,883; 57.4%, 61.5%, 72.8%; 57 false and 20 unresolved; 0.057).'
  - Aslett 2023 full text; the CEUR-WS extended abstract by the same group.
  - 'OpenAlex from 2020, five searches for a fresh against old discernment test: no published within-reader contrast found. The NYU record page for the working-paper version could not be opened (no response); not pursued.'
  - Power figures were not recomputed, because the file fails on its tested section.
---
Part of [[frontier-misinformation-and-correction]].

## Hypothesis

In the same readers, discernment between true and false popular articles from low-quality sources, rated within 72 hours of publication and before any published fact-check, is less than half their discernment on matched articles from the same pipeline rated 60 to 66 days after publication.

## What is already tested

Three studies bear on this claim; two of them come from one group. None settles it.

- **Old, fact-checked items.** Across 194,438 participants, true news was rated more accurate than false news, d = 1.12 ([[pfander-2025-news-judgements-meta]], section Key findings). Every false item had been fact-checked, so the items may be easier than fresh falsehoods, and ratings came from surveys (same note, section Replication and critique).
- **Fresh items, lay crowds against fact-checkers.** 135 popular articles from low-quality sources were judged by lay respondents and by a panel of professional fact-checkers, all no more than 72 hours after the articles appeared, with 12,883 lay evaluations in all ([[godel-2021-crowdsourced-fact-checking]], section Method and Key findings). Agreement with the fact-checkers' verdict rose only from 57.4% for one person to 61.5% for a crowd of 25, below the 72.8% at which one fact-checker matched the others (same note, section Key findings). The paper sets this against an earlier study in which crowds did better on older articles flagged by Facebook, and credits part of the gap to its fresh sample (same note, section Replication and critique). That is a comparison across studies, items and people.
- **Fresh items, search instructions.** Five experiments used the same kind of pipeline, articles shown within 24 to 48 hours of publication (up to 72 hours in two studies), with truth set by six fact-checkers in the same window ([[aslett-2023-online-search-misinformation]], section Method). Being asked to search raised belief in fresh false articles; in Study 1 by 0.057 in the chance of judging one true (same note, section Key findings). Study 3 showed the same articles again 3 to 5 months later, but it measured the search effect, in different people, not discernment (same note, section Method and What it changes in the map). The control group's raw ratings sit in a supplement that was not opened (same note, section Key findings).
- The Godel and Aslett studies share authors, pipeline and collection dates, so they count as one source ([[aslett-2023-online-search-misinformation]], section Replication and critique).

Why the claim was re-scoped, and why the new scope is still open:

1. The fresh-item protocol already exists. The test below reuses it: a preregistered popularity rule, low-quality source streams, a 72-hour window, and six professional fact-checkers.
2. No study found gives the same readers fresh and old items. Godel and Aslett show fresh items, or show old items to other people; the meta-analysis pools old, checked items from other studies.
3. The old claim compared fresh items with different, already checked items. A gap could then come from which items fact-checkers pick. The new test shows each article fresh to one set of readers and old to another, and every reader rates both ages, so item choice cancels within the comparison. The price: an old article here is 60 to 66 days old, not always fact-checked. Whether a published check exists by day 60 is recorded and reported.
4. The old claim gave no age for "old" items. The window is now in the Hypothesis.

So the claim tested here is narrower: one pipeline, the same articles at two ages, the same readers at both ages. No direct test was found (searched: see the Searched section).

## Why it is plausible

- The meta-analysis names its own limit: all its false items were fact-checked ([[pfander-2025-news-judgements-meta]], section Replication and critique). Possible reasons such items are easier, not tested in the note: they are older, and a correction may have reached the reader.
- Lay crowds fall well short of fact-checkers on fresh articles, and aggregation helps little ([[godel-2021-crowdsourced-fact-checking]], section Key findings).
- [[epistemic-vigilance]] (contested) says people judge a claim by its source and its fit with what they know. For a brand-new claim, that background knowledge is thin. Searching does not fill the gap: searches about fresh false articles returned unreliable sources more often than searches about true ones ([[aslett-2023-online-search-misinformation]], section Key findings).
- Repeated statements are rated truer ([[dechene-2010-truth-effect-meta]]), and a fresh claim can be repeated many times before [[debunking]] (solid) starts.
- [[costello-2026-unfolding-conspiracies]] recruited people with conspiratorial views after two crisis events; its note does not say how many days after.
- If discernment is weak only early, the sceptical-majority picture in [[misinformation-spread]] (contested) holds on average and fails in the hours that matter for rumours and runs.

## What would count against it

- Fresh discernment is at least half of old discernment in the same readers. The early window would then be harder, but not by much.
- The fresh-old gap shows up only in response bias, with discrimination unchanged. Readers would then lean one way on new items, not fail to tell them apart.

## Proposed test

- **Design:** preregistered rolling survey experiment. Each reader takes one session. The fresh-versus-old contrast is within reader and, on the main analysis set, within article.
- **Article pipeline:** each day a preregistered rule picks the most popular article of the past 24 hours from each of three streams of low-quality sources (left-leaning, right-leaning, no clear lean), as in [[godel-2021-crowdsourced-fact-checking]]. Articles that already have a published fact-check are dropped and counted. About 20 articles a week enter, for 35 weeks.
- **Readers:** about 4,000 US adults from an online panel, quota-balanced on party, age, gender and education, about 154 a week in weeks 10 to 35.
- **Task:** each reader rates 8 fresh articles, drawn at random from that week's set and shown within 72 hours of publication, and 8 old articles, drawn from the set of 9 weeks earlier and limited to those 60 to 66 days old on the day of the session, in random order. Each article gets a 7-point accuracy rating and a choice of true, false or misleading, or cannot tell. Readers are asked not to search and asked afterwards whether they did.
- **Main analysis set:** articles that entered in weeks 10 to 26, about 340. Each is rated fresh in its own week and old 9 weeks later, by different readers. Articles from weeks 1 to 9 (old only) and 27 to 35 (fresh only) are fillers, reported separately.
- **Truth:** at 60 days, six professional fact-checkers rate each article with time to research. An article is kept if at least 4 of 6 agree on true or on false or misleading; the rest are dropped and counted.
- **Quantities:** D_fresh and D_old are the mean accuracy rating of true articles minus that of false articles, in scale points, from a mixed model with reader and article random effects, on the main set. The contrast is C = D_fresh minus 0.5 times D_old.
- **Precondition:** (a) after the truth rule, at least 90 false and 90 true articles remain in the main set, and no more than 30% of it is dropped; (b) every kept article has at least 40 fresh and 40 old ratings; (a) and (b) are checked before ratings are joined to truth labels. (c) D_old is above zero, one-sided test at alpha 0.025, so the comparison is defined; this is the first analysis step. If any fails, no test has been run and the grade stays `hypothesis`.
- **Confirms:** both hold. (1) C is below zero, one-sided test at alpha 0.025. (2) On the true-or-not choice, with "cannot tell" counted as not true, the point estimate of d' fresh minus 0.5 times d' old is below zero, so the fall is in discrimination, not only in response bias.
- **Refutes:** every other result from a test that meets the precondition, that is, (1) or (2) fails. No rule needs two estimates to be equal.
- **Reported, not decisive:** response bias at each age; crowd agreement with the fact-checkers on fresh articles for single readers and crowds of 25, for comparison with the Godel figures; results for old articles that had a published fact-check by day 60; the fillers; results by stream and by reader party; the share who say they searched.
- **Power.** Assumptions, not sourced numbers: D_old of 1.5 scale points; an s.d. of 1.0 point between article means within a truth class; a correlation of 0.5 between an article's fresh and old deviations; reader-level noise s.d. of 1.8 points; 20% of articles dropped by the truth rule; 40% of kept articles false. The last two are set near the Godel sample, where 57 of 135 articles were rated false and 20 had no consensus or could not be determined ([[godel-2021-crowdsourced-fact-checking]], section Key findings). That gives about 272 kept articles, 109 false and 163 true, each rated about 62 times at each age. The standard error of C is then about 0.112 points. Condition (1) has power 0.80 if fresh discernment is at most 29% of old, 0.92 at 25% and 0.77 at 30%. Between about 30% and 50% the test is underpowered: a true effect there will often fail to confirm. Condition (2) is a point-estimate check and costs little power. The number of distinct articles, not the number of readers, sets the precision.
- **Ethics:** each reader is told at the start that some items are false, gets a debrief at the end with the best evidence available, and gets a second debrief by email once the truth panel has ruled.

## Rival explanations

- **Independent people responding to the same signal.** Fresh items come from breaking events that are uncertain for everyone. One fact-checker matched the others only 72.8% of the time on such articles ([[godel-2021-crowdsourced-fact-checking]], section Key findings). Low fresh discernment may be correct calibration. Fact-checker agreement at the fresh and the 60-day ratings is reported.
- **Selection, not influence.** Only articles that the truth panel resolves enter the analysis, and those may be the clearer ones. Because the same articles appear at both ages, this cannot create the fresh-old gap, but it limits how far the result generalizes. The dropped share is reported.
- **Search.** Readers who search fresh claims meet poor sources ([[aslett-2023-online-search-misinformation]], section Key findings). The self-reported search share is reported, and results are shown with and without searchers.
- **Topic.** Fresh items skew to crises and politics. Within-article comparison holds topic fixed.
- **Source type.** All articles come from low-quality sources, so the result says nothing yet about mainstream news.

## Searched

Searched 2026-12-13 for studies that compare discernment of fresh and older items in the same readers, or the same items at two ages.

- Library grep for discernment, fresh, fact-checked and real-time. Relevant notes: [[pfander-2025-news-judgements-meta]], [[godel-2021-crowdsourced-fact-checking]], [[aslett-2023-online-search-misinformation]] and [[costello-2026-unfolding-conspiracies]]. None compares fresh and old items in the same readers.
- OpenAlex, 2021 onward: "fresh news articles discernment compared older fact-checked headlines same participants"; "news veracity judgments article age time since publication"; "crowdsourced fact-checking real-time versus delayed accuracy". Hits with notes: Godel 2021. Other hits were discernment scales and training studies on fixed item sets; none varies item age.
- The red-team searches (listed in the redteam block) found Godel and Aslett and no within-reader contrast.
- Skeptic recheck, 2026-12-13. OpenAlex, 2024 onward: "news article age discernment same participants fresh versus older"; "truth discernment breaking news newly published articles compared fact-checked headlines"; "time since publication accuracy judgments misinformation within-subject"; "real-time fact-checking crowd fresh articles discernment 2024". arXiv API, newest first: abs:discernment AND abs:misinformation AND abs:fresh; abs:discernment AND abs:news AND abs:publication AND abs:time; abs:"breaking news" AND abs:veracity AND abs:participants. No study found gives the same readers fresh and older items, or the same items at two ages, with discernment as the outcome. The Aslett Study 2 and Study 3 pair (same false articles, within 48 hours and 3 to 5 months after publication, different people) is the nearest; it shows false articles only, so it gives no discernment (full text, PMC10794132, opened through NCBI efetch).
- Theorist cross-file check, 2026-12-14. Shevchenko, Buchanan and Reips 2026, Scientific Reports, doi 10.1038/s41598-026-39555-8 (abstract opened at OpenAlex; no note, not cited as support), already named in [[frontier-misinformation-and-correction]], Unknown: 110 people rated live news headlines on their phones for two weeks, with false versions written on the fly by a language model, and discernment fell under time pressure. It streams only fresh items and runs no fresh-versus-old contrast, and its false items were made by the researchers, so it does not test the claim.

## Current grade

`hypothesis`. No ledger claim grades it. The nearest is [[mass-persuasion-is-easy]] (dead), which concerns persuasion in general, not the early window.
