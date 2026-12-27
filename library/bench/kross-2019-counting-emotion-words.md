---
id: kross-2019-counting-emotion-words
type: source-note
title: "Does counting emotion words on online social networks provide a window into people's subjective experience of emotion? A case study on Facebook"
authors: ["Kross, Ethan", "Verduyn, Philippe", "Boyer, Margaret", "Drake, Brittany", "Gainsburg, Izzy", "Vickers, Brian", "Ybarra, Oscar", "Jonides, John"]
year: 2019
venue: "Emotion, 19(1), 97-107"
doi_or_url: 10.1037/emo0000416
verified: true
verified_via: https://api.openalex.org/works/doi:10.1037/emo0000416
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: critique
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the measure line now separates the two word-count studies from ferrara-2015, which used a sentiment algorithm (full text re-opened today); deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Fresh full review: git diff ebc3b01 read and the whole body checked. Abstract opened on OpenAlex and the open author copy (cris.maastrichtuniversity.nl, PDF, 200): 4 experience-sampling studies, no prediction either way, 3 of 6 simulation models with the wrong sign, judges' ratings predict feelings; the text names Coviello 2014 and Kramer 2014 as users of emotion-word counts and does not mention SentiStrength. PLOS full texts opened: Ferrara and Yang score tweets with SentiStrength (Methods); Coviello uses LIWC word classes. The false all-three line is gone and the new lines hold. No run of 6 or more words shared with the paper. Fixed in place: the deps line left out the card mcdougall-group-emotion, which has cited the note since the carry-back sweep.", verdict: minor}
---
## Thesis
Counting emotion words in posts does not reveal how the writer feels. Studies of emotion on social networks rest on the assumption that it does, and this paper tests that assumption directly.

## Method
Two parts. First, 4 studies of young adults that used experience sampling: participants reported their feelings through the day, and these reports were compared with the emotion words in the same people's Facebook posts. Second, simulations checked what happens to that relationship as the number of observations grows. Human judges also rated how emotional each post was. Record and abstract read at OpenAlex and Crossref.

## Key findings
- Self-reported feelings did not predict emotion-word use on Facebook, and word use did not predict feelings.
- With very large samples the simulations produced significant relationships, but in 3 of 6 models the sign was opposite to the expected one.
- Judges' ratings of the posts did predict how people felt, in all analyses.

## Replication and critique
No retraction on the record. The participants were young adults and the platform was Facebook, so other groups and platforms are untested here. Null results in modest samples can miss small true links; the simulations address this in part. The finding strikes at the measure used in [[kramer-2014-facebook-emotional-contagion]] and [[coviello-2014-detecting-emotional-contagion]], which class posts by counting emotion words. [[ferrara-2015-measuring-emotional-contagion]] did not count emotion words: its open full text (PLOS ONE, Methods, re-opened 2026-12-26) says the tweets were scored with the SentiStrength sentiment algorithm. That is a close relative of word counting which this paper did not test, and its platform was Twitter, so for that study the result is a caution and not a refutation. It supports the measurement doubts in [[panger-2015-reassessing-facebook-experiment]] and [[goldenberg-2020-digital-emotion-contagion]].

## What it changes in the map
It separates contagion of expression from contagion of feeling. The feed studies show that wording spreads. This paper shows that wording is a poor proxy for mood, so the felt-emotion claim stays unproven.

## Cards that depend on it
As of 2026-12-26 these files cite the note: cards [[digital-emotion-contagion]], [[mcdougall-group-emotion]]; case [[facebook-emotional-contagion-2014]]; claims [[emotional-contagion-through-feeds]], [[parasocial-crowds-synchronize-like-physical-ones]]; synthesis file [[unified-model]]; methods guide [[computational-social-science]].
