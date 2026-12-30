# Red-team round 2 fixes, part LIB2 (owner: librarian, 2026-12-30)

15 of 15 units repaired, all in `library/bench/`. All are `status: draft` and wait for the second key.

## Units

| unit | what changed | written from |
|---|---|---|
| `khan-2016-collective-participation-identity` | The project now counts three notes as one source, not two. | Frontmatter of the three notes with `magh-mela-project`; `hopkins-2015-explaining-effervescence` body |
| `kruglanski-2014-significance-quest` (FAIL) | Outside meta-analysis added with its uneven links, the intention-only outcomes and the in-house share of its pool. 2022 restatement linked. Weak-prediction line tied to the pooled result. | OpenAlex abstract 10.1177/15248380231176056, opened; the four correlations and the intention line from the held note |
| `luskin-2002-considered-opinions` (FAIL) | The 2022 pooled test of 21 polls added, with what it does not show for this poll. Design features now sourced. Finding on changed views gives no share. | OpenAlex abstracts of both papers; 2022 article PDF at cambridge.org, pp. 1214 and 1215; `fishkin-2021-america-one-room` |
| `maybin-2017-attention-span-myth` | The 2008 study is described by what its abstract reports. | OpenAlex abstract 10.1145/1357054.1357072 |
| `melnikoff-2018-mythical-number-two` | Four comments named, with the defenders' reply and the rejoinder. Thesis and two findings cut back to the abstract. | PubMed 29571664, 29571662, 29571665, 29937319, 29937320 |
| `nassauer-2019-situational-breakdowns` | Thesis no longer ranks motives below events. | OpenAlex abstract 10.1093/oso/9780190922061.001.0001 |
| `neville-2011-experience-collective-participation` | Sample sizes and coefficients added; the questionnaire link runs only through relatedness, total effects not significant. | Accepted manuscript, pp. 7, 8, 24, 28, 29 (see Access) |
| `parkinson-2009-affecting-others` (FAIL) | Analysis with the other person's own private ratings added, with nulls and limits; sample details added. | Accepted manuscript at ora.ox.ac.uk, pp. 10 to 13 and 18 to 20, opened |
| `peisakhin-2018-russian-television-ukraine` (upgraded to FAIL by the second look) | Case count corrected; the held forced-exposure experiment added with why it is not a test of this result; lesson on opponents narrowed. | OpenAlex abstracts 10.1111/ajps.12355, 10.1017/psrm.2025.10040 and 10.1073/pnas.1414822112; the held notes |
| `proulx-1991-underground-evacuation-messages` | Forewarning stated as the paper leaves it; comparison with the video study split into two agreements and a null. | Open PDF at publications.iafss.org, pp. 847-848; `van-der-wal-2021-incident-videos` (Table 2 figures) and its abstract |
| `reicher-2007-knowledge-based-policing` (FAIL) | The American law review article is recorded as unread; the Edinburgh field study added as a caution. | `maguire-2015-protest-policing`, `gorringe-2012-facilitating-ineffective-protest` |
| `reicher-2012-working-toward-experimenter` | Line on how Crossref holds the subtitle. | Crossref and OpenAlex records, opened |
| `rost-2016-online-firestorms` (FAIL) | The 2026 pool added with its limits; remedy line left open. | OpenAlex abstract 10.1177/15248380261476605 |
| `salganik-2009-web-experiments-cultural-markets` | Two small outside tests on products, plus the larger reuse on political positions. | `epstein-2021-local-trends`, `fox-2021-academic-literature-market`, `macy-2019-opinion-cascades` |
| `tannenbaum-2015-fear-appeals-meta` | Effects by outcome and by delay replace the caution. | PMC5789790 by NCBI efetch |

## Corrections declined or changed, with evidence

- `kruglanski-2014-significance-quest`: the auditor's "intentions or attitudes" not used. The held note says all 42 studies measured an intention (second look agrees).
- `parkinson-2009-affecting-others`: the auditor merged two analyses. The appraisal control (p. 18) and the control for the participant's perception (p. 19) are separate; the four betas belong to the second.
- `neville-2011-experience-collective-participation`: not "23 plus 4". Three of the four later interviewees were among the 23 (p. 7).
- `peisakhin-2018-russian-television-ukraine`: the second look's "did not convert opponents here" not used. The abstract says less effective, and to some degree counter-effective, so the note says that. "Schooling study" for `voigtlander-2015-nazi-indoctrination` widened: its abstract names schools, the Hitler Youth, radio, print and film.
- `reicher-2007-knowledge-based-policing`: "outside the core authors" is qualified. Two authors of the Edinburgh study have published with Stott (held note, Method).
- `tannenbaum-2015-fear-appeals-meta`: one point added to the auditor's figures. In messages without mention of death, the 1 to 14 day interval includes zero (-0.29 to 0.33).
- Cross-reference extras on MINOR units left out, as the brief says: `pizarro-2022` (khan), `caspar-2016` and the 2018 exchange (reicher-2012), `van-de-rijt-2019` (salganik).

## Access

- St Andrews repository: HTTP 503, "Page not available", twice on 2026-12-30. An outage page, not a refusal. The manuscript was read from the copy the round 2 second look saved from the same address on 2026-12-28. The note gives that date.
- OSF preprint of the 2023 meta-analysis: not requested again (403 on 2026-12-28). Its four correlations rest on the held note.

## Twins in other files (not edited)

| place | wrong or stale | corrected fact |
|---|---|---|
| `map/3-emotion-identity/emotional-contagion/emotional-contagion-appraisal.md:44` | "No coefficients are verified" | The note now holds them (r = .42; .57, .44, .44; beta .28, .57, .49, .44 on 49 decisions) |
| `map/3-emotion-identity/emotional-contagion/emotional-contagion-appraisal.md:53` | Self-report from one person in each pair | Mostly so; for 49 decisions the other person rated their own emotion in private and the link held |
| `map/1-foundations-history/classical-crowd-theory/mcdougall-group-emotion.md:52` | "It is self-report and correlational" (true, incomplete) | Same check as above |
| `map/8-movements-physical-crowds/ritual-crowds/festival-crowds.md:63` | Sample sizes not read; shared identity went with a more intense positive experience | Samples 23 and 4 later (3 of them the same people); 9 and 14; 98. In the questionnaire only through relatedness; total effects not significant |
| `map/3-emotion-identity/collective-emotion/collective-euphoria.md:50` | Links shared identity straight to stronger feeling | Same: in the questionnaire, only through relatedness |
| `map/5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md:70` | Separate dimensions; "unintentional yet controllable"; replies not on record | Neither detail is in the abstract. The defenders replied directly in 2018 (Pennycook, De Neys, Evans, Stanovich, Thompson; body not opened) and the authors answered |
| `ledger/claims/two-systems-fast-and-slow.md:42` | Same two points | Same |
| `map/8-movements-physical-crowds/riots/riot-escalation.md:61` | Violence "not carried in by motives" | Abstract: situations can override motivations and strategies; no ranking, no exclusion |
| `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md:23` | "not out of prior motives" | Same |
| `map/8-movements-physical-crowds/emergencies/panic-myth.md:43`; `map/3-emotion-identity/collective-emotion/collective-fear.md:92`; `ledger/claims/mass-panic-in-disasters-is-rare.md:22`; `cases/physical/world-trade-center-evacuation-2001.md:89`; `exams/exam-intervene-ethically.md:155`; `frontier/frontier-crowd-safety-and-dynamics.md:196`; `frontier/hypothesis-staff-guidance-cuts-delay.md:126`; `methods/fieldwork.md:127` | The five Newcastle metro drills called "unannounced" | The 1991 paper does not say whether users were warned; the two staff in drill 2 knew |
| `library/bench/mark-2008-cost-interrupted-work.md:45` | People "switch often" | The abstract does not measure switching |
| `library/frontier-2020s/luskin-2022-deliberative-distortions.md:36, 45, 48` | Full text not read; design unverified | Article PDF is open; Data section, p. 1214, lists the design features |
| `map/3-emotion-identity/collective-emotion/collective-fear.md:62, 71` | Only the composite d = 0.29 | Behaviour alone d = 0.27 (95% CI 0.13 to 0.42); the critique still stands |

## Outside finds

None beyond those the auditors list (White and Albarracín 2018, a reply to the critique recorded in `tannenbaum-2015-fear-appeals-meta`; no note).

## Grade doubts

None. No `evidence_type`, `independence_group` or `verified` value changed.

## Not settled, outside the listed findings

- `luskin-2002-considered-opinions`, What it changes, last sentence: "opinion change through learning". The abstract weighs learning against group influence and gives no verdict, as the note's own Key findings say. `ledger/claims/group-polarization-in-deliberation.md:47` repeats it.
- `peisakhin-2018-russian-television-ukraine`, Thesis: "failed, or backfired". The abstract says less effective and to some degree counter-effective.

## Checks

`validate.py`: 0 errors. `wording_check.py --offline --cross`: 0 prose hits on the 15 files. The opened abstracts and full texts were also compared by script for 7-word runs: only the name of the body that commissioned the 1991 study, one run in an old sentence that crosses a full stop, and a statistic.

## Second key (skeptic, 2026-12-30)

15 of 15 signed: 11 pass, 4 minor (fixed in place), 0 fail. No grade, `evidence_type` or `independence_group` changed. Every finding in the work list is cured from its source; the declined corrections are rightly declined.

Opened today: the OpenAlex abstracts behind the changed sentences, the Crossref record of the 2012 paper, five PubMed records, PMC5789790 by efetch. Read in the copies saved by the owner or the second look: the 2022 article PDF (pp. 1214, 1215), the 2009 and 2011 accepted manuscripts, the 1991 PDF (pp. 847 to 850).

Fixed in place:

- `peisakhin-2018-russian-television-ukraine`, Thesis: "failed" was stronger than the abstract. Now: the largest move among voters who leaned strongly toward Russia; less persuasion, and to some degree the opposite, among those who leaned strongly against (doi 10.1111/ajps.12355).
- `luskin-2002-considered-opinions`, What it changes, last sentence: no longer credits learning. The abstract weighs group influence against information gain and gives no verdict (doi 10.1017/S0007123402000194).
- `melnikoff-2018-mythical-number-two`: the comment by Pennycook and colleagues is described by its authors only. PubMed 29937320 has no abstract and its body was not opened, so which side it argues is not on record; its title itself calls the typology mythical. "Rules out the popular form" became "argues against", because the paper is an opinion article.
- `proulx-1991-underground-evacuation-messages`: the video-study shares are two-way and on the composite delay measure. In the joint model only the staff link holds (held note of `van-der-wal-2021-incident-videos`, Table 3).

Twins, added or changed:

| place | wrong or stale | corrected fact |
|---|---|---|
| `map/1-foundations-history/modern-turn/social-identity-model-of-crowds.md:92` | The 2019 book "puts the weight on how the situation unfolds" | Abstract: it compares the role of unfolding situations with motives, strategies and context; situations can override motives and strategies; no ranking |
| `ledger/claims/group-polarization-in-deliberation.md:47` | "opinion change through learning"; also "Only the abstract was read" of the 2022 paper | The 2002 abstract reports changed views and gives no verdict on the cause. The 2022 article PDF is open and was read at pp. 1214 and 1215 |
| `map/5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md:70`; `ledger/claims/two-systems-fast-and-slow.md:42` (changes the owner's row) | The owner's row says the defenders replied directly | Write only: a 2018 comment by Pennycook, De Neys, Evans, Stanovich and Thompson, and a rejoinder by the authors; bodies not opened, arguments not on record |

`tewari-2012-mass-gatherings-wellbeing:36` names only one of the two other papers of its project. That is a gap, not a wrong fact.

Checks: `validate.py` 0 errors. `wording_check.py --offline --cross`: 0 body hits; two hits in an older review record of `kruglanski-2014-significance-quest`, not in the changed text.
