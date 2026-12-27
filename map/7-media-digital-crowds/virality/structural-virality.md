---
id: structural-virality
type: model-card
title: Structural virality
branch: 7
grade: contested
sources: [goel-2016-structural-virality, goel-2012-diffusion-structure, juul-2021-cascade-size-matching, martin-2016-limits-prediction, cheng-2014-cascades-predicted, vosoughi-2018-true-false-news, weng-2013-virality-community, bakshy-2011-everyones-influencer, watts-2007-influentials, cha-2010-million-follower-fallacy, drolsbach-2023-community-fact-checked, cinelli-2020-covid-infodemic, altay-2023-misinformation-on-misinformation, deverna-2024-superspreaders-low-credibility]
related: [virality-drivers, network-degree-and-hubs, simple-versus-complex-contagion, informational-cascades, cumulative-advantage, misinformation-spread, engagement-ranking, clustering-and-weak-ties]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD: the added sentence in the seeds bullet against the deverna-2024 note and the abstract opened at OpenAlex: 10% sample of 2020 tweets, 1,000 accounts picked on two months, 73 to 78% over the next eight months, retweets and not cascade shape: match. In step with the ledger claim influencers-start-cascades. Grade contested unchanged. All 14 sources verified and cited, 11 units. carryback.py at score 3 read. wording_check offline cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: every changed or added sentence compared with its note (watts-2007, cha-2010, drolsbach-2023, cinelli-2020, altay-2023). The known line on community fact-checked posts is cured and agrees with the drolsbach-2023 note. carryback.py at score 3 and the critique sections of all cited notes read for missing items. Both absence lines tried by grep over library/: prollochs-2021 uses structural virality as an outcome on the vosoughi-2018 data, so it is not a repeat of the measure by an outside team, and the lines hold. Four ledger labels equal the linked grades. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  structural virality: a measure of cascade shape, low for one big broadcast and high for many generations of person-to-person spread
  broadcast: spread in which one source reaches most adopters directly
  cascade depth: the number of generations of resharing from the original post
  cascade breadth: the largest number of adopters at any single generation
  size matching: comparing cascades only against other cascades with the same number of adopters
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "counter-evidence: unsourced dating of the datasets and an absolute 'no independent team' statement narrowed to what the library shows"
    - "rival explanations: reshare-attribution artefact reworded as a possibility, since no source note documents it"
    - "red-team re-audit 2026-12-13, verdict minor: one sentence on the Martin 2016 result ran eight words in step with the abstract and was reworded. Abstracts of goel-2012, goel-2016, juul-2021, martin-2016, cheng-2014, weng-2013, bakshy-2011 and vosoughi-2018 re-fetched; every number and finding matches. Four ledger grades cited in the card confirmed contested. Also: the recommendation-feed boundary had no source and now says so."
    - "numbers checked against opened abstracts of goel-2012, goel-2016, juul-2021 and the bakshy-2011 and vosoughi-2018 notes"
redteam_fix_r1: {date: 2026-12-27, changed: "Real example: the counter-result from community fact-checked posts added, so the size finding is scoped to which stories were checked (work/redteam-r1-C2.md, unit 8)."}
carryback_p8: {date: 2026-12-27, added: [watts-2007-influentials, cha-2010-million-follower-fallacy, drolsbach-2023-community-fact-checked, cinelli-2020-covid-infodemic, altay-2023-misinformation-on-misinformation], thin_lines_changed: 0, r3_twins: {date: 2026-12-27, added: [deverna-2024-superspreaders-low-credibility], thin_lines_changed: 0, changed: "Evidence, Seeds bullet: the held study of accounts that could be named in advance added, with its limit on shape"}}
---
## Claim
Most large online events grow through a few big broadcasts and not through long person-to-person chains, so popularity and virality are different quantities that must be measured apart.

## Mechanism
1. Every share has a parent: the post the sharer saw. Linking shares to parents gives a tree.
2. The tree has a shape. In a broadcast, one node feeds most adopters directly. In a viral chain, adoption runs through many generations and no single node accounts for much.
3. Structural virality scores that shape on one scale. Size is a separate number.
4. Audience sizes are very unequal ([[network-degree-and-hubs]]). One post from a huge account reaches more people than many generations among small accounts.
5. Each ordinary share reaches few people and converts few, so most chains die within a step or two.
6. Large events therefore come mostly from the size of the biggest broadcast. Long chains exist but are rare.

## Boundary conditions
- It holds on follower-graph platforms with very unequal audiences.
- It is measured on public resharing. Private messaging and offline talk are unseen, so some chains are missed.
- Recommendation feeds that show posts to non-followers blur the line between broadcast and chain ([[engagement-ranking]]). This is reasoning from the definition; no source in the library tests it.
- Shape depends on size. Comparisons of shape across groups need size matching.
- Rarity is not absence. Large multi-generation reshare cascades do form ([[cheng-2014-cascades-predicted]]).

## Evidence
- Seven online domains. Most cascades were small and ended within one step of the first adopter. Chains of referrals were extremely rare. Even in the largest cascades, most adoptions often sat one step from a few dominant accounts ([[goel-2012-diffusion-structure]]).
- A billion Twitter diffusion events. Popular events grew by broadcast, by viral spread and by mixes of both. Structural virality was typically low at every size. A simple contagion model matched some patterns but not the diversity of shapes ([[goel-2016-structural-virality]]).
- Seeds. Across 74 million diffusion events from 1.6 million Twitter users, large accounts produced the largest cascades on average, but which user or link would do so could not be predicted reliably ([[bakshy-2011-everyones-influencer]]). A simulation from the same line of work found that big cascades depended mostly on having enough easily influenced people, not on special starters ([[watts-2007-influentials]]). For one class of content the main sources could be named in advance: in an outside team's 10% sample of 2020 tweets, 1,000 accounts picked on two months of past behaviour were the source of 73 to 78% of the low-credibility content retweeted over the next eight months, a count of retweets that says nothing about cascade shape ([[deverna-2024-superspreaders-low-credibility]]).
- Early shape as a signal. On Facebook photo reshares, early breadth predicted a large cascade better than early depth ([[cheng-2014-cascades-predicted]]).
- Communities. Most memes stayed inside the community where they began. The few that grew large entered many communities early ([[weng-2013-virality-community]]).

The first three sources share authors and count as one line of evidence. The library holds no replication, meta-analysis or large preregistered study of the measure, so the card is contested. Related ledger claims are also contested: [[influencers-start-cascades]], [[false-news-spreads-faster-than-true]], [[complex-contagion]] and [[social-influence-makes-hits-unpredictable]].

## Best counter-evidence
- Shape is confounded with size. A reanalysis matched cascades on size and found the reported depth, breadth and speed gaps between false and true news almost disappeared ([[juul-2021-cascade-size-matching]]). Shape statistics can mislead when sizes differ. The same reanalysis found that differences between videos, images, news and petitions survived matching, so shape still carries some information.
- Before posting, even the best models left more than half of the spread in cascade sizes unexplained ([[martin-2016-limits-prediction]]). Knowing the shape model does not tell you which item wins.
- A large audience is not the same as a large broadcast. An outside team found that Twitter users with very many followers were not necessarily the ones who drew retweets or mentions ([[cha-2010-million-follower-fallacy]]). That limits step 4: reach has to be measured, not read off the follower count.
- The largest dataset is from one platform, Twitter. The library holds no independent repeat of the billion-event analysis on another platform. [[martin-2016-limits-prediction]] shares authors with the Goel and Watts line.

## Rival explanations
- Independent people responding to the same signal. Many accounts post about one outside event at once. The data then show many shallow trees. That is common response to news, and no one passed anything on.
- Selection, not influence. Followers chose the big account because they already liked its content. A large first-generation count may reflect that prior taste and not the account's power to persuade.
- Measurement artefact. A platform may credit a reshare to the original poster, not to the intermediate sharer. That would flatten real chains into apparent broadcasts.

## Real example
A 2018 study of about 126,000 fact-checked stories on Twitter reported that false stories went deeper, broader and faster than true ones ([[vosoughi-2018-true-false-news]]). A 2021 reanalysis compared cascades of equal size. The structural gaps almost vanished. What remained was size: false checked stories reached more people. The reanalysts read this as higher infectiousness, not a special route ([[juul-2021-cascade-size-matching]]). The size result depends on which stories were checked. In a different sample, posts that community fact-checkers rated misleading drew an estimated 36.62% fewer retweets than posts rated not misleading ([[drolsbach-2023-community-fact-checked]]). A study of COVID-19 content across platforms found no difference in spreading pattern between reliable and questionable sources ([[cinelli-2020-covid-infodemic]]). A 2023 critique concludes that falsehoods do not outrun truth as a general rule ([[altay-2023-misinformation-on-misinformation]]).

## How to use it
- Marketing: plan reach as broadcasts. Either use channels with large real audiences or seed many ordinary accounts and count on averages. Do not budget on a long chain.
- Forecasting: before launch, give wide intervals. After launch, early breadth and speed are usable signals of final size.
- Trading: when a ticker or story surges, ask whether a few large accounts account for the reach. A broadcast can stop when those accounts stop. This describes a mechanism, not a signal to act on. See [[finfluencers]].

## How it fails or backfires
- Calling every large event "viral" hides who the broadcasters were.
- Paying one star seed buys an average effect with high variance.
- Shape comparisons without size matching produce false mechanisms.

## Diagnostic questions
1. What share of total reach sits one step from the largest few accounts?
2. How many generations deep did the item go, and how much adoption sat past the first?
3. Did sharers see the item from a peer, a large account, a feed recommendation or an outside news event?
4. Were the compared cascades matched on size?
5. How many separate communities did the item enter early?
