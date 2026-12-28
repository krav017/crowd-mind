---
id: vosoughi-2018-true-false-news
type: source-note
title: "The spread of true and false news online"
authors: ["Vosoughi, Soroush", "Roy, Deb", "Aral, Sinan"]
year: 2018
venue: "Science"
doi_or_url: 10.1126/science.aap9559
verified: true
verified_via: https://api.openalex.org/works/doi:10.1126/science.aap9559
verified_on: 2026-12-13
unverified_reason:
access: open
tier: G
evidence_type: primary-study
independence_group: twitter-factchecked-cascades-2006-2017
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: minor
  date: 2026-12-13
  fixes:
    - "skeptic 2026-12-13: independence_group was empty; set to twitter-factchecked-cascades-2006-2017 to match prollochs-2021-emotions-rumors, which reanalyses the same cascade set (PMC8608927, Data collection, reference 17). Status, grade-relevant text and verification unchanged."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "Observational study of rumor cascades on Twitter from 2006 to 2017."
      after: "Observational study of Twitter rumor cascades from 2006 to 2017."
    - before: "The abstract reports about 126,000 stories, tweeted by about 3 million people"
      after: "The abstract reports about 126,000 stories, tweeted more than 4.5 million times"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0135 (L-B, link only); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2100786118 (200): Juul and Ugander, abstract read.'
  changed:
  - 'Replication and critique: the name-and-DOI citation of the cascade-size reanalysis is now a link to its note. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Links that replace name-and-DOI citations: each target note exists, is verified: true and carries the same DOI; the kept sentence agrees with that note.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique now carries the opposing data held in the library (a community fact-check study with the opposite sign, a five-platform source-level comparison, an argument paper) and the same-data reanalysis that names the sampling limit, each written from its note with its limits; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Opened today on OpenAlex: the abstracts of this paper, drolsbach-2023 (36.62% fewer retweets, Birdwatch pilot, sample selection), cinelli-2020 (five platforms, no different spreading pattern by source type), altay-2023 and juul-2021; and the prollochs-2021 full text (Europe PMC, PMC8608927, limitations paragraph; same cascades). Each added sentence matches its source and its held note. No held note is a reply to this paper. The auditor's omission is cured. Fixed in place, two hedges the sources carry: selection is named as a possible bias by prollochs-2021, and Drolsbach suggest (not state) that selection explains part of the difference. 7-word scan: one run, a number string in the unchanged Method line.", verdict: minor}
librarian_twin_r7: {date: 2026-12-27, changed: "full text read in the MIT Media Lab copy: the authors did test stories no fact-checker had chosen (13,240 cascades, p. 1150) and found nearly the same pattern, so the scope limit and the closing sentence are corrected; the six-times figure (p. 1148) and the 70% figure (p. 1149) added; access set to open; deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Full text opened in the MIT Media Lab copy: six times to 1,500 people, the top 1% and 1,000 people (p. 1148), 70% (p. 1149), 3 million tweets, 13,240 cascades, three students and 90% (p. 1150) match. Fixed in place: the acknowledgment (p. 1151) says that Twitter gave funding and data, not part of the funding. wording_check offline: 0 prose hits", verdict: minor}
---
## Thesis
On Twitter, fact-checked false stories travelled further, faster, deeper and more broadly than fact-checked true stories. The authors attribute the gap to human sharing choices, not to automated accounts.

## Method
Observational study of Twitter rumor cascades from 2006 to 2017. The abstract reports about 126,000 stories, tweeted over 4.5 million times by some 3 million people. Stories were labelled true or false using six independent fact-checking organizations, which agreed on 95 to 98% of classifications. The authors compared cascade size, depth, breadth and speed, measured novelty, coded emotions in replies, and repeated the analysis with bot accounts removed. Record and abstract opened via OpenAlex; Crossref confirms Science volume 359, issue 6380, pages 1146-1151. The full text was read on 2026-12-27 in the copy on an MIT Media Lab page (https://politics.media.mit.edu/papers/Vosoughi_Science.pdf); the supplement was not opened. Page numbers below are journal pages. Twitter supplied the data and funding (p. 1151).

## Key findings
- False stories outperformed true ones on every diffusion measure, in every topic category.
- The gap was largest for political news.
- False stories were more novel than true ones.
- Replies to false stories showed fear, disgust and surprise. Replies to true stories showed anticipation, sadness, joy and trust.
- Bots sped up true and false stories at the same rate, so the difference comes from people.
- Size of the gap (p. 1148). To reach 1,500 people, true stories needed roughly six times as long as false ones. The top 1% of false cascades reached between 1,000 and 100,000 people; true ones seldom passed 1,000. With traits of the account and its owner held constant, a false story was 70% more likely to be retweeted (p. 1149).
- A check on stories that no fact-checker had chosen (p. 1150). The authors ran their own rumor-detection program over 3 million English tweets from 2016 and dropped every story a fact-checker had already covered. Three undergraduates then judged the rest true or false, 13,240 cascades in all, and agreed on 90% of them. True and false cascades differed in nearly the same way as in the main data.

## Replication and critique
No retraction or correction (OpenAlex flag is false; Crossref `updated-by` is empty, rechecked by the skeptic on 2026-12-13). The main reanalysis is [[juul-2021-cascade-size-matching]]. Its authors reanalysed the same data and matched cascades on size. The structural differences in depth, breadth and speed then almost vanish. Their reading: false stories are simply more infectious per exposure, and they do not spread by a different mechanism. A scope limit also applies. The main sample holds only stories that fact-checkers chose to check, so it describes contested rumors, not all news. The authors tested this limit themselves with the 13,240 unchecked cascades described above and found nearly the same pattern. The test eases the worry and does not end it: it is their own work, on one platform and one year, in English, with stories picked by their own program and labels from three students. No outside team has repeated it (searched: library grep for 13,240 and for this slug, 2026-12-27). Later work in the library names the same limit. [[prollochs-2021-emotions-rumors]], which reuses this cascade set and so is not independent of it, lists the dependence on which rumors fact-checkers picked as a possible bias.

The library also holds opposing data, none of it a reply to this paper. [[drolsbach-2023-community-fact-checked]] looked at posts that drew community fact-checks in the Birdwatch pilot on the same platform. Its estimate has the opposite sign: posts rated misleading received 36.62% fewer retweets than posts rated not misleading. Its authors suggest that part of the difference comes from which posts get selected for checking, which is the scope limit above; its labels come from self-selected crowd raters, not professionals. [[cinelli-2020-covid-infodemic]] compared COVID-19 content across five platforms and found no difference in spreading pattern between reliable and questionable sources. It classifies sources, not single stories, and covers one topic over a short period. [[altay-2023-misinformation-on-misinformation]] is an argument paper that disputes the general reading of the speed result and cites these studies. So the finding holds for professionally fact-checked rumors on Twitter from 2006 to 2017, and in the authors' own check for unchecked rumors of 2016. The general claim that falsehood outruns truth is disputed.

## What it changes in the map
It supports the claim that fact-checked falsehoods reach more people than fact-checked truths on Twitter, and that humans drive this. It does not support the stronger claim that lies spread through a special structural pathway. The popular six-times-faster figure is in the paper (p. 1148), but it is the time to reach 1,500 people, for fact-checked rumors on Twitter. It is not a general speed of lies.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[misinformation-spread]]`, `[[narrative-economics]]`, `[[structural-virality]]`; claims: `[[false-news-spreads-faster-than-true]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[hypothesis-fact-check-selection-spread-gap]]`, `[[review]]`; methods: `[[computational-social-science]]`, `[[networks]]`; other notes: `[[altay-2023-misinformation-on-misinformation]]`, `[[cinelli-2020-covid-infodemic]]`, `[[drolsbach-2023-community-fact-checked]]`, `[[goel-2016-structural-virality]]`, `[[juul-2021-cascade-size-matching]]`, `[[prollochs-2021-emotions-rumors]]`.
