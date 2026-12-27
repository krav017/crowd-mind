---
id: parasocial-crowds-synchronize-like-physical-ones
type: claim
claim: "Parasocial online crowds synchronize emotion and action like physical crowds"
grade: hypothesis
supporting: [garcia-2019-collective-emotions-paris, kramer-2014-facebook-emotional-contagion, ferrara-2015-measuring-emotional-contagion, coviello-2014-detecting-emotional-contagion, rosenbusch-2019-emotion-transfer-youtube]
opposing: [wolf-2025-online-experience-sharing, goldenberg-2020-digital-emotion-contagion, kross-2019-counting-emotion-words, panger-2015-reassessing-facebook-experiment]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one added sentence and one list entry. Kross sentence against the kross-2019 note, Key findings: emotion words in Facebook posts did not track how their writers said they felt, abstract only: match, and the same reading as the twin in emotional-contagion-through-feeds. Lists: 6 slugs exist, all verified true (kramer-2014, goldenberg-2020 and kross-2019 read draft pending the g-k signatures). kross-2019 as opposing is fair: it weakens the word-count measure. Units: supporting 3, opposing 3. Grade hypothesis unchanged since 2026-12-13 and still fits: no study compares online and physical crowds. wording_check offline cross: one 7-token run shared with the garcia-2019 abstract (the sample count and the words after it), in a sentence that predates phase 8. Fixed in place: the Garcia sentence reworded, same count, platform and event, checked against the garcia-2019 note. Re-run after the fix: 0 prose hits.", verdict: minor}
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
carryback_p8: {date: 2026-12-27, added: [coviello-2014-detecting-emotional-contagion, rosenbusch-2019-emotion-transfer-youtube, panger-2015-reassessing-facebook-experiment, pizarro-2022-collective-effervescence-meta], thin_lines_changed: 4}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 11 cited notes opened, with their Replication and critique sections. 62,114 users, 4.3% to 4.5%, 2,083 vlogs, 144 people and 50 studies match; four word-list studies and one sentiment algorithm is right. Abstracts of Carter 2026 and Swarbrick 2023 opened at OpenAlex, and the open full text of Carter (PMC13619450): 296 people, random assignment, 91 and 32 surveys match. Units for shared wording: 4 (the two Facebook studies as one; Garcia; Ferrara; Rosenbusch); for the comparison with a physical crowd: none for, 1 near-test against. Library grep for livestream, virtual and co-viewing found no other test. Hypothesis stands until the two outside studies have notes, as the claim says. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["the statement that neither study tested live chat went beyond what was opened; it is now worded as what the abstracts say, and the motion result of the 2023 abstract is added because the claim is also about action"]}
---
## Why this grade
The claim has two parts. Part one: online publics show shared emotion. Part two: that sharing matches a physical crowd in strength and in joint action. Only part one has evidence.

For part one, [[garcia-2019-collective-emotions-paris]] tracked the tweets of 62,114 users in the period that followed the November 2015 attacks in Paris. A shared negative response appeared, and solidarity words stayed higher for months. [[kramer-2014-facebook-emotional-contagion]] changed Facebook feeds at random, and users' own wording shifted the same way. [[ferrara-2015-measuring-emotional-contagion]] found the same direction on Twitter without an experiment. Its shifts were small: emotional posts followed exposure to about 4.3% to 4.5% more same-tone content than baseline. [[coviello-2014-detecting-emotional-contagion]] used rain as an outside push and found the same on Facebook; it shares an author and a platform with the Kramer study, so the two count once. [[rosenbusch-2019-emotion-transfer-youtube]] found that the emotion words in a video go with those in its viewers' comments, across 2,083 vlogs.

All five score the wording of posts or comments: four with word lists, Ferrara with a sentiment algorithm. None measures felt emotion, real-time synchrony or joint action. None has a physical comparison group. The one direct test of word counts in the library found that emotion words in Facebook posts did not track how their writers said they felt ([[kross-2019-counting-emotion-words]], Key findings; abstract only). It hits the two Facebook studies directly. For Twitter, YouTube and the algorithm it is a caution, because it did not test them. [[panger-2015-reassessing-facebook-experiment]] argues that the Facebook experiment's design was too poor to settle how the site affects well-being. The review [[goldenberg-2020-digital-emotion-contagion]] says shared events and homophily can produce the same pattern, so even part one is not settled.

For part two there is no supporting study. The physical baseline is [[paez-2015-perceived-emotional-synchrony]]: four studies of marches and demonstrations where felt synchrony carried the gains in identity and efficacy. A pool of 50 studies, by a team that includes those authors, ties collective effervescence to group identity ([[pizarro-2022-collective-effervescence-meta]]); it rests on correlations between self-reports. No held source gives that scale to an online audience. The one held test near the claim cuts against it. [[wolf-2025-online-experience-sharing]], a preregistered experiment with 144 participants, found that silent co-viewing on a shared screen produced no more bonding than watching alone. Its limits are real: pre-recorded partners, no chat, and bonding as the outcome.

The skeptic searched for livestream and fandom synchrony studies on 2026-12-13, and again on OpenAlex on 2026-12-27. The first search found two small surveys of virtual concerts with no in-person arm (Swarbrick et al. 2021, https://api.openalex.org/works/doi:10.3389/fpsyg.2021.648448; Onderdijk et al. 2021, https://api.openalex.org/works/doi:10.3389/fpsyg.2021.647929).

The second search found two studies that do compare a hall with its livestream. Both abstracts were opened; neither has a library note, so neither carries weight on the grade yet. Both lean against the claim.

- Carter and colleagues 2026 (doi 10.1038/s41598-026-59372-3) took 296 people at two concerts and assigned them at random to the hall or to a livestream in another room. The hall group reported more immersion and showed more heart rate synchrony.
- Swarbrick and Vuoskoski 2023 (doi 10.1177/20592043231207595) surveyed 91 people in a hall and 32 on the livestream. The hall audience felt closer to other listeners. Awe, feeling moved and closeness to the performers did not differ.

The Swarbrick team also logged motion with phone sensors, in 82 people in the hall and 25 on the stream: how much people moved changed more from piece to piece in the hall. Neither abstract mentions live chat. The claim stays a hypothesis until these two have notes; then it must be graded again.

## What would change the grade
Part of the test below has been run outside the library (Carter 2026, above). What remains open is viewers at home with live chat, joint action, and an equivalence margin.

Proposed test. Take one live event with a seated audience and a livestream with chat, for example a concert or a final match. Recruit at least 300 people per arm. Give both arms the perceived-emotional-synchrony scale used in [[paez-2015-perceived-emotional-synchrony]] right after the event. Add one behavioural measure: timing of cheers in the hall against timing of chat bursts. Preregister an equivalence margin.

- Refuted: the livestream arm scores reliably below the in-person arm, outside the margin. The claim then moves to `dead` in its strong form.
- Upgrade to `contested`: one such study finds equivalence.
- Upgrade to `solid`: two independent teams find equivalence, one of them large and preregistered.
- A replication of [[wolf-2025-online-experience-sharing]] with live chat that still finds no bonding would count against the claim.
