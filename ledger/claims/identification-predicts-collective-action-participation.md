---
id: identification-predicts-collective-action-participation
type: claim
claim: People who identify more strongly with a group or movement are more likely to intend, and to report, taking part in its collective action; the pooled link is medium-sized and varies by culture
grade: solid
supporting: [vanzomeren-2008-simca, agostini-2021-collective-action-meta, simon-1998-collective-identification, sturmer-2004-collective-identification-panel, da-costa-2023-collective-behavior-review]
opposing: [mcphail-1991-madding-crowd, tiratelli-2021-riot-patterns]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "narrow version split from crowds-follow-shared-identity-and-norms: two meta-analyses from one lab (182 effects, then 403 samples) and an independent German lab with one experiment and one two-wave panel agree, and no failed replication of the link was found"}
carryback_p8: {date: 2026-12-27, added: [mcadam-1986-high-risk-activism, varmann-2023-fusion-meta, khan-2016-collective-participation-identity], thin_lines_changed: 0, r3_fix: {date: 2026-12-27, added: [], changed: "after the librarian fail in work/r3-countersign.md: both identity figures of da-costa-2023 given and its rank corrected; the wider-category null of sturmer-2004 and the overlap warning of da-costa-2023 added; the outside meta-analysis marked as carrying no weight, its abstract read again"}}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff HEAD and 81371a7 read against the fail in work/r3-countersign.md: cured. da-costa-2023 (0.34 fourth in the abstract; 0.41, 0.37 to 0.45, 439 studies, 105,608 in the body) and sturmer-2004 match; abstracts of sturmer-2004 and 10.5817/cp2021-4-10 opened at OpenAlex. Fixed in place: the culture sentence had come to read as a da Costa finding; it is from agostini-2021. Units 3 for by the validator, 2 that count (SIMCA pair, German lab), one with two meta-analyses; 2 against. Solid holds. wording_check offline cross: 0 prose hits.", verdict: minor}
---
## Why this grade

Parent claim: [[crowds-follow-shared-identity-and-norms]]

This is the part of the parent about who joins. It says nothing about what people do or target once inside a crowd.

Two independent groups carry it. [[vanzomeren-2008-simca]] pooled 182 effects and found a medium-sized effect of identity on collective action. [[agostini-2021-collective-action-meta]] set out to repeat that on 403 samples, total N = 123,707, and did. The two share an author and count once. A German lab outside that group adds primary studies: [[simon-1998-collective-identification]] has two field studies, one with an experimental manipulation, and [[sturmer-2004-collective-identification-panel]] measured identification first and predicted reported participation 12 months later. That held for identification with the movement organisation. Identification with the wider group did not predict at first; it did at the three-year follow-up, during open conflict (note, Key findings). [[da-costa-2023-collective-behavior-review]] gives two figures for collective identity and does not explain the gap: r = 0.34 in its abstract, and r = 0.41 in its body (95% CI 0.37 to 0.45, 439 studies, N = 105,608; note, Key findings). It averages earlier meta-analyses, so it does not count toward the rule.

A third team's meta-analysis has no note yet, so it carries no weight here: 46 studies of online-era protest, N = 18,242, a moderate to strong link (doi 10.5817/cp2021-4-10, abstract opened at https://api.openalex.org/works/doi:10.5817/cp2021-4-10). The link was much stronger for newly formed groups than for groups that already existed. Whether a study measured behaviour or intention made no significant difference.

Limits. Outcomes are mostly intentions and self-reports. Most designs are correlational. Identity is one of eight predictors in the da Costa review: fourth in its abstract, the strongest in its body. The review's authors warn that some measures, such as a politicized identity, come close to restating the outcome (note, Replication and critique). In the larger SIMCA meta-analysis, identity was the only one of four motives whose effect shifted with culture ([[agostini-2021-collective-action-meta]]). The meta-analyses pool primary studies from many labs and may include the German lab's; their study lists were not opened, so the two groups are independent as teams, not proven independent as data.

Strongest counter-evidence. [[mcphail-1991-madding-crowd]] explains joining by individual purposes, and Simon's own cost-benefit route supports a parallel path. [[tiratelli-2021-riot-patterns]] finds identity explains less than assumed across 414 riots. Neither shows a null link. [[mcadam-1986-high-risk-activism]] compared 720 people who joined a dangerous 1964 campaign with 241 who signed up and then withdrew. Identification with the movement's values disposed people to take part, but organizational and personal ties were what mainly separated the two groups. Only the abstract was read. Everyone in it had already applied, so it speaks to following through.

Neighbouring constructs. [[varmann-2023-fusion-meta]] pooled 90 studies, N = 36,880, and found that identity fusion, a closer bond than identification, goes more strongly with extreme pro-group orientations than identification does. That gap showed mainly in published studies, and the outcomes are mostly self-reports. It is not a test of this claim. The arrow can also run the other way: one month after a long religious festival, pilgrims identified more strongly with their faith group and people who stayed away did not ([[khan-2016-collective-participation-identity]]).

## What would change the grade

Down to contested:
- A bias-corrected re-analysis of the pooled effects that brings the identity link close to zero.
- A large preregistered panel, with observed participation as the outcome, in which earlier identification fails to predict later participation once cost-benefit motives and past participation are controlled.
- Evidence that the link is produced by participation and not the reverse: cross-lagged studies in which action predicts later identity and identity does not predict later action. The festival study shows the first half only.

Rewording, not regrading: a meta-analysis restricted to observed behaviour that shows a clearly smaller link. The claim would then name intentions only.

The claim must not be stretched. Evidence that shared identity guides conduct inside a crowd stays with the parent, which is contested.
