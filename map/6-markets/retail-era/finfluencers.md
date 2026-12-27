---
id: finfluencers
type: model-card
title: Finfluencers
branch: 6
grade: contested
sources: [kakhbod-2023-finfluencers, cookson-2023-echo-chambers, chen-2014-stock-opinions-social-media, bradley-2024-wallstreetbets-research, pedersen-2022-game-on, bakshy-2011-everyones-influencer, cha-2010-million-follower-fallacy, dim-2025-social-media-analysts-skill, cookson-2024-social-signal, goel-2016-structural-virality, aral-2012-influential-susceptible, jin-2026-learning-digital-crowd]
related: [homophily, echo-chambers, source-credibility, prestige-bias, parasocial-bonds, social-proof, network-degree-and-hubs, epistemic-vigilance, wisdom-of-crowds, retail-herding, attention-driven-trading, meme-stocks, trading-apps, crypto-cycles, engagement-ranking]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the notes: dim-2025 (56% skilled, 13% high-skill, 61 against 6 basis points, popularity with skill 15.4% against 9.7%), cookson-2024 (loss in recent joiners, formal test weak), jin-2026, goel-2016, aral-2012, and kakhbod-2023 by version. The known twin (popularity went with skill on Seeking Alpha) is cured in Claim, Boundary conditions and Best counter-evidence. Replication and critique sections of all 12 notes, carryback at score 3, the two frontier hypothesis files on follower growth and forum fame, and the ledger claim influencers-start-cascades read. Ledger labels match today. wording_check --offline --cross: 0 prose hits. Fixed in place: the line that no held finance study is a replication or a meta-analysis was too wide (ardia-2025, leong-2025, hou-2020 and gric-2023 are held); narrowed to studies of online stock advice.", verdict: minor}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (Evidence, Cookson bullet, the 50-day sentence). Compared with the Method and Key findings of the cookson-2023-echo-chambers note (verified): about 400,000 StockTwits users, in a 50-day window a bull's feed carries 62 more bullish and 24 fewer bearish posts than a bear's. Numbers, window and comparison group unchanged. Grade labels beside links equal the linked grades (validate.py: no label warning). How to use it states that no instruction to buy or sell follows. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  finfluencer: A person who gives investment opinions to a large social media audience.
  negative skill: Advice that is followed by returns below the benchmark more often than chance would give.
  abnormal return: A return minus the return expected from a benchmark.
  selective exposure: Choosing to see sources that agree with a view already held.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all seven source notes; all verified: true after this batch. Re-fetched the Kakhbod abstract on EconPapers and the Cookson and Chen abstracts on OpenAlex: 28%, 2.6%, 16%, 56%, -2.3%, 400,000 users, five times, 62 and 24 messages over 50 days all match."
    - "Grade contested stands: the central study is an unreviewed working paper on one platform with no replication; Chen 2014 and Bradley 2024 point the other way; related ledger claims are contested."
    - "No retraction flags. Counter-evidence is fair and the contrarian result is explicitly not advice. Four rivals, ten sections, usable diagnostics. Detection items only for undisclosed promotion."
  fixes:
    - "Mechanism step 3 stated an unsourced fact about small investors and shorting; reworded as an explicit assumption."
redteam_round2_fix:
  date: 2026-12-14
  agent: theorist
  why: "kakhbod-2023-finfluencers failed gate 5 red-team round 2: the paper was revised in May 2025 (CEPR DP20204) and the revision replaces homophily with an engagement-first platform as its stated mechanism and drops the 2023 shares, returns and contrarian figure from its abstract. The librarian split the note's Key findings by version; this card is re-aligned to it. Both abstracts and the Crossref record for the DOI re-opened by the theorist on 2026-12-14."
  resolved: "2026-12-14, skeptic: minor, verified. Every changed sentence checked against kakhbod-2023-finfluencers (Key findings by version; Replication and critique) and both abstracts re-opened (EconPapers SFI 23-30 and CEPR DP20204; Crossref 10.2139/ssrn.4428232): 28%, 2.6%, 16%, 56%, -2.3%, more followers and more effect on retail trading (2023); unskilled or antiskilled majority, more engagement and larger followings, optimistic tweets before reversals, engagement-over-skill model, no homophily (2025). Grade contested stands. Fixed in place: Claim glossed homophily as followers picking voices that match their optimism, which the 2023 abstract does not say (now like-minded voices); 'neither has been tested causally' (Claim, Mechanism step 2, Evidence) was wider than the note, which says only that neither abstract describes a causal test and that neither full text was read; narrowed in all three places. No 7-word run shared with either abstract. YAML parses, no duplicate keys."
  changed:
    - "Claim: the two causes are now stated as candidates, each attributed to its version of the central study, and neither as causally tested."
    - "Mechanism step 2: split into two parallel candidate routes, choice (homophily, March 2023 version) and ranking ([[engagement-ranking]], May 2025 revision); numbering of later steps unchanged. Step 6 attributed to the March 2023 version. Step 7 now cites the 2025 finding that low-skill accounts' optimistic tweets come before price reversals, framed as timing."
    - "Boundary conditions: the central study is noted as revised once."
    - "Evidence: figures labelled March 2023 version; 2025 revision findings added; 'Returns are before costs.' replaced by 'The abstracts do not say whether returns are net of costs.'; revision noted under the evidence summary."
    - "Best counter-evidence: 28% skilled labelled as March 2023, with the 2025 revision's 'a minority'."
    - "How to use it and How it fails: contrarian result and cost statement attributed to the right version."
    - "Grade unchanged at contested: the association is reported in both versions, Chen 2014 and Bradley 2024 still point the other way, and only the stated cause changed."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): finfluencers, 1 row (reword)'
  opened:
  - 'Note cookson-2023-echo-chambers read (Method; Key findings): 62 more bullish and 24 fewer bearish posts in a 50-day window.'
  changes:
  - 'Evidence, Cookson bullet: the 50-day sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-27, added: [dim-2025-social-media-analysts-skill, cookson-2024-social-signal, goel-2016-structural-virality, aral-2012-influential-susceptible, jin-2026-learning-digital-crowd], thin_lines_changed: 1, note: "Twin from r1-resign-results (kakhbod-2023 and dim-2025): the claim, boundary and counter-evidence now say that popularity went with skill on Seeking Alpha; written from both notes.", r2_handon: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "dim-2025: 61 and 6 basis points now called abnormal returns after a call, in line with the note"}}
---
## Claim
In financial social media, audience size is an unreliable guide to accuracy: on one stock-tip platform it ran against skill, while on an edited site for long articles popularity went with skill; the study of the first platform named homophily, followers drawn to like-minded voices, as the cause in its 2023 version and platforms that reward engagement over results in its 2025 revision, and neither version's abstract reports a causal test of its cause.

## Mechanism
1. An investor holds a position and wants to feel right about it.
2. Two candidate routes bring followers to confident, agreeable accounts. They can act together, and neither version's abstract reports a causal test of either.
   - Choice: the investor follows accounts that agree (see [[homophily]], [[echo-chambers]]). The March 2023 version of [[kakhbod-2023-finfluencers]] reads its result this way.
   - Ranking: the platform's feed promotes accounts whose posts draw reactions, not accounts whose calls prove right (see [[engagement-ranking]]). The May 2025 revision of [[kakhbod-2023-finfluencers]] explains its result with a model of this kind and no longer mentions homophily.
3. Small investors who hold shares and do not short have more use for bullish voices than bearish ones. This step is an assumption; no source here measures it.
4. Confident, optimistic accounts gain followers. Follower count then works as a cue of competence (see [[social-proof]], [[prestige-bias]]).
5. Nobody scores the advice. Followers rarely track outcomes, so poor records are not punished (see [[epistemic-vigilance]]).
6. Advice from large accounts moves retail orders and follower beliefs. Followers become too optimistic. (The March 2023 version of [[kakhbod-2023-finfluencers]] reports both.)
7. Prices move with the flow and later drift back. Followers bear the loss. In the May 2025 revision, the low-skill accounts' tweets are overly optimistic and come before price reversals ([[kakhbod-2023-finfluencers]]). That is an order in time, not proof that the tweets moved the price.

## Boundary conditions
- Applies to personality-led advice with large followings. It does not apply to pooled written analysis from many contributors, and on an edited long-article site the link between popularity and skill reverses ([[dim-2025-social-media-analysts-skill]]).
- Strongest where followers already hold the asset and trade on their beliefs.
- Weakens where track records are public and easy to check.
- Information value can vanish when a community becomes famous. Two teams on different platforms report this after the GameStop episode ([[bradley-2024-wallstreetbets-research]]; [[cookson-2024-social-signal]], where the loss sat in recent joiners but the formal test of that difference is weak).
- The central study covers one platform and is a working paper, revised once (2023, 2025).

## Evidence
- [[kakhbod-2023-finfluencers]]: working paper; tweet-level data from one stock-picking platform; each influencer's advice scored against later abnormal returns.
  - March 2023 version: 28% of influencers were skilled, with monthly abnormal returns of 2.6%. 16% were unskilled. 56% had negative skill, with -2.3% a month. Negatively skilled accounts had more followers and more effect on retail trading than skilled ones. The authors read this as homophily.
  - May 2025 revision: most influencers are unskilled or antiskilled, with negative abnormal returns, and a minority are skilled; no shares are given. The low-skill accounts draw more engagement and larger followings than skilled ones, and their tweets are overly optimistic and come before price reversals. The authors now explain the pattern with a model in which the platform rewards engagement, not skill. Homophily is not mentioned.
  - Neither abstract reports a causal test of its stated mechanism, and neither full text was read. The shares depend on the statistical model. The abstracts do not say whether returns are net of costs.
- [[cookson-2023-echo-chambers]]: about 400,000 StockTwits users. A bull is five times more likely than a bear to follow a user bullish on the same stock. Over 50 days, a bull's feed carries 62 more bullish messages than a bear's, and 24 fewer bearish ones. Beliefs formed this way go with lower later returns. In the February 2022 working paper, a bullish declaration was followed by abnormal returns 1.88 percentage points lower than a bearish one across five trading days. The authors read this as opinions being wrong on average there.
- [[pedersen-2022-game-on]]: theory. In a network of naive learners, the views of stubborn nodes come to dominate.
- [[bakshy-2011-everyones-influencer]] and [[cha-2010-million-follower-fallacy]]: outside finance, large accounts produce large cascades on average, but follower count alone says little about who moves others, and no single account is a reliable trigger. [[goel-2016-structural-virality]], from the same group as the first, adds that popular content mostly spreads through one large broadcast, not long chains. A randomized Facebook experiment shows that influence does differ between people, but it measured personal traits, not audience size ([[aral-2012-influential-susceptible]]).

The central study stands alone on follower counts. It was revised once and changed its stated cause; the association between low skill and large audiences is in both versions. The two studies that find skill on Seeking Alpha come from different teams and agree, but neither repeats the other's test. No held study of online stock advice is a replication, a meta-analysis or a large preregistered study. The ledger grades [[influencers-start-cascades]] and [[retail-attention-herds-predict-poor-returns]] as contested. This card is graded contested.

## Best counter-evidence
[[chen-2014-stock-opinions-social-media]] measured the tone of articles and reader comments on a large United States investor platform. Both predicted later stock returns and earnings surprises. Predicting earnings points to real information, not only price pressure.

[[dim-2025-social-media-analysts-skill]] is the strongest single study against the claim. It is peer-reviewed and scores about 280,000 Seeking Alpha articles, 2005 to 2019. It rates 56% of the writers as skilled. Calls by a high-skill 13% were followed within a week by an abnormal return of 61 basis points, against 6 for the rest. Popularity went with skill: writers above the median for comments received were more often high-skill, 15.4% against 9.7%. Limits: popularity there means comments within two days, not followers; the link is an association over the whole sample; articles are edited; most beliefs were inferred by a model.

[[bradley-2024-wallstreetbets-research]] found that research posts on Wallstreetbets predicted returns and cash-flow news before the GameStop squeeze. Kakhbod and colleagues also find that 28% are skilled (March 2023 version; the 2025 revision says a minority). Length of service is no better a guide: on Seeking Alpha, comments grew less informative as users stayed engaged ([[jin-2026-learning-digital-crowd]], working paper, abstract only). The fair reading: skill exists online, and whether popularity points to it depends on the platform.

## Rival explanations
- Selection, not influence. Followers were already optimistic and would have bought anyway. The influencer is a mirror. The echo-chamber study shows selective following but cannot show that exposure caused the losses.
- Independent people responding to the same signal. Influencers and followers both react to the same news or price move.
- Chasing, not leading. Influencers post about stocks that have already risen. Reversal after their posts is the ordinary attention pattern in [[attention-driven-trading]].
- Model artefact. With many accounts and short records, luck can pass for negative skill.

## Real example
Reddit's Wallstreetbets around January 2021. Before the GameStop squeeze, research posts on the forum predicted returns, and retail trades after a post were informative. After the squeeze made the forum famous, both stopped. A larger share of posts pushed price pressure and attention-grabbing stocks.

## How to use it
- Trading: treat follower count as a measure of reach, not skill. A heavily promoted name carries a higher probability of crowded, optimistic retail positioning. Weigh sources by scored track record.
- Marketing: reach and persuasion are different things. Many ordinary voices with real experience of a product are often a more reliable seed than one star. Paid promotion must be disclosed, and claims must rest on real results.
- Sales: a client who quotes an influencer is often seeking agreement. Ask what evidence would change the view.
- Detection: undisclosed payment, price targets without analysis, urgency and deleted past calls mark promotion.
- No instruction to buy or sell follows from this card, including the contrarian result in the March 2023 version of the source.

## How it fails or backfires
- Dismissing all online analysis throws away the skilled minority and the informative forums.
- Betting against popular accounts as a rule. The result is one working paper, revised once, on one platform, with costs not stated in its abstracts. On another platform the popular writers were the better ones.
- Brands that hire reach without checking record inherit the influencer's failures.

## Diagnostic questions
1. Is there a scored, public record of this account's past calls?
2. Did the audience already hold the asset before following?
3. Does the account ever post bearish or losing calls?
4. Is the content analysis of cash flows, or confidence and price pressure?
5. Did the post come before the price move or after it?
6. Is payment or a holding disclosed?
