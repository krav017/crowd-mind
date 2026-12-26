---
id: social-media-harms-teen-mental-health
type: claim
claim: "Social media harms adolescent mental health at population scale"
grade: contested
supporting: [haidt-2024-anxious-generation, haidt-2026-social-media-harm, braghieri-2022-social-media-mental-health, thrul-2025-reanalysis-abstinence-length, orben-2022-windows-developmental-sensitivity, allcott-2020-welfare-effects-social-media]
opposing: [orben-2019-adolescent-wellbeing-digital-technology, valkenburg-2022-umbrella-review, lemahieu-2025-social-media-abstinence, ferguson-2025-social-media-experiments, odgers-2024-great-rewiring, capraro-2025-consensus-statement]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-26
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
  - {date: 2026-12-26, grade: contested, reason: "re-read after the ferguson-2025 note was rewritten from its abstract, grade kept. The null from pooled experiments is now read in the paper's own abstract; the pooled figure is still second-hand. The abstract names users and no age group, and the paper carries a correction whose text is unread. Neither point moves the grade: it rests on real evidence on both sides, not on a count."}
skeptic_fix_p8:
  date: 2026-12-26
  agent: skeptic
  task: 'phase 8 step 3, item 3: work/fix-librarian-D-handoffs.md, For the skeptic, item 1.'
  opened:
  - 'library/frontier-2020s/ferguson-2025-social-media-experiments.md, read in full as rewritten on 2026-12-26 (verified: true; note status draft, skeptic countersign owed).'
  - 'https://api.openalex.org/works/doi:10.1037/ppm0000541 (200): abstract read, with the correction notice at its head; is_retracted false. It speaks of users, gives no ages, no count of studies and no pooled figure.'
  - 'https://api.crossref.org/works/10.1037/ppm0000586 and https://api.openalex.org/works/doi:10.1037/ppm0000586 (both 200): the correction record, 14(2), p. 328, type erratum, linked to the article; neither serves a text.'
  - 'https://worldhappiness.report/ed/2026/social-media-is-harming-adolescents-at-a-scale-large-enough-to-cause-changes-at-the-population-level/ (200): Exhibit M read; 27 studies, d = 0.088, interval -0.018 to 0.197, and the citation of p. 205 of the paper.'
  - 'https://api.openalex.org/works/doi:10.1037/ppm0000574 (200): Thrul abstract; seven studies excluded, d = -0.175 and d = 0.156, and the call for confirmation, which attaches to the suggested length of about 3 weeks.'
  - 'https://api.openalex.org/works/doi:10.1038/s41598-025-90984-3 (200): LeMahieu abstract; preregistered, ten studies, N = 4,674, no significant effect on any of its three outcomes: the two kinds of affect, positive and negative, and life satisfaction.'
  changes:
  - 'Against, pooled experiments: the clause that the Ferguson abstract could not be opened is replaced by what the abstract says. The pooled figure is attributed to the Haidt and Rausch chapter, with its interval. Three limits added from the note: scope is users, not adolescents; the author''s own doubt about such designs; the correction and its unread erratum.'
  - 'Against, LeMahieu: the three outcomes are named, because they are affect and life satisfaction, not clinical measures.'
  - 'For harm, Thrul: the call for confirmation is moved to where the abstract puts it, the suggested length of about 3 weeks; the post hoc split is cited to the note.'
  - 'Not solid paragraph: the abstracts that give no ages are named; two sentences on the unread erratum and why the grade does not turn on it.'
  lists: 'unchanged. ferguson-2025 stays in opposing: its pooled null bears on the causal claim, with the scope limit stated.'
  grade_effect: 'none; contested stands. Units by the validator function: supporting 6 notes in 5 units, opposing 6 notes in 6 units. No supporting note is a replication, meta-analysis or large preregistered study.'
  twins: 'python3 tools/twins.py --slug ferguson-2025-social-media-experiments, run 2026-12-26: 8 files, all in library/ apart from this claim. No copy in map/, cases/ or frontier/. The library copies were re-read by the librarian on 2026-12-26 (work/fix-librarian-D-handoffs.md).'
  status_change: 'verified to draft; reviewer_agent cleared; needs the librarian countersign.'
  pass_2:
    date: 2026-12-26
    task: 'work/fix-librarian-E-handoffs.md, item S2'
    opened:
    - 'library/frontier-2020s/ferguson-2025-social-media-experiments.md as signed today (skeptic_resign_e_p8, pass), Key findings and Replication and critique.'
    - 'https://api.openalex.org/works/doi:10.1037/ppm0000662 (200): work W4409639536, Rausch and Haidt, Psychology of Popular Media 16(1), 85-89; abstract read. It cites p. 205 for the adolescent conclusion, charges the review with mixing methods, durations and outcomes, and lists inadequate corrections among its flaws without saying which.'
    - 'library/frontier-2020s/allcott-2020-welfare-effects-social-media.md as signed today: the well-being finding is unchanged and the note gives no ages.'
    changes:
    - 'Against, first limit: two opened pages, not one, tie the paper to adolescents; both are by one pair of authors; p. 205 still unopened.'
    - 'Against, erratum limit: three sentences on the commentary, from the note: it calls the corrections inadequate without saying how, and its main charge; marked as not independent of the chapter.'
    lists: 'unchanged. The commentary has no library note and is in neither list; it is a later item inside the ferguson-2025 note.'
    grade_effect: 'none; contested stands. The commentary is a second statement by critics already counted through haidt-2026-social-media-harm; it adds no unit to either side.'
    twins: 'python3 tools/twins.py --slug ferguson-2025-social-media-experiments, run 2026-12-26: 9 files; this claim is the only one outside library/ and PROGRESS.md. The allcott-2020 line here (a well-being gain; no teenage sample in the abstract) was re-read against the extended note and holds.'
    status_change: 'none. Stays draft; reviewer_agent left empty for the librarian countersign.'
---
## Why this grade
Both sides hold real evidence. Neither side has a decisive study on adolescents.

For harm: [[haidt-2024-anxious-generation]] and [[haidt-2026-social-media-harm]] argue from the timing of the decline in youth mental health and from subgroup results for girls and heavy users. Both are advocacy syntheses, not tests. The best causal source is [[braghieri-2022-social-media-mental-health]]: Facebook's staggered arrival at US colleges worsened student mental health. Its subjects were college students in Facebook's first years, not adolescents on current feeds. [[allcott-2020-welfare-effects-social-media]] found a well-being gain from deactivation among US Facebook users; its abstract describes no teenage sample. [[thrul-2025-reanalysis-abstinence-length]] found benefit for breaks of 1 week or longer (d = 0.156) and harm for shorter breaks (d = -0.175); it is a reanalysis of another author's data with a split chosen after the original results were known (note, Replication and critique), and the authors say their suggested length of about 3 weeks needs confirmation. [[orben-2022-windows-developmental-sensitivity]] found age- and sex-specific windows where use predicts lower life satisfaction a year later, and also the reverse path.

Against: [[orben-2019-adolescent-wellbeing-digital-technology]] found technology use explains at most 0.4% of variation in well-being across 355,358 adolescents. [[valkenburg-2022-umbrella-review]] covered 25 reviews; most called the link weak or inconsistent. Pooled experiments are null on average. [[ferguson-2025-social-media-experiments]] reports pooled evidence for a causal effect that is statistically no different from zero, with large differences between studies (note, Key findings; abstract read at OpenAlex on 2026-12-26). The abstract gives no count of studies and no pooled figure. The figure d = 0.088, with an interval from -0.018 to 0.197 that includes zero, is read second-hand from critics of the paper ([[haidt-2026-social-media-harm]], Exhibit M, chapter page re-opened on 2026-12-26). Three limits. The abstract speaks of users and names no age group. Two opened pages tie the paper to adolescents: that chapter's citation of the paper's p. 205, and the abstract of a later commentary on the paper by the same two critics, which cites the same page (Psychology of Popular Media 16(1), 85-89, doi 10.1037/ppm0000662; read in abstract, no library note). Both pages come from one pair of authors, and p. 205 itself was not opened (note, Key findings). The author says every such experiment has a weakness tied to demand characteristics, so it is unclear whether these designs can answer a causal question at all; that doubt applies to the experiments cited for harm as well. A publisher correction changed several sample sizes and effect sizes. Its notice calls the errors minor and says the direction and conclusion stand; the erratum text is unread, and no opened page says whether d = 0.088 is the original or the corrected figure (note, Replication and critique). The commentary's abstract counts inadequate corrections among the paper's flaws and does not say what was left uncorrected. Its main charge is that the review mixes methods, durations and outcomes, so that the pooled result cannot be interpreted. It comes from the same critics as the chapter, so it is not an independent voice (note, Replication and critique). The preregistered [[lemahieu-2025-social-media-abstinence]] pooled 10 studies with 4,674 participants and found no significant effect of abstinence on any of its three outcomes: the two kinds of affect, positive and negative, and life satisfaction. [[odgers-2024-great-rewiring]] argues the time trend does not show cause. The expert panel in [[capraro-2025-consensus-statement]] agreed that mental health declined and that heavy use can harm sleep, but found the evidence too thin for most causal claims.

Not `solid`: no meta-analysis, replication or large preregistered study in the library supports harm, and participant ages in the pooled experiments are not in the abstracts opened (the Ferguson, Thrul and LeMahieu abstracts, each re-opened on 2026-12-26). The Ferguson paper carries a correction whose text is unread. The unread-erratum rule adopted on 2026-12-26 covers supporting sources counted toward solid; this paper is on the opposing side, so the rule does not apply to it. The grade does not turn on the paper in any case: with it set aside, the opposing side still holds five notes. Not `dead`: the correlational average is small but negative, quasi-experimental harm exists, and individual abstinence cannot test a whole peer group leaving. The dispute is about size, subgroups and cause, which is what `contested` means.

## What would change the grade
- Up toward `solid`: a preregistered randomized or school-level trial in adolescents aged 11 to 15 that reduces social media for a whole peer group for at least 3 months and improves clinical measures of depression or anxiety, repeated by a second team. Phone-free-school and age-limit policies now give natural experiments; consistent gains across two or more countries would count.
- Up: an independent replication of the Braghieri design on a platform rollout that reached teenagers.
- Down toward `dead` for the population-scale version: such trials and policy evaluations return precise nulls, and the age windows in [[orben-2022-windows-developmental-sensitivity]] fail to replicate in a second country.
- A narrower claim ("heavy use harms some girls aged 11 to 13") should get its own file. It may earn a different grade from the population-scale claim.
