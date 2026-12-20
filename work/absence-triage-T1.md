# Absence triage T1: sections 1 and 2 of `work/absence-report.md`

Date: 2026-12-20. Reviewer: skeptic. Read-only triage; no knowledge-base file was edited.

Scope: section 1 (27 live "no note" lines; records skipped), section 2a (10), 2b (64), 2c (100, quick pass, real ones only). 201 records in all. Dutta lines are marked `stale-no-note (handled in dutta-twins)` and not worked further.

Method. Each statement was opened in its file and the candidate note was opened. Three checks went beyond the tool: (1) whether note X links each relevant note Y in its body; (2) a grep of `map/`, `ledger/`, `cases/`, `frontier/` for X without Y; (3) a DOI sweep for studies named by DOI whose note exists while the file never links it (Appendix A). Line numbers are as of this pass; other agents were editing at the same time, so re-locate by the quoted words.

Pages re-opened today for the numbers and design facts used below (OpenAlex `works/doi:` unless stated): hou-2020, wagenmakers-2016, hobolt-2023, lederrey-2018, kross-2019, leong-2025, ballot-2026, abrams-1990, dezecache-2021, wan-2025, chang-2006, pfaff-2003, simoiu-2019, epstein-2021, ma-2013, hollander-2017, becker-2021, hauenstein-2024, lee-2025, brand-2021, antonakis-2021, durkee-2020, eriksson-2007, christakis-2013, st-onge-2023, meyer-2024, parkinson-2011, gronlund-2015, strandberg-2017, godinho-de-matos-2016, freiling-2025, juul-2021, lehoucq-2016, murphree-2015; frey-2014 and katsagounos-2021 at EconPapers; ardia-2025 at link.springer.com; Yechiam and Zeif 2025 at ideas.repec.org. Every number in a replacement sentence below was read on one of these pages unless the sentence says "per the note".

## Counts

| verdict | section 1 | 2a | 2b | 2c | total |
|---|---|---|---|---|---|
| stale-no-note | 22 | | | | 22 |
| stale-no-note (handled in dutta-twins) | 5 | | | | 5 |
| contradicted | | 1 | | 1 | 2 |
| later-item-missed | | 2 | 25 | 30 | 57 |
| holds | 0 | 7 | 39 | 69 | 115 |
| total | 27 | 10 | 64 | 100 | 201 |

Not holding: 86 of 201 records (43%); 81 of 196 (41%) without the Dutta lines. Reading the two parts apart: section 1 fails 27 of 27; section 2 fails 59 of 174 (34%).

A caution on section 2. Most flagged sentences there read "No retraction". That sentence is true in every case checked. The defect is in the section around it: a replication, reanalysis or critique that the library holds is missing from "Replication and critique". The statements that are wrong as worded are X0082/X0225, X0079, X0080/X0231, X0093, X0112, X0134, and the extra lines in L-C and S-B that the tool did not list.

The six weakest 2c pairs (X0148, X0149, X0237, X0239, X0244, X0247) are counted as `holds`; an optional link for each is listed at the end of L-B.

Section 2 `holds`, for the record. 2a: X0074, X0075, X0076, X0077, X0078 (link fix only), X0081, X0083. 2b: X0084, X0086, X0087, X0094, X0095, X0096, X0098, X0099, X0102, X0103, X0104, X0105, X0106, X0108, X0110, X0111, X0113, X0114, X0116, X0117, X0118, X0120, X0121, X0122, X0128, X0129, X0135 (link fix only), X0136 to X0147. 2c: every id not named in L-B.

---

## Owner: librarian (`library/`)

### L-A. Section 1: stale "no note" lines in library notes (14 records)

In every case the note exists with `verified: true` and `status: verified`, and the numbers in the stale sentence match it. Fix: replace the name-and-DOI citation with the wikilink and delete the "no note" clause.

| id | file:line | current words | verdict | replacement |
|---|---|---|---|---|
| X0051 | library/bench/anderson-1997-cascades-laboratory.md:34 | "Drehmann, Oechssler and Roider (2005, doi 10.1257/000282805775014317; abstract opened at ...) ran an internet experiment ... That paper has no note yet." | stale-no-note | "[[drehmann-2005-herding-contrarian-internet]] ran an internet experiment with more than 6,400 subjects and found that a flexible market price prevented herding, while contrarian trading distorted prices." Delete "That paper has no note yet." |
| X0052 | library/bench/banerjee-1992-herd-behavior.md:34 | "An internet experiment with a flexible market price (Drehmann, Oechssler and Roider 2005, doi ...; abstract opened on OpenAlex, no note yet) found that the price prevented herding." | stale-no-note | "An internet experiment with a flexible market price, [[drehmann-2005-herding-contrarian-internet]], found that the price prevented herding." |
| X0054 | library/bench/kirilenko-2017-flash-crash.md:43 | "Menkveld and Yueshen (Management Science, 2019, DOI 10.1287/mnsc.2018.3040; abstract opened at OpenAlex, no note yet) give suggestive evidence ..." | stale-no-note | "[[menkveld-2019-flash-crash-fragmented]] gives suggestive evidence that a breakdown of cross-market arbitrage made the large seller depend on one venue's liquidity." The Aldrich pointer on line 44 has no note and holds. |
| X0055 | library/bench/kramer-2014-facebook-emotional-contagion.md:42 | "(Panger 2016, DOI 10.1080/1369118X.2015.1093525, abstract read on OpenAlex by the skeptic). It has no note in the library." | stale-no-note | "([[panger-2015-reassessing-facebook-experiment]])." Delete "It has no note in the library." The note dates the paper 2015 online; drop "2016". |
| X0056 | library/bench/mawson-2005-mass-panic.md:37 | "Frey, Savage and Torgler (2010, PNAS, doi 10.1073/pnas.0911303107; abstract opened at ...) compared the Titanic and the Lusitania ... That paper has no note yet." | stale-no-note | "[[frey-2010-titanic-lusitania]] compared the Titanic and the Lusitania and reports that selfish behaviour dominated on the Lusitania, which sank in 18 minutes." Delete "That paper has no note yet." |
| X0058 | library/bench/mogan-2017-synchrony-meta.md:41 | "Atwood, Schachner and Mehr 2022 (Open Mind 6, 1-11, doi 10.1162/opmi_a_00067; abstract opened on OpenAlex, no note in the library yet) argue ..." | stale-no-note | "[[atwood-2022-expectancy-synchrony]] argues that experimenter and participant expectancy may explain the synchrony effect." |
| X0063 | library/bench/rennung-2016-synchrony-prosociality-meta.md:42 | same sentence as X0058 | stale-no-note | same replacement as X0058 |
| X0060 | library/bench/navajas-2018-debates.md:40 | "A later study by a different team points the same way: Mercier and Claidiere (2021, Cognition, doi 10.1016/j.cognition.2021.104912; abstract read on PubMed, PMID 34620497, no note yet) had N = 1,958 people discuss in large groups of 22 to 212." | stale-no-note, and "points the same way" is too wide | "A later study by a different team points partly the same way: [[mercier-2022-discussion-crowds-wiser]] had N = 1,958 people discuss in large groups of 22 to 212. Per the note's full-text reading, the aggregate answer improved on one of its two questions and not on the other." |
| X0061 | library/bench/perrin-1981-asch-child-of-time.md:35 | "Skeptic addition: a second failed replication exists and has no note yet. Lalancette and Standing (1990, Social Behavior and Personality, doi 10.2224/sbp.1990.18.1.7; abstract opened at ...) made the stimuli more ambiguous ..." | stale-no-note | "A second failed replication exists: [[lalancette-1990-asch-fails-again]] made the stimuli more ambiguous and still observed no conformity." The Usto 2019 pointer has no note and holds. |
| X0062 | library/bench/quarantelli-1954-panic.md:34 | "Skeptic addition: large-N counter-evidence on the cooperation side exists and has no note yet. Elinder and Erixson (2012, PNAS, doi 10.1073/pnas.1207156109; abstract opened at ...) analysed 18 maritime disasters ..." | stale-no-note | "Large-N counter-evidence on the cooperation side exists: [[elinder-2012-maritime-disasters]] analysed 18 maritime disasters covering over 15,000 people ..." (rest unchanged). |
| X0065 | library/bench/schelling-1971-dynamic-models-segregation.md:36 | "Bruch and Mare (2006, American Journal of Sociology, doi 10.1086/507856; abstract opened on OpenAlex, no note yet) report ..." | stale-no-note | "[[bruch-2006-neighborhood-choice]] reports that segregation in such models needs threshold-shaped preferences, and that survey vignettes show smooth preferences instead." The correction sentence that follows stays. |
| X0069 | library/frontier-2020s/brown-2024-loss-aversion-meta-analysis.md:41 (was 40) | "Walasek, Mullett and Stewart (2024, Journal of Economic Psychology, doi 10.1016/j.joep.2024.102740; abstract opened at ..., no note yet) refitted ..." | stale-no-note | "[[walasek-2024-loss-aversion-meta]] refitted prospect theory to the few usable datasets of choices between mixed gambles." The 1.31 (1.10 to 1.53) that follows matches the note. |
| X0070 | library/frontier-2020s/hackenburg-2026-ai-out-persuades-experts.md:165 | "... with small absolute differences (arXiv 2604.03202, abstract opened at OpenAlex, preprint, no note). Its human writers are not described as experts, so it does not replicate this paper." | stale-no-note | "... with small absolute differences ([[caffier-2026-llm-donation-appeals]], preprint). Per the note, its human writers were graduate students trained in behavioural science in one study and lay online workers in the other, not professional fundraisers, so it does not replicate this paper." |
| X0072 | library/frontier-2020s/ross-arguedas-2022-echo-chambers-review.md:43 | "Added by the skeptic: a peer-reviewed systematic review exists and has no source note yet. Terren and Borge (2021, Review of Communication Research 9, doi ..., abstract opened at ...) reviewed 55 studies." | stale-no-note | "A peer-reviewed systematic review exists: [[terren-2021-echo-chambers-systematic-review]] reviewed 55 studies." (rest unchanged). |

Twin lines the tool did not list (same fix):

- library/bench/reicher-2012-working-toward-experimenter.md:41, "... eight coded features of the set-up predicted it. No source note yet." Replace the name-and-DOI citation with `[[haslam-2014-meta-milgram]]` and delete "No source note yet." (twin of X0044).
- library/bench/schkade-2010-deliberation-extremism.md:42 and library/bench/gronlund-2015-enclave-deliberation.md:55, "No source note exists for it yet." Replace the Strandberg name-and-DOI citation with `[[strandberg-2017-like-minded-deliberation-norms]]` and delete the sentence (twins of X0047).
- library/core-50/schelling-1978-micromotives.md:37 names Bruch and Mare 2006 by DOI with no link. Link `[[bruch-2006-neighborhood-choice]]` (twin of X0065).

### L-B. Section 2: later items missing from "Replication and critique"

For each block: add the sentence to note X under "Replication and critique". "Downstream" says whether a card, claim or case that cites X needs a change.

**X0082 and X0225. library/core-50/tetlock-2015-superforecasting.md:45. Verdict: contradicted.**
Current: "No independent replication or published critique was opened; that search stays open, and any claim resting on this source alone is contested at best."
Evidence: [[katsagounos-2021-superforecasting-reality-check]] (outside team; pool of 314 experts and a 9-month identification phase, abstract at EconPapers; per the note as corrected today from the full text, section 4.3, extra training did not give a statistically significant gain in top forecasters). [[hauenstein-2024-teams-training]] (abstract: an item response reanalysis of the first 2 years; with extraneous variables controlled the teaming and training effects were reduced, removed or in some cases reversed; strategic responding separates superforecasters from others). [[mandel-2014-strategic-intelligence-forecasts]] is also unlinked.
Replace with: "Two later papers by outside authors are in the library. [[katsagounos-2021-superforecasting-reality-check]] is a conceptual replication with a small pool of 314 experts and 9 months of identification; it again found a small top group, and extra training did not give a significant gain in top forecasters. [[hauenstein-2024-teams-training]] reanalysed the tournament's first 2 years with an item response model: once extraneous variables were controlled, the teaming and training effects were reduced, removed or in some cases reversed. No direct replication of the tournament itself is in the library, and any claim resting on this source alone is contested at best."
Downstream: none. Only ledger/claims/forecasting-skill-is-real-and-trainable.md cites X, and it already cites both.

**X0079 (and X0078). library/core-50/costello-2024-ai-conspiracy-dialogues.md:80. Verdict: later-item-missed.**
Current: "As of 2026-12-13 I found no published replication by a different lab; OpenAlex lists only a preregistration for a replication in Japan (10.17605/osf.io/5kpd4)."
Evidence: [[ballot-2026-chatbots-conspiracy-ai-label]], abstract: a different team, 554 participants, COVID-19 conspiracy claims; confidence fell 7.88 percentage points more than control with an AI-labelled model (d = 0.63) and 13.76 points with a human-labelled one (d = 0.87). [[meyer-2024-street-epistemologist-chatbot]], abstract: a chatbot that prompts reflection weakened conviction, and so did reflection without a chatbot.
Replace with: "No direct replication by a different lab was found as of 2026-12-13; OpenAlex lists a preregistration for one in Japan (10.17605/osf.io/5kpd4). Two outside teams have run related tests. [[ballot-2026-chatbots-conspiracy-ai-label]] is a conceptual replication on COVID-19 claims with 554 participants: confidence fell 7.88 percentage points more than control under an AI label (d = 0.63) and 13.76 points under a human label (d = 0.87). [[meyer-2024-street-epistemologist-chatbot]] found that a chatbot prompting reflection weakened conviction, and that reflection without a chatbot did too, so it is not a test of counter-argument by the model."
Also link `[[boissin-2025-ai-perceived-human]]` where the same-lab study is named by DOI (X0078 holds as worded).
Downstream: ledger/claims/ai-dialogue-reduces-conspiracy-belief.md and two frontier files already cite both. map/7-media-digital-crowds/misinformation/conspiracy-belief.md line 50 lacks ballot-2026 (add the link; no grade change). frontier/review.md lacks meyer-2024 (minor).

**X0080 and X0231. library/frontier-2020s/brand-2020-prestige-online.md:40. Verdict: later-item-missed.**
Current: "No replication was found."
Evidence: [[brand-2021-domain-specific-prestige]], abstract: same first author, online experiment, n = 397; same-topic prestige cues were preferred, general prestige cues were the second choice. [[chellappoo-2020-rethinking-prestige]]: conceptual critique of how prestige bias is defined and measured.
Replace with: "No independent replication was found. The same lab extended the task in [[brand-2021-domain-specific-prestige]] (n = 397): people preferred prestige earned on the same topic and used general prestige when that was all they had. [[chellappoo-2020-rethinking-prestige]] criticises how prestige bias is defined and measured in this literature."
Downstream: map/2-social-influence/persuasion/source-credibility.md lines 39 and 47 and map/3-emotion-identity/needs/status-seeking.md lines 34 and 42 cite X alone. No wording is wrong; adding brand-2021 would let them say the cue is domain-specific. Not material.

**X0085. library/bench/becker-2017-network-dynamics-wisdom.md:41. Verdict: later-item-missed.**
Current: "No retraction (OpenAlex)." (true)
Evidence: [[becker-2021-crowd-classification]], abstract: same first author; new data plus a reanalysis of three earlier data sets; for yes/no votes, exchange tends to grow the majority whether or not it is right, so groups that start wrong get worse, even when the mean numeric estimate improves.
Add: "A later paper by the same first author, [[becker-2021-crowd-classification]], reanalysed these data with two other sets. It marks a limit: when the same estimates are turned into yes/no votes, exchange tends to enlarge the first majority, so a group that starts wrong becomes more wrong even while its mean estimate improves. Same lab; not independent."
Downstream (material, mild): ledger/claims/crowd-wisdom-needs-independence.md line 55 and map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md line 60 report the 2017 gain without this limit. Add one clause each.

**X0088. library/bench/centola-2007-complex-contagions.md:35. X0089. library/bench/centola-2010-online-network-experiment.md:34. Verdict: later-item-missed.**
Current: "No retraction (OpenAlex)." (true, both)
Evidence: [[wan-2025-reach-reinforcement]], abstract: a model with probabilistic adoption; in most cases random networks spread behaviour as far or farther than clustered ones even with reinforcement; even in the setting that favours clustering most, clustered networks lead by 5% or more in just 22% of the parameter space. [[lee-2025-complex-contagion-field-experiment]], abstract: a country-scale randomized field experiment exposing people to one or two encouraged friends; strong support for reinforcement; it does not compare clustered with random networks. Lee and Wan share two authors (Lazer, Riedl): one group. [[st-onge-2023-nonlinear-bias]]: a method critique for observational data.
Add to both: "[[wan-2025-reach-reinforcement]] is a theoretical challenge: once adoption is probabilistic, random networks spread behaviour as far or farther than clustered ones in most of the parameter space, and even in the setting kindest to clustering, clustered networks lead by 5% or more in just 22% of it."
Add to centola-2010 only: "[[lee-2025-complex-contagion-field-experiment]], from the same team as Wan, is a country-scale randomized field experiment: two encouraged friends raised adoption by more than two separate single exposures would. It supports reinforcement and does not test whether clustered networks spread behaviour further. [[st-onge-2023-nonlinear-bias]] warns that observational data can make simple contagion look complex; that does not apply to this randomized design."
Downstream (material):
- map/4-collective-dynamics/diffusion/diffusion-of-innovations.md line 47, "A health behaviour spread further and faster in clustered networks than in random ones." Add the wan-2025 limit, or point to [[simple-versus-complex-contagion]] for it.
- map/4-collective-dynamics/networks/simple-versus-complex-contagion.md line 42 has eckles-2024 elsewhere and lacks wan-2025 and lee-2025.
- map/4-collective-dynamics/networks/small-world-networks.md line 77, "A model predicts that one distant contact is not enough ([[centola-2007-complex-contagions]]); no field data here test it." Too wide: the library holds [[eckles-2024-long-ties]] and [[lee-2025-complex-contagion-field-experiment]]. Lines 42 and 59 cite only the 2007 model. Narrow line 77 to "the card's sources hold no field test; see [[simple-versus-complex-contagion]]", or cite the two notes.
- map/4-collective-dynamics/thresholds-tipping/threshold-models.md line 36: no change needed (it states the reinforcement finding only).

**X0090. library/bench/centola-2018-tipping-points.md:98. Verdict: later-item-missed (mild).**
Current: "I found no independent human replication of the naming-game threshold." (holds as worded)
Evidence: [[efferson-2019-harmful-traditions]] (OpenAlex serves no abstract; note read): a model in which heterogeneous groups limit spillovers, so no single tipping share applies. [[ehret-2022-group-identities-tipping]] is also unlinked.
Add: "Two notes bound the reach of the result without replicating it. [[efferson-2019-harmful-traditions]] argues from a model that differences between people can stop a change from spreading past the converted group. [[ehret-2022-group-identities-tipping]] tests tipping when group identities divide the population."
Downstream: ledger/claims/committed-minorities-flip-conventions.md and map/7-media-digital-crowds/ai/synthetic-consensus.md line 108 lack efferson-2019. Not material; both already say one lab, minimal stakes.

**X0091. library/bench/cohen-cole-2008-obesity-contagious.md:38. X0092. library/bench/fowler-2008-spread-happiness.md:39. Verdict: later-item-missed.**
Current: "No retraction listed." / "No retraction is listed." (true)
Evidence: [[christakis-2013-social-contagion-theory]], abstract: the original authors review their own work and methods, and grant that current methods for causal inference on network data have known and often unavoidable limits.
Add to both: "The original authors answered their critics in [[christakis-2013-social-contagion-theory]]. It is a reply and review by the same team, not independent evidence; it concedes that methods for causal inference from observed networks have known limits."
Downstream: none. Only ledger/claims/network-contagion-of-obesity-and-happiness cites these, and it has the reply.

**X0093. library/bench/godinho-de-matos-2016-culling-the-herd.md:40. Verdict: later-item-missed.**
Current: "No replication was found in OpenAlex searches on 2026-12-13."
Evidence: [[lederrey-2018-when-sheep-shop]], abstract: observational natural experiment matching the same beer on two rating sites; a very high first rating lifts the next rating by about half a standard deviation, compared with a very low first rating; the effect is still visible after 20 or more ratings.
Replace with: "No replication was found in OpenAlex searches on 2026-12-13. One note in the library conflicts with the quick-correction result: [[lederrey-2018-when-sheep-shop]], an observational natural experiment on two beer-rating sites, found the second rating half a standard deviation higher after a very high first rating, with the gap still visible after 20 or more ratings. The settings differ: free ratings there, paid and well-known films here."
Downstream (material, mild): ledger/claims/social-influence-makes-hits-unpredictable.md line 35 uses X for "a short-run effect" and lacks lederrey-2018 as the conflicting result on persistence.

**X0109. library/bench/muchnik-2013-social-influence-bias.md:35. Verdict: later-item-missed.**
Current: "Crossref lists no retraction." (true)
Add: "Two later field studies bear on persistence. [[godinho-de-matos-2016-culling-the-herd]], a randomized experiment in a paid video-on-demand market, found little lasting bias: promoted and demoted films returned to their true rank quickly. [[lederrey-2018-when-sheep-shop]], an observational natural experiment, found a first-rating effect still visible after 20 or more ratings."
Downstream: map/2-social-influence/persuasion/social-proof.md lines 48 and 59, cumulative-advantage.md lines 39 and 46, feedback-loops.md line 43 cite X alone. Not material; an optional boundary clause ("in a paid market with known goods the bias faded fast").

**X0097, X0178, X0179. library/bench/hatfield-1994-emotional-contagion.md:35. Verdict: later-item-missed.**
Current: "No retraction." (true)
Evidence: [[wagenmakers-2016-facial-feedback-rrr]], abstract: 17 direct replications of the pen-in-mouth study; pooled difference 0.03 units, 95% interval -0.11 to 0.16, against 0.82 in the original. [[parkinson-2011-interpersonal-emotion-transfer]], abstract: emotion transfer appears not to hinge on mimicry. [[dezecache-2015-contagion-limits]]: opinion article against the contagion metaphor. [[coles-2022-many-smiles]] and [[hess-2013-emotional-mimicry-social-regulation]] are named by DOI and unlinked.
Add: "The feedback step of the mimicry account has been tested and criticised. [[wagenmakers-2016-facial-feedback-rrr]] pooled 17 direct replications of the pen-in-mouth study and found a difference of 0.03 units (95% interval -0.11 to 0.16) against 0.82 in the original. [[parkinson-2011-interpersonal-emotion-transfer]] reviews evidence that the passing of emotion between people does not hinge on mimicry. [[dezecache-2015-contagion-limits]] argues that the contagion metaphor misdescribes how emotions pass between people." Link the two notes named by DOI.
Downstream: ledger/claims/emotional-contagion-through-feeds.md line 24 treats X as background only, so no change. Cards citing X without these three (2 to 3 files, see pairs list) need no wording change unless they state the mimicry-feedback chain as established.

**X0100, X0101. library/bench/henrich-2001-evolution-of-prestige.md:41. Verdict: later-item-missed.**
Current: "No retraction (OpenAlex)." (true)
Evidence: [[durkee-2020-status-allocation]], abstract: 515 American raters and 240 personal characteristics, status impacts rated by 2,751 people in 14 nations; benefit-generation explained most variance, cost-infliction was a weak or null predictor in joint models. [[chellappoo-2020-rethinking-prestige]]: conceptual critique.
Add: "[[chellappoo-2020-rethinking-prestige]] is the most direct critique of the prestige-bias concept. [[durkee-2020-status-allocation]] tested the dual-pathway account that grew from this paper: across 240 traits rated by 515 Americans, with status impacts rated in 14 nations, the ability and willingness to benefit others accounted for the bulk of the differences in status, and the capacity to inflict costs predicted little or nothing. The Durkee note records a reply by the dual-pathway authors."
Downstream: not material (2 to 3 cards cite X as origin of the idea).

**X0107. library/bench/lohmann-1994-informational-cascades.md:42. Verdict: later-item-missed.**
Current: "OpenAlex lists no retraction." (true)
Evidence: [[pfaff-2003-exit-voice-dynamics]], abstract: county-level data on migration and protest in East Germany, 1989 to 1990; strong support for an inverted-U relationship between emigration and protest.
Add: "[[pfaff-2003-exit-voice-dynamics]] tests a rival driver on county-level East German data: protest rose and then fell with the rate of emigration, an inverted U. That makes exit, and the local ties it broke, part of the explanation, which an information-only account does not cover."
Downstream (material, mild): ledger/claims/preference-falsification-and-sudden-cascades.md line 21, map/2-social-influence/norms/preference-falsification.md line 47 and map/4-collective-dynamics/thresholds-tipping/critical-mass.md line 77 present Lohmann's information account as the rival to preference falsification and omit the exit-voice account. The Leipzig case already cites pfaff-2003. Add one clause to each of the three.

**X0112. library/bench/schkade-2010-deliberation-extremism.md:42. Verdict: later-item-missed.**
Current: "No direct independent replication was found." (holds as a statement about direct replication)
Evidence: [[hobolt-2023-partisan-echo-chambers]], abstract: a large preregistered experiment run in Britain with partisans recruited from the public; same-party discussion raised policy and affective polarization relative to mixed groups. Per the note (full text): 724 partisans in 86 groups. Found by this review; the tool's pair for this line (luskin-2022) holds.
Add: "No direct replication was found. The closest independent test is [[hobolt-2023-partisan-echo-chambers]], a large preregistered experiment in the United Kingdom: partisans who discussed a policy with their own side ended more polarized, on the policy and in feeling, than partisans in mixed groups. It compares group composition and does not repeat this design."
Downstream (material): map/2-social-influence/group-decisions/group-polarization.md (grade contested) lists neither hobolt-2023 nor strandberg-2017 in `sources`. The ledger claim group-polarization-in-deliberation has both. The card should cite both; the grade question belongs to the theorist and a skeptic recheck.

**X0134. library/core-50/sunstein-2009-going-to-extremes.md:36. Verdict: later-item-missed.**
Current: "The book's own deliberation experiment is a single study by the author's team; no independent replication of it was found in this check."
Replace with: "The book's own deliberation experiment is a single study by the author's team, and no direct replication of it was found. Three independent tests of the general claim are in the library. [[hobolt-2023-partisan-echo-chambers]], preregistered, found that same-party discussion polarized partisans relative to mixed groups. [[gronlund-2015-enclave-deliberation]] found that like-minded groups became more tolerant under deliberative rules. [[strandberg-2017-like-minded-deliberation-norms]], which shares an author with the Gronlund study, found polarization under free discussion and none under deliberative norms. So the effect holds for free discussion and is not general."
Also link `[[bail-2018-opposing-views-polarization]]` and `[[isenberg-1986-group-polarization-meta]]` where they are named by DOI.
Downstream: none material. map/7 echo-chambers card treats the book as history.

**X0115. library/bench/sornette-2003-stock-markets-crash.md:35. Verdict: later-item-missed.**
Current: "No retraction (OpenAlex record, ...)." (true)
Evidence: [[chang-2006-bayesian-log-periodic]], abstract: Bayesian test of the log-periodic model on the S&P 500 before October 1987; without crash probabilities a null model without log-periodicity has the higher marginal likelihood; with them the model wins only under added conditions; the data carry negligible information on the oscillation parameters.
Add: "[[chang-2006-bayesian-log-periodic]] ran a Bayesian test on the S&P 500 before October 1987: with crash probabilities left out, a model without log-periodic oscillation fitted better, and the data said almost nothing about the oscillation frequency. [[bree-2013-lppl-testing]] is a second published test of the fitting method." (bree-2013 is named by DOI in the note; link it.)
Downstream: none. ledger/claims/bubbles-are-identifiable-in-advance has both; the three market cases cite X only inside `(searched: ...)` lists.

**X0119. library/bench/van-knippenberg-2013-charisma-critique.md:43. Verdict: later-item-missed.**
Current: "OpenAlex lists the record as not retracted, with about 1,750 citations." (true)
Evidence: [[antonakis-2021-charismatic-speech]], abstract: field and laboratory experiments that manipulate the speech itself; workers given the charismatic speech raised output by about 17%; in public goods games contributions rose by up to 19%, with effects varying by context.
Add: "[[antonakis-2021-charismatic-speech]] answers the measurement objection with experiments that manipulate the speech and measure output: about 17% more output in a field experiment and up to 19% higher contributions in the laboratory, with effects that varied by context."
Downstream: map freud-leader-identification card line 54 lacks it. Not material.

**X0123. library/core-50/drury-2018-emergency-identity.md:36. Verdict: later-item-missed.**
Current: "OpenAlex lists no retraction (...)." (true)
Evidence: [[dezecache-2021-mass-shooting]], abstract: interviews with 32 Bataclan survivors; supportive acts were frequent, and more often reported when people could not get out, had minimal protection and felt close to others; the authors separate what people did from why.
Add: "[[dezecache-2021-mass-shooting]], from an independent team, interviewed 32 survivors of the Bataclan attack. Supportive acts were frequent, which fits this review. They were more often reported when people could not escape, had little protection and felt close to those around them, so physical constraints share the explanation with shared identity."
Downstream (mild): map/3-emotion-identity/collective-emotion/collective-fear.md lines 37 and 48 and ledger/claims/crowd-crushes-come-from-density-not-panic.md line 101 cite X without it. The shared-fate card and the mass-panic claim have it. Optional clause on collective-fear line 37.

**X0124 to X0127, X0130, X0212 to X0214. The four Meta 2020 notes. Verdict: later-item-missed, plus one stale sentence (see L-C).**
Files: library/core-50/gonzalez-bailon-2023-ideological-segregation.md:51, guess-2023-feed-algorithms.md:35, guess-2023-reshares.md:47, nyhan-2023-like-minded-sources.md:48.
The content of the critiques is already in each note by name and DOI. The fix is links: `[[freiling-2025-industry-control-reply]]` for the 2025 PNAS letter, `[[thorp-2024-context-matters]]` for the Science editorial, `[[bagchi-2024-algorithms-curb-misinformation]]` for the letter credited with reporting the ranking changes.
Downstream (material for two lines):
- map/7-media-digital-crowds/attention-ranking/engagement-ranking.md line 69, "... both platforms showed more political content and more content from untrustworthy sources ([[guess-2023-feed-algorithms]])." This is the comparison the Bagchi letter contests: per the note, emergency ranking changes cut misinformation in the algorithmic control feed during the study window. Add: "A critique argues that emergency ranking changes during the study lowered misinformation in the ranked feed, so this gap may not hold in ordinary periods ([[bagchi-2024-algorithms-curb-misinformation]])."
- frontier/hypothesis-hostile-content-dose.md lines 185 and 218 repeat the untrustworthy-content comparison without the caveat. Same clause.
- ledger/claims/algorithms-drive-polarization.md line 85, "A 2025 PNAS letter recorded in that note objects ..." Replace "A 2025 PNAS letter recorded in that note" with "[[freiling-2025-industry-control-reply]]".
- ledger/claims/identity-first-sorting-by-feeds.md line 41, map agenda-setting line 50 and frontier/hypothesis-network-level-feed-effects.md line 154 cite the null on attitudes, which the critique weakens as a general null and does not reverse. Optional caveat.

**X0131. library/core-50/richerson-2004-not-by-genes-alone.md:42. Verdict: later-item-missed.**
Current: "No retraction notice was found in Crossref." (true)
Evidence: [[eriksson-2007-conformist-critique]], abstract: two models in which random copying does better than copying the majority unless cultural change is very slow; a review finding neither strong evidence nor a strong theoretical case for a general conformist bias.
Add: "[[eriksson-2007-conformist-critique]] disputes the conformist-bias argument: in models without the assumption that everyone knows every variant, copying at random beats copying the majority, and the authors' review finds no strong evidence for a general conformist bias."
Downstream: none; the ledger claim on conformist and prestige bias has it.

**X0132. library/core-50/sherif-1936-social-norms.md:37. Verdict: later-item-missed.**
Current: "No retraction or failed replication was found in the OpenAlex and Crossref searches run for this note." (holds as worded)
Evidence: [[abrams-1990-self-categorization-influence]], abstract: in the autokinetic task, the more the confederates were marked as belonging to another category, the less they shaped the norm.
Add: "[[abrams-1990-self-categorization-influence]] reran the autokinetic task with a group manipulation: confederates shaped the emerging norm less as their out-group status became more salient. The convergence is real; the reading that it is driven by information alone is disputed."
Downstream (material, mild): ledger/claims/conformity-under-ambiguity-and-unanimity.md line 24, "Ambiguity rests on [[sherif-1936-social-norms]]. ... It says itself that a verified modern replication is needed." Add abrams-1990 as a later use of the same task that qualifies the mechanism. The informational-conformity card has it.

**X0133. library/core-50/shiller-2019-narrative-economics.md:36. X0135. library/core-50/vosoughi-2018-true-false-news.md:55. Verdict: X0133 later-item-missed (link only); X0135 holds for its listed pair, link fix.**
Both notes already describe the later item by DOI. Link `[[roos-2024-narratives-economics]]` in shiller-2019 and `[[juul-2021-cascade-size-matching]]` in vosoughi-2018 (abstract re-opened: the structural differences between true and false cascades are almost entirely explained by false cascades being larger).
Downstream: map narrative-economics card line 59 mentions the reanalysis without a link; add `[[juul-2021-cascade-size-matching]]`.

**2c, real items.**

**X0230. library/frontier-2020s/boehmer-2021-tracking-retail.md:40. Verdict: later-item-missed. Serious.**
Current: "No retraction (OpenAlex)." (true)
Evidence: [[ardia-2025-revisiting-retail-order-imbalance]]. Published abstract opened today at link.springer.com: in 2016 to 2021 the predictive power weakens considerably, past imbalance no longer predicts weekly returns of large-cap stocks, and the matching long-short strategy stops making money; with the quote-midpoint method the original-period conclusions stand, and in 2016 to 2021 that method supports the original results more strongly than the original algorithm does.
Add: "[[ardia-2025-revisiting-retail-order-imbalance]] re-ran the analysis on 2016 to 2021. With the original algorithm the predictive power weakens considerably: past imbalance no longer predicts weekly returns of large-cap stocks and the matching long-short strategy stops making money. With the quote-midpoint method of flagging trades the later sample supports the original results more strongly. So the finding depends on the period and on how retail trades are signed."
Librarian, second fix: the Ardia note's fourth Key findings bullet says only that the two methods "disagree in 2016-2021". The published abstract gives the direction (the quote-midpoint method is the more supportive one). Add it, and record the Springer page in `verified_via` notes.
Downstream (material, all three lack ardia-2025):
- ledger/claims/retail-attention-herds-predict-poor-returns.md line 24, "[[boehmer-2021-tracking-retail]] found about 10 basis points of outperformance over the next week. Its method for flagging retail trades was later shown to mis-sign many of them."
- map/6-markets/herding/retail-herding.md line 55 (same two sentences).
- map/6-markets/sentiment/noise-traders.md line 59 (same).
Add to each: "A re-run on 2016 to 2021 found the signal much weaker under the original method, absent for large-cap stocks ([[ardia-2025-revisiting-retail-order-imbalance]])." Description of evidence only; no trading advice.

**X0185 to X0188. library/bench/kramer-2014-facebook-emotional-contagion.md:40. X0166. coviello-2014-detecting-emotional-contagion.md:37. X0169. ferrara-2015-measuring-emotional-contagion.md:36. Verdict: later-item-missed.**
Current: "Not retracted." / "No retraction on the OpenAlex record." (true)
Evidence: [[kross-2019-counting-emotion-words]], abstract: 4 experience-sampling studies; self-reported feelings neither predicted nor were predicted by emotion-word use on Facebook; in simulations 3 of 6 models gave the opposite sign; judges' ratings of posts did predict feelings.
Add to all three: "[[kross-2019-counting-emotion-words]] tested the measure these studies rely on. In 4 experience-sampling studies, how people said they felt did not predict the emotion words in their Facebook posts; judges' ratings of the same posts did. A change in word counts is therefore weak evidence of a change in feeling."
Add to kramer-2014 only: link `[[flick-2015-informed-consent-facebook]]` (ethics critique), `[[verma-2014-expression-of-concern-kramer]]` (named by DOI) and `[[panger-2015-reassessing-facebook-experiment]]` (X0055).
Downstream (material): ledger/claims/emotional-contagion-through-feeds.md lines 18 to 24 state the word-count limit without the one direct test of it. Add kross-2019 to `opposing` and one sentence. Also lacking it: ledger parasocial-crowds claim line 18, the mcdougall card, frontier/hypothesis-network-level-feed-effects.md.

**X0151. library/bench/galton-1907-vox-populi.md:42. Verdict: later-item-missed.**
Current: "Not retracted (OpenAlex)." (true)
Evidence: [[simoiu-2019-wisdom-at-scale]], abstract: 1,000 questions in 50 domains, over half a million answers from almost 2,000 people; the crowd beats the average individual with wide variation by question; social influence can lower crowd performance in some instances.
Add: "The largest test in the library is [[simoiu-2019-wisdom-at-scale]]: 1,000 questions in 50 domains and more than 500,000 answers. The crowd beat the average individual, with wide variation between questions, and showing a running consensus lowered crowd accuracy in some conditions."
Downstream (material): ledger/claims/crowd-wisdom-needs-independence.md line 53 does not cite simoiu-2019 anywhere. It is a randomized test of social influence on crowd accuracy at scale and belongs in `supporting`. The wisdom-of-crowds card has it.

**X0157, X0223. library/core-50/salganik-2006-music-lab.md:36. Verdict: later-item-missed.**
Current: "OpenAlex flags no retraction." (true)
Evidence: [[epstein-2021-local-trends]], abstract: a different team re-adapted the design to machine-made images and reports a successful replication (unpredictable, winner-take-all outcomes) plus diverse local trends. Per the note, the study stopped short of its preregistered sample and is underpowered. [[salganik-2009-web-experiments-cultural-markets]]: same-lab replication.
Add: "[[salganik-2009-web-experiments-cultural-markets]] is a same-lab replication. [[epstein-2021-local-trends]] is an independent replication in a different medium, machine-made images: social signals again raised inequality and unpredictability. Per that note it stopped short of its preregistered sample, so it is weak confirmation." Link the three notes named by DOI: `[[salganik-2008-leading-herd-astray]]`, `[[macy-2019-opinion-cascades]]`, `[[van-de-rijt-2019-self-correcting]]`.
Downstream: the ledger claim has epstein-2021. Cards citing X alone need no change.

**X0181. library/bench/helbing-2007-crowd-disasters.md:36. X0183. library/bench/helbing-2012-love-parade.md:41. Verdict: later-item-missed.**
Current: "No retraction on the record." (true)
Evidence: [[ma-2013-crowd-quakes]], abstract: a different team analysed video from just before the Love Parade disaster and found turbulent-flow features and that crowd pressure is a good indicator.
Add to both: "[[ma-2013-crowd-quakes]], from a different team, measured video recorded just before the Love Parade disaster and found the same turbulent motion and the same usefulness of crowd pressure as a warning measure. That is a second event, analysed independently."
Downstream (material, mild): map crowd-density-and-flow card line 46 says "This is one event." With ma-2013 it is two events and two teams. Change that sentence and cite the note.

**X0191. library/bench/mclean-2016-academic-research-predictability.md:43. Verdict: later-item-missed.**
Current: "No retraction (OpenAlex, Crossref). [[jacobs-2020-anomalies-across-globe]] ... repeated the design ..." (true)
Evidence: [[hou-2020-replicating-anomalies]], abstract: 65% of 452 anomalies fail the t = 1.96 hurdle with microcaps down-weighted, 96% in the trading-frictions category, 82% at the 2.78 hurdle.
Add: "[[hou-2020-replicating-anomalies]] gives a rival reading of post-publication decay: 65% of 452 anomalies fail a t-value of 1.96 once microcaps are down-weighted, and 82% fail at 2.78. On that reading many anomalies were never there, so their fading says less about arbitrage."
Downstream (material): ledger/claims/limits-to-arbitrage-let-mispricing-persist.md line 41 cites mclean-2016 as pooled evidence and lacks hou-2020 as the counter-reading. The anomaly claim is X0042 (S-A).

**X0207. library/bench/wermers-1999-mutual-fund-herding.md:43. Verdict: later-item-missed.**
Current: "No retraction (OpenAlex record)." (true)
Evidence: [[frey-2014-measuring-fund-herding]], abstract at EconPapers: under a simple trading model the traditional herding measure is biased, the bias depends on features of the data, and a corrected measure shows herding in German fund data that the old statistic misses.
Add: "[[frey-2014-measuring-fund-herding]] shows that the herding measure used here is biased under a simple trading model, with a bias that varies between data sets. Levels of herding from this measure are therefore not comparable across samples."
Downstream (mild): ledger/claims/institutional-herding-is-modest.md says the two studies "share a measure that later work disputes" without a link. Add `[[frey-2014-measuring-fund-herding]]`.

**X0209, X0210. library/core-50/baker-2006-investor-sentiment.md:36. Verdict: later-item-missed.**
Current: "No retraction is flagged in OpenAlex." (true)
Evidence: [[leong-2025-sentiment-replication]], abstract: confirms the cross-sectional effect in the original sample, 1963 to 2002, and in 2002 to 2023; sentiment measures can weaken or reverse as predictors as time passes; in China the effect disappears when its preconditions are not met.
Add: "[[leong-2025-sentiment-replication]], by a different team, confirms the cross-sectional effect in the original sample, 1963 to 2002, and in a new one, 2002 to 2023. It also reports that sentiment measures can weaken or reverse as predictors over the years and that the effect is absent in China when its preconditions are not met." Link `[[sibley-2016-information-content-sentiment]]` and `[[huang-2015-sentiment-aligned]]` where they are named by DOI.
Downstream: ledger investor-sentiment claim, see S-B.

**X0194. library/bench/reicher-2012-working-toward-experimenter.md:41. Verdict: later-item-missed.**
Current: "No retraction listed." (true)
Evidence: [[hollander-2017-normalizing-trust]], abstract: 91 archived recordings of interviews held right after the sessions; obedient participants seldom gave identification with science as their reason, against what engaged followership predicts.
Add: "[[hollander-2017-normalizing-trust]] examined 91 archived recordings of the interviews held straight after the sessions. Obedient participants seldom gave identification with science as their reason, which is what this account predicts they would say."
Downstream (mild): ledger/claims/automatic-obedience.md line 27 cites X as the rival reading and lacks hollander-2017. Add one clause. The engaged-followership card has it.

**X0211. library/core-50/bernays-1928-propaganda.md:32. Verdict: later-item-missed.**
Add: "[[murphree-2015-torches-of-freedom]] checked the press coverage of the 1929 march. The event was staged as described, but the coverage was less celebratory than Bernays claimed and its impact was likely smaller." Downstream: none material; ledger mass-persuasion-is-easy already treats the book as history.

**X0165. library/bench/chenoweth-2011-why-civil-resistance-works.md:39. Verdict: later-item-missed.**
Add: "[[lehoucq-2016-does-nonviolence-work]], a review essay, argues that civil disobedience fails about as often as violence at toppling authoritarian regimes, and that the regime's choices shape whether opposition stays peaceful." Downstream: ledger the-3-5-percent-rule line 22 could cite it; not material to a claim already graded on other grounds.

**X0195. library/bench/romero-2011-hashtag-diffusion.md:36. X0202. library/bench/state-2015-equal-sign.md:35. Verdict: later-item-missed (method caution).**
Add to both: "[[st-onge-2023-nonlinear-bias]] shows that when transmission rates differ between settings and the analysis ignores this, simple contagion can look like complex contagion. Observational exposure curves like the one here are open to that bias." Downstream: simple-versus-complex-contagion card lacks it; optional.

**Link-only, 2c.** X0243 library/frontier-2020s/mueller-vahl-2022-social-media-illness.md:53: link `[[conelea-2022-call-for-caution]]`, `[[martino-2022-functional-tic-registry]]` and `[[hartung-2025-msmi-tic-followup]]` (all named by DOI). X0224 library/core-50/tajfel-1979-intergroup-conflict.md:35: link `[[brown-2000-social-identity-theory]]` and `[[balliet-2014-ingroup-favoritism-meta]]`. X0240 library/frontier-2020s/maier-2022-nudging-publication-bias.md:37: link `[[szaszi-2022-no-large-consistent-nudge-effects]]`, `[[mertens-2021-effectiveness-of-nudging]]` and `[[dellavigna-2022-rcts-to-scale]]`.

**Optional, counted as holds.** X0148 anderson-1997 (noth-2002 is a third lab that observed cascades). X0149 burger-2009 (the belief critique in perry-2019 applies to it too). X0237 jiang-2024-bank-fragility-2023 (kelly-2025 argues against it). X0239 liang-2024 (su-2024 gives the institutional account). X0244 pfander-2025 and X0247 roozenbeek-2022 (tay-2026 limits generalization to short formats).

### L-C. Extra stale or contradicted lines the tool did not list (library)

| file:line | current words | verdict | evidence | replacement |
|---|---|---|---|---|
| library/bench/lakonishok-1992-institutional-trading.md:48 | "The record was confirmed at ... but no abstract could be opened, so its findings are not verified here." | contradicted | [[frey-2014-measuring-fund-herding]] exists; abstract opened today at EconPapers | "[[frey-2014-measuring-fund-herding]] proposes a structural alternative and shows that the traditional measure is biased, with a bias that depends on the data set." Delete the "no abstract" sentence. |
| library/bench/dejong-2009-dual-listed-arbitrage.md:48 | "The skeptic confirmed that record at OpenAlex but could not open its abstract, so its result is not restated here. The OpenAlex and Crossref records list Froot only; the second author name is not on an opened record. That paper has no note yet." | contradicted | [[froot-1999-location-of-trade]]: verified, authors Froot and Dabora, findings recorded | "It extends the twin-share evidence of [[froot-1999-location-of-trade]]: the relative price of a twin rises when the market where it trades most rises." Delete the three stale sentences. |
| library/core-50/haidt-2024-anxious-generation.md:41 | "Candice Odgers reviewed the book in Nature (..., record opened via Crossref); the record has no abstract, so only its title is used: it questions whether social media is behind the trend." | contradicted | [[odgers-2024-great-rewiring]]: review text read | "[[odgers-2024-great-rewiring]], a review in Nature, argues that the trend lines do not show cause, that studies find null, small or inconsistent associations, and that other causes are available." |
| library/core-50/guess-2023-feed-algorithms.md:35; nyhan-2023-like-minded-sources.md:48; guess-2023-reshares.md:47; gonzalez-bailon-2023-ideological-segregation.md:51 | "It credits Bagchi and colleagues with reporting this; their letter was not opened and its DOI is unconfirmed." | contradicted | [[bagchi-2024-algorithms-curb-misinformation]]: arXiv abstract read; per the note, published as a Science eLetter | "It credits [[bagchi-2024-algorithms-curb-misinformation]] with reporting this: that letter says emergency ranking changes after the election cut misinformation in the algorithmic control feed, and that the paper did not account for them." |
| library/bench/baker-2007-investor-sentiment-stock-market.md:47; library/bench/sibley-2016-information-content-sentiment.md:47 | "... It has no note yet." (Leong) | stale-no-note | [[leong-2025-sentiment-replication]] | Replace the name-and-DOI citation with the link; delete "It has no note yet." |
| library/core-50/sunstein-2009-going-to-extremes.md:36 | Isenberg and Bail named by DOI | link only | notes exist | link `[[isenberg-1986-group-polarization-meta]]`, `[[bail-2018-opposing-views-polarization]]` |

Class finding: 146 body lines name a study by DOI whose note exists while the file never links that note (library 134, ledger 8, frontier 3, cases 1). Full list in Appendix A. The fix is mechanical: add the wikilink beside the DOI.

---

## Owner: skeptic (`ledger/`)

### S-A. Section 1: stale "no note" lines in claims (8 records, plus 1 Dutta)

| id | file:line | current words | verdict | replacement |
|---|---|---|---|---|
| X0042 | ledger/claims/anomaly-returns-persist-where-arbitrage-is-costly.md:42 | "Rival reading: Hou, Xue and Zhang 2020 (doi 10.1093/rfs/hhy131, abstract opened, no note) report that 65% of 452 anomalies fail a standard test." | stale-no-note | "Rival reading: [[hou-2020-replicating-anomalies]] reports that 65% of 452 anomalies fail a t-value of 1.96 once microcaps are down-weighted, 96% in the trading-frictions category, and 82% at the stricter 2.78." Add the slug to `opposing`. |
| X0043 | ledger/claims/anonymity-makes-crowds-antisocial.md:32 | "Not in the library: Chu and colleagues, 2026, Trauma, Violence and Abuse, a meta-analysis." | stale-no-note | "[[chu-2026-anonymity-cyber-aggression]], a meta-analysis (Trauma, Violence and Abuse, 2026)." The rest of the bullet stands. Decide whether it goes in `supporting`: it is correlational and online only. |
| X0044 | ledger/claims/automatic-obedience.md:33 | "A synthesis without a note yet, from a team outside the Haslam and Reicher group: Nick Haslam, Loughnan and Perry (2014, doi ..., abstract opened at ...) pooled 21 conditions (N = 740)." | stale-no-note | "A synthesis from a team outside the Haslam and Reicher group, [[haslam-2014-meta-milgram]], pooled 21 conditions (N = 740)." Add to `opposing`. |
| X0045 | ledger/claims/collective-effervescence-bonds-ritual-crowds.md:29 and :41 | "Counter-evidence, not in the library: Atwood, Schachner and Mehr, 2022, Open Mind." and "A library note for Atwood 2022 should be added and listed under opposing." | stale-no-note | Line 29: "Counter-evidence: [[atwood-2022-expectancy-synchrony]]." Line 41: delete. Frontmatter: `opposing: [atwood-2022-expectancy-synchrony]` (now empty). |
| X0046 | ledger/claims/echo-chambers-enclose-most-users.md:44 | "A systematic review without a source note fits this split. Terren and Borge (2021) reviewed 55 studies: ..." | stale-no-note | "A systematic review fits this split. [[terren-2021-echo-chambers-systematic-review]] reviewed 55 studies: ..." (rest unchanged). |
| X0047 | ledger/claims/group-polarization-in-deliberation.md:26 | "One paper with no source note bridges the two sides: Strandberg, Himmelroos and Gronlund (2017, ...). ... If confirmed in a note, it is outside support for the claim and names its boundary." | stale-no-note | "One paper bridges the two sides: [[strandberg-2017-like-minded-deliberation-norms]]. Like-minded groups polarized under free discussion and did not under deliberative norms. It shares an author with [[gronlund-2015-enclave-deliberation]] and counts with it as one group; it is independent of [[schkade-2010-deliberation-extremism]]. It supports the claim for free discussion and names its boundary." |
| X0048 | ledger/claims/rational-herding-and-fragile-cascades.md:28 | "Drehmann, Oechssler and Roider (2005, doi ..., abstract opened at ..., no note yet) ran more than 6,400 subjects ..." | stale-no-note | "[[drehmann-2005-herding-contrarian-internet]] ran more than 6,400 subjects and found that a flexible market price prevented herding." Line 30 already links the note; merge the two. |
| X0050 | ledger/claims/weak-ties-carry-novel-opportunities.md:30 | "One relevant study has no source note. Park, Blumenstock and Macy (2018, Science) found ..." | stale-no-note | "[[park-2018-long-range-ties]] found long-range ties nearly as strong as close ones in 11 large networks." Line 31 already links the note; merge. |
| X0049 | ledger/claims/troll-farms-shift-opinion.md:111 | Dutta | stale-no-note (handled in dutta-twins) | none here |

### S-B. Extra lines the tool did not list (ledger)

**ledger/claims/loss-aversion.md, lines 23 and 25, and the grade. Verdict: contradicted. Most serious item in this file.**
Current, line 25: "The same lab published a 2025 re-meta-analysis whose title says loss aversion is not robust (listed in the Kahneman note, doi 10.1016/j.joep.2025.102801). Its abstract could not be opened on Crossref, OpenAlex or Semantic Scholar, so its numbers are not weighed here. That is a gap in this grade."
Evidence: the abstract is open at https://ideas.repec.org/a/eee/joepsy/v107y2025ics0167487025000133.html (opened today): a re-analysis of the Brown dataset, 84 papers, 163 estimates, n = 149,218; strong loss aversion where losses are smaller than gains or items are ordered by size; where gains and losses were equal in size and unordered the coefficient is about 1.07 and not significantly above 1.0. The same facts are recorded in [[walasek-2024-loss-aversion-meta]], Replication and critique. The card map/5-judgment-uncertainty/heuristics-prospect/loss-aversion-model.md was downgraded to **contested** on 2026-12-13 for this reason and asked the ledger to re-check. The claim is still **solid**. Card and claim disagree; under the protocol the lower grade stands.
Replace with: "The same lab published a 2025 re-meta-analysis of the Brown dataset (Yechiam and Zeif, doi 10.1016/j.joep.2025.102801; abstract recorded in [[walasek-2024-loss-aversion-meta]]; no note of its own): 84 papers, 163 estimates, n = 149,218. Strong loss aversion appeared where losses were smaller than gains or items were ordered by size. With symmetric, unordered items the coefficient was about 1.07 and not significantly above 1. The analysis is one lab's; the data come from many labs."
Line 23: "(Walasek and colleagues 2024, no note yet)" becomes "([[walasek-2024-loss-aversion-meta]])"; add the slug to the frontmatter. "Bleichrodt and L'Haridon 2023, no note yet" holds.
Grade: recommend `solid` to `contested`, with a `grade_history` entry and a row in `ledger/changelog.md`. The claim's own test on line 34 asks for pooled estimates that vanish once ordering effects are removed, "across labs and not only in the Yechiam lab"; the pooled data are multi-lab, the analyst is not. That is an argument for holding at solid, and it should be written down if the grade is kept; as it stands the claim says the paper is unread, which is false.

**ledger/claims/investor-sentiment-predicts-returns.md:33. Verdict: stale-no-note.**
Current: "Not in the library: Leong and colleagues, Economic Inquiry, online 2025, a replication of the 2006 study."
Replace with: "[[leong-2025-sentiment-replication]] is a replication of the 2006 study by a different team." Add to `supporting`. The claim is contested; an independent replication of the main supporting study now exists, so the "what would change the grade" test should be re-read against it. The replication also reports that the measures can weaken or reverse over the years, which cuts the other way.

**ledger/claims/mass-social-media-induced-illness.md:45. Verdict: stale-no-note (half).**
Current: "Needed in the library: a note for the Hannover reply to Conelea (10.1093/brain/awac029) and for the 2025 follow-up by Hartung and colleagues (10.1002/mdc3.70384)."
Replace with: "Needed in the library: a note for the Hannover reply to Conelea (10.1093/brain/awac029). The 2025 follow-up now has one: [[hartung-2025-msmi-tic-followup]]."

**Downstream claim lines named in L-B, collected:** crowd-wisdom-needs-independence (add simoiu-2019, becker-2021); emotional-contagion-through-feeds (add kross-2019); retail-attention-herds-predict-poor-returns line 24 (add ardia-2025); limits-to-arbitrage-let-mispricing-persist line 41 (add hou-2020); preference-falsification-and-sudden-cascades line 21 (add pfaff-2003); social-influence-makes-hits-unpredictable line 35 (add lederrey-2018); conformity-under-ambiguity-and-unanimity line 24 (add abrams-1990); automatic-obedience line 27 (add hollander-2017); institutional-herding-is-modest (link frey-2014); algorithms-drive-polarization line 85 (link freiling-2025). None of these changes a grade on its face; each needs the skeptic recheck and the librarian countersign.

---

## Owner: theorist (`map/`, `frontier/`)

No section 1 or section 2 statement sits in `map/` or `mind/`. The frontier Dutta lines (X0012, X0037, X0038) are `stale-no-note (handled in dutta-twins)`. The theorist's work here is the downstream lines from L-B:

| file:line | current words | change |
|---|---|---|
| map/6-markets/herding/retail-herding.md:55; map/6-markets/sentiment/noise-traders.md:59 | "[[boehmer-2021-tracking-retail]]: stocks with net retail buying beat stocks with net selling by about 10 basis points over the next week. ..." | add the ardia-2025 sentence given under X0230 |
| map/7-media-digital-crowds/attention-ranking/engagement-ranking.md:69 | "... more content from untrustworthy sources ([[guess-2023-feed-algorithms]])." | add the bagchi-2024 caveat given under X0124 |
| frontier/hypothesis-hostile-content-dose.md:185, :218 | same comparison | same caveat |
| map/4-collective-dynamics/networks/small-world-networks.md:77 | "... no field data here test it." | too-wide; narrow or cite eckles-2024 and lee-2025 |
| map/4-collective-dynamics/diffusion/diffusion-of-innovations.md:47; simple-versus-complex-contagion.md:42 | "spread further and faster in clustered networks" | add the wan-2025 limit |
| map/2-social-influence/group-decisions/group-polarization.md | sources lack hobolt-2023 and strandberg-2017 | add both; state the free-discussion boundary |
| map/8-movements-physical-crowds/crowd-physics/crowd-density-and-flow.md:46 | "This is one event." | two events with ma-2013 |
| map/5-judgment-uncertainty/vigilance-wisdom/wisdom-of-crowds.md:60 | becker-2017 gain | add the becker-2021 limit for yes/no votes |
| map/2-social-influence/norms/preference-falsification.md:47; map/4-collective-dynamics/thresholds-tipping/critical-mass.md:77 | Lohmann as the rival | add pfaff-2003 as a second rival |
| map/7-media-digital-crowds/misinformation/conspiracy-belief.md:50 | costello-2024 | add ballot-2026 |
| map/3-emotion-identity/collective-emotion/collective-fear.md:37 | drury-2018 | optional: dezecache-2021 |
| map/6-markets/mania-anatomy/narrative-economics.md:59 | "A reanalysis recorded in that note found ..." | link juul-2021 |

## Owner: analyst (`cases/`, `applications/`)

Only X0002 (cases/digital/ira-troll-farm-2016.md:186): `stale-no-note (handled in dutta-twins)`. No section 2 item changes a case: the market cases cite sornette-2003 only inside `(searched: ...)` lists, and the Leipzig case already cites pfaff-2003.

---

## Incidental: runs of 7 or more words shared with an abstract (W45), in notes opened for this triage

Found while checking my own replacement sentences against the abstracts re-opened today. Not part of the absence brief; listed so the copied-run sweep can confirm it has them. All are in note bodies. Owner: librarian.

| file:line | shared run, first words only |
|---|---|
| library/frontier-2020s/wan-2025-reach-reinforcement.md:36 | starts "by a 5% margin in only ..." (9 words) |
| library/frontier-2020s/leong-2025-sentiment-replication.md:36 | starts "the predictive strength of sentiment ..." (9 words) |
| library/bench/baker-2007-investor-sentiment-stock-market.md:47 | starts "strength of sentiment indicators can ..." (9 words; Leong abstract) |
| library/bench/sibley-2016-information-content-sentiment.md:47 | same run |
| library/bench/lederrey-2018-when-sheep-shop.md:31 | starts "a high first rating on ..." (14 words) |
| library/bench/lederrey-2018-when-sheep-shop.md:34 | starts "on average half a standard ..." (7 words) |
| library/bench/kross-2019-counting-emotion-words.md:26 | starts "data from 4 experience ..." (7 words) |
| library/bench/pfaff-2003-exit-voice-dynamics.md:35 | starts "data set on migration and ..." (14 words) |
| library/bench/wagenmakers-2016-facial-feedback-rrr.md:26, :29 | three runs, starting "the difference in funniness ..." (11 words), "difference of 0.82 units ..." (8 words) and "0.03 units with a ..." (7 words) |

The replacement sentences in this file were checked the same way against the 38 abstracts re-opened today and share no run of 7 words with them.

## Not checked

- No full text was re-opened. Numbers marked "per the note" (hobolt 724 and 86; the mercier per-question result; the caffier writer groups; the epstein shortfall; the Bagchi eLetter publication) rest on verified notes, not on a page opened today.
- efferson-2019: OpenAlex serves no abstract; the note was read and nothing was re-fetched.
- The Dutta lines were not worked.
- The 63 other 2c pairs were judged from note X's "Replication and critique" and note Y's thesis only.
- Appendix A is a machine list. Each line was not opened.

## Appendix A. Studies named by DOI with no wikilink to their existing note (146 lines)

Format: `file:line | DOI -> note slug`.

```
cases/digital/ira-troll-farm-2016.md:186 | 10.1145/3449164 -> dutta-2021-ira-contact-behavior
frontier/frontier-generative-ai-and-synthetic-crowds.md:362 | 10.1145/3449164 -> dutta-2021-ira-contact-behavior
frontier/review.md:742 | 10.1145/3449164 -> dutta-2021-ira-contact-behavior
frontier/review.md:895 | 10.1145/3449164 -> dutta-2021-ira-contact-behavior
ledger/claims/anomaly-returns-persist-where-arbitrage-is-costly.md:42 | 10.1093/rfs/hhy131 -> hou-2020-replicating-anomalies
ledger/claims/anonymity-makes-crowds-antisocial.md:32 | 10.1177/15248380261476605 -> chu-2026-anonymity-cyber-aggression
ledger/claims/automatic-obedience.md:33 | 10.1371/journal.pone.0093927 -> haslam-2014-meta-milgram
ledger/claims/collective-effervescence-bonds-ritual-crowds.md:29 | 10.1162/opmi_a_00067 -> atwood-2022-expectancy-synchrony
ledger/claims/echo-chambers-enclose-most-users.md:44 | 10.12840/issn.2255-4165.028 -> terren-2021-echo-chambers-systematic-review
ledger/claims/investor-sentiment-predicts-returns.md:33 | 10.1111/ecin.13290 -> leong-2025-sentiment-replication
ledger/claims/mass-social-media-induced-illness.md:45 | 10.1002/mdc3.70384 -> hartung-2025-msmi-tic-followup
ledger/claims/troll-farms-shift-opinion.md:111 | 10.1145/3449164 -> dutta-2021-ira-contact-behavior
library/bench/anderson-1997-cascades-laboratory.md:34 | 10.1257/000282805775014317 -> drehmann-2005-herding-contrarian-internet
library/bench/baker-2007-investor-sentiment-stock-market.md:47 | 10.1111/ecin.13290 -> leong-2025-sentiment-replication
library/bench/banerjee-1992-herd-behavior.md:34 | 10.1257/000282805775014317 -> drehmann-2005-herding-contrarian-internet
library/bench/dejong-2009-dual-listed-arbitrage.md:48 | 10.1016/s0304-405x(99)00020-3 -> froot-1999-location-of-trade
library/bench/goldenberg-2020-digital-emotion-contagion.md:36 | 10.1073/pnas.1320040111 -> kramer-2014-facebook-emotional-contagion
library/bench/goldenberg-2020-digital-emotion-contagion.md:36 | 10.1073/pnas.1412469111 -> verma-2014-expression-of-concern-kramer
library/bench/goldgar-2007-tulipmania.md:36 | 10.1086/261615 -> garber-1989-tulipmania
library/bench/goldgar-2007-tulipmania.md:36 | 10.7551/mitpress/2958.001.0001 -> garber-2000-famous-first-bubbles
library/bench/gronlund-2015-enclave-deliberation.md:55 | 10.1177/0192512117692136 -> strandberg-2017-like-minded-deliberation-norms
library/bench/hatfield-1994-emotional-contagion.md:36 | 10.1038/s41562-022-01458-9 -> coles-2022-many-smiles
library/bench/hatfield-1994-emotional-contagion.md:37 | 10.1177/1088868312472607 -> hess-2013-emotional-mimicry-social-regulation
library/bench/janis-1982-groupthink.md:36 | 10.1002/bdm.3960030402 -> park-1990-groupthink-review
library/bench/janis-1982-groupthink.md:37 | 10.1037/0022-3514.63.3.403 -> tetlock-1992-groupthink-test
library/bench/janis-1982-groupthink.md:38 | 10.1006/obhd.1998.2756 -> turner-1998-groupthink-25-years
library/bench/janis-1982-groupthink.md:38 | 10.1006/obhd.1998.2758 -> esser-1998-groupthink-review
library/bench/kirilenko-2017-flash-crash.md:43 | 10.1287/mnsc.2018.3040 -> menkveld-2019-flash-crash-fragmented
library/bench/kramer-2014-facebook-emotional-contagion.md:40 | 10.1073/pnas.1412469111 -> verma-2014-expression-of-concern-kramer
library/bench/kramer-2014-facebook-emotional-contagion.md:42 | 10.1080/1369118x.2015.1093525 -> panger-2015-reassessing-facebook-experiment
library/bench/lakonishok-1992-institutional-trading.md:48 | 10.1016/j.intfin.2014.05.006 -> frey-2014-measuring-fund-herding
library/bench/letexier-2019-debunking-spe.md:40 | 10.1037/amp0000443 -> haslam-2019-rethinking-cruelty
library/bench/letexier-2019-debunking-spe.md:41 | 10.1037/amp0000593 -> zimbardo-2020-dehumanizing-environments
library/bench/mawson-2005-mass-panic.md:37 | 10.1073/pnas.0911303107 -> frey-2010-titanic-lusitania
library/bench/mercier-2020-not-born-yesterday.md:37 | 10.1038/s41562-024-02086-1 -> pfander-2025-news-judgements-meta
library/bench/minsky-1986-stabilizing-unstable-economy.md:36 | 10.1257/aer.102.2.1029 -> schularick-2012-credit-booms-gone-bust
library/bench/minsky-1986-stabilizing-unstable-economy.md:37 | 10.1111/jofi.13105 -> greenwood-2022-predictable-financial-crises
library/bench/mogan-2017-synchrony-meta.md:41 | 10.1162/opmi_a_00067 -> atwood-2022-expectancy-synchrony
library/bench/navajas-2018-debates.md:40 | 10.1016/j.cognition.2021.104912 -> mercier-2022-discussion-crowds-wiser
library/bench/noelle-neumann-1984-spiral-of-silence.md:35 | 10.1177/0093650217745429 -> matthes-2018-spiral-silence-meta
library/bench/noelle-neumann-1984-spiral-of-silence.md:36 | 10.1086/297808 -> glynn-1997-spiral-silence-meta
library/bench/noelle-neumann-1984-spiral-of-silence.md:37 | 10.1093/ijpor/12.1.3 -> scheufele-2000-spiral-of-silence-review
library/bench/perrin-1981-asch-child-of-time.md:35 | 10.2224/sbp.1990.18.1.7 -> lalancette-1990-asch-fails-again
library/bench/quarantelli-1954-panic.md:34 | 10.1073/pnas.1207156109 -> elinder-2012-maritime-disasters
library/bench/reicher-2012-working-toward-experimenter.md:41 | 10.1371/journal.pone.0093927 -> haslam-2014-meta-milgram
library/bench/rennung-2016-synchrony-prosociality-meta.md:42 | 10.1162/opmi_a_00067 -> atwood-2022-expectancy-synchrony
library/bench/scharfstein-1990-herd-behavior-investment.md:38 | 10.2307/3867650 -> bikhchandani-2000-herd-behavior-financial-markets
library/bench/schelling-1971-dynamic-models-segregation.md:36 | 10.1086/507856 -> bruch-2006-neighborhood-choice
library/bench/schkade-2010-deliberation-extremism.md:42 | 10.1177/0192512117692136 -> strandberg-2017-like-minded-deliberation-norms
library/bench/sibley-2016-information-content-sentiment.md:47 | 10.1111/ecin.13290 -> leong-2025-sentiment-replication
library/bench/sornette-2003-stock-markets-crash.md:37 | 10.1016/j.irfa.2013.05.005 -> bree-2013-lppl-testing
library/bench/watts-2007-influentials.md:41 | 10.1257/aer.20200295 -> beaman-2021-network-targeting
library/bench/weizsacker-2010-follow-others.md:34 | 10.1257/aer.103.6.2633 -> ziegelmeyer-2013-weizsacker-comment
library/core-50/asch-1956-minority-of-one.md:38 | 10.1371/journal.pone.0294325 -> franzen-2023-asch-replication
library/core-50/asch-1956-minority-of-one.md:39 | 10.1111/j.2044-8309.1981.tb00533.x -> perrin-1981-asch-child-of-time
library/core-50/asch-1956-minority-of-one.md:40 | 10.1002/ejsp.2420200104 -> friend-1990-asch-misinterpretation
library/core-50/bail-2021-social-media-prism.md:26 | 10.1073/pnas.1804840115 -> bail-2018-opposing-views-polarization
library/core-50/baker-2006-investor-sentiment.md:36 | 10.1016/j.jbankfin.2015.10.001 -> sibley-2016-information-content-sentiment
library/core-50/baker-2006-investor-sentiment.md:36 | 10.1093/rfs/hhu080 -> huang-2015-sentiment-aligned
library/core-50/barber-2022-attention-induced-trading.md:36 | 10.1111/jofi.13128 -> welch-2022-robinhood-crowd
library/core-50/bikhchandani-1992-informational-cascades.md:36 | 10.1257/0002828041464461 -> celen-2004-cascades-vs-herds
library/core-50/bikhchandani-1992-informational-cascades.md:36 | 10.1257/aer.100.5.2340 -> weizsacker-2010-follow-others
library/core-50/bond-1996-culture-conformity.md:40 | 10.1111/j.2044-8309.1981.tb00533.x -> perrin-1981-asch-child-of-time
library/core-50/bond-1996-culture-conformity.md:41 | 10.1371/journal.pone.0294325 -> franzen-2023-asch-replication
library/core-50/bond-1996-culture-conformity.md:42 | 10.5334/irsp.874 -> capuano-2024-conformity-systematic-review
library/core-50/bond-1996-culture-conformity.md:43 | 10.1177/1368430205056464 -> bond-2005-group-size-conformity
library/core-50/brady-2017-moral-contagion.md:35 | 10.1038/s41562-021-01133-5 -> burton-2021-reconsidering-moral-contagion
library/core-50/brady-2017-moral-contagion.md:36 | 10.1093/pnasnexus/pgaf327 -> brady-2025-moral-contagion-replication
library/core-50/centola-2018-how-behavior-spreads.md:26 | 10.1086/521848 -> centola-2007-complex-contagions
library/core-50/centola-2018-how-behavior-spreads.md:26 | 10.1126/science.1185231 -> centola-2010-online-network-experiment
library/core-50/centola-2018-how-behavior-spreads.md:35 | 10.1038/ncomms14753 -> aral-2017-exercise-contagion
library/core-50/centola-2018-how-behavior-spreads.md:35 | 10.1038/s41562-024-01865-0 -> eckles-2024-long-ties
library/core-50/centola-2018-how-behavior-spreads.md:35 | 10.1073/pnas.1116502109 -> ugander-2012-structural-diversity
library/core-50/cialdini-2021-influence.md:38 | 10.1037/pspa0000261 -> genschow-2021-door-in-the-face-replication
library/core-50/cialdini-2021-influence.md:39 | 10.1016/j.jretai.2022.06.003 -> barton-2022-scarcity-meta
library/core-50/cialdini-2021-influence.md:41 | 10.1371/journal.pone.0104086 -> bohner-2014-towel-reuse-revisited
library/core-50/costello-2024-ai-conspiracy-dialogues.md:80 | 10.1093/pnasnexus/pgaf325 -> boissin-2025-ai-perceived-human
library/core-50/freud-1921-group-psychology.md:32 | 10.1002/ejsp.2420140102 -> reicher-1984-st-pauls
library/core-50/freud-1921-group-psychology.md:32 | 10.1207/s15327957pspr0503_1 -> hogg-2001-social-identity-leadership
library/core-50/gonzalez-bailon-2023-ideological-segregation.md:51 | 10.1073/pnas.2522924122 -> freiling-2025-industry-control-reply
library/core-50/gonzalez-bailon-2023-ideological-segregation.md:51 | 10.1126/science.adt2983 -> thorp-2024-context-matters
library/core-50/granovetter-1978-threshold.md:37 | 10.1086/521848 -> centola-2007-complex-contagions
library/core-50/guess-2023-feed-algorithms.md:35 | 10.1073/pnas.2522924122 -> freiling-2025-industry-control-reply
library/core-50/guess-2023-feed-algorithms.md:35 | 10.1126/science.adt2983 -> thorp-2024-context-matters
library/core-50/guess-2023-reshares.md:47 | 10.1073/pnas.2522924122 -> freiling-2025-industry-control-reply
library/core-50/guess-2023-reshares.md:47 | 10.1126/science.adt2983 -> thorp-2024-context-matters
library/core-50/haidt-2024-anxious-generation.md:41 | 10.1038/d41586-024-00902-2 -> odgers-2024-great-rewiring
library/core-50/haslam-2012-contesting-conformity.md:37 | 10.1111/josi.12072 -> haslam-2014-nothing-by-mere-authority
library/core-50/haslam-2012-contesting-conformity.md:38 | 10.1177/0190272519861952 -> perry-2019-credibility-incredulity
library/core-50/haslam-2012-contesting-conformity.md:39 | 10.1037/amp0000401 -> letexier-2019-debunking-spe
library/core-50/haslam-2012-contesting-conformity.md:40 | 10.1037/a0010932 -> burger-2009-replicating-milgram
library/core-50/haslam-2020-leadership.md:33 | 10.1177/2041386620962569 -> steffens-2021-leader-prototypicality
library/core-50/haslam-2020-leadership.md:36 | 10.1080/15534510.2017.1316771 -> barreto-2017-prototypical-leaders
library/core-50/hoffer-1951-true-believer.md:32 | 10.1086/226464 -> mccarthy-1977-resource-mobilization
library/core-50/kahneman-1979-prospect-theory.md:36 | 10.1002/jcpy.1047 -> gal-2018-loss-of-loss-aversion
library/core-50/kahneman-1979-prospect-theory.md:36 | 10.1038/s41562-020-0886-x -> ruggeri-2020-prospect-theory-replication
library/core-50/kahneman-1979-prospect-theory.md:36 | 10.1257/jel.20221698 -> brown-2024-loss-aversion-meta-analysis
library/core-50/kuran-1995-private-truths.md:37 | 10.1017/s0007123419000735 -> shen-2021-self-censorship
library/core-50/kuran-1995-private-truths.md:37 | 10.1177/0010414015626450 -> jiang-2016-lying-or-believing
library/core-50/lebon-1895-crowd.md:32 | 10.1002/ejsp.2420140102 -> reicher-1984-st-pauls
library/core-50/lebon-1895-crowd.md:32 | 10.4324/9781315133270 -> mcphail-1991-madding-crowd
library/core-50/lorenz-2011-social-influence-wisdom.md:36 | 10.1073/pnas.1109947108 -> farrell-2011-social-influence-letter
library/core-50/lorenz-2011-social-influence-wisdom.md:36 | 10.1073/pnas.1615978114 -> becker-2017-network-dynamics-wisdom
library/core-50/mackay-1841-delusions.md:32 | 10.1086/261615 -> garber-1989-tulipmania
library/core-50/mackay-1841-delusions.md:32 | 10.7208/chicago/9780226301303.001.0001 -> goldgar-2007-tulipmania
library/core-50/milgram-1974-obedience.md:26 | 10.1037/h0040525 -> milgram-1963-behavioral-study
library/core-50/milgram-1974-obedience.md:29 | 10.1037/h0040525 -> milgram-1963-behavioral-study
library/core-50/milgram-1974-obedience.md:35 | 10.1037/a0010932 -> burger-2009-replicating-milgram
library/core-50/milgram-1974-obedience.md:35 | 10.1177/1948550617693060 -> dolinski-2017-electric-shock-2015
library/core-50/milgram-1974-obedience.md:36 | 10.1111/josi.12072 -> haslam-2014-nothing-by-mere-authority
library/core-50/milgram-1974-obedience.md:37 | 10.1177/0190272519861952 -> perry-2019-credibility-incredulity
library/core-50/moscovici-1980-conversion.md:36 | 10.1037/0033-2909.115.3.323 -> wood-1994-minority-influence-meta-analysis
library/core-50/nyhan-2023-like-minded-sources.md:48 | 10.1073/pnas.2522924122 -> freiling-2025-industry-control-reply
library/core-50/nyhan-2023-like-minded-sources.md:48 | 10.1126/science.adt2983 -> thorp-2024-context-matters
library/core-50/reicher-1984-st-pauls.md:42 | 10.1002/ejsp.2376 -> stott-2018-normative-dimensions-riot
library/core-50/reicher-1984-st-pauls.md:42 | 10.1093/bjc/azw036 -> stott-2017-tottenham-hackney-riots
library/core-50/reicher-2011-mad-mobs.md:35 | 10.1093/bjc/azw036 -> stott-2017-tottenham-hackney-riots
library/core-50/reicher-2011-mad-mobs.md:36 | 10.1002/ejsp.2376 -> stott-2018-normative-dimensions-riot
library/core-50/rogers-2003-diffusion-innovations.md:36 | 10.1111/j.0887-378x.2004.00325.x -> greenhalgh-2004-diffusion-service-organizations
library/core-50/salganik-2006-music-lab.md:36 | 10.1086/702899 -> van-de-rijt-2019-self-correcting
library/core-50/salganik-2006-music-lab.md:36 | 10.1126/sciadv.aax0754 -> macy-2019-opinion-cascades
library/core-50/salganik-2006-music-lab.md:36 | 10.1177/019027250807100404 -> salganik-2008-leading-herd-astray
library/core-50/schelling-1978-micromotives.md:37 | 10.1086/507856 -> bruch-2006-neighborhood-choice
library/core-50/shiller-2019-narrative-economics.md:36 | 10.1111/joes.12576 -> roos-2024-narratives-economics
library/core-50/soros-1987-alchemy-finance.md:35 | 10.1080/1350178x.2013.859412 -> notturno-2013-soros-popper
library/core-50/sunstein-2009-going-to-extremes.md:36 | 10.1037/0022-3514.50.6.1141 -> isenberg-1986-group-polarization-meta
library/core-50/sunstein-2009-going-to-extremes.md:36 | 10.1073/pnas.1804840115 -> bail-2018-opposing-views-polarization
library/core-50/surowiecki-2004-wisdom-of-crowds.md:37 | 10.1073/pnas.1615978114 -> becker-2017-network-dynamics-wisdom
library/core-50/tajfel-1979-intergroup-conflict.md:35 | 10.1002/1099-0992(200011/12)30:6<745::aid-ejsp24>3.0.co;2-o -> brown-2000-social-identity-theory
library/core-50/tajfel-1979-intergroup-conflict.md:35 | 10.1037/a0037737 -> balliet-2014-ingroup-favoritism-meta
library/core-50/tetlock-2015-superforecasting.md:35 | 10.1177/0956797614524255 -> mellers-2014-forecasting-tournament
library/core-50/tetlock-2015-superforecasting.md:35 | 10.1177/1745691615577794 -> mellers-2015-superforecasters
library/core-50/vosoughi-2018-true-false-news.md:55 | 10.1073/pnas.2100786118 -> juul-2021-cascade-size-matching
library/core-50/watts-2002-global-cascades.md:36 | 10.1086/518527 -> watts-2007-influentials
library/frontier-2020s/brown-2024-loss-aversion-meta-analysis.md:41 | 10.1016/j.joep.2024.102740 -> walasek-2024-loss-aversion-meta
library/frontier-2020s/ferguson-2025-social-media-experiments.md:34 | 10.1037/ppm0000574 -> thrul-2025-reanalysis-abstinence-length
library/frontier-2020s/ferguson-2025-social-media-experiments.md:34 | 10.1038/s41598-025-90984-3 -> lemahieu-2025-social-media-abstinence
library/frontier-2020s/hackenburg-2024-llm-microtargeting.md:45 | 10.1093/pnasnexus/pgae035 -> simchon-2024-ai-political-microtargeting
library/frontier-2020s/maier-2022-nudging-publication-bias.md:26 | 10.1073/pnas.2107346118 -> mertens-2021-effectiveness-of-nudging
library/frontier-2020s/maier-2022-nudging-publication-bias.md:37 | 10.3982/ecta18709 -> dellavigna-2022-rcts-to-scale
library/frontier-2020s/mueller-vahl-2022-social-media-illness.md:53 | 10.1002/mdc3.70384 -> hartung-2025-msmi-tic-followup
library/frontier-2020s/mueller-vahl-2022-social-media-illness.md:53 | 10.1093/brain/awac028 -> conelea-2022-call-for-caution
library/frontier-2020s/mueller-vahl-2022-social-media-illness.md:53 | 10.1111/ene.15611 -> martino-2022-functional-tic-registry
library/frontier-2020s/piccardi-2025-feed-reranking.md:38 | 10.1038/s41586-026-10098-2 -> gauthier-2026-x-feed-algorithm
library/frontier-2020s/rathje-2021-outgroup-animosity.md:51 | 10.1073/pnas.2512765122 -> marks-2025-ingroup-solidarity-crises
library/frontier-2020s/ross-arguedas-2022-echo-chambers-review.md:43 | 10.12840/issn.2255-4165.028 -> terren-2021-echo-chambers-systematic-review
```

The Dutta lines in this list are handled in `work/dutta-twins.md`.
