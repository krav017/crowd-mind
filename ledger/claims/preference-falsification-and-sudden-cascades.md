---
id: preference-falsification-and-sudden-cascades
type: claim
claim: Hidden private preferences make regimes look stable until a sudden cascade
grade: contested
supporting: [kuran-1995-private-truths, kuran-1991-now-out-of-never, lohmann-1994-informational-cascades, jiang-2016-lying-or-believing, granovetter-1978-threshold, andreoni-2021-social-tipping]
opposing: [blair-2020-sensitivity-bias, frye-2017-putin-popularity, shen-2021-self-censorship, opp-1993-dissident-groups-networks]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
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
carryback_p8: {date: 2026-12-27, added: [andreoni-2021-social-tipping, opp-1993-dissident-groups-networks], thin_lines_changed: 4, note: "studies recorded in the jiang-2016, frye-2017 and shen-2021 notes, without notes of their own, are worded as such and not counted", countersign_fix: "2026-12-27, after the librarian's fail in work/r3-countersign.md: Tannenberg 2021 and Chapkovski and Schaub 2022 added to the paragraph on evidence without notes; Kuran's April 1989 paper named. Lists unchanged. Units: 5 for, 4 against"}
librarian_carryback_p8: {date: 2026-12-27, checked: "Second pass after the fail in work/r3-countersign.md. git diff HEAD read, whole file re-read. Failed point cured: Tannenberg 2021 and Chapkovski and Schaub 2022 carried as studies without notes, no weight. Both abstracts opened at OpenAlex (228,000 people, 37 countries, bias in more autocratic countries only, no size; 3,000 people, 71% and 61%): match. April 1989 paper: kuran-1991 note, last section but one. Notes of shen-2021, frye-2017, jiang-2016, opp-1993, andreoni-2021: match. Units: 5 for, 4 against. Contested stands. Carryback at 3 screened. wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
## Why this grade

The mechanism is coherent. The measurements disagree. No field source in the library measured hidden preferences first and then watched a cascade arrive.

The theory is in [[kuran-1991-now-out-of-never]] and [[kuran-1995-private-truths]]. They are one author and count as one source. The kuran-1991 note records that he had set the theory out in a paper dated April 1989, before the events; the reading of the events came after them. The threshold logic is from [[granovetter-1978-threshold]]. These supply a model and a reading of 1989. They do not test it. A theory that predicts surprise is also hard to refute. The threshold half has laboratory support. In [[andreoni-2021-social-tipping]], with 54 groups whose preferences were set by payoffs, a threshold model called the outcome correctly in 96% of cases, and harmful norms often stayed in place. Nothing there was hidden out of fear.

[[lohmann-1994-informational-cascades]] documents a real cascade: 42 Monday demonstrations in Leipzig. It supports the "sudden cascade" part with a rival mechanism. In her account protests reveal information about the regime. They do not unmask fixed preferences. A second rival is exit. [[pfaff-2003-exit-voice-dynamics]] analysed migration and protest across East German counties in 1989 and 1990 and reports an inverted U: protest rose with emigration up to a point and fell beyond it (note, Key findings; abstract only, with no coefficients; counties, not people). On that account the wave of people leaving, and not only hidden preferences or revealed information, drove the marches. A survey of Leipzig residents in autumn 1990 also strains the fear account: expected repression made no difference to who joined, while discontent backed by a sense of influence did, and friends were the main setting for joining ([[opp-1993-dissident-groups-networks]]; asked a year later, abstract only).

[[jiang-2016-lying-or-believing]] is the best measured case among the notes. After a 2006 purge in Shanghai, expressed support rose sharply while a composite meant to capture actual support fell; the abstract sizes neither change. It is one event in one city.

The counter-evidence is about size. [[blair-2020-sensitivity-bias]], a meta-analysis of list experiments, finds sensitivity bias is typically under 10 percentage points; its abstract does not say how many of the pooled studies come from autocracies, so using that figure for regimes is an extrapolation. [[frye-2017-putin-popularity]] puts support for Putin at about 80%, within 10 points of direct polls. [[shen-2021-self-censorship]] finds that citizens of many authoritarian states do not skip regime questions more than citizens of democracies. Each has a gap. List experiments can deflate estimates. A nonresponse index cannot see a false "yes".

Evidence without notes of its own is mixed. Robinson and Tannenberg (2019, Research & Politics, abstract opened at https://api.openalex.org/works/doi:10.1177/2053168019856449) ran list experiments in China and estimate self-censorship of regime support at 24.5 to 26.5 percentage points. The [[jiang-2016-lying-or-believing]] note records a second Chinese study with a large gap (Carter, Carter and Schick 2024: approval above 90% when asked directly, 50 to 70% in list form). The [[shen-2021-self-censorship]] note records a study that answers it. Among more than 228,000 people in 37 African countries, those who believed the government had ordered the survey gave biased answers on trust and approval in the more autocratic countries, and not in the more democratic ones (Tannenberg 2021, by a co-author of the first Chinese study; the abstract calls the bias substantial and gives no size). The [[frye-2017-putin-popularity]] note records weaker signs in Russia. In an online survey of 3,000 Russians in 2022, 71% backed the war when asked directly and 61% in list form (Chapkovski and Schaub). For Putin himself, the 2017 team's later lists fell 10 to 20 points below the polls, but placebo lists showed that the method itself lowers the estimate, and a 2026 paper traces part of such gaps to weak preferences and list format.

So falsification exists, its usual size is disputed, and the link from hidden preferences to sudden collapse is inferred after the fact.

## What would change the grade

Up to solid:
- Verified notes on two or more independent measurements of falsification above 10 points in autocracies, one of them a meta-analysis or large preregistered study. The two Chinese list studies are the first candidates. The African study is a third if its full text gives a size. None has a note.
- And one prospective case: hidden opposition measured before a cascade, with the measured gap predicting where or when public opposition spread.

Down to dead:
- A meta-analysis limited to authoritarian settings that finds bias near zero with methods shown not to deflate.
- Or case studies of several regime collapses showing private and public opinion moved together beforehand.
