---
id: group-polarization-in-deliberation
type: claim
claim: Like-minded groups move to more extreme positions after discussion
grade: contested
supporting: [sunstein-2009-going-to-extremes, schkade-2010-deliberation-extremism, isenberg-1986-group-polarization-meta, hobolt-2023-partisan-echo-chambers, strandberg-2017-like-minded-deliberation-norms]
opposing: [gronlund-2015-enclave-deliberation, fishkin-2021-america-one-room, luskin-2002-considered-opinions, luskin-2022-deliberative-distortions]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-30
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; five changed passages and two list entries. Strandberg sentences against the strandberg-2017 note (Key findings; Replication and critique): like-minded groups polarized under free discussion and did not under deliberative norms, no sample or effect size in the abstract, shares authors with gronlund-2015 and counts with it as one group, independent of schkade-2010: match. Hobolt sentence against the hobolt-2023 note: preregistered, 724 partisans in England, same-party against mixed discussion: match (the note adds that 658 of the 724 took part in discussions). The re-read sentence that the count for solid is now met for free discussion (three experiments from three teams, one large and preregistered) follows from the types: schkade-2010, strandberg-2017, hobolt-2023. Lists: 8 slugs exist, all verified true (gronlund-2015 reads draft pending the g-k signatures). Adding hobolt-2023 and strandberg-2017 to supporting is fair. Units: supporting 5, opposing 2. Grade contested is the lower grade and is justified: the sentence carries no condition and the deliberative-norms results run against it. History rows for solid and contested on 2026-12-13 present. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "the only meta-analysis could not be read past a cut-off abstract and the founding review has no readable abstract, so verified support is one experiment from one team, with an independent experiment against"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0047 (S-A)'
  - 'work/fix-theorist-1-handoffs.md: group-polarization card grade paragraph (twin statements in this claim)'
  opened:
  - 'library/bench/strandberg-2017-like-minded-deliberation-norms.md and library/frontier-2020s/hobolt-2023-partisan-echo-chambers.md, read in full (both verified: true).'
  - 'ledger/claims/unstructured-like-minded-talk-polarizes.md: lists and grade history read.'
  - 'https://api.openalex.org/works/doi:10.1177/0192512117692136 (200): abstract rebuilt; two enclaves, random assignment to norms or no norms, polarization under free talk only; is_retracted false.'
  - 'https://api.openalex.org/works/doi:10.1017/S0003055423001211 (200): abstract rebuilt; large preregistered experiment, same-party against mixed groups; is_retracted false.'
  changes:
  - 'Why this grade: the stale no-source-note paragraph on the 2017 Finnish experiment now cites the note and states its independence (one group with gronlund-2015, independent of schkade-2010).'
  - 'Why this grade, second paragraph: the sentence that the count fails is dated to the first pass.'
  - 'New search paragraph: one passage added saying the count is now met for free discussion and why the grade still does not move.'
  - 'What would change the grade, back up to solid: the Finnish-note bullet is marked met for free discussion, and the missing piece (a conditioned sentence or evidence under rules) is named.'
  lists: hobolt-2023-partisan-echo-chambers and strandberg-2017-like-minded-deliberation-norms added to supporting, as in the narrow claim. The body has counted both as support since 2026-12-13.
  grade_effect: none; contested stands. The count rule is met for free discussion, but the sentence as worded has no condition and gronlund-2015 and the norms arm of strandberg-2017 run against it.
  twins: 'python3 tools/twins.py --slug strandberg-2017-like-minded-deliberation-norms: copies in ledger/claims/unstructured-like-minded-talk-polarizes.md and map/2-social-influence/group-decisions/group-polarization.md agree with the note.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [luskin-2022-deliberative-distortions], thin_lines_changed: 1}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; luskin-2022 (2,601 pairs, 21 polls, faint drift to moderation, abstract only, authors built the method) matches; Luskin and Fishkin are on both the 2002 and the 2022 papers, so the Deliberative Polling papers are one unit. Units: 4 for (sunstein with schkade; isenberg; hobolt; strandberg, whose team also wrote gronlund), 2 against. Contested right. The card agrees. Carryback at score 3 read; bail-2018 is not about deliberation. wording_check --offline --cross: 0 prose hits.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "the 2002 poll is described without a cause for the change in views, and what was read of the 2022 article is stated"}
librarian_redteam_r2: {date: 2026-12-30, checked: "The 2002 sentences against the OpenAlex abstract of 10.1017/s0007123402000194 re-opened (weighs group influence against information gain, no verdict, no polarization test) and the luskin-2002 note; the pages read of the 2022 article (1214, 1215) as that note records. Grade contested holds", verdict: pass}
---
## Why this grade

Downgraded from solid. The effect is probably real for free discussion. The verified record in this library does not yet meet the bar.

Solid needs two independent verified sources, one a meta-analysis or replication whose finding was read. At the first pass on 2026-12-13 that failed here; the later search below changed the count but not the grade. [[isenberg-1986-group-polarization-meta]] is the only meta-analysis. Its abstract is cut off mid-sentence on the one record that holds it. The opened part confirms the topic, the two candidate mechanisms and a count of 21 sources. It does not state a result. [[myers-1976-group-polarization]], the founding review, has no abstract on any record opened. Its content is not verified.

What was read: [[schkade-2010-deliberation-extremism]] put self-identified liberals and conservatives in separate groups. Views became more extreme and more alike after discussion, in anonymous statements too. [[sunstein-2009-going-to-extremes]] describes the same experiment and shares an author. They are one evidence line.

The independent test went the other way. In [[gronlund-2015-enclave-deliberation]] people with anti-immigrant attitudes became more tolerant in like-minded groups run under deliberative rules. [[fishkin-2021-america-one-room]] found large depolarization among more than 500 voters, but in mixed groups, so it marks a limit and does not contradict the claim. [[luskin-2002-considered-opinions]] reports that people from a national sample learned facts and changed their views. Its abstract weighs small-group influence against information gain as the cause and gives no verdict, and it reports no polarization test. A later paper by two of its authors, with others, does test it. [[luskin-2022-deliberative-distortions]] pooled 2,601 group-issue pairs from 21 Deliberative Polls and found no regular polarization; the faint drift was toward moderation. Its groups were not sorted by view, so it limits the reach of the claim and does not test like-minded talk. Its abstract gives no effect size. Of the open full text only pp. 1214 and 1215 were read, for the design and the list of polls (luskin-2002 note, Replication and critique; What it changes). The authors built the method. These three Deliberative Polling papers count as one source.

One paper bridges the two sides: [[strandberg-2017-like-minded-deliberation-norms]]. Like-minded groups polarized under free discussion and did not under deliberative norms (note, Key findings; abstract only, with no sample or effect size). It shares an author, Grönlund, with [[gronlund-2015-enclave-deliberation]] and counts with it as one group; it is independent of [[schkade-2010-deliberation-extremism]] (note, Replication and critique). It supports the claim for free discussion and names its boundary.

Working reading: unstructured talk among the like-minded tends to polarize. Rules, facilitation and mixed membership can cancel or reverse it.
New search, 2026-12-13. Two notes were added. [[hobolt-2023-partisan-echo-chambers]] is a preregistered experiment with 724 partisans in England: same-party discussion polarized policy views and feelings relative to mixed discussion. [[strandberg-2017-like-minded-deliberation-norms]] now has a note: free talk polarized like-minded groups and deliberative norms prevented it. The Isenberg pooled effect could still not be opened. Re-read on 2026-12-20: on a count of sources the rule for solid is now met for free discussion, with three experiments from three teams and one of them large and preregistered. The parent stays contested all the same: as stated it has no condition, and the Finnish work shows that like-minded groups under deliberative rules do not move to the extreme. That is real evidence on both sides of the sentence as worded.

Narrow version, graded solid by the skeptic and lowered to contested at second-key review: [[unstructured-like-minded-talk-polarizes]]

## What would change the grade

Back up to solid:
- A source note that reads the full abstract or text of the Isenberg meta-analysis and records its pooled effect.
- Plus a verified note for the 2017 Finnish experiment, or another independent replication of polarization in like-minded groups. The Finnish note now exists and [[hobolt-2023-partisan-echo-chambers]] is an independent preregistered test, so this point is met for free discussion only.
- And a reworded sentence that carries the condition, or evidence that like-minded groups under deliberative rules polarize too. The narrow, conditioned version is [[unstructured-like-minded-talk-polarizes]], itself contested.
- A modern meta-analysis with a publication-bias check would do the same job alone with the Schkade experiment.

Down to dead:
- A large preregistered study of free, unmoderated like-minded discussion that finds no shift toward the extreme.
- A bias-corrected meta-analysis of the laboratory literature with a pooled shift near zero.
