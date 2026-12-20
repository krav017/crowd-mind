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
last_checked: 2026-12-20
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
No retraction or correction (OpenAlex flag is false; Crossref `updated-by` is empty, rechecked by the skeptic on 2026-12-13). The main critique is [[juul-2021-cascade-size-matching]]. Its authors reanalysed the same data and matched cascades on size. The structural differences in depth, breadth and speed then almost vanish. Their reading: false stories are simply more infectious per exposure, and they do not spread by a different mechanism. A scope limit also applies. The sample holds only stories that fact-checkers chose to check, so it describes contested rumors, not all news. This limit is the librarian's reading of the sampling design, not a number from an opened critique.

## What it changes in the map
It supports the claim that fact-checked falsehoods reach more people than fact-checked truths on Twitter, and that humans drive this. It does not support the stronger claim that lies spread through a special structural pathway. The popular six-times-faster figure was not read on an opened page, so it is not recorded.

## Cards that depend on it
Rumor and misinformation cascades. Novelty bias in sharing. Emotional contagion online. Bots versus human amplification. Information cascade structure, see also [[brady-2017-moral-contagion]].
