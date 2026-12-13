---
id: algorithms-drive-polarization
type: claim
claim: "Feed algorithms drive political polarization"
grade: contested
supporting: [piccardi-2025-feed-reranking, stray-2026-prosocial-ranking-challenge, levy-2021-social-media-news-polarization, milli-2025-engagement-divisive-content, allcott-2020-welfare-effects-social-media, lorenz-spreen-2022-digital-media-democracy]
opposing: [guess-2023-feed-algorithms, guess-2023-reshares, nyhan-2023-like-minded-sources, allcott-2024-deactivation-2020-election, gauthier-2026-x-feed-algorithm, boxell-2017-internet-use-polarization, boxell-2024-cross-country-affective-polarization, bail-2018-opposing-views-polarization, bail-2021-social-media-prism, huszar-2022-algorithmic-amplification-politics]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-13
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "re-checked after the Gauthier 2026 note was added: affective-polarization null on X goes to opposing; its one-way issue shift is a move toward conservative positions, not a measured widening between parties; the Prosocial Ranking Challenge goes to supporting but shares a group with Piccardi 2025, so support is still one line of evidence; grade unchanged"}
review:
  verdict: fail-fixed
  date: 2026-12-13
  reasons:
    - "red-team 2026-12-13, fail: the file said all nulls came from one project and one company's platforms. The library's own Piccardi note records an independent 7-week X experiment (Gauthier and colleagues 2026) with no change in affective polarization and a shift in opinions. The claim file left it out."
    - "red-team 2026-12-13, fail: the two errata and the classifier and ranking-change critique of the Meta 2020 studies, recorded in the source notes, were not stated"
  fixes:
    - "Gauthier abstract re-opened on OpenAlex and summarised; wrong sentence corrected; limits of the Meta group added; grade unchanged at contested"
    - "skeptic 2026-12-13: Gauthier note now exists (gauthier-2026-x-feed-algorithm); stale 'needed in the library' line replaced; Gauthier moved to the opposing list; the Prosocial Ranking Challenge preprint added to supporting, counted in the same group as Piccardi; the 'up for the broad claim' condition reworded so that a one-way issue shift does not count as polarization; grade unchanged at contested; librarian countersign requested for the edited text"
    - "skeptic 2026-12-13 (second pass): body said the Stray study assigned 9,386; 9,386 is the analysed sample (kept the extension at least one week), 17,095 installed (stray-2026 note, Design facts). Reworded to analysed 9,386 of 17,095 installs. Grade unchanged at contested. Claim text changed, so librarian countersign requested."
countersign:
  - {by: librarian, date: 2026-12-13, result: verified, note: "Re-check after the skeptic added gauthier-2026 to opposing and stray-2026 to supporting. Opened all 16 cited notes plus gonzalez-bailon-2023; all verified: true. Body numbers match the notes: 1,256 and about 2 points (piccardi-2025); 4,965 main sample, about 7 weeks in 2023, nulls on affective polarization and partisanship, conservative issue shift, conservative content promoted (gauthier-2026); 9,386, three platforms, September 2024 to February 2025, -0.03 s.d., shared authors with Piccardi and same independence_group (stray-2026); 23,377 and one third (nyhan-2023); 19,857 and 15,585 over 6 weeks (allcott-2024); six of twelve OECD countries (boxell-2024); errata and PNAS classifier letter (guess-2023). Wording fixed: 4,965 is Gauthier's analysed sample (6,043 started), so 'randomly assigned 4,965' became 'analysed 4,965 ... randomly assigned'. Minor, left for the skeptic: 9,386 for stray-2026 is likewise the analysed sample (kept the extension at least one week; 17,095 installed), so 'assigned 9,386' is loose in the same way. The reworded upward condition correctly excludes a one-way issue shift. Grade contested follows the rule: support is one group (stanford-feed-reranking), nulls come from two independent teams."}
---
## Why this grade
Direct tests of ranking disagree.

For the claim: [[piccardi-2025-feed-reranking]] is a preregistered 10-day experiment on X with 1,256 people. Moving hostile political posts down or up shifted feeling toward the other party by about 2 points on a 100-point scale. [[milli-2025-engagement-divisive-content]] shows engagement ranking pushes up hostile out-group posts. [[levy-2021-social-media-news-polarization]] shows Facebook's ranking supplied less counter-attitudinal news, and that such news lowered hostility. Each link is inferred in two steps, or is small and short.

Against: the Meta 2020 studies changed what feeds showed and found no significant change in polarization ([[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[nyhan-2023-like-minded-sources]]). The first two ran for 3 months; the third cut like-minded content by about one third for 23,377 users. They are one project and count as one group. The deactivation study [[allcott-2024-deactivation-2020-election]] belongs to the same group. A fourth paper from that project, [[gonzalez-bailon-2023-ideological-segregation]], is descriptive: it found high ideological segregation in news exposure and tested no attitudes, so it is counted on neither side.

Platform-level evidence is weaker still. [[allcott-2020-welfare-effects-social-media]] found deactivation lowered polarization. The later study [[allcott-2024-deactivation-2020-election]], with 19,857 Facebook and 15,585 Instagram users over 6 weeks, found effects on polarization near zero. [[lorenz-spreen-2022-digital-media-democracy]] reports an association with polarization in established democracies, for digital media in general. Neither isolates ranking.

Trend data limit the claim. US polarization grew most in the groups that use the internet least ([[boxell-2017-internet-use-polarization]]). Six of twelve OECD countries saw affective polarization fall ([[boxell-2024-cross-country-affective-polarization]]). [[bail-2018-opposing-views-polarization]] and [[bail-2021-social-media-prism]] undercut the echo-chamber mechanism. [[huszar-2022-algorithmic-amplification-politics]] found amplified reach for the mainstream right, not for the extremes, and measured no attitudes.

A second team tested the feed on X. [[gauthier-2026-x-feed-algorithm]] analysed 4,965 active US users, randomly assigned to an algorithmic or a chronological feed for about 7 weeks in 2023. Neither switch significantly changed affective polarization or partisanship. That is an independent null on the outcome most often meant by polarization. The same study found that switching the algorithm on moved opinions toward conservative positions and that the algorithm promoted conservative content. So ranking changed attitudes in one direction without widening the measured gap in feeling. The note now exists. The study is listed as opposing, because the claim as usually meant is about the gap between sides, and the gap in feeling did not move. Its issue result is a shift toward conservative positions among those switched onto the ranked feed; the note does not report whether the gap in issue positions between parties widened.

A months-long reranking test now exists too. [[stray-2026-prosocial-ranking-challenge]], a preprint, randomly assigned desktop users on three platforms to the platform feed or one of five researcher-built rankers from September 2024 to February 2025. Of 17,095 who installed the extension, 9,386 kept it for at least a week and form the analysed sample. Pooled over rankers, affective polarization fell by 0.03 s.d. It compares bridging-oriented rankers with the platforms' own feeds, so it bears on the claim in the same direction as Piccardi. It shares authors and method with [[piccardi-2025-feed-reranking]], so the two count as one line of evidence. It is listed as supporting but adds no independent support.

Limits of the main opposing group. Science published two errata for [[guess-2023-feed-algorithms]]; their text was not opened, so what they change is not verified. A 2025 PNAS letter recorded in that note objects that the studies relied on Meta's own classifiers and that Meta made emergency ranking changes during the study window. The control feed may therefore not be the usual algorithm.

Not `solid`: one line of evidence, the Piccardi study and the Challenge preprint from overlapping authors, supports a small effect on feelings, and larger direct tests of platform ranking are null. Not `dead`: the nulls on affective polarization come from two teams, the Meta 2020 project and the X experiment, on three platforms, each lasting at most three months, and the X experiment did find opinion change. Two deactivation trials outside the library (Asimovic and colleagues 2021 and 2023, abstracts opened at https://api.openalex.org/works/doi:10.1073/pnas.2022819118 and https://api.openalex.org/works/doi:10.1177/20531680231205157) found a worsening of out-group regard in Bosnia and no effect in Cyprus.

## What would change the grade
- Up to `solid` for a narrow version ("ranking hostile content higher raises out-party hostility"): an independent preregistered replication of the reranking result on a second platform, lasting at least 3 months, with an effect that persists after the treatment ends.
- Up for the broad claim: a ranking experiment that widens the gap in issue positions or vote choice between sides, not only feelings, or a country-level natural experiment where the timing of an algorithm change predicts a change in polarization. A one-way shift, as in [[gauthier-2026-x-feed-algorithm]], does not meet this.
- Down to `dead`: one more independent, long-run ranking experiment outside Meta with a precise null on affective polarization, added to the X experiment above, plus a failed replication of [[piccardi-2025-feed-reranking]].
- Not enough to move it: the Prosocial Ranking Challenge runs for months but does not meet the replication condition above, because it is not independent of the Piccardi study and bundles demotion of toxic posts with promotion of bridging posts.
- Independent reanalysis of the Meta 2020 data that overturns the nulls would remove the main opposing group.
