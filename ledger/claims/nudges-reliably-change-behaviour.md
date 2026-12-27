---
id: nudges-reliably-change-behaviour
type: claim
claim: "Nudges reliably change behaviour"
grade: contested
supporting: [mertens-2021-effectiveness-of-nudging, jachimowicz-2019-default-effects-meta-analysis, dellavigna-2022-rcts-to-scale, bergquist-2019-social-norms-field-meta, allcott-2011-social-norms-energy]
opposing: [maier-2022-nudging-publication-bias, szaszi-2022-no-large-consistent-nudge-effects, dellavigna-2022-rcts-to-scale, foxcroft-2015-social-norms-alcohol, allcott-2015-site-selection-bias]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
carryback_p8: {date: 2026-12-27, added: [bergquist-2019-social-norms-field-meta, foxcroft-2015-social-norms-alcohol, allcott-2011-social-norms-energy, allcott-2015-site-selection-bias], thin_lines_changed: 2, r5_twins: {date: 2026-12-27, added: [], changed: "Mertens average 0.43 after the publisher correction, not 0.45, and severe-bias value 0.08, not 0.03 (notice opened today, PMC9171817); norm messages placed in the information group with 0.36 before bias adjustment and the Maier result for that group; units 5 for, 5 against, 2 on both sides, 8 in all"}}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 9 cited notes opened, with their Replication and critique sections, and rhodes-2020, bohner-2014 and allcott-2014. 0.45, 0.68, 0.31, 0.08, 0.04 with 0.00 to 0.14, -0.01 to 0.08, 126 trials, 23 million, 1.4 against 8.7, 91 field experiments, 2.0%, 10 and 101 sites match. The line that no method predicts which nudge works where tried by library grep for nudge, megastudy and default, holds. Units: 5 for (Mertens; Jachimowicz; DellaVigna; Bergquist; Allcott); against, the two letters on one dataset, DellaVigna, Foxcroft and Allcott. A small average is well supported, 'reliably' is not; contested stands. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["pointer added to the sibling claim that carries the other norm-message notes, with the size of the second pool as its note gives it (rhodes-2020-changing-norms, Method and Key findings)"], r5_twins_sign: {date: 2026-12-27, checked: "Correction notice opened (NCBI, PMC9171817, 200): 0.45 to 0.43, severe bias 0.03 to 0.08, moderate 0.31 unchanged, social reference 0.36 (0.27 to 0.46), retracted Shu paper removed, coding errors fixed, no conclusion changed. maier-2022 note: information group 0.00 once adjusted, no separate norm figure. All match. Units 5 for, 5 against, 2 on both sides, 8 in all. wording_check offline cross on the whole file and a 7-word run test on the pages opened: 0 prose hits in the new text.", verdict: pass}}
---
## Why this grade
The claim is true in a weak form and false in the form usually sold.

For: [[mertens-2021-effectiveness-of-nudging]] pooled more than 200 studies and reports an average of d = 0.43 (0.45 before the publisher correction of 2022). [[jachimowicz-2019-default-effects-meta-analysis]] pooled 58 default studies and found d = 0.68. Both headline figures are averages from the research literature with no correction for publication bias. The Mertens authors' own sensitivity checks give d = 0.31 if publication bias is moderate and d = 0.08 if it is severe (0.03 as first printed). Their reply to the critics repeats those figures and agrees that the bias is a problem. The correction removed data from a retracted paper and fixed coding errors; the authors say no conclusion changes.

Against: two reanalyses of the Mertens data show the average collapses after correction for publication bias. [[maier-2022-nudging-publication-bias]] gets d = 0.04, with an interval from 0.00 to 0.14; it calls the overall evidence undecided, not proof of zero. [[szaszi-2022-no-large-consistent-nudge-effects]] gets values from -0.01 to 0.08 and stresses very large spread between studies. The two letters use the same dataset, so they are one line of evidence, and bias-correction models rest on assumptions.

The decisive source cuts both ways, so it is listed on both sides. [[dellavigna-2022-rcts-to-scale]] covers all 126 trials run by two US nudge units, 23 million people, with no selective publication. The average effect was 1.4 percentage points, against 8.7 in academic journals. It is clearly above zero and about one sixth of the published figure.

One kind of nudge has tests of its own: telling people what others do. In the Mertens pool these messages average d = 0.36 (95% interval 0.27 to 0.46) after the publisher correction, with no adjustment for publication bias. They belong to its information group. For that whole group the Maier letter finds evidence against an average effect, 0.00 once adjusted, and it gives no separate figure for norm messages ([[maier-2022-nudging-publication-bias]], Key findings). A review of 91 field experiments found a positive average against no treatment; whether it corrected for publication bias was not verified ([[bergquist-2019-social-norms-field-meta]]). A Cochrane review of such messages for student drinkers found effects its authors judged too small to matter ([[foxcroft-2015-social-norms-alcohol]]). Home energy reports cut use by 2.0% on average ([[allcott-2011-social-norms-energy]]), but the first 10 sites substantially overstated what the next 101 achieved ([[allcott-2015-site-selection-bias]]). The two energy papers share one author and one programme, so they count once. The rest of the evidence on norm messages, including a second pool of 110 articles with small average effects, is in [[social-proof-messaging-effects]].

Boundary: defaults hold up better. Maier found the evidence undecided for structure nudges, and Szaszi names defaults as the likely exception. The size of 0.68 is still probably too high.

Why not `solid`: "reliably" fails. Effects vary widely, many may be near zero, and the supporting meta-analyses are not independent of the bias they suffer from. Why not `dead`: complete field data show a real, small average effect. A split claim would grade differently: "light-touch nudges produce small average effects at scale" is close to `solid`; "nudges produce medium effects across domains" is close to `dead`.

## What would change the grade
- Up to `solid` for the weak form: a second complete, unselected set of trials from different units or countries that shows a small positive average, similar to [[dellavigna-2022-rcts-to-scale]]. Megastudies that test many nudges under one preregistered protocol would also count.
- Up for defaults: a bias-corrected or registered-report meta-analysis of default effects that still finds a clear positive effect. Defaults should then get their own claim file.
- Down to `dead` for the claim as stated: further unselected field sets show averages that cannot be told from zero, or large preregistered replications of the best-known nudges fail.
- A method to predict in advance which nudge works in which setting, validated out of sample, would justify the word "reliably". None is in the library (searched: library/ on 2026-12-27 for nudge, megastudy and default).
