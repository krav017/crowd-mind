---
id: mellers-2014-forecasting-tournament
type: source-note
title: "Psychological Strategies for Winning a Geopolitical Forecasting Tournament"
authors: ["Mellers, Barbara A.", "Ungar, Lyle", "Baron, Jonathan A.", "Ramos, Jaime", "Gürçay, Burcu", "Fincher, Katrina M.", "Scott, Sydney", "Moore, Don A.", "Atanasov, Pavel Dimitrov", "Swift, Samuel A.", "Murray, Terry", "Stone, Eric M.", "Tetlock, Philip E."]
year: 2014
venue: "Psychological Science, 25(5), 1106-1115"
doi_or_url: 10.1177/0956797614524255
verified: true
verified_via: https://api.openalex.org/works?search=Psychological%20strategies%20for%20winning%20a%20geopolitical%20forecasting%20tournament&per-page=2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: tetlock-forecasting
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
    - "Red-team re-audit 2026-12-13: OpenAlex and Europe PMC records re-fetched; metadata, the top 2% figure and all findings match the abstract. Minor fix: 'randomly assigned' is not in the abstract and the open copy could not be fetched, so the Method now says only what the opened pages support. Hauenstein 2024 abstract re-fetched; the critique is stated fairly."
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Edit checked: independence_group tetlock-forecasting. Crossref author list re-fetched: 13 authors ending with Tetlock. Shared author confirmed."
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  opened:
  - 'https://api.openalex.org/works/doi:10.1177/0956797614524255 (200): title, 13 authors, 2014, is_retracted false; abstract rebuilt and read.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): Katsagounos 2021 full text; section 4.3 with Fig. 3 and Fig. 5, and section 5, re-read.'
  changed:
  - location: Replication and critique, last sentence
    old_gist: 'An outside team found supporting evidence in a small pool (katsagounos-2021), placed right after the training sentences, so it read as support for training.'
    new_gist: 'Limited to identification. Training: equal superforecaster count (one per arm), top 10% and 25% band gains not significant on all four metrics (section 4.3, Fig. 3); only whole-distribution tests favour the trained arm (section 4.3, Fig. 5); section 5 calls it inconclusive. Matches the katsagounos-2021 librarian_fix_r7.'
  - location: Method, second sentence
    old_gist: 'Pre-existing wording shared a run of 7 or more words with the source text.'
    new_gist: 'Same facts reworded; no meaning or number changed.'
  run_check: 'Whole body (frontmatter excluded) against the Mellers OpenAlex abstract and the PMC7333631 full text, both fetched 2026-12-20, lowercase word tokens: no shared run of 7 or more words.'
recheck_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: pass
  scope: librarian_fix_r7 (Replication and critique last sentences, Method sentence 2) and the whole note
  opened:
  - 'https://api.openalex.org/works/doi:10.1177/0956797614524255 (200): 13 authors, 2014, is_retracted false; abstract rebuilt.'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200): Katsagounos sections 4.3 and 5.'
  checked:
  - 'Method and Key findings against the abstract: five groups, 2-year tournament, training, teaming and tracking of the year-1 top 2%, calibration and resolution, best forecasts both years with statistical aggregation. Match; no assignment or sample claim beyond the abstract.'
  - 'Katsagounos sentences: one superforecaster per arm, 10% and 25% band gaps not significant on any of four metrics (section 4.3, Fig. 3), whole-distribution tests only (Fig. 5), inconclusive (section 5). Match the full text and the twins.'
  - 'Copied-run check, body against the Mellers abstract and the Katsagounos full text: no shared run of 7 words.'
  - 'Strict YAML loader: no duplicate keys.'
  fixes: []
librarian_twin_r7: {date: 2026-12-27, changed: "Method: the statement on random assignment now rests on a companion report by the same team (Ungar and colleagues 2012, AAAI FS-12-06, pp. 37-42, opened), recorded as an outside find with what it says on forecasters who saw the spread of others' forecasts; the paper's full text was not opened (bot check); deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Companion report (Ungar and colleagues 2012) opened, pp. 37 to 42, and Figure 3 viewed: over 2,000 people, assignment by chance, three trainings times four ways of working, spread of forecasts about as good as the market, no figure printed for it, and the disagreement on teams against markets all match. Fixed in place: three files added to the dependents list. wording_check offline: 0 prose hits", verdict: minor}
librarian_twin_r8: {date: 2026-12-27, changed: "Key findings, companion report: the comparison of pooled forecasts in its Figure 3 (p. 41) added, read by eye from the PDF opened today; the 2014 paper itself was not tried again (bot check)"}
skeptic_twin_r8: {date: 2026-12-27, checked: "Companion report PDF opened and Figure 3, p. 41, viewed: plain mean about 0.29 against 0.32, transformation alone about 0.26 against 0.24, all three about 0.22 against 0.23, test weights and decay also better with the spread shown. No test printed. wording_check offline: 0 prose hits", verdict: pass}
r6t_p8: {date: 2026-12-27, changed: "Key findings, companion report: the ranking of the push away from 0.5 is given as the report gives it, overall (p. 39) and against three other ways of handling uncertainty (pp. 39, 42), with the exception in Figure 3 (p. 41, by eye) for the group that saw the spread; PDF opened and the figure viewed"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read. Companion report PDF opened (cdn.aaai.org), pp. 39 and 42 read and Figure 3, p. 41, rendered and viewed: the overall sentence and the smallest benefit of test weights are on p. 39; the four numbered ways (self-rated expertise, transform each first, median, average then transform) run from p. 39 to p. 42 and do not include decay; median a close second on p. 42; in the figure decay alone is about 0.24 and the transformation alone about 0.26 for the group that saw the spread, and the transformation is the lowest single bar for the blind group and for teams. Both leads cured; the earlier Figure 3 bullet agrees. wording_check offline cross: 0 prose hits; 7-word run test against the report text: 0 hits", verdict: pass}
---
## Thesis
Forecast accuracy on world events can be raised by three behavioural steps: train people in probability, put them in teams, and group the best performers together.

## Method
Field experiment inside a 2-year geopolitical forecasting tournament in which five university groups competed. This group tested training and teaming conditions as experimental manipulations and, in year 2, moved the year-1 top 2% into elite teams. Accuracy was scored on calibration and resolution. Record and abstract opened on OpenAlex. The abstract gives neither the number of forecasters nor the way they were assigned. The paper's full text was not opened for this note: on 2026-12-27 the open eScholarship copy answered with a bot check and sent no file. A conference report by the same team states that assignment was random; see the last part of Key findings.

## Key findings
- Probability training, team collaboration and tracking each improved calibration and resolution.
- Training taught reference classes and averaging of estimates.
- Combined with statistical aggregation, these methods gave the best forecasts in both years.
- No effect sizes appear in the abstract.

From a companion report, not from this paper. Ungar, Mellers, Satopää, Baron, Tetlock, Ramos and Swift 2012, on the first year of the Good Judgment Project, AAAI Technical Report FS-12-06, pp. 37-42 (https://cdn.aaai.org/ocs/5570/5570-23868-1-PB.pdf, opened 2026-12-27). It is an outside find with no note here. It comes from the same team, so it is not an independent source and supports no grade.
- More than 2,000 people were recruited, and chance decided the condition of each (p. 38). There were 12 conditions: three kinds of training (none, probability, scenario) times four ways of working.
- The four ways of working (p. 38): alone and blind to others; alone but shown the spread of forecasts in the group, with no contact; a prediction market; a team of 15 to 20 that explained its forecasts to each other.
- Seeing the spread of others' forecasts helped accuracy, by about as much as the market did (p. 39). The authors note that anchoring theory would predict the opposite. The page prints no figure and no test for this comparison.
- Pooled forecasts of the same two groups (Figure 3, p. 41; bar heights read by eye, no test printed; a lower Brier score is better). The pool of people who saw the spread beat the pool of people working blind under the plain mean (about 0.29 against 0.32), with weights for test scores, with old forecasts discounted, and with all three adjustments together (about 0.22 against 0.23). It did worse when the only adjustment was pushing the average away from 0.5 (about 0.26 against 0.24).
- Both kinds of training improved accuracy, and teams did best of all (p. 39).
- Pooled forecasts: markets and teams each beat the pooled forecasts of people working alone (p. 42). The text says that, overall, the most useful single choice was to push the pooled average away from 0.5, and that weights from test scores added least (p. 39). It ranks that transformation first against three other ways of handling uncertainty, not against the discount on old forecasts: weights from self-rated expertise, transforming each forecast before averaging, and the median, which came close (pp. 39, 42). Figure 3 shows one exception to the overall ranking (p. 41, by eye): for the group that saw the spread, discounting old forecasts alone scored lower (about 0.24) than the transformation alone (about 0.26). For the blind group and for teams the transformation was the lowest single adjustment. The report disagrees with itself on teams against markets: the conclusion puts teams first (p. 42), while the caption of Figure 1 puts plain team averages behind the market until they are weighted and transformed (p. 40).

## Replication and critique
No retraction (OpenAlex). The main critique is [[hauenstein-2024-teams-training]], a reanalysis of the same data. With an item response model and controls for extraneous variables, the training and teaming effects shrank, vanished or reversed. The training effect was re-estimated over four years by the same lab in [[chang-2016-forecasting-training]]. An outside team, working with a small pool over 9 months, backs only the identification side: consistently accurate forecasters could be found ([[katsagounos-2021-superforecasting-reality-check]]). It does not back the training effect at the level of top forecasters. Its extra-training arm yielded the same count of superforecasters (one per arm), and its larger counts in the top 10% and 25% bands were not statistically significant on any of four scoring metrics (section 4.3, Fig. 3). Only tests on the whole score distribution favoured the trained arm (section 4.3, Fig. 5), and section 5 calls the training analysis inconclusive.

## What it changes in the map
It is the primary experimental source for the claim that forecasting is trainable. After the 2024 reanalysis, the trainable part must be held more loosely than the stable-skill part.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[forecasting-and-calibration]]`, `[[wisdom-of-crowds]]`; claims: `[[crowd-wisdom-needs-independence]]`, `[[exchange-after-first-estimates-helps]]`, `[[forecasting-skill-is-real-and-trainable]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-blind-first-forecast-gain]]`; mind: `[[05-forecasting-protocol]]`, `[[write-a-forecast]]`; methods: `[[forecasting]]`; other notes: `[[benjamin-2023-hybrid-forecasting]]`, `[[brier-1950-verification-probability-forecasts]]`, `[[chang-2016-forecasting-training]]`, `[[gurcay-2015-social-influence-estimation]]`, `[[hauenstein-2024-teams-training]]`, `[[katsagounos-2021-superforecasting-reality-check]]`, `[[mandel-2014-strategic-intelligence-forecasts]]`, `[[mellers-2015-superforecasters]]`, `[[tetlock-2015-superforecasting]]`.
