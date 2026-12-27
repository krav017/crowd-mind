---
id: rational-herding-and-fragile-cascades
type: claim
claim: Rational people can herd on thin information, and the resulting cascades are fragile
grade: contested
supporting: [bikhchandani-1992-informational-cascades, banerjee-1992-herd-behavior, anderson-1997-cascades-laboratory, hung-2001-cascades-replication, goeree-2007-self-correcting-cascades, noth-2002-cascades-overconfidence]
opposing: [weizsacker-2010-follow-others, kubler-2004-limited-depth-reasoning, ziegelmeyer-2010-fragility-cascades, goeree-2007-self-correcting-cascades, drehmann-2005-herding-contrarian-internet]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one changed sentence and one list entry. Drehmann sentence against the drehmann-2005 note (Method; Key findings): internet experiment, more than 6,400 subjects, a flexible market price prevented herding, contrarian behaviour distorted prices, abstract only: match. Lists: 9 distinct slugs exist, all verified true (hung-2001 reads draft pending the g-k signatures; goeree-2007 sits on both lists). drehmann-2005 as opposing is fair: with a flexible price the herding half did not appear. The skeptic left open whether cipriani-2005 should join it in the list; not required, the body links it. Units: supporting 5, opposing 4. Grade contested follows. History rows for solid and contested on 2026-12-13 present. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: solid, reason: "seed grade from the build brief"}
  - {date: 2026-12-13, grade: contested, reason: "Herding in the lab is replicated, but a 13-experiment meta-dataset shows subjects under-follow, and the fragility half has direct evidence on both sides (Goeree 2007 for, Ziegelmeyer 2010 against)."}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0048 (S-A)'
  opened:
  - 'library/bench/drehmann-2005-herding-contrarian-internet.md, read in full (verified: true; status draft for a wording fix).'
  - 'https://api.openalex.org/works/doi:10.1257/000282805775014317 (200): abstract rebuilt; more than 6,400 subjects, flexible price prevents herding, contrarian behaviour distorts prices; is_retracted false.'
  changes:
  - 'Why this grade, price-limit paragraph: the stale no-note citation now links the note; the contrarian finding is added from the note. The new-search paragraph already linked the note and is unchanged.'
  lists: 'drehmann-2005-herding-contrarian-internet added to opposing: with a flexible price the herding in part two did not appear. cipriani-2005-herd-behavior-laboratory-market reports the same boundary and stays linked in the body only; the librarian may ask for it in the list too.'
  grade_effect: none; contested stands.
  twins: 'python3 tools/twins.py --slug drehmann-2005-herding-contrarian-internet: copies in ledger/claims/lab-cascades-form-but-subjects-under-follow.md and map/4-collective-dynamics/cascades-herding/informational-cascades.md agree.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [noth-2002-cascades-overconfidence, eyster-2010-naive-herding], thin_lines_changed: 2, note: "eyster-2010 in the body only, for the 2021 test its note records; Park and Sgroi 2012 worded as recorded in the drehmann-2005 note"}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All cited notes opened with their critique sections; abstracts of Angrisani 2021 and Noth and Weber 2003 re-opened at OpenAlex. Units by hand: 6 for (Bikhchandani; Banerjee; Anderson; Hung; Goeree; Noth), 4 against (Weizsacker with Kubler; Ziegelmeyer; Goeree; Drehmann). Contested stands. Carryback at 3: nothing left at 5 or more. Card informational-cascades agrees. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["'gained nothing' now reads 'gained no break rates': the Noth abstract does bear on when copying breaks", "'Three laboratories' now reads 'At least three': the Goeree and Ziegelmeyer notes also report cascades"]}
---
## Why this grade

The claim has three parts. Each has a different standing.

Part one: herding can be rational. This is a theorem. [[bikhchandani-1992-informational-cascades]] and [[banerjee-1992-herd-behavior]] prove it independently. A proof shows what is possible. It does not show what people do.

Part two: real people herd this way. [[anderson-1997-cascades-laboratory]] saw cascades form in a paid urn task. [[hung-2001-cascades-replication]], from a different lab, replicated it. So lab cascades exist. But [[weizsacker-2010-follow-others]] pooled 13 such experiments. When following others against one's own signal paid better, most players did not follow. The average player switched only when the odds against the own signal passed 2:1, not 1:1. A 2013 comment confirms the violation but finds it smaller. [[kubler-2004-limited-depth-reasoning]] finds subjects reason only a few steps about others. That paper shares an author with the meta-dataset. [[goeree-2007-self-correcting-cascades]] independently finds overweighting of private signals. So people herd less than the rational model says. A 2021 belief-statement experiment, recorded in the [[eyster-2010-naive-herding]] note, points to the same cause: a model of overconfidence in one's own signal fitted the data, and the rational benchmark did not.

Part three: cascades are fragile. [[goeree-2007-self-correcting-cascades]] supports it. In long sequences cascades were short-lived and reversals usually went to the correct state. [[ziegelmeyer-2010-fragility-cascades]] opposes it. Better-informed subjects broke only one third of cascades, and 15% after five or more matching guesses. No replication of either design is in the library.

Two halves, real evidence on both sides of each. That is contested.

One more limit. All these tasks lack prices. [[drehmann-2005-herding-contrarian-internet]] ran more than 6,400 subjects in an internet experiment and found that a flexible market price prevented herding; contrarian trading then distorted prices instead (note, Key findings; abstract only). The limit is not absolute: the same note records a 2012 laboratory market with prices (Park and Sgroi) in which some kinds of information did produce herding.

New search, 2026-12-13. The grade stays contested. [[noth-2002-cascades-overconfidence]] adds a third lab that observed cascades, and [[ziegelmeyer-2013-weizsacker-comment]] now has a note: under-following is confirmed and smaller than first estimated. The fragility half gained no break rates. [[bikhchandani-2024-cascades-social-learning]] is a theory review by the original authors and pools no break rates. [[celen-2004-cascades-vs-herds]] and [[alevy-2007-cascades-market-professionals]] give no cascade rates in their abstracts. The price boundary is now a two-lab result: [[drehmann-2005-herding-contrarian-internet]] and [[cipriani-2005-herd-behavior-laboratory-market]]. It was not split off as solid. The only source typed as a replication, [[cipriani-2009-herding-professionals]], is same-lab and shows herding returning in part under event uncertainty.

Narrow version graded solid: [[lab-cascades-form-but-subjects-under-follow]]

## What would change the grade

Up to solid:
- A preregistered replication that runs the Goeree and Ziegelmeyer designs side by side and shows when cascades break: by length, by who holds the contrary signal, by noise.
- A meta-analysis of cascade length and break rates across labs.
- Narrowing to "cascades form in sequential-choice experiments" no longer helps here. At least three laboratories have seen them, and that claim already stands apart as solid: [[lab-cascades-form-but-subjects-under-follow]].

Down to dead: field or lab evidence that apparent cascades vanish once payoff links and conformity rewards are removed. Hung and Plott show that payment rules move cascade rates, but their individual-reward treatment still produced cascades.
