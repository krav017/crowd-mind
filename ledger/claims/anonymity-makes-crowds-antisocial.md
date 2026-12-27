---
id: anonymity-makes-crowds-antisocial
type: claim
claim: Anonymity in a crowd makes people antisocial
grade: contested
supporting: [zimbardo-1969-human-choice, diener-1976-halloween-deindividuation, chu-2026-anonymity-cyber-aggression]
opposing: [postmes-1998-deindividuation, huang-2016-anonymity-conformity-meta, johnson-1979-valence-of-cues, reicher-1995-side-model, spears-2016-deindividuation, rost-2016-online-firestorms]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 9 cited notes opened, with their Replication and critique sections, and festinger-1952. huang-2016 (0.16, 0.33, two kinds not different from zero), rost-2016 with the laboratory experiment its note records, and chu-2026 (80 studies, 57,725, r = .463) match. Library grep on anonymity and deindividuation tried. Units: 3 for, 4 against (the three rival-model papers as one voice). Not dead: the outside pooling measures conformity, and chu-2026 points the other way. Contested stands. Card deindividuation-and-side agrees. wording_check --offline --cross: 0 prose hits.", verdict: pass}
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; two changed passages and one list entry. Chu bullet against the chu-2026 note (Method; Key findings; Replication and critique): meta-analysis, 80 studies, 57,725 participants, r = .463 with interval .342 to .568, authors read it as support for deindividuation theory, online only, correlations cannot separate cause from selection, abstract silent on manipulated anonymity and on group norms: all match. Last line of the grade section against the same note: written from the abstract, full text unread: match. Lists: 8 slugs exist, all verified true (huang-2016 reads draft pending the g-k signatures). chu-2026 as supporting is fair and its limits are in the body. Units: supporting 3, opposing 4. Grade contested follows; history rows for dead and contested on 2026-12-13 present; no change in phase 8. wording_check offline cross: one 7-token run shared with the spears-2016 full text in the Postmes bullet, a sentence that predates phase 8. Fixed in place: the phrase on anonymity and group immersion reworded, same meaning, checked against the postmes-1998 note. Re-run after the fix: 0 prose hits.", verdict: minor}
grade_history:
  - {date: 2026-12-13, grade: dead, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "Real evidence on both sides. The refutation rests on one meta-analysis by proponents of the rival model plus an online conformity meta-analysis. A 2026 meta-analysis found by the skeptic, not yet in the library, links anonymity to online aggression."}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0043 (S-A)'
  opened:
  - 'library/frontier-2020s/chu-2026-anonymity-cyber-aggression.md, read in full (verified: true, evidence_type meta-analysis).'
  - 'https://api.openalex.org/works/doi:10.1177/15248380261476605 (200): abstract rebuilt; 71 articles, 80 studies, 57,725 participants, r = .463 with interval .342 to .568 match; is_retracted false.'
  changes:
  - 'For the claim, third bullet: the stale not-in-the-library line now cites the note, with the pooled correlation, its interval and the limits the note records.'
  - 'What would change the grade, last line: the request for a note is replaced by what the note still lacks (full text unread).'
  lists: chu-2026-anonymity-cyber-aggression added to supporting. It is the only pooled result that favours the claim. It is correlational and online only, which the body states.
  grade_effect: none; contested stands. The 2026-12-13 downgrade from dead already weighed this paper from its abstract.
  twins: 'python3 tools/twins.py --slug chu-2026-anonymity-cyber-aggression: copies in ledger/claims/crowds-follow-shared-identity-and-norms.md and map/1-foundations-history/modern-turn/deindividuation-and-side.md; both read and agree (r = .463, correlational, online).'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [rost-2016-online-firestorms], thin_lines_changed: 0}
---
## Why this grade

As a general law the claim fails. As a conditional effect it has support. That is contested, not dead.

Against the general law:

- [[postmes-1998-deindividuation]] pooled 60 studies. It found little support for the view that being anonymous and immersed in a group produces norm-breaking. People followed the norm of the situation more closely.
- [[huang-2016-anonymity-conformity-meta]], by other authors, pooled 13 articles on online groups. Anonymity went with more conformity to group norms. The weighted mean effect was 0.16. For visual anonymity it was 0.33; for the other two kinds the result did not differ from zero (note, Key findings).
- [[johnson-1979-valence-of-cues]] found no main effect of anonymity on shocks. The costume cue set the direction.
- [[zimbardo-1969-human-choice]] contains its own counter-example. Hooded soldiers gave shorter shocks.
- [[reicher-1995-side-model]] and [[spears-2016-deindividuation]] explain the pattern: anonymity changes which norm governs. They share authors with the 1998 pooling, so the three are one voice.
- [[rost-2016-online-firestorms]], field data from one petition platform by another team: during online firestorms, people posting under their names were more aggressive than anonymous ones. Users chose whether to be named, and the abstract gives no effect size. The note records a laboratory experiment by a different team, with no note of its own. There anonymity had no direct effect on aggressive wording, and named users were not found to be harsher.

For the claim:

- In [[zimbardo-1969-human-choice]], hooded students gave longer shocks.
- In [[diener-1976-halloween-deindividuation]], anonymous children in groups broke a rule most often. Lower risk of being caught explains this as well as loss of self does.
- [[chu-2026-anonymity-cyber-aggression]], a meta-analysis of 80 studies with 57,725 participants, found that anonymity correlated with cyber aggression at r = .463 (95% interval .342 to .568). Its authors read that as support for deindividuation theory (note, Method; Key findings; abstract only). It concerns online behaviour, not physical crowds. It pools correlations, so it cannot tell anonymity causing aggression from aggressive users seeking anonymity. The abstract does not say how many studies manipulated anonymity or whether group norms were coded, so it does not test the rival model (note, Replication and critique).

Why not dead: the main refutation is by authors of the rival model. The independent meta-analysis measures conformity, not antisocial acts. The supporting results stand, though neither experiment has a replication in the library. Why not solid: no verified source shows a general effect in crowds, and the 1998 pooling runs against one.

The rival model itself predicts antisocial acts when the group norm is antisocial.

## What would change the grade

Down to dead: an updated meta-analysis of experiments, by a team outside the dispute, that again finds no general effect of anonymity on antisocial acts and shows that the group norm sets the direction.

Up: field or experimental work in physical crowds, preregistered, showing that anonymity raises antisocial acts when the norm is held constant or is prosocial. Two independent teams would be needed for solid.

The 2026 meta-analysis now has a note, [[chu-2026-anonymity-cyber-aggression]], written from the abstract. Its full text has not been read, so how many of its 80 studies manipulated anonymity is still unknown.
