---
id: ferrara-2015-measuring-emotional-contagion
type: source-note
title: "Measuring Emotional Contagion in Social Media"
authors: ["Ferrara, Emilio", "Yang, Zeyao"]
year: 2015
venue: "PLoS ONE"
doi_or_url: 10.1371/journal.pone.0142390
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0142390
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-20
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0169 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1037/emo0000416 (200): Kross and colleagues, abstract read.'
  changed:
  - 'Replication and critique: sentences added for the Kross 2019 test of emotion-word counts against self-reported feeling, with its limit (Facebook, word counts; not the scorer used in this study).'
---
## Thesis
Emotional contagion on social media can be detected without manipulating anyone's feed. The authors compare what Twitter users saw before posting with the tone of what they then posted.

## Method
Observational study in volume 10, issue 11, article e0142390. A random sample of Twitter users was followed for one week in September 2014. For each of a user's own tweets, the authors scored the emotional valence of what that user had been exposed to beforehand. A null model was built to discount some confounds. Abstract read on OpenAlex. The number of users is not in the abstract. Not verified.

## Key findings
- Before posting something negative, users had been exposed to negative content at 4.34% above baseline.
- Positive posts followed exposure to 4.50% more positive content than baseline.
- Average valence of exposure and of response were linearly related.
- Users split into highly and scarcely susceptible groups.
- Positive emotion was adopted much more readily than negative emotion.

## Replication and critique
- No retraction on the OpenAlex record.
- It points the same way as the randomized Facebook experiment [[kramer-2014-facebook-emotional-contagion]], with a different platform, team and design. It is a conceptual follow-up, not a direct replication.
- The design is observational. Shared events and homophily can produce the same pattern, the central worry in [[goldenberg-2020-digital-emotion-contagion]].
- Sentiment scoring of short texts is noisy and measures expression, not feeling. [[kross-2019-counting-emotion-words]] tested a close relative of this measure, counts of emotion words in Facebook posts. In 4 experience-sampling studies those counts did not predict how people said they felt, while judges' ratings of the same posts did. The test was not run on Twitter or on the scoring method used here, so it is a caution and not a refutation.

## What it changes in the map
It adds a second, independent data point that expressed emotion online tracks prior exposure. The shifts are a few percent. That size matters for the parasocial-crowd claim: small average contagion in feeds is not the same as the intense synchrony reported in physical gatherings by [[paez-2015-perceived-emotional-synchrony]].

## Cards that depend on it
Digital emotion contagion; susceptibility differences; parasocial crowds.
