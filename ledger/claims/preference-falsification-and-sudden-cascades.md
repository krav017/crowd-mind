---
id: preference-falsification-and-sudden-cascades
type: claim
claim: Hidden private preferences make regimes look stable until a sudden cascade
grade: contested
supporting: [kuran-1995-private-truths, kuran-1991-now-out-of-never, lohmann-1994-informational-cascades, jiang-2016-lying-or-believing, granovetter-1978-threshold]
opposing: [blair-2020-sensitivity-bias, frye-2017-putin-popularity, shen-2021-self-censorship]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-26
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one added passage. Pfaff sentences against the pfaff-2003 note (Method; Key findings): migration and protest across East German counties in 1989 and 1990, inverted U (protest rises with emigration up to a point and falls beyond it), abstract only with no coefficients or turning points, counties and not people: match. Calling it a second rival beside the Lohmann account is a fair reading of the note. Lists: 8 slugs exist, all verified true (kuran-1995 and granovetter-1978 read draft pending the g-k signatures). pfaff-2003 in neither list is fair: it measures no hidden preferences. Units: supporting 4, opposing 3; no supporting note is a replication, meta-analysis or large preregistered study. Grade contested follows. No grade change. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0107 (L-B downstream, Pfaff and Kim)'
  - 'work/fix-theorist-1-handoffs.md: Lohmann line'
  opened:
  - 'library/bench/pfaff-2003-exit-voice-dynamics.md, read in full (verified: true; status draft for a wording fix).'
  - 'https://api.openalex.org/works/doi:10.1086/378342 (200): abstract rebuilt; county-level variation in exit and voice, East Germany 1989 to 1990, inverted-U relation between emigration and protest; is_retracted false.'
  changes:
  - 'Why this grade, Lohmann paragraph: exit added as a second rival mechanism for the Leipzig cascade.'
  lists: 'pfaff-2003-exit-voice-dynamics is in neither list: it offers a rival cause for one cascade and measures no hidden preferences.'
  grade_effect: none; contested stands.
  twins: 'python3 tools/twins.py --slug pfaff-2003-exit-voice-dynamics: copies in map/2-social-influence/norms/preference-falsification.md, map/4-collective-dynamics/thresholds-tipping/critical-mass.md and cases/movements/leipzig-monday-demonstrations-1989.md agree; no other ledger file cites lohmann-1994.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
---
## Why this grade

The mechanism is coherent. The measurements disagree. No source in the library measured hidden preferences first and then watched a cascade arrive.

The theory is in [[kuran-1991-now-out-of-never]] and [[kuran-1995-private-truths]]. They are one author and count as one source. The threshold logic is from [[granovetter-1978-threshold]]. These supply a model and a reading of 1989. They do not test it. A theory that predicts surprise is also hard to refute.

[[lohmann-1994-informational-cascades]] documents a real cascade: 42 Monday demonstrations in Leipzig. It supports the "sudden cascade" part with a rival mechanism. In her account protests reveal information about the regime. They do not unmask fixed preferences. A second rival is exit. [[pfaff-2003-exit-voice-dynamics]] analysed migration and protest across East German counties in 1989 and 1990 and reports an inverted U: protest rose with emigration up to a point and fell beyond it (note, Key findings; abstract only, with no coefficients; counties, not people). On that account the wave of people leaving, and not only hidden preferences or revealed information, drove the marches.

[[jiang-2016-lying-or-believing]] is the one direct measurement in the library. After a 2006 purge in Shanghai, expressed support rose while an indirect measure of actual support fell. It is one event in one city.

The counter-evidence is about size. [[blair-2020-sensitivity-bias]], a meta-analysis of list experiments, finds sensitivity bias is typically under 10 percentage points. [[frye-2017-putin-popularity]] puts support for Putin at about 80%, within 10 points of direct polls. [[shen-2021-self-censorship]] finds that citizens of many authoritarian states do not skip regime questions more than citizens of democracies. Each has a gap. List experiments can deflate estimates. A nonresponse index cannot see a false "yes".

Evidence without a note cuts the other way. Robinson and Tannenberg (2019, Research & Politics, abstract opened at https://api.openalex.org/works/doi:10.1177/2053168019856449) ran list experiments in China and estimate self-censorship of regime support at 24.5 to 26.5 percentage points.

So falsification exists, its usual size is disputed, and the link from hidden preferences to sudden collapse is inferred after the fact.

## What would change the grade

Up to solid:
- Verified notes on two or more independent measurements of falsification above 10 points in autocracies, one of them a meta-analysis or large preregistered study.
- And one prospective case: hidden opposition measured before a cascade, with the measured gap predicting where or when public opposition spread.

Down to dead:
- A meta-analysis limited to authoritarian settings that finds bias near zero with methods shown not to deflate.
- Or case studies of several regime collapses showing private and public opinion moved together beforehand.
