---
id: gu-2025-collective-oscillations
type: source-note
title: "Emergence of collective oscillations in massive human crowds"
authors: ["Gu, François", "Guiselin, Benjamin", "Bain, Nicolas", "Zuriguel, Iker", "Bartolo, Denis"]
year: 2025
venue: "Nature, 638(8049), 112-119"
doi_or_url: 10.1038/s41586-024-08514-6
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41586-024-08514-6
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: navarra-pedestrian-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record and abstract re-fetched on OpenAlex: title, authors, year, volume and pages match; no retraction flag."
    - "Full text opened on Europe PMC (PMC11798876)."
    - "OpenAlex citing-works search for comment, reply, replication, critique, correction and retraction run on 2026-12-13. No independent re-measurement or comment found."
  fixes:
    - "Critique: the note said the finding is in line with the earlier turbulence reports. The full text disputes the turbulence label, so the sentence is corrected."
    - "Method: added the crowd size, the years measured and the Duisburg density from the full text."
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Edited paragraph checked against the echeverria-huarte-2026 full text: reference 9 is this paper, cited as showing similar numbers and sizes of clockwise and counterclockwise regions in a very dense crowd. OpenAlex re-fetched: Zuriguel is an author of both, so the 'not independent labs' statement and the navarra-pedestrian-lab group are right."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the disputed label is now attributed to the 2012 Love Parade analysis the full text cites for it (a held note), and the 2013 study is credited, as in the full text, with reporting periodic oscillations; full text re-opened today; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; git diff ebc3b01 read line by line. OpenAlex and Crossref: Nature 638(8049) 112-119, no update. Full text opened (PMC11798876): more than 5,000 people, about 50 m by 20 m, 2019, 2022, 2023 and 2024, Duisburg 8 plus or minus 1 per square metre; the turbulence label is cited to reference 4 (Helbing and Mukerji 2012) and reference 21 (Ma 2013) is credited with periodic velocity oscillations. Abstracts of both opened. Echeverria-Huarte 2026 full text opened (PMC13254405): its reference 9 is this paper, used as the note says. 130 citing titles screened: no independent re-measurement. Group navarra-pedestrian-lab right (Zuriguel on both). Two wording fixes in place: the sentence on Ma and colleagues is limited to the passage it reports, and the map line now says a confined crowd once dense enough, as the Thesis does, instead of density alone. Dependents line compared with grep. No shared run of 7 words with the full text except one place name.", verdict: minor}
---
## Thesis
A confined crowd of thousands, once dense enough, starts to swing in large slow orbits on its own. No one leads it and no one intends it. The motion follows from mechanics.

## Method
Measurement of the motion of thousands of densely packed people at the San Fermín festival in Spain, followed by a mechanical model built from the measurements and from symmetry arguments. The authors then looked for the same motion in footage from the start of the 2010 Love Parade disaster. Abstract read on OpenAlex. Full text read on Europe PMC (PMC11798876): the festival opening gathers more than 5,000 people each year on a square about 50 m by 20 m, spectra are shown for 2019, 2022, 2023 and 2024, and the Duisburg crowd was analysed at a density of 8 plus or minus 1 people per square metre.

## Key findings
- Dense crowds organised into large oscillators that moved hundreds of people in orbits, without outside guidance.
- A model with a particular friction-like force reproduces the transition to these oscillations and the measurements.
- Similar motion was seen as the Love Parade disaster began.
- The authors propose a way to anticipate the onset.

## Replication and critique
No retraction or correction on the Crossref record. Published in 2025; no independent re-measurement by another group was found in the OpenAlex citing list on 2026-12-13. The check on Love Parade footage is by the same team, so it is a robustness test, not an outside replication. One author is also on [[pastor-2015-faster-is-slower]]. The festival crowd was dense but not a disaster, which is a strength for the argument: the collective motion appears without any emergency or fear. On one point the paper agrees with [[helbing-2007-crowd-disasters]] and [[ma-2013-crowd-quakes]], from different labs with different methods: a very dense crowd moves collectively without anyone intending it. On another it disagrees. The full text says the Duisburg motion was periodic, not turbulent, and treats the turbulence label as a misdescription. The label it disputes is cited there to Helbing and Mukerji 2012, held as [[helbing-2012-love-parade]] (reference 4; Europe PMC, PMC11798876, re-opened 2026-12-26). The same passage credits [[ma-2013-crowd-quakes]] (reference 21) with having reported periodic velocity oscillations at Duisburg. Against Ma and colleagues, that passage objects only to the form of the motion: orbits with a rotation direction, not back-and-forth swaying. Which description is right is open. A 2026 paper from a team that includes Zuriguel, [[echeverria-huarte-2026-counterclockwise]], found that sparse roaming crowds circle counterclockwise because of a bias in each walker, not interaction. It is not a direct rival: it studies low density, and its full text cites this paper as showing no net preferred direction in a very dense crowd. Read together, the two separate a low-density individual bias from a high-density mechanical rotation; they are not independent labs.

## What it changes in the map
Third lab and third setting showing that uncontrolled collective motion can start in a confined crowd once it is dense enough, with no outside cue. Strong support for the physical half of the crush claim.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[canetti-crowd-types]]`, `[[crowd-crush]]`, `[[crowd-density-and-flow]]`, `[[festival-crowds]]`, `[[pilgrimage-crowds]]`; claims: `[[crowd-crushes-come-from-density-not-panic]]`, `[[dense-crowds-move-collectively-without-intent]]`; cases: `[[love-parade-2010]]`, `[[mina-hajj-crush-2015]]`; frontier: `[[frontier-crowd-safety-and-dynamics]]`, `[[hypothesis-oscillation-onset-warning]]`, `[[review]]`; methods: `[[fieldwork]]`; synthesis: `[[unified-model]]`; other notes: `[[bhargavan-2026-cctv-early-warning]]`, `[[echeverria-huarte-2026-counterclockwise]]`, `[[kim-2026-itaewon-early-warning-index]]`, `[[ma-2013-crowd-quakes]]`.
