---
id: false-news-spreads-faster-than-true
type: claim
claim: False news spreads farther and faster than true news
grade: contested
supporting: [vosoughi-2018-true-false-news, mosleh-2025-news-quality-seven-platforms]
opposing: [juul-2021-cascade-size-matching, cinelli-2020-covid-infodemic, drolsbach-2023-community-fact-checked, altay-2023-misinformation-on-misinformation]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
carryback_p8: {date: 2026-12-27, added: [mosleh-2025-news-quality-seven-platforms, prollochs-2021-emotions-rumors], thin_lines_changed: 2}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; mosleh-2025 (10,966,502 posts, seven platforms, about 7%, sources and engagement, not stories and cascades), prollochs-2021 (same cascades as vosoughi-2018), juul-2021, drolsbach-2023, cinelli-2020 and altay-2023 match their notes. No independent replication on other cascades: tried by library grep, holds. Units: 2 for, 4 against. Contested right. Card misinformation-spread agrees. wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
## Why this grade

The seed grade stands. The claim rests on one famous study. No independent replication of it is in the library. Three later studies limit it. One large study of posts that no fact-checker picked leans the same way, weakly and at the level of sources.

The support is [[vosoughi-2018-true-false-news]]. On Twitter, false stories that fact-checkers had checked beat true ones on every diffusion measure, in every topic. The gap was largest for politics. Bots did not explain it. [[prollochs-2021-emotions-rumors]] works on the same set of cascades, so its results on true and false rumours are not a second sample.

First limit: structure. [[juul-2021-cascade-size-matching]] reanalysed the same data and compared cascades of equal size. The differences in depth, breadth and speed almost vanished. What remains is size. False checked stories reached more people. They did not travel by a special route.

Second limit: sampling. The original sample holds only stories that professional fact-checkers chose to check. [[drolsbach-2023-community-fact-checked]] used posts checked by Twitter's community fact-checkers. There, misleading posts got an estimated 36.62% fewer retweets than posts rated not misleading. Same platform, opposite sign. The authors point to which posts get picked. Its labels come from a self-selected crowd in a pilot programme, and no replication of it is in the library.

Third limit: other platforms. [[cinelli-2020-covid-infodemic]] compared reliable and questionable sources on five platforms during the early pandemic and found no difference in spreading pattern. It classed sources, not stories, so it is not a like-for-like test.

Data without fact-checker selection. [[mosleh-2025-news-quality-seven-platforms]] collected 10,966,502 posts with links to rated news sites on seven platforms in January 2024. For the same user, posts linking to lower-quality sites drew more engagement on every platform. The gap between the lowest and the highest quality was roughly 7%. In total, good-quality news was far more common and drew far more engagement. The study rates sources and not stories, and counts engagement and not cascades. So it backs the direction of the claim, not its size, and says nothing on speed or depth.

[[altay-2023-misinformation-on-misinformation]] argues the result depends on how misinformation is defined. It is an argument, not new data.

One relevant study has no source note; the altay-2023 note records it too. Zhao and colleagues (2020, EPJ Data Science) report that fake and real news spread in distinct ways on Weibo and on Twitter in Japan (abstract opened at https://api.openalex.org/works/doi:10.1140/epjds/s13688-020-00224-z). Whether that survives matching on cascade size was not checked.

## What would change the grade

Up to solid:
- An independent replication on a different platform or period, using stories sampled without regard to whether a fact-checker picked them, that still finds false items reach more people. The seven-platform study above does not meet this: its labels belong to news sites, so a low-rated post is not shown to be false.
- A reanalysis of the Zhao data, or similar data, that controls for cascade size and still finds a difference.

Down to dead:
- A study with a representative sample of true and false items that finds no reach advantage for false ones, or the reverse, and is replicated.
- Evidence that the size gap in the original data comes from which stories fact-checkers select.

A narrower claim is the best supported now: "on Twitter from 2006 to 2017, fact-checked false stories produced larger cascades than fact-checked true stories."
