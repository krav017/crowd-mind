---
id: algorithms-drive-polarization
type: claim
claim: "Feed algorithms drive political polarization"
grade: contested
supporting: [piccardi-2025-feed-reranking, levy-2021-social-media-news-polarization, milli-2025-engagement-divisive-content, allcott-2020-welfare-effects-social-media, lorenz-spreen-2022-digital-media-democracy]
opposing: [guess-2023-feed-algorithms, guess-2023-reshares, nyhan-2023-like-minded-sources, allcott-2024-deactivation-2020-election, boxell-2017-internet-use-polarization, boxell-2024-cross-country-affective-polarization, bail-2018-opposing-views-polarization, bail-2021-social-media-prism, huszar-2022-algorithmic-amplification-politics]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-13
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
---
## Why this grade
Direct tests of ranking disagree.

For the claim: [[piccardi-2025-feed-reranking]] is a preregistered 10-day experiment on X with 1,256 people. Moving hostile political posts down or up shifted feeling toward the other party by about 2 points on a 100-point scale. [[milli-2025-engagement-divisive-content]] shows engagement ranking pushes up hostile out-group posts. [[levy-2021-social-media-news-polarization]] shows Facebook's ranking supplied less counter-attitudinal news, and that such news lowered hostility. Each link is inferred in two steps, or is small and short.

Against: the Meta 2020 studies changed what feeds showed and found no significant change in polarization ([[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[nyhan-2023-like-minded-sources]]). The first two ran for 3 months; the third cut like-minded content by about one third for 23,377 users. They are one project and count as one group. The deactivation study [[allcott-2024-deactivation-2020-election]] belongs to the same group. A fourth paper from that project, [[gonzalez-bailon-2023-ideological-segregation]], is descriptive: it found high ideological segregation in news exposure and tested no attitudes, so it is counted on neither side.

Platform-level evidence is weaker still. [[allcott-2020-welfare-effects-social-media]] found deactivation lowered polarization. The later study [[allcott-2024-deactivation-2020-election]], with 19,857 Facebook and 15,585 Instagram users over 6 weeks, found effects on polarization near zero. [[lorenz-spreen-2022-digital-media-democracy]] reports an association with polarization in established democracies, for digital media in general. Neither isolates ranking.

Trend data limit the claim. US polarization grew most in the groups that use the internet least ([[boxell-2017-internet-use-polarization]]). Six of twelve OECD countries saw affective polarization fall ([[boxell-2024-cross-country-affective-polarization]]). [[bail-2018-opposing-views-polarization]] and [[bail-2021-social-media-prism]] undercut the echo-chamber mechanism. [[huszar-2022-algorithmic-amplification-politics]] found amplified reach for the mainstream right, not for the extremes, and measured no attitudes.

Not `solid`: one preregistered study supports a small short-run effect on feelings, and larger direct tests are null. Not `dead`: the nulls come from one project, one company's platforms, one election and at most three months. Two deactivation trials outside the library (Asimovic and colleagues 2021 and 2023, abstracts opened at https://api.openalex.org/works/doi:10.1073/pnas.2022819118 and https://api.openalex.org/works/doi:10.1177/20531680231205157) found a worsening of out-group regard in Bosnia and no effect in Cyprus.

## What would change the grade
- Up to `solid` for a narrow version ("ranking hostile content higher raises out-party hostility"): an independent preregistered replication of the reranking result on a second platform, lasting at least 3 months, with an effect that persists after the treatment ends.
- Up for the broad claim: a ranking experiment that moves issue positions or vote choice, not only feelings, or a country-level natural experiment where the timing of an algorithm change predicts a change in polarization.
- Down to `dead`: two more independent, long-run ranking experiments outside Meta with precise nulls on affective polarization, plus a failed replication of [[piccardi-2025-feed-reranking]].
- Independent reanalysis of the Meta 2020 data that overturns the nulls would remove the main opposing group.
