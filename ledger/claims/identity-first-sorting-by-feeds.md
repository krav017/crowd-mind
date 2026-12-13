---
id: identity-first-sorting-by-feeds
type: claim
claim: "Recommendation feeds sort people by identity first and information second"
grade: hypothesis
supporting: [milli-2025-engagement-divisive-content, rathje-2021-outgroup-animosity, huszar-2022-algorithmic-amplification-politics, gonzalez-bailon-2023-ideological-segregation, piccardi-2025-feed-reranking, brady-2017-moral-contagion, brady-2023-algorithm-mediated-social-learning]
opposing: [chen-2023-youtube-subscriptions, guess-2023-feed-algorithms, nyhan-2023-like-minded-sources, guess-2023-reshares]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-13
grade_history:
  - {date: 2026-12-13, grade: hypothesis, reason: "seed grade from the build brief"}
---
## Why this grade
No study tests the claim as stated. No source compares sorting by identity with sorting by information on the same users. The evidence is nearby, and it points both ways.

Feeds do select on identity signals. [[rathje-2021-outgroup-animosity]] analysed 2,730,215 posts. Each out-group term raised the odds of a share by 67%, more than emotional or moral wording. [[brady-2017-moral-contagion]] found a similar boost that worked mostly inside one camp. That model is disputed: [[burton-2021-reconsidering-moral-contagion]] reports that it predicts no better than a nonsense model. [[milli-2025-engagement-divisive-content]], a preregistered audit, found that Twitter's engagement ranking pushed up out-group-hostile posts that users did not prefer. [[huszar-2022-algorithmic-amplification-politics]] used a control group of nearly 2 million accounts and showed that ranking changes the political mix. [[gonzalez-bailon-2023-ideological-segregation]] found that segregation of news audiences on Facebook rises from potential exposure to ranked exposure to engagement. [[piccardi-2025-feed-reranking]] showed that reranking hostile posts moves feelings toward the other party by about 2 points on a 100-point scale. [[brady-2023-algorithm-mediated-social-learning]] gives a mechanism but no data.

The counter-evidence is strong. [[chen-2023-youtube-subscriptions]] (1,181 participants) found that extremist viewing sat with people who already held resentful views and who subscribed. Identity came first and the feed followed. The Meta 2020 experiments removed ranking or reshares for three months, or cut like-minded content by about a third during the campaign. Attitudes did not move: [[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[nyhan-2023-like-minded-sources]]. These papers share one collaboration, one platform and one election, so they count as one independent source. Huszar also found no extra amplification of the political extremes.

Boundary conditions. Rathje studied elite accounts only. A later preregistered study found that in-group solidarity, not hostility, led engagement after the party crises of July 2024 (Marks et al. 2025, https://api.openalex.org/works/doi:10.1073/pnas.2512765122, no note in the library). Amplified exposure is not the same as sorted people. The book [[bail-2021-social-media-prism]] is not counted, because its argument was not confirmed on an opened page.

## What would change the grade
Proposed test. Create or recruit at least 2,000 new accounts with no follow history. Randomize them to an engagement-ranked feed or a chronological feed for three months. Record, week by week, how exposure and follow graphs cluster by identity markers (party, group terms) and by information markers (topic, source quality).

- Supports the claim: under engagement ranking, identity clustering appears earlier and grows faster than topic or quality clustering, and more than in the chronological arm.
- Refutes the claim: the two arms cluster alike, or clustering tracks the user's own follows and searches. That would match [[chen-2023-youtube-subscriptions]].
- One preregistered study of this kind would move the grade to `contested`. Two independent ones would be needed for `solid`.
