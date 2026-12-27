---
id: asch-minority-yields-to-wrong-majority
type: claim
claim: In Asch-type line tasks a minority of answers yield to a wrong majority, most answers stay independent, and the rate varies by era and population
grade: solid
supporting: [asch-1956-minority-of-one, bond-1996-culture-conformity, franzen-2023-asch-replication, capuano-2024-conformity-systematic-review]
opposing: [perrin-1981-asch-child-of-time, lalancette-1990-asch-fails-again, friend-1990-asch-misinterpretation]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 9 cited notes opened, with their Replication and critique sections. 133 studies, 17 countries, N = 210, 33%, 25%, 1 of 396, 125 studies, 48 articles and 35.4% match. Library grep for Asch: 15 notes, none missing that bears on the claim. Units: 3 for (Asch; Bond, one meta-analysis; Franzen, one replication; the 2024 review not counted), 2 failed reruns against, both covered by the wording that the rate varies. Solid meets the rule. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["64 and 40 are all the students, not the people in the minority; the sentence now says so"]}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "narrow version split from conformity-under-ambiguity-and-unanimity: three first authors and labs agree, one source is a meta-analysis of 133 studies and one is a 2023 replication with N = 210, and the known failed replication is covered by the statement that the rate varies"}
carryback_p8: {date: 2026-12-27, added: [mori-2010-asch-without-confederates, bond-2005-group-size-conformity], thin_lines_changed: 0}
---
## Why this grade

Parent claim: [[conformity-under-ambiguity-and-unanimity]]

This is the core of the parent claim with the two unconfirmed conditions removed. It says nothing about ambiguity or unanimity.

Three independent sources carry it. [[asch-1956-minority-of-one]] is the original. [[bond-1996-culture-conformity]] is a meta-analysis of 133 Asch-type studies from 17 countries and still finds the effect. [[franzen-2023-asch-replication]] is a replication from another lab and decade, with N = 210. It found a 33% error rate, and 25% when correct answers were paid. So about two thirds of critical answers stayed independent. [[capuano-2024-conformity-systematic-review]] reviewed 48 articles published since 2004 and reports that the effect is still observed. It pools no effect sizes and does not count toward the rule. Neither does [[bond-2005-group-size-conformity]], a later meta-analysis of 125 Asch-type studies: it shares its author and much of its study pool with the 1996 one, and it asks how group size matters.

Two more reruns bear on "varies by population". [[mori-2010-asch-without-confederates]], in Japan and with no actors, found that women in the minority conformed and men did not. It supports the claim for women and not for men, so it is in neither list. The 104 students (64 women, 40 men) sat in groups of four with one in the minority, so few people were tested. The perrin-1981 note records a 2019 rerun with 95 students in Bosnia and Herzegovina, where yielding came on 35.4% of critical trials. That paper has no note of its own and carries no weight on the grade.

Second-key check, 2026-12-13. The librarian re-fetched the abstracts of the meta-analysis and the 2023 replication on OpenAlex and Crossref. The 133 studies, 17 countries, N = 210, 33% and 25% all match. The meta-analysis abstract confirms the decline and the culture link. It gives no yielding rate, so "a minority of answers" rests on the 2023 rate and on the two failed replications, where yielding was near zero.

Limits. The Asch note takes its rates from a secondary summary, so no rate here rests on the 1956 monograph. The meta-analysis note holds no pooled effect size. The 33% figure comes from one Swiss laboratory. The Bosnian rate is close to it, but was read only as an abstract.

Strongest counter-evidence. [[perrin-1981-asch-child-of-time]] saw compliance on 1 of 396 critical trials among British students, and yielding returned where dissent was costly. [[lalancette-1990-asch-fails-again]] also saw no conformity. The claim absorbs both: it states that the rate varies, and Bond and Smith find a decline in US studies since the 1950s. [[friend-1990-asch-misinterpretation]] shows textbooks overstate yielding. The claim says "a minority of answers" for that reason.

## What would change the grade

Down to contested:
- A large preregistered multi-site replication that finds error rates near the alone-condition baseline in most sites.
- A reading of the Asch 1956 monograph or the Bond and Smith full text that contradicts the notes, for example a pooled effect that does not differ from zero in recent decades.
- Evidence that the 2023 replication does not hold up: a correction, a retraction, or two failed direct replications of it.

The claim would need rewording, not regrading, if a new meta-analysis shows the rate is now well below one third. No rate is part of the claim.
