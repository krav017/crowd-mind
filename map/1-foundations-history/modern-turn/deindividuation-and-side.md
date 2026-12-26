---
id: deindividuation-and-side
type: model-card
title: Deindividuation and the SIDE model
branch: 1
grade: contested
sources: [festinger-1952-deindividuation, zimbardo-1969-human-choice, reicher-1995-side-model, postmes-1998-deindividuation, huang-2016-anonymity-conformity-meta, chu-2026-anonymity-cyber-aggression, johnson-1979-valence-of-cues, diener-1976-halloween-deindividuation]
related: [le-bon-group-mind, what-died-and-why, self-categorization-theory, social-identity-model-of-crowds, mcphail-critique, pile-ons, descriptive-and-injunctive-norms, normative-conformity]
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-26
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
  - 'Best counter-evidence, last bullet: "No independent update was found" contradicted the card itself, which cites an independent meta-analysis. The bullet now names it, scopes it to online conformity, says its abstract reports no publication-bias test, and keeps only the narrow absence (no re-pooling of the 1998 study set in the library). Figures from the ledger twin that the note does not hold were left out. Grade unchanged.'
  run_check: 'Copied-run check, new sentences, 7 words, against the Huang abstract: no shared run.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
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

On paper there are two meta-analyses from different first authors. The card stays contested: the first is by the model's authors, the second measures conformity, not antisocial acts, and the ledger claim [[anonymity-makes-crowds-antisocial]] is contested.

## Best counter-evidence
- [[chu-2026-anonymity-cyber-aggression]]: meta-analysis of 80 studies, N = 57,725. Anonymity and cyber aggression correlate at r = .463, 95% CI .342 to .568. The authors read this as support for classic deindividuation. It pools correlations, so aggressive users seeking anonymity is not ruled out. The abstract does not code group norms, so it does not test SIDE directly.
- [[zimbardo-1969-human-choice]]: hooded women students gave longer shocks than students with name tags. The same chapter reports hooded Belgian soldiers giving shorter shocks.
- [[diener-1976-halloween-deindividuation]]: anonymous children in groups broke a rule most often. Percentages are not verified. No replication was found.
- [[huang-2016-anonymity-conformity-meta]] also limits SIDE. The effect is small, rests on 13 articles and is absent for two of three kinds of anonymity.
- The 1998 pooling predates modern bias correction. The one independent pooling in the library that bears on it, [[huang-2016-anonymity-conformity-meta]], covers online conformity only. Its full text runs no test for publication bias and names that bias as a limit (same note, Replication and critique; p. 412). No later re-pooling of the 1998 study set is in the library.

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
