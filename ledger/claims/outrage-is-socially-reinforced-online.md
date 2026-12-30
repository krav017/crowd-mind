---
id: outrage-is-socially-reinforced-online
type: claim
claim: Likes and shares teach users to express more moral outrage over time
grade: contested
supporting: [brady-2021-social-learning-outrage, lindstrom-2021-reward-learning-social-media]
opposing: [brady-2023-overperception-outrage, brady-2026-redesigning-algorithms-norms, johnen-2018-digital-outcry, sawaoka-2018-paradox-viral-outrage, beknazar-yuzbashev-2025-toxic-content-engagement]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-30
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one changed sentence. Old: no strong opposing study exists. New: no strong opposing study was found in that search (OpenAlex, 2026-12-13). The new sentence claims less and names its search; nothing else changed. Lists: 3 slugs exist, all verified true. Units: supporting 2, opposing 1; neither supporting note is a replication, meta-analysis or large preregistered study. Grade contested follows from missing independent confirmation. Unchanged since 2026-12-13; no history row owed. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T3: T3-18 (line beside A1140), wording only'
  opened:
  - 'library/frontier-2020s/brady-2021-social-learning-outrage.md, Replication and critique: no independent direct replication found; all outrage-specific evidence from one group.'
  changes:
  - 'Why this grade, search paragraph: the universal line on opposing studies is scoped to the dated search.'
  lists: unchanged.
  grade_effect: none; contested stands.
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [brady-2026-redesigning-algorithms-norms, johnen-2018-digital-outcry, sawaoka-2018-paradox-viral-outrage, beknazar-yuzbashev-2025-toxic-content-engagement, candia-2026-moral-saturation, rebasso-2026-moral-content-selection], thin_lines_changed: 2}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 13 cited notes opened, with their Replication and critique sections. Abstracts of the 2021 paper, Turner 2026 and Ryu and Lee 2025 opened at OpenAlex: 7,331 users, 12.7 million tweets, 240 people, 2,696 users and 25 million comments match, and neither outside test measures outrage. 2,000 Bluesky users and the null on engagement (brady-2026) and 25% to 30% on two platforms after six weeks (beknazar-yuzbashev-2025) match. Units: 1 for the outrage step plus Lindstrom for posting rate only; against, the same lab twice and three outside teams that set limits. A single lab without replication; contested stands. Card moral-outrage agrees. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["the 2021 abstract says positive social feedback, not likes and shares; the sentence now says so, as the note and the moral-outrage card do"]}
redteam_fix_r2: {date: 2026-12-30, changed: "exposure rival: the two Nextdoor trials added beside the browser-tool result, and the publication status of that paper brought up to date; lists and grade unchanged"}
librarian_redteam_r2: {date: 2026-12-30, checked: "Exposure bullet against the gruning-2026 note, the arXiv abstract 2607.21853 and the arXiv HTML v2 (both trials measured offensive posts and offensive comments created, no significant effect); AEA page re-opened, under Forthcoming Articles; 30% and 25% against the beknazar-yuzbashev-2025 note. Fixed in place: the outcome measures differ too (average toxicity against counts of offensive items), now said. Lists and grade contested hold", verdict: minor}
---
## Why this grade

One well-designed paper from one lab supports the claim. Nobody outside that lab has repeated it. That is contested by rule.

The direct evidence is [[brady-2021-social-learning-outrage]]. Two preregistered observational studies covered 7,331 Twitter users and 12.7 million tweets. Users whose outrage posts drew more positive social feedback were more likely to post outrage later. Two preregistered experiments, 240 people in total, tested the same learning process. The abstract gives no effect size.

Partial outside support: [[lindstrom-2021-reward-learning-social-media]], from a different lab (its first author co-wrote a 2023 review with Brady, so independence is partial after that), fitted reward-learning models to more than one million posts by more than 4,000 people and ran an experiment with 176 people. It shows likes shape how often people post. It does not show likes shape what they say. The outrage-specific step rests on the Brady paper alone.

Not counted as evidence: [[crockett-2017-moral-outrage-digital-age]] is a commentary that poses the hypothesis, by the senior author of the 2021 paper. [[brady-2023-algorithm-mediated-social-learning]] is theory. [[brady-2017-moral-contagion]] and [[brady-2025-moral-contagion-replication]] concern sharing of moral content, a neighbouring claim with its own dispute ([[moral-outgroup-content-spreads-further]]). So do two outside teams: engagement falls when moral words are packed densely ([[candia-2026-moral-saturation]]), and people choosing what to see did not pick moral-emotional items ([[rebasso-2026-moral-content-selection]]).

Counter-evidence and limits, stated fairly:
- The Twitter studies are observational. Likes were not randomized. Users who are becoming angrier for other reasons may post more outrage and collect more likes.
- The paper carries its own boundary. In ideologically extreme networks, where outrage is common, users responded less to feedback and followed network norms. The angriest places were the least feedback-driven.
- [[brady-2023-overperception-outrage]], from the same lab, shows readers see more outrage than authors report feeling. Part of the apparent rise in outrage is perception. The note lists a 2026 replication report on this paper; its verdict was not read.
- In a registered report with 2,000 Bluesky users, an engagement-ranked feed served more moral outrage, yet its users were not detectably more likely to engage with moral or toxic posts ([[brady-2026-redesigning-algorithms-norms]]). It tests what people see and engage with, not likes as a reward. It shares its first author with the 2021 paper.
- A larger crowd can deter. In [[johnen-2018-digital-outcry]], more earlier commenters made people less willing to join in, though those who did matched the dominant tone. In [[sawaoka-2018-paradox-viral-outrage]], observers judged an outraged commenter more harshly when many others had said the same.
- Exposure is a rival to reward. When a browser tool hid toxic posts for six weeks, users' own posts and comments became 25% to 30% less toxic on two platforms ([[beknazar-yuzbashev-2025-toxic-content-engagement]]; listed as forthcoming in the American Economic Review, AEA page opened 2026-12-30). Two larger trials found no such change. Inside Nextdoor, each with 100,000 users, filters cut views of offensive comments by 12% in one trial and views of offensive posts by 95% in the other, and neither trial found a change in the offensive posts or comments users wrote ([[gruning-2026-nextdoor-filtering]], Key findings; a preprint with no preregistration stated). So the exposure rival has one result for it and one larger null, on different platforms, with different filters and different measures: average toxicity in the first, counts of offensive posts and comments in the other two. The Nextdoor paper bears on the rival and not on the claim, so it is on neither list. Toxicity is not outrage, and all three trials changed what users saw, not the likes they got.
- Twitter in the study period is one platform at one time.

My search on OpenAlex (2026-12-13) found no failed replication and no independent replication. No strong opposing study was found in that search. A second search on 2026-12-27, over the titles of works that cite the 2021 paper, found no replication either. It found two outside tests of the wider idea. Both abstracts were opened; neither has a library note, so neither carries weight here. Turner and colleagues 2026 (doi 10.1038/s41467-026-73547-6) modelled 2,696 Twitter users and found that posting follows reward learning mixed with habit; it says nothing on content. Ryu and Lee 2025 (doi 10.1177/10776990251343076) studied 25 million South Korean news comments: positive feedback went with more non-hateful commenting, while negative feedback went with more hateful comments. The grade reflects missing confirmation, not known refutation.

## What would change the grade

Up to solid:
- A preregistered replication by a lab with no shared authors, on fresh data or another platform, that finds the same feedback effect on outrage content.
- A field experiment that randomizes visible likes on outrage posts and finds later outrage expression changes.

Down to dead:
- A randomized-feedback experiment with adequate power that finds no effect on later outrage.
- A reanalysis showing the within-user pattern disappears once time trends or news events are controlled.

Needed in the library: notes for Turner 2026 and Ryu and Lee 2025, and any independent test of the Brady 2021 design.
