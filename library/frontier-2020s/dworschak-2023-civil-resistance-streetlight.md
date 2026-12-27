---
id: dworschak-2023-civil-resistance-streetlight
type: source-note
title: "Civil Resistance in the Streetlight: Replicating and Assessing Evidence on Nonviolent Effectiveness"
authors: ["Dworschak, Christoph"]
year: 2023
venue: "Comparative Politics, 55(4), 639-651"
doi_or_url: 10.5129/001041523x16745900727169
verified: true
verified_via: https://api.crossref.org/works/10.5129/001041523x16745900727169
verified_on: 2026-12-27
unverified_reason:
access: open
tier: frontier
evidence_type: replication
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3: {date: 2026-12-27, checked: "Opened today by the skeptic: the Crossref record (title, one author, Comparative Politics 55(4), 639-651, issued 2023-07-01, relation empty, no update-to, 11 references) and the OpenAlex record W4319869227 (abstract, not retracted, 19 citing works, all 19 titles read: no comment, correction, erratum or retraction; both SSRN records of the 2026 reply are among them). OpenAlex and Crossref title searches: no reply or comment addressed to this article. Full text: the accepted manuscript downloaded afresh from White Rose Research Online (eprint 196441, 34 PDF pages, dated 5 January 2023) and read whole, main text and appendix A.1 to A.5; Table 1 also rendered and read by eye. Every sentence of Thesis, Method and Key findings compared with it: 323 campaigns 1900 to 2006, 134 in Models 7 and 8, the three-star marks on Models 2, 3 and 8 against 0.52 (0.43), 0.43 (0.43), 0.43 (0.68), the joint-test footnote, Model 7 at 0.96 (0.53), counts 61, 23, 21, 29 (Table A.2), 28 dropped failures, 50 imputations, pool of 1,400, 10,000 draws, bootstrap 93.28%, 15.96%, 27.85%, Table A.3 1.620 and 1.339, up to 17 and up to 7 added failures, Table A.4 0.336 (0.090) and 0.258 (0.103), robustness values 14.5% and 4.6%, the instrument point (A.2), the Lehoucq count of 13, 11 and 3 (p. 7), the conclusion and its hedges (pp. 11-13), the acknowledgements: all match. No registration is mentioned in the manuscript (text search). The journal page was not opened; nothing rests on it. evidence_type: a same-data reproduction with stress tests of a named study; replication stands on the precedent of cohen-cole-2008, and it is not a new-sample replication. Independence: single author, on no held note on the question (authors fields of the 14 older notes and the 2 new ones read); group left empty as for the other outside critics, with the same-dataset caveat in the text. Absence and list lines checked by grep. wording_check: 0 prose hits, 0 quote hits, own source and cross. Four fixes in place, none of substance: a second locator (p. 8) for the 134-campaign sample; the bootstrap bullet now names Model 7; the line that said critical-mass cites the note of the book corrected (it does not; political-opportunity does); the-3-5-percent-rule added to the files that name the study.", verdict: minor}
---
## Thesis
The best-known statistical case that nonviolent campaigns win more often than violent ones is weaker than its reputation. Dworschak re-runs the main regressions of the 2011 book ([[chenoweth-2011-why-civil-resistance-works]]) and gets the same coefficients. He then shows that the nonviolent lead in those regressions is not statistically firm. He does not conclude that nonviolence fails or that violence does better.

## Method
A research note by one author, outside the team that built the data. Record read at Crossref and OpenAlex. Full text read in the author's accepted manuscript, dated 5 January 2023, held by White Rose Research Online (https://eprints.whiterose.ac.uk/id/eprint/196441/, 34 PDF pages with the online appendix). The manuscript is the version before copy-editing. Page numbers below are manuscript pages, not the journal's pages 639 to 651. The journal's own page was not opened.

Three steps.

1. Reproduction. He re-runs all eight models of the book's Table 3.1 from the authors' own data and code, retrieved from the first author's website (p. 4). The data are NAVCO 1.1: 323 campaigns from 1900 to 2006, one row per campaign, outcome success or failure, main predictor a yes-or-no marker for a mainly nonviolent campaign (pp. 3-4). Models 7 and 8 use 134 campaigns because of missing covariates (Table 1, p. 5; list-wise deletion, p. 8).
2. Argument about missing cases. Failed campaigns are more likely to be recorded when they were violent and bloody. Successful ones get recorded whatever their method. So failed nonviolent campaigns are the cases most likely to be absent from the data (pp. 6-8). He calls this the streetlight effect.
3. Stress tests. He adds simulated failed nonviolent campaigns to Model 7 and re-estimates. The added cases are drawn from 28 real failed nonviolent campaigns that the original analysis had dropped for missing covariates. Their gaps are filled by multiple imputation, 50 versions each, a pool of 1,400. Each scenario is drawn 10,000 times (pp. 8-9). The appendix adds a bootstrap of the 134 campaigns (A.4), models without the participation covariate (A.5), and a formal test of sensitivity to an unmeasured confounder (Tables A.4 and A.5).

Scope stated by the author: only the book's multivariate regressions on NAVCO 1.1 are tested. Later NAVCO releases and other datasets are not (appendix A.2). The study is not preregistered as far as the manuscript shows; no registration is mentioned.

## Key findings
All numbers are from the accepted manuscript opened on 2026-12-27.

- The coefficients and standard errors of all eight models reproduce (Table 1, p. 5).
- The significance marks do not all reproduce. In Models 2, 3 and 8 the book prints the nonviolence coefficient with three stars. The book's own files give 0.52 (standard error 0.43), 0.43 (0.43) and 0.43 (0.68), none significant at the 10% level. The book's footnote says the stars refer to a joint test of nonviolence together with logged participants (p. 5). So nonviolence alone is significant in five of eight models and not in three (p. 11).
- Model 8, the fullest specification, shows no significant nonviolence effect to begin with. Model 7 shows 0.96 (standard error 0.53), significant only at the 10% level (Table 1).
- Raw counts in the 134-campaign sample of Models 7 and 8 (Figure 1, p. 7; Table A.2): violent campaigns 61 failures and 23 successes; nonviolent campaigns 21 failures and 29 successes. My arithmetic: 29 of 50 nonviolent campaigns succeeded (58%) against 23 of 84 violent ones (27%). The raw gap is in the data; what fails is its firmness once covariates are held constant.
- Adding one simulated failed nonviolent campaign to Model 7 pushes most simulated p-values above 0.1 (Figures 2 and 3, pp. 9-10).
- A plain bootstrap of the 134 campaigns of Model 7, 10,000 resamples, with no cases added: 93.28% of coefficients are positive, 15.96% reach p < 0.05 and 27.85% reach p < 0.1. Both the 90% and the 95% interval include zero (Figure A.2, appendix A.4).
- Dropping the participation covariate, on the argument that size is partly how nonviolence works, raises the coefficient: 1.620 in Model 7 and 1.339 in Model 8, against 0.963 and 0.433 (Table A.3). These versions stay significant in most simulations with up to 17 and up to 7 added failures (appendix A.5).
- Those larger estimates are not safe from confounding. In linear probability form they are 0.336 (standard error 0.090) and 0.258 (0.103), with robustness values of 14.5% and 4.6% (Tables A.4 and A.5). An unmeasured confounder as strong as the campaign's goal would remove significance in both (appendix A.5). The author lists caveats to this test himself.
- On the book's instrumental-variable check (its Table 3.3): it reproduces, but some instruments, such as the polity score and the capability score, are also covariates in the main models, which he says probably breaks the exclusion restriction (appendix A.2).
- He reports the count from [[lehoucq-2016-does-nonviolence-work]]: 13 South American campaigns missing from the data, 11 of them nonviolent, and only 3 of those 11 successful (p. 7).
- Conclusion (pp. 11-13): the book gives no robust statistical evidence that civil resistance beat violent resistance. At most the results point to no difference. He adds that effects on later democratization are better documented than effects on immediate campaign success.

## Replication and critique
Checked 2026-12-27. Crossref: no `relation`, no `update-to`. OpenAlex: not retracted, 19 citing works. A title screen of those 19 found no comment, correction, erratum or retraction. It found one reply that bears on it, from the book's authors, addressed to a later paper: [[chenoweth-2026-evidence-surprisingly-strong]], which OpenAlex lists among the works citing this article.

What this note tests: [[chenoweth-2011-why-civil-resistance-works]] directly, and with it the earlier article on the same data, [[stephan-2008-why-civil-resistance-works]].

What agrees with it: [[crabtree-2026-peaceful-resistance-evidence]], a 2026 preprint by two other authors, also re-runs the book and also finds the results unstable. That preprint was read as an abstract only. The abstract does not name its data. If it uses the book's files, the two re-analyses are two teams on one dataset, not two datasets. Earlier critiques on coding and missing cases are [[anisin-2020-debunking-nonviolent-myths]] and [[lehoucq-2016-does-nonviolence-work]]; [[onken-2021-criticisms-civil-resistance]] answers Anisin. Dworschak cites all three.

Limits. It is a same-data reproduction plus sensitivity analysis, not a test on a new sample. The added cases are simulated; no real overlooked campaign is identified or coded. The simulations assume that unseen nonviolent failures resemble the seen ones (appendix A.4). The headline test turns on significance thresholds for a coefficient that was only significant at the 10% level before any case was added.

Independence. No author is shared with any held note on this question (Chenoweth, Stephan, Schock, Ulfelder, Belgioioso, Anisin, Onken, Shemia-Goeke, Martin, Lehoucq, Kadivar, Ketchley, Pinckney, Crabtree, Holbein). The data are the original team's NAVCO 1.1, so this is an outside analyst on the same dataset. The `independence_group` is left empty, as for [[anisin-2020-debunking-nonviolent-myths]], because the note counts as a critic of the `navco` group and not as part of it. The acknowledgements thank the book's first author for feedback and support, and also thank Onken and Pinckney; none is a co-author.

## What it changes in the map
A lead for the owners, not a grade ruling.

- [[nonviolent-campaigns-succeed-more-often]]: cuts against the firmness of the gap and against any fixed ratio. The raw gap in the book's own regression sample stands (58% against 27% by my arithmetic from Figure 1). The regression-adjusted gap cannot be told apart from zero in the fullest model, in a plain bootstrap, or after one added failed nonviolent campaign. Models 7 and 8 already hold target capabilities and polity score constant. The claim's "what would change the grade" line asks for re-analyses with missed cases and regime strength included; the owners should decide whether this one meets it. It is peer reviewed. It uses no new data.
- [[the-3-5-percent-rule]]: no test of a threshold. It does show that the book treats participation as a covariate, and that the nonviolence estimate changes a lot depending on whether participation is held constant.
- [[political-opportunity]] cites the book's note. [[critical-mass]] does not; it cites the same team's notes on the threshold and on falling success, with the Anisin and Onken exchange. Any line in either card that leans on a firm nonviolent success ratio should be read against this note.

## Cards that depend on it
None yet (note written 2026-12-27). Files that name the study without a link, by grep on 2026-12-27: the claims [[nonviolent-campaigns-succeed-more-often]] and [[the-3-5-percent-rule]]; `frontier/frontier-movements-and-mobilization.md`; and the notes [[chenoweth-2011-why-civil-resistance-works]], [[stephan-2008-why-civil-resistance-works]], [[lehoucq-2016-does-nonviolence-work]] and [[chenoweth-2023-role-of-violence]].
