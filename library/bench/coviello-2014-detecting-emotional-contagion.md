---
id: coviello-2014-detecting-emotional-contagion
type: source-note
title: "Detecting Emotional Contagion in Massive Social Networks"
authors: ["Coviello, Lorenzo", "Sohn, Yunkyu", "Kramer, Adam D. I.", "Marlow, Cameron", "Franceschetti, Massimo", "Christakis, Nicholas A.", "Fowler, James H."]
year: 2014
venue: "PLoS ONE, 9(3), e90315"
doi_or_url: 10.1371/journal.pone.0090315
verified: true
verified_via: https://api.crossref.org/works/10.1371/journal.pone.0090315
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: facebook-emotion-2014
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0166 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1037/emo0000416 (200): Kross and colleagues, abstract read.'
  changed:
  - 'Replication and critique: sentences added for the Kross 2019 test of emotion-word counts against self-reported feeling (4 experience-sampling studies).'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Kross 2019 sentences checked against the OpenAlex abstract for doi 10.1037/emo0000416, fetched 2026-12-26: 4 experience-sampling studies; reported feelings neither predict nor are predicted by emotion words in Facebook posts; judges' ratings of the posts predict feelings. The reworded dry-cities bullet says the same.", verdict: pass}
---
## Thesis
Rain changes what people post, and that change shows up in the posts of their friends in other cities where it is not raining. Emotional expression spreads through an online network.

## Method
An observational study that uses weather as a natural experiment. Using data from millions of Facebook users, the authors treat rainfall in a user's city as an outside push on the emotional tone of that user's status updates. They then test whether the tone of friends living in cities without rain shifts too. Because the friend's city is dry, shared weather cannot explain the friend's change. Record and abstract read at Crossref and OpenAlex.

## Key findings
- Rainfall directly changes the emotional content of status messages.
- The effect carries over to friends who live in cities where it is not raining: their status messages change too.
- For each person affected directly, about one to two further people are affected.

## Replication and critique
No retraction on the OpenAlex record. The design answers the homophily objection better than plain correlation, but it needs rain to affect friends only through the user's posts. Phone calls, messages and shared news about the weather are other routes. The outcome is emotional words in posts, not felt emotion. [[kross-2019-counting-emotion-words]] tested the measure this study relies on. In 4 experience-sampling studies, how people said they felt did not predict the emotion words in their Facebook posts, and the words did not predict the feelings. Judges' ratings of the same posts did track the feelings. A change in word counts is therefore weak evidence of a change in feeling. One author, Kramer, also led the randomized feed experiment [[kramer-2014-facebook-emotional-contagion]], and both use Facebook's internal data, so the two are filed in one independence group. Evidence from other teams and platforms: [[ferrara-2015-measuring-emotional-contagion]] and [[rosenbusch-2019-emotion-transfer-youtube]]. The review [[goldenberg-2020-digital-emotion-contagion]] treats the measurement of felt emotion online as open.

## What it changes in the map
It adds a second identification strategy for contagion of expressed emotion on Facebook, with a spillover estimate. It is not independent of the Kramer experiment.

## Cards that depend on it
Digital emotion contagion; natural experiments in networks; homophily versus influence.
