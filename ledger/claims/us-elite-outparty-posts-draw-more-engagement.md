---
id: us-elite-outparty-posts-draw-more-engagement
type: claim
claim: Posts by US politicians and partisan accounts that target the other party draw more likes and shares than posts that favour their own party, outside party crises
grade: contested
supporting: [rathje-2021-outgroup-animosity, yu-2024-partisanship-social-media, marks-2025-ingroup-solidarity-crises]
opposing: [kasper-2025-ingroup-outgroup-sharing, marks-2025-ingroup-solidarity-crises, martin-gutierrez-2024-in-party-love]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-20
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one changed bullet (Ranking). Milli sentences against the milli-2025 note (Method; Key findings): preregistered audit against a reverse-chronological baseline, 806 US users, more emotional posts hostile to the out-group, users did not prefer the political posts the ranking chose: match. The two absence statements in the bullet compared with the library: grep for notes that randomise or audit a feed against a time-ordered one. Lists: 5 distinct slugs exist, all verified true; units supporting 3, opposing 3. wording_check offline cross: 0 prose hits.", verdict: fail, reasons: "The rewritten bullet says one audit in the library separates what users choose from what the feed shows, for exposure and not for engagement. The library holds a second such study that does measure engagement: brady-2026-redesigning-algorithms-norms, a Registered Report on Bluesky that assigned users at random to an engagement-based or a reverse-chronological feed for 8 weeks and recorded their own engagement by content type (note, Method; Key findings, RQ3: null in the abstract, 0.51 percentage points more engagement with intergroup content in a supplementary model). It does not split attacks on the other party from praise of one's own, so the last sentence of the bullet still holds; the count of one and the words for exposure and not for engagement do not. Grade contested is not disputed. Exact correction is in work/countersign-ledger-fails.md, item 2."}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "narrow version split from moral-outgroup-content-spreads-further: Rathje 2021 (2,730,215 posts) is confirmed by an independent, preregistered study of 1,195,844 tweets with a different classifier (Yu 2024); no failed replication on US elite posts was found"}
  - {date: 2026-12-13, grade: contested, reason: "Second-key review. The sentence is wider than what the two independent sources share. Partisan accounts appear only in the 2025 study, which is linked to the Rathje group. Likes were measured only by Yu 2024; Rathje 2021 measured shares, retweets and reactions. The two agree only on shares of US politicians' posts."}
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
---
## Why this grade

Parent claim: [[moral-outgroup-content-spreads-further]]

This is an association in engagement data. It is not a causal effect of wording and not a preference of the typical user.

Support. [[rathje-2021-outgroup-animosity]] analysed 2,730,215 Facebook and Twitter posts by news media and members of Congress. Out-group posts drew roughly double the shares of in-group posts. [[yu-2024-partisanship-social-media]] is the large leg: a different team, a different classifier, 1,195,844 tweets from 564 US politicians. Users liked and shared politicians' tweets against the other party more often than their tweets in favour of their own. The project was preregistered, but this engagement comparison was a registered research question, RQ1, that set no expected direction (pp. 806-807), while the registered supply hypothesis H1, that politicians post more attacks than praise, was rejected (pp. 805, 813) (yu-2024 note, Replication and critique). It is a registered analysis, not a confirmed prediction. [[marks-2025-ingroup-solidarity-crises]], preregistered, 62,118 posts by 484 partisan accounts in 2024, found out-group hostility is typically the dominant predictor. It shares co-authors with the Rathje group and adds no independent voice.

Second-key review, 2026-12-13. The two independent sources overlap on less than the sentence says.

- Accounts. Both cover US politicians. Partisan accounts other than politicians appear only in the 2025 study, which is linked to the Rathje group. The 2021 study did include news media accounts, and found a weaker effect there.
- Outcome. Both measured shares or retweets. Only the 2024 study measured likes. The 2021 study measured reactions, not likes.
- Contrast. Only the 2024 study compares attacks on the out-party with praise of the in-party.

The part both confirm is narrower: US politicians' posts about the other party are shared more than their posts about their own. The sentence as written goes beyond that, so it is contested.

Limits and counter-evidence.
- Crises. The same 2024 study found in-group solidarity led after each party's July 2024 crisis. The claim excludes those periods.
- Users. [[kasper-2025-ingroup-outgroup-sharing]] ran three experiments, N = 609. US partisans said they would rather share posts favouring their own party. The outcome is stated intention, so it limits the claim to observed engagement; it does not refute it.
- Measure. The 2021 study counts out-group words, not attacks as such. Only the 2024 study compares attacks with praise directly, and it covers Twitter only.
- Country. [[martin-gutierrez-2024-in-party-love]] found the reverse at community level in Spain. Nothing here extends beyond the United States.
- Ranking. Neither study behind this claim separates what users choose from what the feed puts in front of them. One audit in the library does so, for exposure and not for engagement. Set against a time-ordered baseline, Twitter's engagement ranking showed 806 US users more emotional posts hostile to the out-group, and the users did not prefer the political posts it picked ([[milli-2025-engagement-divisive-content]], Method; Key findings). It samples each user's own timeline, not politicians' posts as such, and it counts no likes or shares. So ranking can raise what is seen; whether it produces the engagement edge in this claim is not tested by any note in the library.

## What would change the grade

Up to solid:
- An independent team finding the same edge for US partisan accounts that are not politicians, and for likes.
- Or cut the sentence to the part that passes now: posts by US politicians about the other party are shared more than posts about their own party.

Would weaken it further:
- A preregistered study of US politicians' posts on a current platform that finds no engagement edge for out-party posts outside crises.
- Evidence that the edge disappears in chronological feeds, which would make it a ranking artefact.
- A re-analysis showing the edge comes from a few accounts or from the classifiers used.

Wider claim to solid:
- For ordinary users: a field experiment that randomises out-party wording and measures real shares.
- For other countries: a preregistered non-US test that compares out-party attacks with in-party praise, per post.
