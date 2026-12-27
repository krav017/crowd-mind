---
id: haroon-2023-youtube-audit
type: source-note
title: "Auditing YouTube's recommendation system for ideologically congenial, extreme, and problematic recommendations"
authors: ["Haroon, Muhammad", "Wojcieszak, Magdalena", "Chhabra, Anshuman", "Liu, Xin", "Mohapatra, Prasant", "Shafiq, Zubair"]
year: 2023
venue: "Proceedings of the National Academy of Sciences, 120(50), e2213020120"
doi_or_url: 10.1073/pnas.2213020120
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2213020120
verified_on: 2026-12-27
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3: {date: 2026-12-27, checked: "Opened: Crossref and OpenAlex records for the DOI; full text PMC10723127 through the BioC API (main text, footnotes, Table 1, reference list) and through the Europe PMC fullTextXML, which keeps the math; PubMed 38051772 (no comment or correction link); arXiv API record 2203.10666; OpenAlex abstracts of the four outside audits; the three held notes cited. Every sentence of Thesis, Method and Key findings compared with the text: all numbers match, and 22,146 of 1,535,263 is 1.44%. Europe PMC confirms what the BioC text drops: the scale runs from -1 to +1 with cuts at -0.6, -0.2, +0.2 and +0.6. Later-items search repeated at OpenAlex (4 hits, none about this paper). Absence lines repeated by grep (prereg, intervention, held authors, files naming the study): hold. Author lists compared; unit computed with tools/validate.py: alone. wording_check plain and cross: 0 prose hits. Fixed in place: the single-channel side run had over thirty accounts for MSNBC and over thirty for Fox News, not over thirty in all. Not in the note, for the librarian: Europe PMC prints the very-right exposure as 1.7x at depth 1 and 1.3x at depth 20 beside the sentence on a 37% rise; the note uses only that sentence and the Discussion, which agree with it.", verdict: minor}
---
## Thesis
Bot accounts with a fixed viewing history show what YouTube's recommender offers when no human is choosing. The recommender gave partisan accounts mostly videos from their own side, and still some from the other side. Along the up-next chain the videos grew only slightly more extreme. The share of recommendations from channels on outside lists of extremist, conspiracy and other problem channels did grow, most for far-right accounts. The paper measures what is offered. It does not measure what people click, watch or come to believe, and the authors say so.

## Method
An audit with automated browser accounts, which the paper calls sock puppets. No people took part.

- Training. Each account was assigned one of five slant classes, from very left to very right. It watched 100 videos drawn at random from that class, 30 seconds each (Materials and Methods, Training sock puppets).
- Testing. After training, the team saved the account's homepage recommendations. Then the account started from one of the training videos and kept taking the up-next video, as autoplay would (Materials and Methods, Testing sock puppets). The analysis follows this chain to depth 20 (Results, Up-Next Recommendations).
- Size. 100,000 accounts. They watched 9,930,110 videos in training and 5,393,820 in testing, 15,323,930 in all. The data hold 399,935 distinct videos from 120,073 channels (Table 1).
- Slant per video, not per channel. The team collected tweets that mention a video and checked which well-known partisan figures the tweeting accounts follow. A video got a score only when more than 12 such figures were involved. The score runs from very left to very right, with ends at minus 1 and plus 1, and is cut into the five classes (Materials and Methods, Estimating video ideology; the PMC text drops the minus signs and the class cut-offs).
- Problem channels. Two earlier lists, 4,150 channels in all. The labels IDW, Alt-right and Alt-lite come from [[horta-ribeiro-2020-youtube-radicalization]]. The labels AntiSJW, Conspiracy, MRA, ReligiousConservative, Socialist, QAnon and WhiteIdentitarian come from a list by Ledwich and Zaitsev (Results, Radicalization via Recommendations). No listed channel was used in training (same section).
- No login. The accounts were not signed in to Google, since sign-in needs phone verification. Personalization therefore rested on browser cookies and the watch history (footnote to Testing sock puppets).
- Two side runs. In the first, over thirty accounts were trained on MSNBC videos only and over thirty on Fox News videos only. In the second, over thirty accounts were trained on a mix in which very left and very right videos each made up 40% and center videos 20% (Results, Additional Analyses).
- Not an experiment on users and not preregistered as far as the main text shows (searched the PMC text for `prereg` and `pre-reg`: none). The main text gives no collection dates. Crossref lists the paper as received on 1 August 2022 and accepted on 21 September 2023.

Opened on 2026-12-27:
- Record: https://api.crossref.org/works/10.1073/pnas.2213020120 (six authors, volume 120, issue 50, published online 5 December 2023, CC BY, no update notice) and https://api.openalex.org/works/doi:10.1073/pnas.2213020120 (abstract; not retracted).
- Full text: PMC10723127 through https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC10723127/unicode. Main text, footnotes and Table 1 were read. Figures were read through their captions and the text that describes them. The SI Appendix and the data deposit at the Open Science Framework (osf.io/gvsk5) were not opened.

## Key findings
All numbers come from the full text. They describe recommendations served to bots.

- Homepages lean toward the trained side. A regression of recommended slant on trained slant gave a slope of 0.58 for the first homepage video and 0.36 for the first eight; 1 would mean a perfect match and 0 none (Results, Homepage Recommendations, Fig. 1).
- For very left accounts the first homepage video was very left 58.0% of the time. For very right accounts it was very right about 65.5% of the time. Over the first eight videos the shares were 33.6% and 48.0% (Fig. 2).
- Counting both classes on the account's own side, 77% of first videos matched for very left accounts and 81.7% for very right accounts; over the first eight, 57.2% and 68.7% (Fig. 3).
- The other side still appears. Very left accounts got a very right first video 6.6% of the time and a right one 9.6%. Very right accounts got a very left first video 3.2% of the time and a left one 5.1% (Fig. 3).
- Center accounts got a center first video 30.1% of the time, a right one 20.3% and a very right one 24.1% (Fig. 2).
- Along the chain, same-side supply rose only on the right. By depth 20 very right accounts were offered 37% more very right videos than at the start. Very left accounts saw an early dip, a 5% rise at depth 1 and no growth after that (Results, Up-Next Recommendations, Fig. 4; Discussion).
- Extremity barely moved. For very left accounts the mean slant of their own-side videos went from 0.75 to 0.79 along the chain, and for very right accounts from 0.77 to 0.79, on a scale whose ends are 1. The change is statistically significant and small. Left, center and right accounts showed none (Results, Radicalization via Recommendations, Fig. 5; Discussion).
- Problem channels were rare and became less rare. Their share of up-next recommendations rose from 1.2% at depth 1 to 2.5% at depth 10 (Fig. 6A). After depth 10 the share fell, while staying above the depth 1 level. The authors think this is a labeling gap: 37.9% of the channels met at depth 1 are on the two lists in any category, against 21.6% at depth 20, so later problem channels are probably undercounted (Results; footnote).
- A third of accounts met one. Across all accounts, 36.1% were offered one or more recommendations from a problem channel somewhere along the chain: 40% of very right accounts and 32% of left and of center accounts. The curve flattens near depth 10 (Fig. 6B). The abstract puts the first figure as more than 36.1%. The body gives 36.1% as the average, and the Introduction and Discussion speak of more than 32%.
- By count, very right accounts met the most problem-channel recommendations, 22,146 out of 1,535,263 chain recommendations, which is about 1.4% by my division. Right accounts met 19,239, very left 17,374, center 16,101 and left 15,132 (Results; footnote).
- The side runs point the same way. An MSNBC-trained account got left recommendations and a Fox-trained account right ones, mostly from other channels: 23 of 184 homepage recommendations came from MSNBC itself and 21 of 176 from Fox News itself. Accounts trained on the balanced mix got homepages that leaned right. Both kinds also met a growing share of problem channels (Results, Additional Analyses; details are in the SI Appendix, not opened).
- The authors' reading: an average user is unlikely to be steered toward more extreme videos, but may be offered conspiracy and similar channels deeper in the chain, and the recommender tilts right (Discussion).

## Replication and critique
- **Retraction or correction.** None found. Crossref shows no update notice and an empty relation field; OpenAlex marks the paper not retracted; PubMed (PMID 38051772) lists no comment or correction (all opened 2026-12-27).
- **Replies and replications.** None found among citing works (searched 2026-12-27: OpenAlex cites filter for W4389331683 with the title words reply, comment, correction, erratum, retraction, replication, reproduc, response, revisit, critique: 4 hits, none about this paper).
- **Preprint with a stronger claim.** arXiv 2203.10666, posted 20 March 2022 and revised 25 March 2022, has the same six authors and describes an audit with a hundred thousand sock puppets (arXiv API record opened 2026-12-27). Its abstract says recommendations lead users, right-leaning ones most, to increasingly radical videos, and it tests a tool that reduces the slant. The journal article says the rise in extremity is not meaningful, and its main text has no such tool (searched the PMC text for `intervention`: none). So the claim about growing extremity was softened before publication. Crossref does not link the two records; the match is by authors and design.
- **Limits the authors state** (Discussion). The bots always took the recommended video, so the results show what would happen if a person did the same. No clicks, attitudes or behavior were measured. The audit does not track changes in the algorithm over time, or what happens when a video is watched for longer or shorter. People who watch such videos on YouTube probably meet similar material elsewhere, so supply and demand act together with the algorithm.
- **Librarian's cautions, not from the paper.** (1) The 36.1% counts accounts that were offered a problem-channel video at least once in a chain of up to 20 steps. It is not a share of viewing. (2) The problem lists are broad: they include Socialist and ReligiousConservative channels beside QAnon and white identitarian ones, so a problem channel in this paper is not always an extremist one. (3) The lists were built for earlier studies and are labels per channel, while slant was scored per video. (4) Thirty seconds per video and no login may not match how the recommender treats a real signed-in history.
- **Other studies of the same recommender. They do not agree on its tilt.**
  - Real users. [[hosseinmardi-2021-radical-content-youtube]] found no systematic push to the far right in browsing records up to 2019. [[chen-2023-youtube-subscriptions]] found that recommendations to extremist channels went mostly to people already watching them. This paper's Discussion cites the 2021 report of that second panel as consistent with its own result. Neither panel contradicts this audit: they measure viewing, and this audit measures supply.
  - An experiment on a YouTube-like site, [[liu-2025-youtube-filter-bubble]], tests the next step. Slanted recommendations changed what people picked and barely moved their views in one session.
  - Hosseinmardi and colleagues 2024 (PNAS, doi 10.1073/pnas.2313377121; abstract at OpenAlex, 2026-12-27; no note) compared bots that replayed real histories with bots that followed only the recommender. Following only the recommender gave less partisan viewing on average. The baselines differ: that study asks what the recommender adds to a real user's own choices, this one asks what a bot on autoplay is offered.
  - Ibrahim and colleagues 2023 (PNAS Nexus, doi 10.1093/pnasnexus/pgad264; abstract at OpenAlex, 2026-12-27; no note) ran persona accounts from far left to far right. By its abstract the algorithm pulled accounts away from both extremes, more strongly away from the far right, and skewed left even with no history. That is the opposite tilt. Its first author also wrote [[ibrahim-2026-tiktok-partisan-skew]], a different study.
  - Brown and colleagues 2026 (Political Communication, doi 10.1080/10584609.2026.2671765; abstract at OpenAlex, 2026-12-27; no note) report mild ideological echo chambers driven mainly by user behavior, no pathways to ever more extreme videos, and a push of all users toward moderately conservative content.
  - Horta Ribeiro, Veselovsky and West 2023 (ICWSM, doi 10.1609/icwsm.v17i1.22223; abstract at OpenAlex, 2026-12-27; no note) argue from a simulation that bots which blindly follow recommendations reach niche content that real users, who can choose, seldom take.
  - The 2022 systematic review recorded in the two panel notes ran its searches in late 2020, per [[chen-2023-youtube-subscriptions]], so it predates this paper.
- **Independence.** No held note has Haroon as first author or Shafiq as an author (grep of the `authors` fields in `library/`, 2026-12-27). Three of the six authors, Haroon (spelled Muhammed there), Chhabra and Wojcieszak, are among the 44 authors of [[stray-2026-prosocial-ranking-challenge]]. That study reranks Facebook, Reddit and X feeds for real users and measures attitudes. It is a different question, platform and data set, so under the author rule of 2026-12-27 (`DECISIONS.md`) the overlap is stated here and not linked. Wojcieszak is also an author of the Meta 2020 election papers held in the library, such as [[guess-2023-feed-algorithms]] and [[nyhan-2023-like-minded-sources]], and of [[yu-2024-partisanship-social-media]]: one shared name on other data, not linked. The Xin Liu here is not the Naijia Liu of [[liu-2025-youtube-filter-bubble]]. One dependence on another note is real: the problem-channel result uses channel labels from [[horta-ribeiro-2020-youtube-radicalization]], so the two audits share a definition of Alt-right, Alt-lite and IDW channels. They share no author and no recommendation data.

## What it changes in the map
Leads for the owners, not grade rulings.

- [[engagement-ranking]] and the claim [[algorithms-drive-polarization]]: it is direct evidence that the recommender sorts supply by an account's politics, and that this holds without any human choice. It is also evidence against steep escalation: extremity along the chain rose by a few hundredths on a scale that ends at 1. It says nothing about attitudes, so it cannot support the polarization half of the claim.
- [[echo-chambers-enclose-most-users]] and [[identity-first-sorting-by-feeds]]: supply is slanted but not sealed. Even far-left and far-right bots were offered videos from the other side.
- Several files say that problem channels were at most 2.5% of recommendations yet reached over 36.1% of accounts. From the full text, 2.5% is the peak share, at depth 10 of the up-next chain; 36.1% is the average across all accounts, with a range of 32% to 40%; and the problem lists include categories that are not extremist.
- Three audits of the same recommender report three different tilts (right here, left in Ibrahim 2023, moderately conservative in Brown 2026). A statement about which way YouTube leans should not rest on this paper alone.

## Cards that depend on it
None yet (note written 2026-12-27).

Files that name the study without a link (grep for Haroon, the DOI and "100,000 automated accounts", 2026-12-27): card [[engagement-ranking]]; claims [[algorithms-drive-polarization]] and [[identity-first-sorting-by-feeds]]; frontier files [[frontier-feeds-and-polarization]], [[frontier-movements-and-mobilization]] and [[review]]; source note [[hosseinmardi-2021-radical-content-youtube]] (Replication and critique).
