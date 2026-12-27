---
id: group-polarization
type: model-card
title: Group polarization
branch: 2
grade: contested
sources: [moscovici-1969-group-polarizer, myers-1976-group-polarization, isenberg-1986-group-polarization-meta, schkade-2010-deliberation-extremism, sunstein-2009-going-to-extremes, sieber-2019-processing-effort, gronlund-2015-enclave-deliberation, luskin-2022-deliberative-distortions, hobolt-2023-partisan-echo-chambers, strandberg-2017-like-minded-deliberation-norms, fishkin-2021-america-one-room]
related: [echo-chambers, affective-polarization, informational-conformity, normative-conformity, homophily, groupthink, bounded-confidence-models, informational-cascades, elaboration-likelihood-model, social-proof]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, every changed sentence, against the fishkin-2021-america-one-room note and abstract: random assignment, moderated mixed groups, no effect sizes in the abstract, follow-up silent on lasting change of attitude. The sentence that all three results concern structured deliberation holds for gronlund-2015, luskin-2022 and fishkin-2021. Thin lines hold: no independent replication of sieber-2019 is held, and persistence was not tested in hobolt-2023. carryback.py: no candidate at 5 or more; bail-2018 and luskin-2002 (score 4) do not bear on the Claim. Agrees with claims group-polarization-in-deliberation and unstructured-like-minded-talk-polarizes, both contested.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two Boundary bullets extended, two Evidence bullets added (Hobolt, Strandberg), grade paragraph rewritten and extended with the ruling of 2026-12-26; two sources added. Hobolt bullet compared with the hobolt-2023-partisan-echo-chambers note (verified, large-preregistered; Method, Key findings, Replication and critique): 724 partisans, 86 Zoom discussions, 30 minutes, groups of 6 to 8 or balanced, light facilitation, no deliberative rules; more than 1 point on 0 to 10; about 5 points on -100 to +100; +1.97 and -3.2 within condition; one country, one issue, one meeting. Abstract re-fetched at OpenAlex (doi 10.1017/S0003055423001211, 200, not retracted): preregistered, same-party against mixed groups, policy and affective polarization both higher. Strandberg bullet compared with its note and with the abstract re-fetched at OpenAlex (doi 10.1177/0192512117692136, 200): two enclaves by attitude to a linguistic minority, random assignment to norms or no norms, free talk polarized, norms groups did not, no sample or effect size; shared author with the Gronlund study. Grade paragraph compared with ledger claims group-polarization-in-deliberation and unstructured-like-minded-talk-polarizes (both contested today): three experiments from three teams, none a direct replication. The departure from the handoff text listed in work/fix-theorist-4-handoffs.md is right: the narrow claim records the Finnish design as a randomized contrast of free talk with norms and the Schkade study as a before-and-after shift with no comparison group. Grade contested unchanged and not above the ledger. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
glossary:
  group polarization: After discussion, a group's average position sits further out in the direction its members already leaned.
  risky shift: The older name for the same pattern when the topic is a choice about risk.
  persuasive arguments: The account that members shift because they hear new arguments for the side they already favour.
  social comparison: The account that members shift to look at least as committed as the others in the room.
  enclave deliberation: Discussion inside a group whose members all start on the same side.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; all are verified: true after JOB 1. Re-fetched abstracts of Schkade 2010, Isenberg 1986 (truncated at '21 pu'), Luskin 2022, Sieber 2019 and Gronlund 2015 on OpenAlex: statements and the numbers 21 sources, 1974 to 1982, 2,601 pairs and 21 polls match."
    - "Grade contested stands and equals the ledger claim group-polarization-in-deliberation. The meta-analysis was not read past a cut-off abstract, the field support is one team, and no preregistered replication of the basic effect turned up in an OpenAlex search."
    - "No retraction flags. Counter-evidence (Luskin, Gronlund) is stated fairly with its own limits. Three rival explanations, ten sections, usable diagnostics. No buy or sell instruction; no text close to source wording."
  fixes:
    - "Mechanism step 5: 'agreement raises confidence' is marked unverified in the Sunstein note; flagged as such and the homogenization half sourced to Schkade."
    - "Boundary conditions: 'moderators and balanced briefings remove it' is not on any opened page; narrowed to what the Gronlund abstract supports."
    - "Evidence: 'reproduce the shift' for Sieber 2019 went beyond the abstract; reworded. 'Field experiment' for Schkade changed to 'Deliberation experiment', the abstract's term."
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0112 (downstream)'
  - 'Pass of 2026-12-26 (ledger-3 handoff): work/fix-skeptic-ledger-3-handoffs.md, For the theorist, item 5'
  opened:
  - 'https://api.openalex.org/works/doi:10.1017/S0003055423001211 (200): Hobolt abstract.'
  - 'https://api.openalex.org/works/doi:10.1177/0192512117692136 (200): Strandberg abstract.'
  - Notes hobolt-2023-partisan-echo-chambers (full-text figures), strandberg-2017-like-minded-deliberation-norms and gronlund-2015-enclave-deliberation read. Ledger claims group-polarization-in-deliberation and unstructured-like-minded-talk-polarizes read (both contested).
  - 'Pass of 2026-12-26 (ledger-3 handoff): ledger/claims/group-polarization-in-deliberation.md and ledger/claims/unstructured-like-minded-talk-polarizes.md read as they stand (both contested): Why this grade; What would change the grade.'
  changes:
  - 'Evidence: added the preregistered England experiment (724 partisans, 86 group discussions; policy gap more than 1 point on 0 to 10; dislike of the other party about 5 points on -100 to +100; same-party groups +1.97, mixed groups -3.2) and the Finnish free-talk-against-norms experiment.'
  - 'Boundary conditions: mixed-group and deliberative-norm bullets now cite those two notes.'
  - 'Grade paragraph: the sentences "one experiment from one team" and "no modern preregistered replication" were no longer true against the library and are replaced: three experiments from three teams for free discussion, none a direct replication, effect not general. Grade unchanged: contested, matching both ledger claims.'
  - 'For the skeptic: the grade is kept. The narrow free-talk claim was lowered to contested at second key; this card states the wider claim.'
  - 'Pass of 2026-12-26 (ledger-3 handoff): Grade paragraph: the skeptic ruling of 2026-12-26 added. One departure from the handoff text: it called both older experiments before-and-after shifts; the narrow claim records that one of them (the Finnish design) compares free talk with deliberative norms, so the sentence says that. Card grade unchanged (contested).'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - hobolt-2023-partisan-echo-chambers
  - strandberg-2017-like-minded-deliberation-norms
  run_check_2026_12_26: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
carryback_p8: {date: 2026-12-26, added: [fishkin-2021-america-one-room], thin_lines_changed: 0}
---
## Claim
Free discussion among people who already lean the same way tends to move the group further in that direction, but rules, facilitation and mixed membership can cancel or reverse the shift.

## Mechanism
1. Members arrive with a shared lean. Nobody holds the opposite view strongly.
2. The pool of arguments voiced is lopsided. Each member hears new reasons for the side they already favour and few against it.
3. Each member also learns where the others stand. Some move to be at least as committed as the group average.
4. Which route does the work depends on effort. Distracted or uninvolved members follow the visible group position. Engaged members follow argument quality. [[sieber-2019-processing-effort]]
5. Spread of opinion inside the group falls. [[schkade-2010-deliberation-extremism]] A further step, that agreement raises confidence, is attributed to Sunstein's book and was not read on an opened page.
6. The group mean ends further out than the mean of the members' starting views.

## Boundary conditions
- It needs a like-minded starting composition. Mixed groups behave differently: in one preregistered experiment, dislike of the other party fell in mixed groups and rose in same-party groups. [[hobolt-2023-partisan-echo-chambers]]
- It appears in free talk. Deliberative norms and procedures can cancel it. [[gronlund-2015-enclave-deliberation]] In one randomized design, like-minded groups polarized under free discussion and did not under deliberative norms. [[strandberg-2017-like-minded-deliberation-norms]] Which design features do the work was not read on an opened page.
- Isolation from outside voices is described as the accelerator. [[sunstein-2009-going-to-extremes]]
- The step from one small group to a whole society is an extrapolation, not a finding.

## Evidence
- Origin: a 1969 paper framed the group as a polarizer of attitudes, extending the earlier risky shift work. Its design and numbers were not read, so it is cited for the concept only. [[moscovici-1969-group-polarizer]]
- A 1976 review gave the effect its standing. Its text was not read; it is cited for priority only. [[myers-1976-group-polarization]]
- Meta-analysis: effect sizes from 21 sources, studies from 1974 to 1982, organised around the social comparison and persuasive arguments accounts. The pooled effect sizes were not read on an opened page, so none is given here. [[isenberg-1986-group-polarization-meta]]
- Deliberation experiment: self-identified liberals and conservatives deliberated in separate groups. Views became more extreme, agreement inside groups rose and diversity of opinion fell. The shift also appeared in anonymous private statements. No effect sizes verified. [[schkade-2010-deliberation-extremism]]
- Modern laboratory work: three experiments tie each mechanism to processing effort. Two gave individuals information about a group; one used real discussion. The abstract gives no size for the basic shift. One laboratory, no independent replication found. [[sieber-2019-processing-effort]]
- Large preregistered experiment in England: 724 Labour and Conservative partisans, 86 group discussions on Zoom, 30 minutes on a government immigration and asylum plan, with a facilitator who stayed in the background and no deliberative rules. People were randomly placed with 6 to 8 fellow partisans or in a group balanced between the parties. Relative to mixed groups, same-party discussion widened the gap between the parties on the policy by more than 1 point on a 0 to 10 scale and raised dislike of the other party by about 5 points on a scale from -100 to +100. Part of that gap is mixed groups moving together: same-party groups rose 1.97 points and mixed groups fell 3.2. One country, one issue, one meeting; persistence not tested. [[hobolt-2023-partisan-echo-chambers]]
- Free talk against rules in one design: participants were sorted into two like-minded enclaves by their attitude to a linguistic minority, then randomly assigned to discuss with or without deliberative norms. Free discussion polarized the groups; groups under norms did not polarize. The abstract gives no sample size and no effect sizes. The team shares an author with the Gronlund study below, so the two count as one group; it is independent of the Schkade experiment. [[strandberg-2017-like-minded-deliberation-norms]]

Grade: contested, matching the ledger claim [[group-polarization-in-deliberation]]. The only meta-analysis could not be read past a truncated abstract. For free discussion the read support is three experiments from three teams, one of them large and preregistered, plus one laboratory's mechanism study. None directly replicates another. The preregistered one compares same-party with mixed groups, and part of its gap is mixed groups depolarizing. Under deliberative rules, like-minded groups did not polarize. So the effect holds for free discussion and is not general. The ledger grades the narrow free-talk version separately, also contested: [[unstructured-like-minded-talk-polarizes]]. Skeptic ruling, 2026-12-26: for free discussion the count of sources meets the solid rule, and the grade still stays contested. The one preregistered experiment tests same-party groups against mixed groups. Of the other two, one compares free talk with talk under deliberative norms and one reports a before-and-after shift with no comparison group; both are read from abstracts with no sample or effect size. No experiment repeats another. The narrow claim lists what would lift it.

## Best counter-evidence
- 2,601 group-issue pairs from 21 Deliberative Polls: no routine polarization. The faint pattern ran toward slight moderation. The size of any distortion depended on the design of the deliberation. The authors created the method, so this is not an independent evaluation. [[luskin-2022-deliberative-distortions]]
- From the same programme: a weekend of moderated small-group deliberation with a national sample, with participants assigned to groups at random. Policy attitudes moved toward each other across party lines and dislike of the other side fell. The abstract gives no effect sizes. The groups were mixed by design, so this marks the limit of the claim and does not contradict polarization among the like-minded. A follow-up by overlapping authors is recorded in the note; whether the attitude changes lasted is not stated there. [[fishkin-2021-america-one-room]]
- Independent test: people with restrictive views on immigration were placed in like-minded groups run under deliberative rules. They became more tolerant, not more extreme. One experiment, one issue. [[gronlund-2015-enclave-deliberation]]
- All three results concern structured deliberation. They limit the claim; they do not test free talk among the like-minded.

## Rival explanations
- Selection, not influence. People who already hold stronger views choose like-minded groups and stay in them, while moderates leave. The group mean moves with no one changing their mind. See [[homophily]].
- Independent people responding to the same signal. Members of one camp read the same news between measurements. Each moves alone. A no-discussion control group is needed to rule this out.
- Public conformity only. Members state a stronger view in the room and keep their private view. The anonymous-statement result argues against this in one study. See [[normative-conformity]].

## Real example
In the deliberation experiment described in [[sunstein-2009-going-to-extremes]] and reported in [[schkade-2010-deliberation-extremism]], liberals who discussed climate change with other liberals grew more concerned. Conservatives who discussed same-sex unions with other conservatives grew more opposed. Each group also became more uniform inside.

## How to use it
- Marketing and community: a forum of existing fans will tend to rate the product higher after talking to each other. Treat that as a biased sample of the market, not as demand evidence. Test with mixed or cold audiences.
- Sales: a buying committee whose members all lean one way before the meeting is likely to leave more committed to that lean. Supply the strongest real counter-arguments early, with real proof.
- Trading: a chat room or desk that shares one view of an asset is likely to grow more confident without new information. That raises the probability of crowded positioning; it says nothing about direction or timing. See [[positioning-and-crowding]] and [[echo-chambers]].

## How it fails or backfires
- The analyst assumes polarization in a group that is in fact mixed or moderated, and predicts extremism that does not come.
- The analyst credits discussion for a shift that selection produced.
- Forced exposure to the other side is assumed to cure it. The book note records one field experiment in which such exposure backfired. [[sunstein-2009-going-to-extremes]]

## Diagnostic questions
1. Did members lean the same way before they met, and how was that measured?
2. Did individuals move, or did the membership change?
3. Was the talk free, or run under rules with a moderator and balanced material?
4. Does the shift show in private, anonymous answers?
5. Did a comparable group that did not talk move the same way?
6. Were opposing arguments voiced at all?
