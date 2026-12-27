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
access: paywalled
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
---
## Thesis
On Twitter, fact-checked false stories travelled further, faster, deeper and more broadly than fact-checked true stories. The authors attribute the gap to human sharing choices, not to automated accounts.

## Method
Observational study of Twitter rumor cascades from 2006 to 2017. The abstract reports about 126,000 stories, tweeted more than 4.5 million times by about 3 million people. Stories were labelled true or false using six independent fact-checking organizations, which agreed on 95 to 98% of classifications. The authors compared cascade size, depth, breadth and speed, measured novelty, coded emotions in replies, and repeated the analysis with bot accounts removed. Record and abstract opened via OpenAlex; Crossref confirms Science volume 359, issue 6380, pages 1146-1151.

## Key findings
- False stories outperformed true ones on every diffusion measure, in every topic category.
- The gap was largest for political news.
- False stories were more novel than true ones.
- Replies to false stories showed fear, disgust and surprise. Replies to true stories showed anticipation, sadness, joy and trust.
- Bots sped up true and false stories at the same rate, so the difference comes from people.

## Replication and critique
No retraction or correction (OpenAlex flag is false; Crossref `updated-by` is empty, rechecked by the skeptic on 2026-12-13). The main reanalysis is [[juul-2021-cascade-size-matching]]. Its authors reanalysed the same data and matched cascades on size. The structural differences in depth, breadth and speed then almost vanish. Their reading: false stories are simply more infectious per exposure, and they do not spread by a different mechanism. A scope limit also applies. The sample holds only stories that fact-checkers chose to check, so it describes contested rumors, not all news. Later work in the library names the same limit. [[prollochs-2021-emotions-rumors]], which reuses this cascade set and so is not independent of it, lists the dependence on which rumors fact-checkers picked as a possible bias.

The library also holds opposing data, none of it a reply to this paper. [[drolsbach-2023-community-fact-checked]] looked at posts that drew community fact-checks in the Birdwatch pilot on the same platform. Its estimate has the opposite sign: posts rated misleading received 36.62% fewer retweets than posts rated not misleading. Its authors suggest that part of the difference comes from which posts get selected for checking, which is the scope limit above; its labels come from self-selected crowd raters, not professionals. [[cinelli-2020-covid-infodemic]] compared COVID-19 content across five platforms and found no difference in spreading pattern between reliable and questionable sources. It classifies sources, not single stories, and covers one topic over a short period. [[altay-2023-misinformation-on-misinformation]] is an argument paper that disputes the general reading of the speed result and cites these studies. So the finding holds for professionally fact-checked rumors on Twitter from 2006 to 2017, and the general claim that falsehood outruns truth is disputed.

## What it changes in the map
It supports the claim that fact-checked falsehoods reach more people than fact-checked truths on Twitter, and that humans drive this. It does not support the stronger claim that lies spread through a special structural pathway. The popular six-times-faster figure was not read on an opened page, so it is not recorded.

## Cards that depend on it
Cited by, as of 2026-12-26 (grep of `map`, `cases`, `ledger`, `frontier`, `mind`): cards [[narrative-economics]], [[misinformation-spread]], [[structural-virality]]; ledger claims [[false-news-spreads-faster-than-true]]; frontier files [[frontier-misinformation-and-correction]], [[hypothesis-fact-check-selection-spread-gap]], [[review]]; other files `methods/computational-social-science.md`.
