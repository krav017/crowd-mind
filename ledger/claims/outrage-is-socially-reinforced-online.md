---
id: outrage-is-socially-reinforced-online
type: claim
claim: Likes and shares teach users to express more moral outrage over time
grade: contested
supporting: [brady-2021-social-learning-outrage, lindstrom-2021-reward-learning-social-media]
opposing: [brady-2023-overperception-outrage]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-26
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
---
## Why this grade

One well-designed paper from one lab supports the claim. Nobody outside that lab has repeated it. That is contested by rule.

The direct evidence is [[brady-2021-social-learning-outrage]]. Two preregistered observational studies covered 7,331 Twitter users and 12.7 million tweets. Users whose outrage posts drew more likes and shares were more likely to post outrage later. Two preregistered experiments, 240 people in total, tested the same learning process. The abstract gives no effect size.

Partial outside support: [[lindstrom-2021-reward-learning-social-media]], from a different lab (its first author co-wrote a 2023 review with Brady, so independence is partial after that), fitted reward-learning models to more than one million posts by more than 4,000 people and ran an experiment with 176 people. It shows likes shape how often people post. It does not show likes shape what they say. The outrage-specific step rests on the Brady paper alone.

Not counted as evidence: [[crockett-2017-moral-outrage-digital-age]] is a commentary that poses the hypothesis, by the senior author of the 2021 paper. [[brady-2023-algorithm-mediated-social-learning]] is theory. [[brady-2017-moral-contagion]] and [[brady-2025-moral-contagion-replication]] concern sharing of moral content, a neighbouring claim with its own dispute.

Counter-evidence and limits, stated fairly:
- The Twitter studies are observational. Likes were not randomized. Users who are becoming angrier for other reasons may post more outrage and collect more likes.
- The paper carries its own boundary. In ideologically extreme networks, where outrage is common, users responded less to feedback and followed network norms. The angriest places were the least feedback-driven.
- [[brady-2023-overperception-outrage]], from the same lab, shows readers see more outrage than authors report feeling. Part of the apparent rise in outrage is perception.
- Twitter in the study period is one platform at one time.

My search on OpenAlex (2026-12-13) found no failed replication and no independent replication. No strong opposing study was found in that search. The grade reflects missing confirmation, not known refutation.

## What would change the grade

Up to solid:
- A preregistered replication by a lab with no shared authors, on fresh data or another platform, that finds the same feedback effect on outrage content.
- A field experiment that randomizes visible likes on outrage posts and finds later outrage expression changes.

Down to dead:
- A randomized-feedback experiment with adequate power that finds no effect on later outrage.
- A reanalysis showing the within-user pattern disappears once time trends or news events are controlled.

Needed in the library: any independent test of the Brady 2021 design.
