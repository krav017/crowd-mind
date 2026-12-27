---
id: us-elite-outparty-posts-draw-more-engagement
type: claim
claim: Posts by US politicians and partisan accounts that target the other party draw more likes and shares than posts that favour their own party, outside party crises
grade: contested
supporting: [rathje-2021-outgroup-animosity, yu-2024-partisanship-social-media, marks-2025-ingroup-solidarity-crises]
opposing: [kasper-2025-ingroup-outgroup-sharing, marks-2025-ingroup-solidarity-crises, martin-gutierrez-2024-in-party-love]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one changed bullet (Ranking). Milli sentences against the milli-2025 note (Method; Key findings): preregistered audit against a reverse-chronological baseline, 806 US users, more emotional posts hostile to the out-group, users did not prefer the political posts the ranking chose: match. The two absence statements in the bullet compared with the library: grep for notes that randomise or audit a feed against a time-ordered one. Lists: 5 distinct slugs exist, all verified true; units supporting 3, opposing 3. wording_check offline cross: 0 prose hits.", verdict: fail, reasons: "The rewritten bullet says one audit in the library separates what users choose from what the feed shows, for exposure and not for engagement. The library holds a second such study that does measure engagement: brady-2026-redesigning-algorithms-norms, a Registered Report on Bluesky that assigned users at random to an engagement-based or a reverse-chronological feed for 8 weeks and recorded their own engagement by content type (note, Method; Key findings, RQ3: null in the abstract, 0.51 percentage points more engagement with intergroup content in a supplementary model). It does not split attacks on the other party from praise of one's own, so the last sentence of the bullet still holds; the count of one and the words for exposure and not for engagement do not. Grade contested is not disputed. Exact correction is in work/countersign-ledger-fails.md, item 2."}
librarian_countersign_2_p8: {date: 2026-12-26, checked: "git diff 9a233ea read: the third history row, record pass_2, the Support sentence on the co-author chain, the re-decided paragraph, the Ranking bullet with its three sub-points and closing lines, and the second weakening test. Count of feed comparisons: the same library grep re-run, 22 notes; the matching lines of all 22 read. Six set a ranked feed against a time-ordered one: milli-2025, huszar-2022, bandy-2023, guess-2023-feed-algorithms, gauthier-2026 and brady-2026; none of the other 16 does. Each design line against its note: milli (806 US users, audit against a reverse-chronological baseline, ratings and no likes or shares); huszar (control group on a reverse-chronological feed, reach of legislators' tweets, abstract only); bandy (same holdback, impressions); guess (less time and less activity on the time-ordered feed, two errata unread); gauthier (engagement index per user, no split by hostile against friendly posts); piccardi and stray (no result for engagement by type of post; the stray note says those outcomes are not yet reported): all match. Brady sentences against the note and against the abstract opened at Europe PMC: 2,000 randomly assigned, an 8-week run spanning the 2024 election, three feeds, more intergroup, moralized, emotional and toxic content on the engagement feed, no significant change in users' own engagement: match; 0.51 percentage points (p = .012), lower for negative-valence and toxic posts, the classifier limit, the author-built ranker and US partisans on Bluesky: match the note (SI pp. 185-186, 58, 129, 131); note text holds no line on politicians (grep). Unit count from the author lists opened at Crossref for the four DOIs: rathje-2021 and kyrychenko-2024 share Sander van der Linden (same ORCID on both records); marks-2025 and kyrychenko-2024 share Kyrychenko and Roozenbeek and one independence_group; yu-2024 shares no author with any of them. The validator rule joins such links transitively, so the supporting list is 2 units, as the claim says; the validator printed 3 only because the field was missing. Field set on the kyrychenko-2024 note (librarian_fix_p8 there); the validator function now returns supporting 2, opposing 3, and no other claim or card changes its count. Lists: 5 distinct slugs exist, all verified true and status verified. Grade contested follows the rule: three parts of the sentence each rest on one unit. The history row carries date and reason. wording_check offline cross: 0 prose hits.", verdict: minor, fixed_in_place: "Three wording slips, no change of substance. Re-decided paragraph: the sentence that the validator counts three units is put in the past tense and says the field is now recorded and the count is two. Ranking bullet, search line: the list of what the other 16 notes are now also names the engineering report (covington-2016) and the survey experiments on stated sharing (kasper-2025), which fit none of the kinds listed. Crises bullet: the words same 2024 study pointed at the marks-2025 study while the 2024 study elsewhere in the file is yu-2024; it now reads the 2025 study, whose posts are from 2024.", unread: "brady-2026 main text (paywalled; the note rests on the abstract, the Supplementary Information and the peer review file); huszar-2022 and guess-2023 beyond their abstracts; the two guess-2023 errata."}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "narrow version split from moral-outgroup-content-spreads-further: Rathje 2021 (2,730,215 posts) is confirmed by an independent, preregistered study of 1,195,844 tweets with a different classifier (Yu 2024); no failed replication on US elite posts was found"}
  - {date: 2026-12-13, grade: contested, reason: "Second-key review. The sentence is wider than what the two independent sources share. Partisan accounts appear only in the 2025 study, which is linked to the Rathje group. Likes were measured only by Yu 2024; Rathje 2021 measured shares, retweets and reactions. The two agree only on shares of US politicians' posts."}
  - {date: 2026-12-26, grade: contested, reason: "re-decided after the librarian countersign failed the Ranking bullet, grade kept. Counted in independent units: supporting 2 (the 2021 and 2025 studies are joined through a co-author chain; the 2024 study is the second), opposing 3. Likes, partisan accounts that are not politicians, and the contrast of attack with praise each rest on one unit. The Bluesky Registered Report (brady-2026) randomizes the feed and records engagement, but does not measure this claim's contrast and joins neither list."}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "grade lowered from solid to contested; reasons in grade_history and in the body"
  notes:
    - "all five cited notes opened; abstracts of Rathje 2021 and Yu 2024 re-fetched at OpenAlex, Marks 2025 also; every number in the body is in those abstracts"
    - "a sentence limited to shares of US politicians' posts would meet the solid rule on Rathje 2021 plus Yu 2024"
skeptic_fix_r6:
  date: 2026-12-20
  agent: skeptic
  trigger: "work/gate5/r6-fixlist.md item 9: the body called yu-2024 'the large preregistered leg'. The yu-2024 note (Replication and critique) records that the engagement test was a registered open question, RQ1, with no predicted direction (pp. 806-807; OSF hn2f5), and that the registered supply hypothesis H1 was rejected (pp. 805, 813)."
  changes:
    - "Why this grade, Support paragraph. Old: 'the large preregistered leg'. New: 'the large leg', followed by the RQ1 status of the engagement comparison (pp. 806-807), the rejected H1 (pp. 805, 813), and 'a registered analysis, not a confirmed prediction'."
    - "grade_history entry of 2026-12-13 ('independent, preregistered study') left as written: it records the reason given on that date."
  grade_effect: "none. contested stands."
  status_change: "verified to draft; reviewer_agent cleared for a librarian countersign."
countersign_r6:
  date: 2026-12-20
  agent: librarian
  checked:
    - "The skeptic_fix_r6 change holds: the yu-2024 note records RQ1 as an open registered question (pp. 806-807) and H1 rejected (pp. 805, 813); 'the large leg' plus that scope is right."
    - "Lists: all 5 notes verified true with status verified. marks-2025 sits on both sides, as the body explains. Grade contested: allowed."
    - "Abstracts re-fetched 2026-12-20 at OpenAlex for rathje-2021 (doi 10.1073/pnas.2024292118) and yu-2024 (doi 10.1007/s11109-022-09850-x)."
  withheld:
    - line: "(paraphrased in countersign_r6b) the Rathje 2021 sentence giving the roughly two-to-one share ratio of out-group to in-group posts"
      location: "Why this grade, Support paragraph, second sentence (body line 39)."
      problem: "Shared a 9-token run with the Rathje 2021 abstract (run not repeated here)."
      fix: "Replace with: Out-group posts drew roughly double the shares of in-group posts."
    - line: "(paraphrased in countersign_r6b) the Yu 2024 sentence saying users liked and shared out-party attacks more than in-party praise"
      location: "Why this grade, Support paragraph, fourth sentence (body line 39)."
      problem: "Shared a 7-token run with the Yu 2024 abstract (run not repeated here)."
      fix: "Replace with: Users liked and shared politicians' attacks on the other party more often than their praise of their own."
  verdict: "withheld; status stays draft"
skeptic_fix_r6b:
  date: 2026-12-20
  agent: skeptic
  trigger: "countersign_r6 withheld two Support sentences for 7+ token runs shared with the Rathje 2021 and Yu 2024 abstracts."
  changes:
    - "Support, second sentence (Rathje 2021). Reworded to say out-group posts drew roughly double the shares of in-group posts. Same meaning and number (about twice, shares or retweets)."
    - "Support, fourth sentence (Yu 2024). Reworded to say users liked and shared politicians' tweets against the other party more often than their tweets in favour of their own. Same meaning; no number involved."
  run_check: "OpenAlex abstracts re-fetched 2026-12-20 for rathje-2021 (doi 10.1073/pnas.2024292118), yu-2024 (doi 10.1007/s11109-022-09850-x), marks-2025 (doi 10.1073/pnas.2512765122) and martin-gutierrez-2024 (doi 10.1038/s41598-024-65688-9). Script check: the body shares no run of 7 or more tokens with any of them."
  grade_effect: "none. contested stands."
  status_change: "stays draft; reviewer_agent empty for a librarian countersign."
countersign_r6b:
  date: 2026-12-20
  agent: librarian
  checked:
    - "Both reworded Support sentences hold against the notes: rathje-2021-outgroup-animosity (Key findings: out-group posts shared about twice as often as in-group posts) and yu-2024-partisanship-social-media (Key findings: audiences liked and shared out-party attacks more than in-party praise). Meaning and number unchanged."
    - "Rest of the body re-read against rathje-2021, yu-2024 (RQ1 open question, pp. 806-807; H1 rejected, pp. 805, 813), marks-2025 (62,118 posts, 484 accounts, crisis reversal), kasper-2025 (three experiments, N = 609, stated intention) and martin-gutierrez-2024 (community-level reverse in Spain). Every sentence matches."
    - "Lists: all 5 notes verified true with status verified. Grade contested: justified; the two independent sources agree only on shares of US politicians' posts, and the sentence also covers likes and non-politician partisan accounts."
    - "Run check: OpenAlex abstracts re-fetched 2026-12-20 for all five DOIs. Script check over the whole file, frontmatter included: no run of 7 or more tokens shared with any of them."
  own_record_fix: "countersign_r6.withheld held the two old sentences and their runs verbatim. Both quotes cut to a paraphrase; the runs are no longer repeated."
  verdict: "signed; status verified"
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T3: T3-14 (A1205)'
  opened:
  - 'library/frontier-2020s/milli-2025-engagement-divisive-content.md, read in full (verified: true, status verified, primary-study).'
  - 'https://api.openalex.org/works/doi:10.1093/pnasnexus/pgaf062 (200): abstract rebuilt; preregistered audit against a reverse-chronological baseline; is_retracted false. The 806 users and the 10-plus-10 tweet sample are from the note (Method, full text opened by the skeptic on 2026-12-14), not re-opened today.'
  changes:
  - 'Limits, Ranking bullet: the line that no source separates user choice from the feed is scoped to the two studies behind the claim, and the one audit that does separate them, for exposure, is added with its limits.'
  lists: 'unchanged. milli-2025 is in neither list: it measures what ranking shows, not likes or shares of out-party posts by politicians.'
  grade_effect: 'none; contested stands. The two independent supporting sources still agree only on shares of US politicians posts, as the second-key review found.'
  twins: 'python3 tools/twins.py --slug milli-2025-engagement-divisive-content: ledger copies in identity-first-sorting-by-feeds, algorithms-drive-polarization and moral-outgroup-content-spreads-further describe the audit the same way; none carries the old absence line.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
  pass_2:
    date: 2026-12-26
    task: 'phase 8 step 3, item 2: the librarian countersign failed this claim (work/countersign-ledger-fails.md, item 2; librarian_countersign_p8 above).'
    opened:
    - 'library/frontier-2020s/brady-2026-redesigning-algorithms-norms.md, read in full (verified: true; status verified; large-preregistered; group brady-lab-algorithm-norms).'
    - 'Europe PMC search API, query DOI:10.1038/s41586-026-10536-1 (200): abstract read; 2,000 participants, random assignment, 8 weeks that span the 2024 US presidential election; more intergroup, moralized, emotional and toxic content on engagement-based feeds; no significant change in users'' own engagement. Crossref record for the DOI (200): Nature 655(8124), 942-956, no update relation. OpenAlex (200): no abstract, is_retracted false. The nature.com article page answered 503.'
    - 'Notes read at Method, Key findings and Replication and critique: milli-2025-engagement-divisive-content, huszar-2022-algorithmic-amplification-politics, bandy-2023-marginally-abusive-exposure, guess-2023-feed-algorithms, gauthier-2026-x-feed-algorithm, piccardi-2025-feed-reranking, stray-2026-prosocial-ranking-challenge, bagchi-2024-algorithms-curb-misinformation; marks-2025-ingroup-solidarity-crises and kyrychenko-2024-social-identity-ukraine for the co-author chain. All verified: true; guess-2023, gauthier-2026 and kyrychenko-2024 have note status draft.'
    - 'OpenAlex abstracts re-fetched for 10.1073/pnas.2025334119, 10.1126/science.abp9364, 10.1038/s41586-026-10098-2, 10.1093/pnasnexus/pgaf062 and 10.1609/icwsm.v17i1.22123 (all 200): each design line in the bullet matches.'
    searched: 'library grep for reverse-chronological, chronological, time-ordered, newest-first, holdback, algorithmic feed, ranked feed, engagement-based, engagement-ranked and engagement ranking: 22 notes. Six compare a ranked feed with a time-ordered one. The matching line of each of the other 16 was read.'
    changes:
    - 'Limits, Ranking bullet: rewritten. The count of one audit was wrong, and so was the count of two proposed in the fails file: the library holds six comparisons of a ranked feed with a time-ordered one. They are sorted by what they measure. The Bluesky Registered Report is added with its abstract-level null, the supplementary 0.51-point result and three limits.'
    - 'Support: the sentence that the 2025 study shares co-authors with the Rathje group now gives the chain the marks-2025 note records (through kyrychenko-2024).'
    - 'New paragraph Re-decided on 2026-12-26, with the count in independent units.'
    - 'Would weaken it further, second bullet: the nearest design held is named.'
    lists: 'unchanged. brady-2026 is in neither list, for the reason milli-2025 is not: it does not measure engagement with out-party against in-party posts by politicians.'
    grade_effect: 'none; contested stands. Units: supporting 2 by the notes'' text (validator function independence_units: 3, because the Rathje link is not in a shares_authors_with field), opposing 3. Likes, non-politician accounts and the attack-against-praise contrast each rest on one unit.'
    twins: 'python3 tools/twins.py --slug brady-2026-redesigning-algorithms-norms, run 2026-12-26: 10 files. No copy of the count of one audit outside this file (repo grep for the phrase). The parent claim and the card engagement-ranking do not carry it. Nothing to hand off for this item.'
    status_change: 'none. Stays draft; reviewer_agent empty for a new librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [burton-2021-reconsidering-moral-contagion, brady-2025-moral-contagion-replication, klinger-2023-campaigns-uglier, bagchi-2024-algorithms-curb-misinformation, freiling-2025-industry-control-reply], thin_lines_changed: 1}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. rathje, yu, marks, kasper, martin-gutierrez, burton, brady-2025, klinger, kyrychenko, bagchi, freiling, rebasso and candia notes opened; abstracts of Yu, Klinger, Kyrychenko and Brady 2025 re-opened. 14,293 posts, 12 countries and the invasion turn match. The line that no third team has settled the nonsense-model dispute was tried: candia-2026 and rebasso-2026 do not rerun it, so it holds. Units: 2 for (Rathje with Marks; Yu), 3 against. Three parts of the sentence rest on one unit each, so contested stands. Fixed in place: the Country bullet now says which contrast is missing abroad, since the Ukraine study does compare hostile with in-group posts, between nations. wording_check --offline --cross: 0 prose hits.", verdict: minor}
---
## Why this grade

Parent claim: [[moral-outgroup-content-spreads-further]]

This is an association in engagement data. It is not a causal effect of wording and not a preference of the typical user.

Support. [[rathje-2021-outgroup-animosity]] analysed 2,730,215 Facebook and Twitter posts by news media and members of Congress. Out-group posts drew roughly double the shares of in-group posts. [[yu-2024-partisanship-social-media]] is the large leg: a different team, a different classifier, 1,195,844 tweets from 564 US politicians. Users liked and shared politicians' tweets against the other party more often than their tweets in favour of their own. The project was preregistered, but this engagement comparison was a registered research question, RQ1, that set no expected direction (pp. 806-807), while the registered supply hypothesis H1, that politicians post more attacks than praise, was rejected (pp. 805, 813) (yu-2024 note, Replication and critique). It is a registered analysis, not a confirmed prediction. [[marks-2025-ingroup-solidarity-crises]], preregistered, 62,118 posts by 484 partisan accounts in 2024, found out-group hostility is typically the dominant predictor. It adds no independent voice. Two of its authors also wrote [[kyrychenko-2024-social-identity-ukraine]], and that paper shares a co-author with the 2021 study (marks-2025 note, Replication and critique; author fields of the three notes).

Second-key review, 2026-12-13. The two independent sources overlap on less than the sentence says.

- Accounts. Both cover US politicians. Partisan accounts other than politicians appear only in the 2025 study, which is linked to the Rathje group. The 2021 study did include news media accounts, and found a weaker effect there.
- Outcome. Both measured shares or retweets. Only the 2024 study measured likes. The 2021 study measured reactions, not likes.
- Contrast. Only the 2024 study compares attacks on the out-party with praise of the in-party.

The part both confirm is narrower: US politicians' posts about the other party are shared more than their posts about their own. The sentence as written goes beyond that, so it is contested.

Re-decided on 2026-12-26, grade kept. The librarian countersign found that the Ranking bullet below undercounted the library. The count for the solid rule was redone in independent units.

- Supporting: three notes, two units. The 2021 study and the 2025 study are one unit, joined through the co-author chain named above. The 2024 study is the second unit and is filed as large and preregistered. The validator counted three units when this was written, because the link between the 2021 study and the 2025 study's group stood in the notes' text and not in a `shares_authors_with` field. The librarian recorded the field on the kyrychenko-2024 note later the same day, from the Crossref author lists, and the validator now counts two.
- Opposing: three notes, three units. One is stated intention, one is the crisis reversal inside a supporting study, one is another country.
- On a bare count, two units with one large preregistered study would meet the rule. The sentence does not, because three of its parts each rest on one unit: likes (the 2024 study), partisan accounts that are not politicians (the 2025 study), and the contrast of attack with praise (the 2024 study). In the 2024 study the engagement comparison was an open registered question, not a confirmed prediction.
- [[brady-2026-redesigning-algorithms-norms]] is large and preregistered, and it adds no unit to either side. It tests whether ranking changes what users engage with. It does not measure whether out-party posts by politicians draw more engagement than in-party posts. It stays out of both lists, as [[milli-2025-engagement-divisive-content]] does.

So the grade is contested, as before.

Limits and counter-evidence.
- Crises. The 2025 study, whose posts are from 2024, found in-group solidarity led after each party's July 2024 crisis. The claim excludes those periods.
- Users. [[kasper-2025-ingroup-outgroup-sharing]] ran three experiments, N = 609. US partisans said they would rather share posts favouring their own party. The outcome is stated intention, so it limits the claim to observed engagement; it does not refute it.
- Measure. The 2021 study counts out-group words, not attacks as such. Only the 2024 study compares attacks with praise directly, and it covers Twitter only.
- Method. Counting dictionary words in millions of posts can mislead. For moral wording, a related claim, [[burton-2021-reconsidering-moral-contagion]] found that such a model predicted sharing no better than a nonsense model. The original lab reports the opposite in a preregistered replication ([[brady-2025-moral-contagion-replication]]), and no third team has settled it. Burton and colleagues did not test the out-group result; the library note on them says the same doubt applies there. The 2024 study used machine learning in place of word counts, so it does not share that weakness in full.
- Country. The claim covers the United States only. Evidence from elsewhere is split, and none of it sets attacks on a rival party against praise of one's own, post by post. In 14,293 Facebook posts by parties in 12 European countries, negative campaigning drew more engagement than all other posts ([[klinger-2023-campaigns-uglier]]). In Ukraine, posts on news pages showed an out-group edge before the 2022 invasion and an in-group edge after it ([[kyrychenko-2024-social-identity-ukraine]], linked to the 2021 study). [[martin-gutierrez-2024-in-party-love]] found the reverse at community level in Spain.
- Ranking. Neither study behind this claim separates what users choose from what the feed puts in front of them. Six notes in the library hold the design that can: a ranked feed set against a time-ordered one. None of the six measures this claim's contrast (searched: library grep on 2026-12-26 for reverse-chronological, chronological, time-ordered, newest-first, holdback, algorithmic feed, ranked feed, engagement-based, engagement-ranked and engagement ranking: 22 notes matched. Six are linked in the three sub-points below. The other 16 are theory, critiques and commentary, an engineering report, observational studies, one set of survey experiments on stated sharing, companion studies with a different treatment, and two reranking trials against a platform default, [[piccardi-2025-feed-reranking]] and [[stray-2026-prosocial-ranking-challenge]], whose notes record no engagement by type of post).
  - Exposure only, three notes. An audit: set against a time-ordered baseline, Twitter's engagement ranking showed 806 US users more emotional posts hostile to the out-group, and the users did not prefer the political posts it picked ([[milli-2025-engagement-divisive-content]], Method; Key findings). It samples each user's own timeline, not politicians' posts as such, and it counts no likes or shares. Twitter's own experiment kept a random control group on a time-ordered feed. One study used it to compare the reach of elected legislators' tweets under the two feeds, by party; it reports reach, not likes or shares ([[huszar-2022-algorithmic-amplification-politics]], Method; Replication and critique; abstract only). Another used it to count impressions of marginally abusive posts ([[bandy-2023-marginally-abusive-exposure]], Method).
  - Overall activity, two notes. On Facebook and Instagram, users moved to a time-ordered feed spent less time on the platforms and were less active ([[guess-2023-feed-algorithms]], Key findings; abstract only; two errata unread). Critics add that Facebook made emergency ranking changes during that study, so its ranked feed may not be the usual one ([[bagchi-2024-algorithms-curb-misinformation]]; [[freiling-2025-industry-control-reply]]). On X, switching the ranked feed on raised engagement, measured as one index per user; the note says the paper does not split engagement by hostile against friendly posts ([[gauthier-2026-x-feed-algorithm]], Key findings).
  - Engagement by type of content, one note. A Registered Report on Bluesky assigned 2,000 US partisans at random to an engagement-ranked feed, a reverse-chronological feed or a third, redesigned feed for 8 weeks around the 2024 election ([[brady-2026-redesigning-algorithms-norms]], Method; abstract re-opened at Europe PMC on 2026-12-26). Per the abstract, the engagement-ranked feed served more intergroup, moralized and emotional posts and did not significantly change what users themselves engaged with. A supplementary model recorded in the note points the other way for one content type: engagement with intergroup posts was 0.51 percentage points higher than on the time-ordered feed (p = .012), while engagement with negative-valence and toxic posts was lower (note, Key findings; SI pp. 185-186; main text not read; the note says the two results still need reconciling). Three limits keep it from testing this claim. Its intergroup classifier marks posts about a social or political group and does not split attacks on the other party from praise of one's own (note, Key findings; SI p. 58 and p. 129). The authors built the ranker, so it is no platform's production system (note, Method; Replication and critique). Its subjects are US partisans using Bluesky, and the note records no analysis of politicians' posts (searched: note text for politician, legislator, Congress and elite, no match).

  So ranking can raise what people see and how much they do. The one randomized test of engagement by type of content is mixed and does not measure this claim's contrast. Whether ranking produces the engagement edge in this claim is still not tested by any note in the library (searched: the same 22 notes).

## What would change the grade

Up to solid:
- An independent team finding the same edge for US partisan accounts that are not politicians, and for likes.
- Or cut the sentence to the part that passes now: posts by US politicians about the other party are shared more than posts about their own party.

Would weaken it further:
- A preregistered study of US politicians' posts on a current platform that finds no engagement edge for out-party posts outside crises.
- Evidence that the edge disappears in chronological feeds, which would make it a ranking artefact. The nearest design held is the Bluesky Registered Report ([[brady-2026-redesigning-algorithms-norms]]): it has the two feeds and the engagement records, and lacks the split of attack from praise and the politicians' posts. The same comparison run on politicians' posts, with that split, would be the test.
- A re-analysis showing the edge comes from a few accounts or from the classifiers used.

Wider claim to solid:
- For ordinary users: a field experiment that randomises out-party wording and measures real shares.
- For other countries: a preregistered non-US test that compares out-party attacks with in-party praise, per post.
