---
id: parasocial-crowds-synchronize-like-physical-ones
type: claim
claim: "Parasocial online crowds synchronize emotion and action like physical crowds"
grade: hypothesis
supporting: [garcia-2019-collective-emotions-paris, kramer-2014-facebook-emotional-contagion, ferrara-2015-measuring-emotional-contagion]
opposing: [wolf-2025-online-experience-sharing, goldenberg-2020-digital-emotion-contagion, kross-2019-counting-emotion-words]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-20
grade_history:
  - {date: 2026-12-13, grade: hypothesis, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0185 to X0188 (twin of the word-count limit in emotional-contagion-through-feeds)'
  opened:
  - 'library/bench/kross-2019-counting-emotion-words.md, read in full (verified: true).'
  - 'https://api.openalex.org/works/doi:10.1037/emo0000416 (200): abstract rebuilt; is_retracted false.'
  changes:
  - 'Why this grade, third paragraph: one sentence added citing the direct test of the word-count measure.'
  lists: 'kross-2019-counting-emotion-words added to opposing: it weakens the measure behind two of the three supporting studies.'
  grade_effect: none; hypothesis stands.
  twins: Twin of the limit sentence in ledger/claims/emotional-contagion-through-feeds.md.
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
---
## Why this grade
The claim has two parts. Part one: online publics show shared emotion. Part two: that sharing matches a physical crowd in strength and in joint action. Only part one has evidence.

For part one, [[garcia-2019-collective-emotions-paris]] tracked 62,114 Twitter users after the Paris attacks of November 2015. A shared negative response appeared, and solidarity words stayed higher for months. [[kramer-2014-facebook-emotional-contagion]] changed Facebook feeds at random, and users' own wording shifted the same way. [[ferrara-2015-measuring-emotional-contagion]] found the same direction on Twitter without an experiment. Its shifts were small: emotional posts followed exposure to about 4.3% to 4.5% more same-tone content than baseline.

All three measure words in posts. None measures felt emotion, real-time synchrony or joint action. The one direct test of that measure in the library found that emotion words in Facebook posts did not track how their writers said they felt ([[kross-2019-counting-emotion-words]], Key findings; abstract only). None has a physical comparison group. The review [[goldenberg-2020-digital-emotion-contagion]] says shared events and homophily can produce the same pattern, so even part one is not settled.

For part two there is no supporting study. The physical baseline is [[paez-2015-perceived-emotional-synchrony]]: four studies of marches and demonstrations where felt synchrony carried the gains in identity and efficacy. No source gives that scale to an online audience. The one direct test near the claim cuts against it. [[wolf-2025-online-experience-sharing]], a preregistered experiment with 144 participants, found that silent co-viewing on a shared screen produced no more bonding than watching alone. Its limits are real: pre-recorded partners, no chat, and bonding as the outcome.

The skeptic searched for livestream and fandom synchrony studies. Two small surveys of virtual concerts turned up (Swarbrick et al. 2021, https://api.openalex.org/works/doi:10.3389/fpsyg.2021.648448; Onderdijk et al. 2021, https://api.openalex.org/works/doi:10.3389/fpsyg.2021.647929). Neither has an in-person arm and neither has a note. The claim stays a hypothesis.

## What would change the grade
Proposed test. Take one live event with a seated audience and a livestream with chat, for example a concert or a final match. Recruit at least 300 people per arm. Give both arms the perceived-emotional-synchrony scale used in [[paez-2015-perceived-emotional-synchrony]] right after the event. Add one behavioural measure: timing of cheers in the hall against timing of chat bursts. Preregister an equivalence margin.

- Refuted: the livestream arm scores reliably below the in-person arm, outside the margin. The claim then moves to `dead` in its strong form.
- Upgrade to `contested`: one such study finds equivalence.
- Upgrade to `solid`: two independent teams find equivalence, one of them large and preregistered.
- A replication of [[wolf-2025-online-experience-sharing]] with live chat that still finds no bonding would count against the claim.
