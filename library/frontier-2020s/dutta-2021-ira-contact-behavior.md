---
id: dutta-2021-ira-contact-behavior
type: source-note
title: "Analyzing Twitter Users' Behavior Before and After Contact by the Russia's Internet Research Agency"
authors: ["Dutta, Upasana", "Hanscom, Rhett", "Zhang, Jason Shuo", "Han, Richard", "Lehman, Tamara", "Lv, Qin", "Mishra, Shivakant"]
year: 2021
venue: "Proceedings of the ACM on Human-Computer Interaction, 5(CSCW1), Article 90, 1-24"
doi_or_url: 10.1145/3449164
verified: true
verified_via: https://api.crossref.org/works/10.1145/3449164
verified_on: 2026-12-20
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
opened:
  - 'https://api.crossref.org/works/10.1145/3449164 (200): title, seven authors, volume 5, issue CSCW1, pages 1-24, issued 2021-04-13, type journal-article, no update-to entry. The Crossref title reads "by the Russia''s"; the paper''s own title line reads "by Russia''s".'
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200): OpenAlex W3047455070, same seven authors, abstract rebuilt and read, is_retracted false, open-access copy listed at arXiv 2008.01273.'
  - 'https://arxiv.org/pdf/2008.01273v2 (200, 5,933,487 bytes): full text, dated 15 Feb 2021, carrying the CSCW1 Article 90 header; converted with pdftotext and read from the first page to the Conclusions. Page locators below are the labels printed on that file (90:1 to 90:22).'
  - 'https://api.crossref.org/works?filter=updates:10.1145/3449164 (200): 0 results.'
  - 'https://api.openalex.org/works?filter=cites:W3047455070 (200): 27 citing works, titles screened; abstracts opened for doi 10.1145/3487351.3492718 and doi 10.37016/mr-2020-217.'
run_check: 'Body, lower-case letter-and-digit tokens, quoted span removed, against the arXiv v2 full text (line-break hyphens rejoined) and the OpenAlex abstract: no shared run of 7 words.'
note_on_scope: 'Owner rule for phase 8 allows this one new library note (HANDOFF.md W57).'
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-theorist-1-handoffs, For the librarian (stale Cards line)'
  opened:
  - 'No page: repository check only (grep for the slug in map, ledger, cases and frontier on 2026-12-20).'
  changed:
  - 'Cards that depend on it: the line that no card cites the note is replaced by the files that cite it now.'
skeptic_resign_p8: {date: 2026-12-26, checked: "New note, checked from scratch on 2026-12-26. Record: Crossref 10.1145/3449164 (title, seven authors, volume 5, issue CSCW1, pages 1-24, issued 2021-04-13, no update-to) and OpenAlex W3047455070 (not retracted). Full text: arXiv 2008.01273v2 fetched (5,933,487 bytes, 24 pages) and read from the title to the Conclusions. Every count, mean, percentage, P value and page locator in Method and Key findings matches the text; the three sums marked as the librarian's arithmetic were recomputed (1,839; 3,056 before and 2,698 after the 358 removals; 4,895; 34.9%). Design statements confirmed: baseline users have no before-and-after values and are compared by Kolmogorov-Smirnov test over January 2009 to December 2016 and 2014 to 2016 only (pp. 90:9, 90:17); no step that checks the baseline for IRA contact is described; no correction for multiple tests is mentioned; the authors disclaim causality (p. 90:4; Limitations, p. 90:21). The quote is exact, 13 words, the only one. Later items: Crossref updates filter 0 results; OpenAlex 27 citing works, titles screened, no replication, critique or correction; the Wang 2021 abstract (10.1145/3487351.3492718) says what the note reports and shares four authors. Statements about bail-2020 and eady-2023 match those notes. Cards line matches a grep of map, ledger and cases. wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "What it changes in the map: the count is scoped to posting behaviour; the two follow-behaviour outcomes of bail-2020, both null, are named from its full text and added to the safe statement"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "bail-2020 full text PMC6955293 opened: two behavioural outcomes read from Twitter accounts (number of political accounts followed; percentage of them that share the party of the user), no significant association with any of the 6 outcomes, about one month between waves. The narrowed count and the safe statement match", verdict: pass}
---
## Thesis
Twitter users whom Internet Research Agency (IRA) accounts had retweeted, replied to and mentioned posted more, and named the two 2016 candidates more, in the months after first contact than in the months before. The authors present this as a correlation and say the study cannot show that contact caused the change (p. 90:4; Limitations, p. 90:21).

## Method
An observational study of public tweet histories. No survey, no randomization.

- **Source of IRA accounts.** Twitter's released data set, unhashed version: 3,479 accounts and 8,768,633 tweets dated May 2009 through June 2018 (Data Collection, p. 90:5).
- **Who counts as contacted.** A user whom an IRA account replied to, retweeted or mentioned. That gives 837,688 non-IRA users reached in at least one way. The study keeps only the 15,929 reached in all three ways, the most heavily contacted (p. 90:5). The contact is the IRA account's act. The user need not have seen it.
- **Filters.** 2,873 inaccessible accounts dropped, leaving 13,056: 6,565 with under 5,000 followers ("low") and 6,491 with 5,000 or more ("high") (p. 90:6). Tweet histories were scraped for 5,001 low and 5,712 high accounts (p. 90:6). Removed after that: accounts with a Botometer score of 0.4 or more (151 low, 182 high), accounts with under 75% of tweets in English (2,792 low, 2,474 high), and accounts with no tweet on file before first contact (219 low, 358 high) (pp. 90:7 to 90:8). English is the stand-in for being American.
- **Final groups (Table 1, p. 90:8).** Low: 1,839 users, 578 who engaged back (mentioned or replied to an IRA account) and 1,261 who did not. High: 3,056 users, 430 engaged back and 2,626 not. Four groups in all. My arithmetic: the low filters reconcile to 1,839; the high filters give 3,056 before the 358 removals and 2,698 after, so the printed high total does not reconcile.
- **Window.** Day zero is each user's first IRA contact. Behaviour is charted for 12 months each side, in 31-day months (Method, p. 90:8). The tests, means and medians use only six months each side (Results, p. 90:10). The tests include only users active for at least 6 months before contact (p. 90:9).
- **Outcomes (p. 90:9).** Six per user and month: tweets posted (own tweets and replies; retweets and favourites left out because the scraper could not recover old ones); mean VADER sentiment on a scale from -1 to 1; tweets tagging @realDonaldTrump; tweets tagging @HillaryClinton; mean sentiment of each of those two sets.
- **Before-and-after test.** Paired Wilcoxon test inside each contacted group, at the 0.05 level (p. 90:9).
- **Baseline.** Random numeric ids were tried until four American accounts opened no later than 2014 turned up. Their followers, and followers of followers, were collected by snowball sampling into a list of over three million usernames. The list was shuffled, the first 10,000 went through the same filters, and 8,023 remained (p. 90:8). The text says these users had no IRA contact (p. 90:9). It describes no step that checks this.
- **What the baseline is compared on.** Baseline users have no contact date, so they have no before and after. Each contacted group is set against the baseline with a Kolmogorov-Smirnov test on monthly values over calendar spans: January 2009 to December 2016, and 2014 to 2016 (p. 90:9; p. 90:17). This compares levels across calendar time. It is not a control for the change after contact.

## Key findings
All numbers below are from the Results section of the opened full text. Percentages are the paper's. They do not equal the change between the two printed means (my arithmetic: 430.02 to 579.89 is about 35%, printed as 26.02%), and the paper does not say how they were computed.

- **Tweet volume rose in all four groups (p. 90:11).** Low, engaged: 430.02 to 579.89 tweets a month (printed 26.02%, P = 3.56e-14). Low, not engaged: 365.99 to 395.38 (15.43%, P = 1.23e-5). High, engaged: 804.24 to 993.09 (15.96%, P = 1.02e-5). High, not engaged: 546.48 to 618.39 (9.83%, P = 3.83e-12).
- **Overall sentiment moved very little (p. 90:11).** Low, engaged: 0.023 to 0.015 (P = 0.0001). Low, not engaged: 0.049 to 0.05 (P = 0.62, not significant). High, engaged: 0.022 to 0.019 (P = 0.024). High, not engaged: 0.092 to 0.088 (P = 0.01). The largest shift is 0.008 on a scale that runs from -1 to 1.
- **Trump tags rose in all four groups (p. 90:12).** Monthly means: low engaged 6.92 to 16.75; low not engaged 2.96 to 5.27; high engaged 10.46 to 30.79; high not engaged 1.62 to 5.74. Printed changes: 65.51%, 27.93%, 94.72% and 145.82%.
- **Clinton tags rose in all four groups (p. 90:13).** Monthly means: low engaged 2.24 to 4.41; low not engaged 0.86 to 1.28; high engaged 2.89 to 9.35; high not engaged 0.68 to 1.82. Printed changes: 55.44%, 14.75%, 101.62% and 67.4%.
- **Sentiment of candidate tweets mostly did not change.** For Trump tags only one group changed significantly, the high not-engaged group, and it became more positive: 0.019 to 0.029, P = 0.003 (p. 90:13). For Clinton tags the text is not consistent with itself about which high group changed (pp. 90:14 to 90:15; Fig. 15), so no result is recorded here.
- **Engaged users changed more on most count measures, not all.** Among high-follower users the not-engaged group shows the larger printed rise in Trump tags (p. 90:20).
- **Follower count made no clear difference (RQ3, p. 90:20).**
- **When contact happened.** First contacts peaked in 2015 (p. 90:15; Fig. 16). The median user was contacted 8 times, and the mean gap from first to last contact was 503.67 days (p. 90:16). So "after first contact" is a period of repeated contact, and for many users it overlaps the 2016 campaign.
- **Against the baseline (pp. 90:17 to 90:18; Table 2).** Every contacted group differed from the baseline on every measure in both calendar spans, with one exception: sentiment of Trump tags for high not-engaged users in 2014 to 2016 (p = 0.29). Contacted users tweeted more, tagged the candidates more even as a share of their tweets, and were more negative. Baseline users' candidate tags also rose as the election approached (p. 90:18).

## Replication and critique
No retraction, correction or direct replication found (searched: Crossref update-to field and updates filter for this DOI, 0 results; OpenAlex is_retracted false; OpenAlex works citing W3047455070, 27 titles screened, 2026-12-20). A later conference paper sharing four of the authors runs a similar before-and-after comparison for misinformation exposure and reports that exposed users already differed from baseline users before exposure (doi 10.1145/3487351.3492718, abstract only, no note, not support).

The authors' own limits (Limitations, pp. 90:21 to 90:22): "We have been careful not to claim cause and effect in this research." General rises in tweeting, negativity and candidate mentions over the period could explain the changes. Retweets and favourites are missing. Nationality is unknown; English is a proxy. Sentiment is not attitude, and the target of a tweet's tone is unclear. The baseline is not matched on topic, and four seed accounts may bias it.

Limits the design adds, on my reading of the full text:

- The baseline does not answer the election-calendar rival. It is compared on levels over calendar years, not on change around a contact date, and its own candidate tags rose toward the election. No difference-in-differences is run.
- The baseline comparison shows that heavily contacted users were a different kind of user: heavier, more political, more negative tweeters across 2009 to 2016. That fits selection of targets as much as influence.
- First contact depends on the user's own activity, since an IRA account can only retweet or reply to a tweet that exists. A peak just after day zero may partly reflect when contact tends to happen. The paper does not test this.
- Engaging back is the user's choice, so the engaged versus not-engaged gap is self-selected.
- Twenty-four paired tests at the 0.05 level are reported with no correction for multiple tests mentioned.
- Two internal inconsistencies are noted above: the high-follower total and the Clinton sentiment paragraph.

Beside the library's two individual-level studies:

- [[bail-2020-ira-twitter-attitudes]] is a survey panel of 1,239 partisans over one month in late 2017 and finds no substantial change on 6 measures of attitudes and behaviour. Dutta and colleagues cite it and argue that strong partisans are hard to move, and that their own population is broader and watched for longer (p. 90:2; p. 90:4). The two do not measure the same thing. This paper has no attitude or vote measure, and its users were picked for heavy contact; 3,056 of the 4,895 in Table 1 (my sum) had 5,000 or more followers.
- [[eady-2023-ira-exposure-2016]] joins 2016 feed exposure to survey answers and finds no meaningful link to attitudes, polarization or vote, with exposure concentrated on a small set of users. The baseline result here points the same way on selection: the contacted were unusual users to begin with.

Net: the two nulls on attitudes and vote stand untouched. On posting behaviour this paper reports an association after contact, with no control for the calendar. It is not evidence that troll contact changed opinions. The aggregate claim in [[ruck-2019-ira-twitter-polls]] gains nothing from it.

## What it changes in the map
It is the library's only individual-level study of posting behaviour after troll contact, and it narrows what the nulls cover. It is not the only one with on-platform behaviour. Two of the six outcomes in [[bail-2020-ira-twitter-attitudes]] were read from respondents' Twitter accounts: how many political accounts they followed, and what share of those accounts sided with their own party. Neither showed a significant link with IRA interaction over one month (Bail full text, PMC6955293, opened 2026-12-30). The safe statement is: no measured shift in attitudes, in vote or in whom users follow; a before-and-after rise in posting and candidate mentions among heavily contacted users, causally uninterpreted. It also supplies a design lesson for any contact or exposure study: a baseline helps only if it is compared on change around the same dates.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[propaganda]]`, `[[synthetic-consensus]]`; claims: `[[troll-farms-shift-opinion]]`; cases: `[[ira-troll-farm-2016]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[bail-2020-ira-twitter-attitudes]]`, `[[eady-2023-ira-exposure-2016]]`, `[[howard-2018-ira-polarization-report]]`, `[[mueller-2019-russian-interference-report]]`, `[[ruck-2019-ira-twitter-polls]]`, `[[ssci-2019-russian-social-media]]`.

As of 2026-12-20 the card [[synthetic-consensus]], the ledger claim [[troll-farms-shift-opinion]] and the case [[ira-troll-farm-2016]] cite it. Candidate: [[propaganda]].
