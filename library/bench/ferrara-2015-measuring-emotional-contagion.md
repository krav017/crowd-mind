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
shares_authors_with: [ferrara-2016-rise-social-bots]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0169 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1037/emo0000416 (200): Kross and colleagues, abstract read.'
  changed:
  - 'Replication and critique: sentences added for the Kross 2019 test of emotion-word counts against self-reported feeling, with its limit (Facebook, word counts; not the scorer used in this study).'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Kross 2019 sentences checked against the OpenAlex abstract for doi 10.1037/emo0000416, fetched 2026-12-26: 4 experience-sampling studies; reported feelings neither predict nor are predicted by emotion words in Facebook posts; judges' ratings of the posts predict feelings. That this study's scorer is not an emotion-word count was confirmed in the cached open full text, which names SentiStrength. The 4.34% bullet matches the OpenAlex abstract for doi 10.1371/journal.pone.0142390.", verdict: pass}
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): link set to ferrara-2016 and stated in the text; author lists and author IDs opened today at OpenAlex; deps line lists the citing files"}
skeptic_twin_r8: {date: 2026-12-27, checked: "OpenAlex author lists opened for this note and the notes it is joined to: same first author, link right under the author rule; joined unit recomputed with the validator's functions, no solid grade touched, and no citing card or claim states a count that turns false. Dependents list checked. wording_check offline: 0 prose hits", verdict: pass}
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
- Ferrara is also first author of [[ferrara-2016-rise-social-bots]], a review on another question; the two notes are linked and count as one independent unit.

## What it changes in the map
It adds a second, independent data point that expressed emotion online tracks prior exposure. The shifts are a few percent. That size matters for the parasocial-crowd claim: small average contagion in feeds is not the same as the intense synchrony reported in physical gatherings by [[paez-2015-perceived-emotional-synchrony]].

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[digital-emotion-contagion]]`; claims: `[[emotional-contagion-through-feeds]]`, `[[parasocial-crowds-synchronize-like-physical-ones]]`; cases: `[[facebook-emotional-contagion-2014]]`; methods: `[[computational-social-science]]`; synthesis: `[[unified-model]]`; other notes: `[[coviello-2014-detecting-emotional-contagion]]`, `[[kramer-2014-facebook-emotional-contagion]]`, `[[kross-2019-counting-emotion-words]]`, `[[panger-2015-reassessing-facebook-experiment]]`, `[[rosenbusch-2019-emotion-transfer-youtube]]`.
