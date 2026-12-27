---
id: influencers-start-cascades
type: claim
claim: A few special influencers start most cascades
grade: contested
supporting: [aral-2012-influential-susceptible, banerjee-2013-diffusion-microfinance, beaman-2021-network-targeting, deverna-2024-superspreaders-low-credibility]
opposing: [watts-2007-influentials, bakshy-2011-everyones-influencer, goel-2016-structural-virality, cha-2010-million-follower-fallacy, kim-2015-network-targeting-trial]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; two changed passages. New Kim sentences against the kim-2015 note (frontmatter; Method; Replication and critique): registered cluster randomised trial (NCT01672580), 32 Honduran villages, 5,773 people, outcome is uptake by the whole village, one group, no independent replication, typed large-preregistered and listed as opposing: match. The narrowed line (no replication, meta-analysis or large preregistered study supports the claim) agrees with the types of the three supporting notes. Beaman rewording against the beaman-2021 note: 200 villages, Malawi: same meaning. Lists: 8 slugs exist, all verified true (goel-2016 reads draft pending the g-k signatures). Units: supporting 3, opposing 3. Grade contested follows. No grade change. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "replaced 'in a stable way', which the Aral and Walker abstract does not state, with the traits it does report"
    - "added that the Goel result partly favours the claim, as its source note says"
    - "red-team 2026-12-13: the file said Beaman 2021 had no note; it has one, now linked and listed as supporting"
    - "red-team 2026-12-13: added the randomized trial kim-2015-network-targeting-trial, already in the library, where seeding the most connected villagers did no better than random seeding; it was missing from the opposing side"
    - "red-team 2026-12-13, minor: the Aral and Walker abstract ties age and marital status to susceptibility, not to influence; sentence corrected"
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T3: T3-11 (A1103)'
  opened:
  - 'library/bench/kim-2015-network-targeting-trial.md, read in full (verified: true, status verified, evidence_type large-preregistered, group christakis-fowler-honduras).'
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25952354&rettype=abstract&retmode=text (200): cluster randomised trial, NCT01672580, 32 villages, 5773 people, endpoint is the share of products redeemed by the whole village; high-degree seeding no better than random for either product.'
  - 'Frontmatter of all 8 listed notes: evidence_type is primary-study or theory for 7; kim-2015 is the only large-preregistered one; none is a replication or meta-analysis.'
  changes:
  - 'Why this grade, Not solid paragraph: the line that no large preregistered study sat on either side contradicted the opposing list. It now says none supports the claim, names the registered trial on the opposing side, and states what that trial measures.'
  - 'Seeding paragraph: one 8-token run shared with the beaman-2021 abstract reworded; no fact changed.'
  lists: unchanged.
  grade_effect: 'none; contested stands. Solid rule re-applied to supporting: three primary studies, no replication, meta-analysis or large preregistered study.'
  twins: 'python3 tools/twins.py --slug kim-2015-network-targeting-trial: one card, map/4-collective-dynamics/networks/network-degree-and-hubs.md, already calls it a registered cluster randomised trial; no other ledger file cites it.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [alexander-2022-seeding-urban-india, van-den-bulte-2001-medical-innovation-revisited, deverna-2024-superspreaders-low-credibility, grinberg-2019-fake-news-twitter, baribi-bartov-2024-supersharers, goel-2012-diffusion-structure], thin_lines_changed: 2, r3_fix: {date: 2026-12-27, added: [deverna-2024-superspreaders-low-credibility, grinberg-2019-fake-news-twitter, baribi-bartov-2024-supersharers, goel-2012-diffusion-structure], changed: "after the librarian fail in work/r3-countersign.md: the no-direct-test line was false; the nearest held study of the strong form added and listed as supporting, with two neighbours and one paper of the Watts group in the body only"}, note: "the 2026-12-20 and 2026-12-26 records above call kim-2015 large-preregistered; its note is typed primary-study since the late registration was found on 2026-12-26, and the body follows the note"}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff HEAD and 81371a7 read against the fail in work/r3-countersign.md: cured. deverna-2024 (10% sample, top 10 about 34%, top 1,000 or 0.25% 73 to 78%, ranking on two months, retweets not cascades), goel-2012, grinberg-2019 and baribi-bartov-2024 match their notes; abstracts of deverna-2024 and goel-2012 opened at OpenAlex, not retracted. Four opposing papers as one line: right by author lists. Units 4 for, 3 against; contested. wording_check offline cross: 0 prose hits.", verdict: pass}
---
## Why this grade

The claim bundles three statements. Influential people exist. Seeding them helps. They start most cascades. The first two have support. The third has one near test, for one kind of content on one platform.

Support for the weak forms. [[aral-2012-influential-susceptible]] randomized exposure among 1.3 million Facebook users. Influence differed by sex: men were more influential than women. Susceptibility differed by age and marital status. Influential people clustered together and were less susceptible than others. It does not count cascades. [[banerjee-2013-diffusion-microfinance]] studied 43 villages in India. The network position of the first informed people predicted later adoption. Non-participants still carried about one-third of the spread.

Nearest to the strong form. [[deverna-2024-superspreaders-low-credibility]] used a 10% sample of public tweets from 2020 and ranked accounts on January and February. Over the next eight months, the top 10 were the source of about 34% of the low-credibility content that got retweeted. The top 1,000, 0.25% of those who posted, were the source of 73 to 78% (note, Key findings). So a very small set, named in advance, supplied most of it. Three limits. It counts retweets of posts an account originated, not cascades. It covers listed low-credibility sources only. The set includes news outlets and pundits with large followings, so it fits broadcasting as well as it fits a spark. Two studies of voter panels find sharing of such content just as top-heavy, but they count who shared, not who started ([[grinberg-2019-fake-news-twitter]] and [[baribi-bartov-2024-supersharers]], one line of work).

Opposition to the strong form. [[watts-2007-influentials]] is simulation only. Under most conditions tested, large cascades came from a critical mass of easily influenced people. [[bakshy-2011-everyones-influencer]] tracked 74 million diffusion events from 1.6 million Twitter users. Large accounts produced the largest cascades on average. Predicting which user would produce one was unreliable. [[goel-2016-structural-virality]] studied a billion events. Popularity came mostly from the size of the largest broadcast. Long person-to-person chains were rare. This cuts both ways: a few very large accounts do account for much of the reach. An earlier paper on seven online domains found that even in the largest cascades most adoption often sat within one step of a few dominant people ([[goel-2012-diffusion-structure]]). All four share one research group and count as one line. [[cha-2010-million-follower-fallacy]] is independent. Follower count alone said little about who gets retweeted.

Big accounts matter as broadcasters. That is closer to mass media than to one spark lighting a chain. [[katz-1955-personal-influence]] is the historical origin. Its content was read from a secondary page only, so it is not counted as evidence. A classic field case for personal influence, doctors taking up a new drug, lost its contagion effect once the makers' marketing was controlled ([[van-den-bulte-2001-medical-innovation-revisited]]).

Not solid: no replication, meta-analysis or large preregistered study supports the claim. The strongest design in the lists is on the opposing side. [[kim-2015-network-targeting-trial]] is a cluster randomised trial in 32 Honduran villages with 5,773 people (note, Method). It was registered late: the record was first submitted six days after the last village was treated, so it does not count as preregistered. It compares seeding rules by how much of a product a whole village took up. It does not count who started which chain, so it tests the seeding form of the claim and not the cascade form. Its null for the best connected comes from one group, and no independent replication of it is in the library (note, Replication and critique). Not dead: randomized and field evidence shows that who is seeded matters.

Seeding trials are mixed on who the right seeds are. Hinz and colleagues (2011, doi 10.1509/jm.10.0088, abstract opened on OpenAlex, no note yet) found that seeding well-connected people worked best in two small field experiments and in a campaign with more than 200,000 customers. They reached more people but did not persuade better. [[beaman-2021-network-targeting]] found that targeting network-central farmers mattered in a 200-village field experiment in Malawi. Against this, [[kim-2015-network-targeting-trial]] randomized seeding rules across villages in Honduras. Seeding the people with the most ties did no better than random seeding for either product tested. Seeding friends named by random villagers did beat random seeding for one product. Two later trials from the same group again favour friend nomination, in 50 Mumbai buildings ([[alexander-2022-seeding-urban-india]]) and in 176 Honduran villages (2024, recorded in the kim-2015 note, no note of its own). They are not independent, and the Mumbai trial had no arm for the most connected people. So who is seeded matters, but the most connected people are not reliably the best seeds.

## What would change the grade

Up to solid, for the weak form only (seeding central people raises adoption):
- A source note for the Hinz field study above, plus one more randomized seeding trial from another team in which chosen central seeds beat random seeds. The null for high-degree seeds in [[kim-2015-network-targeting-trial]] would also need an explanation.

Up to solid for the claim as stated:
- A census of cascades on at least two platforms showing that a small, identifiable set of accounts starts most large ones, and that the set can be named in advance. [[deverna-2024-superspreaders-low-credibility]] does part of this, for one platform, one class of content and retweets in place of cascades.

Down to dead:
- Randomized seeding trials from two or more teams in which random seeds, or a few more random seeds, match chosen influentials. [[kim-2015-network-targeting-trial]] is one such result for high-degree seeds.
- Platform data showing that the accounts behind large cascades change from one period to the next with no stable set. For low-credibility content the DeVerna study points the other way: accounts ranked on two months of data still supplied most of it over the next eight.
