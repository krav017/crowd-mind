---
id: deindividuation-and-side
type: model-card
title: Deindividuation and the SIDE model
branch: 1
grade: contested
sources: [festinger-1952-deindividuation, zimbardo-1969-human-choice, reicher-1995-side-model, postmes-1998-deindividuation, huang-2016-anonymity-conformity-meta, chu-2026-anonymity-cyber-aggression, johnson-1979-valence-of-cues, diener-1976-halloween-deindividuation, spears-2016-deindividuation, rost-2016-online-firestorms]
related: [le-bon-group-mind, what-died-and-why, self-categorization-theory, social-identity-model-of-crowds, mcphail-critique, pile-ons, descriptive-and-injunctive-norms, normative-conformity]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Best counter-evidence, Halloween bullet: the absence line scoped to direct replications and dated, and two close 1979 studies named as lacking a note; grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Halloween bullet against the Diener note and the OpenAlex abstracts of both 1979 papers, opened today: masks (a changed manipulation, so not a direct repeat) and self-awareness, two shared authors (Beaman, Diener): match; absence line dated and scoped", verdict: pass}
skeptic_recheck_4_p8: {date: 2026-12-26, checked: "git diff a466cc7: one bullet changed, Best counter-evidence, last bullet; it is the replacement text of work/recheck-r4-cards-A-fails.md, word for word. Compared with the three notes as they stand. huang-2016-anonymity-conformity-meta (verified true; status draft for an owed signature): points the same way as the 1998 pooling, online conformity only, no test for publication bias in the full text, bias named as a limit on p. 412. chu-2026-anonymity-cyber-aggression (verified): pooled correlations between anonymity and cyber aggression, read by its authors as support for deindividuation theory, abstract only, and the note records no test for publication bias. postmes-1998-deindividuation (verified): predates modern bias correction. Huang and Chu share no author with the 1998 paper or with each other. The Chu figures in the first bullet of the section match its note. Search re-run today: 11 library notes name both deindividuation and anonymity; three are typed meta-analysis, replication or large-preregistered, the 1998 paper, Huang 2016 and Chu 2026; neither later one re-pools the 1998 set. A looser grep for either word gives 27 notes and four more typed ones (becker-2019, bouwmeester-2017, lalancette-1990, blair-2020); each uses anonymous only to describe its own procedure and none pools deindividuation studies, so the absence line holds on both searches. Grade contested, unchanged. validate.py: no grade-label warning. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["Wording only, in the search bracket: 'library grep for deindividuation and anonymity' now reads 'library grep for notes that name both deindividuation and anonymity' and gives the count, 11 notes. The count of three typed notes is exact for that search and not for a grep on either word. No claim changed."]}
skeptic_recheck_p8:
  date: 2026-12-26
  agent: skeptic
  verdict: fail
  checked: "git diff ebc3b01: Evidence, Huang bullet (metric, pooled counts and interval added) and Best counter-evidence, last bullet (rewritten). Huang figures compared with the huang-2016-anonymity-conformity-meta note and with the open PDF fetched today (ijoc.org article download 4037/1544, 19 pages): Pearson's r, p. 405; 23 correlations, N = 2,042, 95% interval 0.08 to 0.24, p. 407; publication bias named as a limit, p. 412; no funnel, fail-safe, trim or Egger test in the text. All confirmed. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file."
  passes:
    - "Evidence, Huang bullet: every added figure and page locator is confirmed on the page. This part needs no change."
  reasons:
    - "Best counter-evidence, last bullet: the words that Huang 2016 is the one independent pooling in the library that bears on the 1998 pooling are contradicted by a note this card cites. chu-2026-anonymity-cyber-aggression is a meta-analysis by other authors (80 studies, N = 57,725), it is the first bullet of the same section, and its note links postmes-1998-deindividuation on its critique line as a result it conflicts with in emphasis. Two independent poolings in the library bear on the 1998 result, and they point in different directions."
    - "Same bullet: the closing absence line (no later re-pooling of the 1998 study set in the library) does not end with what was searched."
  correction: "Exact replacement text is in work/recheck-r4-cards-A-fails.md. Substance, so not fixed in place (W34)."
glossary:
  deindividuation: "Classic idea: in a group, people stop feeling singled out, inner restraints weaken, and impulsive acts follow."
  SIDE: "Social identity model of deindividuation effects: anonymity shifts people to a group identity and its norms."
  cognitive route: "In SIDE, anonymity makes the group identity more salient, so members conform more to its norm."
  strategic route: "In SIDE, anonymity changes what members can safely express in front of a powerful out-group."
  visual anonymity: "Not being seen by others, as distinct from being unnamed or physically apart."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "each cited source note opened; abstracts of the load-bearing sources re-fetched at OpenAlex; numbers traced; grade checked against the ledger claims"
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T3: T3-6 (A3324)'
  - 'Third pass (2026-12-26): work/fix-librarian-A-handoffs.md, theorist item 2 (the Huang note was extended from the open full text)'
  opened:
  - 'https://api.openalex.org/works/W2223832088 (200): Huang and Li abstract (13 articles; no publication-bias test mentioned). Note huang-2016-anonymity-conformity-meta read in full.'
  - 'Third pass (2026-12-26): note huang-2016-anonymity-conformity-meta read as it stands after the librarian fix (verified true, status draft, skeptic re-sign under way): Method (Pearson r, p. 405), Key findings (23 correlations, 2,042 participants, interval 0.08 to 0.24, p. 407), Replication and critique (no publication-bias test; named as a limit, p. 412). No page outside the repository opened.'
  changes:
  - 'Third pass (2026-12-26): Evidence, Huang bullet: "the metric is not shown in the abstract" replaced by the metric, the count of pooled correlations and people, and the interval, as the note records them from the full text. Best counter-evidence, last bullet: "its abstract reports no test" tightened to what the note now records from the full text. Grade unchanged.'
  - 'Fourth pass (2026-12-26): work/recheck-r4-cards-A-fails.md, the one fail. Best counter-evidence, last bullet replaced with the skeptic''s exact text: "the one independent pooling" was wrong, because chu-2026-anonymity-cyber-aggression, cited in the same section, is a second independent pooling that points the other way. The bullet now names both, and the absence line ends with its search. Written from the two notes as they stand (huang-2016-anonymity-conformity-meta: Replication and critique; chu-2026-anonymity-cyber-aggression: Thesis, Method, Replication and critique); the library search was rerun and gives the same three notes. No number added. No page outside the repository opened. Grade unchanged. Status stays draft for the skeptic re-sign.'
  - 'Best counter-evidence, last bullet: "No independent update was found" contradicted the card itself, which cites an independent meta-analysis. The bullet now names it, scopes it to online conformity, says its abstract reports no publication-bias test, and keeps only the narrow absence (no re-pooling of the 1998 study set in the library). Figures from the ledger twin that the note does not hold were left out. Grade unchanged.'
  run_check: 'Copied-run check, new sentences, 7 words, against the Huang abstract: no shared run.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [spears-2016-deindividuation, rost-2016-online-firestorms], thin_lines_changed: 0}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 against the two added notes: spears-2016 (handbook review by a builder of the model, mixed support for the classic account, no data beyond 1998, the 2017 outside review) and rost-2016 (one petition platform, named users harsher, anonymity chosen; the laboratory experiment of another team worded as recorded in the note, no link, no weight). All match. Thin lines re-run: the 11-note search holds with the same three typed notes; no replication of the 1976 Halloween study is held. carryback.py at min-score 5: only vanzomeren-2008 is left, on who joins, not on anonymity. Ledger sibling agrees on grade and content; it does not yet name rost-2016. Grade contested unchanged. wording_check: 0 prose hits.", verdict: pass}
---
## Claim
Anonymity in a group does not remove self-control; it changes which norm controls, so anonymous members follow the local group norm more closely, for better or worse.

## Mechanism
The classic account, described as history:
1. Anonymity, arousal and group immersion lower self-awareness.
2. Inner restraints weaken.
3. Impulsive, often antisocial acts follow.

This line runs from [[le-bon-group-mind]] through [[festinger-1952-deindividuation]] to [[zimbardo-1969-human-choice]].

The SIDE account:
1. The self has a personal level and a group level. See [[self-categorization-theory]].
2. Anonymity hides personal differences between members.
3. Cognitive route: the group identity becomes more salient. Members conform more to the group norm.
4. Strategic route: members who cannot be identified by an out-group can express group norms that the out-group would punish.
5. Direction depends on the norm. A prosocial norm gives prosocial acts. A hostile norm gives hostile acts.

## Boundary conditions
- SIDE needs a group identity and a norm that members can read. Anonymity with no group predicts little.
- The independent meta-analysis found a clear effect for visual anonymity only.
- Most evidence is from laboratories and online text groups, not street crowds.
- SIDE does not say anonymity is safe. Where the local norm is hostile, it predicts hostility.

## Evidence
- [[postmes-1998-deindividuation]]: meta-analysis of 60 studies that manipulated anonymity, self-awareness and group size. Little support for antinormative behaviour or for a distinct deindividuated state. Results fitted situation-specific norms better than general norms. The authors are proponents of SIDE. Effect sizes are not verified.
- [[huang-2016-anonymity-conformity-meta]]: meta-analysis of 13 articles by authors outside the SIDE group. Anonymity online goes with more conformity to group norms. Weighted mean effect 0.16; visual anonymity 0.33; outgroup present 0.22, no outgroup 0.10. The metric is Pearson's r (note, Method; full text, p. 405). The overall figure pools 23 correlations from 2,042 participants, with a 95% interval of 0.08 to 0.24 (note, Key findings; p. 407).
- [[johnson-1979-valence-of-cues]]: a shock experiment with costumes. Anonymity had no main effect. The costume cue set the direction. The design details are second-hand.
- [[reicher-1995-side-model]]: the theory statement. No numbers.
- [[spears-2016-deindividuation]]: a handbook review by one of the model's builders. On close reading the primary studies give at best mixed support for the classic account, and textbooks report them as stronger than they are. It adds no data beyond the 1998 pooling. The note records an outside review from 2017 that still treats several theoretical questions as open.
- [[rost-2016-online-firestorms]]: field data from one petition platform. In online firestorms, users who posted under their names were more aggressive than anonymous users. Anonymity was chosen, not assigned. The note records a laboratory experiment by a different team, with no note of its own, in which an aggressive peer norm raised aggressive wording and named users were not harsher.

On paper there are two meta-analyses from different first authors. The card stays contested: the first is by the model's authors, the second measures conformity, not antisocial acts, and the ledger claim [[anonymity-makes-crowds-antisocial]] is contested.

## Best counter-evidence
- [[chu-2026-anonymity-cyber-aggression]]: meta-analysis of 80 studies, N = 57,725. Anonymity and cyber aggression correlate at r = .463, 95% CI .342 to .568. The authors read this as support for classic deindividuation. It pools correlations, so aggressive users seeking anonymity is not ruled out. The abstract does not code group norms, so it does not test SIDE directly.
- [[zimbardo-1969-human-choice]]: hooded women students gave longer shocks than students with name tags. The same chapter reports hooded Belgian soldiers giving shorter shocks.
- [[diener-1976-halloween-deindividuation]]: anonymous children in groups broke a rule most often. Percentages are not verified. No direct replication was found (OpenAlex searches, 2026-12-13, recorded in the note). Two close Halloween studies from 1979 exist and have no source note, so they are named but not weighed here: Miller and Rowold (doi 10.2466/pr0.1979.44.2.422), on masks, and Beaman and colleagues (doi 10.1037/0022-3514.37.10.1835), on self-awareness, with two authors of the 1976 study.
- [[huang-2016-anonymity-conformity-meta]] also limits SIDE. The effect is small, rests on 13 articles and is absent for two of three kinds of anonymity.
- The 1998 pooling predates modern bias correction. Two independent poolings in the library bear on it, and they point in different directions. [[huang-2016-anonymity-conformity-meta]] agrees with it but covers online conformity only; its full text runs no test for publication bias and names that bias as a limit (same note, Replication and critique; p. 412). [[chu-2026-anonymity-cyber-aggression]] pools correlations between anonymity and cyber aggression, and its authors read the result as support for the classic account (first bullet above; abstract only, and the note records no test for publication bias). No later re-pooling of the 1998 study set is in the library (searched: library grep for notes that name both deindividuation and anonymity, 2026-12-26, 11 notes; three of them are typed meta-analysis, replication or large-preregistered: the 1998 paper, Huang 2016 and Chu 2026, and neither later one re-pools the 1998 set).

## Rival explanations
- Loss of restraint: the classic account. It fits the online correlation and the Halloween result. It does not fit the soldiers or the nurse costumes.
- Accountability: anonymous people cannot be punished, so they take what they want. This explains the Halloween result without any change of self.
- Selection, not influence: people who intend to be aggressive choose anonymous settings, masks and throwaway accounts. This applies directly to correlational data.
- Independent people responding to the same signal: a hostile cue, such as an insulting post or a hood that signals aggression, moves each person separately. No group identity is needed.
- Both SIDE and the classic account can hold if the norm in many online spaces is hostile.

## Real example
Two experiments in one 1969 chapter. Hooded students gave longer shocks than identifiable ones. Hooded soldiers gave shorter shocks than identifiable ones. The same manipulation gave opposite results in two groups. SIDE predicts that direction depends on the group and its norm. See [[zimbardo-1969-human-choice]].

## How to use it
- Platform and community design: removing anonymity is not a general cure. First find the norm. Then make a prosocial norm visible. See [[descriptive-and-injunctive-norms]].
- Marketing: anonymous community feedback tracks the community norm. Read it as a norm signal.
- Trading: anonymous forums can show strong conformity to the board's prevailing view. Agreement there is weaker evidence than it looks, because posts are not independent. See [[echo-chambers]] and [[wisdom-of-crowds]].
- Detection: a flood of uniform anonymous posts can also be manufactured. See [[synthetic-consensus]].

## How it fails or backfires
- Reading SIDE as "anonymity is harmless". It is not when the norm is hostile.
- Forcing real names where the norm is already hostile. Hostility may continue, and vulnerable users lose protection.
- Assuming a visible norm exists. In a new or mixed group there may be none to follow.
- Treating online correlations as proof for street crowds, or the reverse.

## Diagnostic questions
1. Is there a group identity here, or only unconnected anonymous people?
2. What is the local norm, and can members see it?
3. Which kind of anonymity is present: visual, by name, or physical?
4. Is an out-group watching that could punish members?
5. Did aggressive people choose the anonymous setting?
6. Would the act bring approval or disapproval from fellow members?
