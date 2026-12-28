---
id: everall-2025-pareto-tipping
type: source-note
title: "The Pareto effect in tipping social networks: from minority to majority"
authors: ["Everall, Jordan P.", "Tschofenig, Fabian", "Donges, Jonathan F.", "Otto, Ilona M."]
year: 2025
venue: "Earth System Dynamics, 16(1), 189-214"
doi_or_url: 10.5194/esd-16-189-2025
verified: true
verified_via: https://esd.copernicus.org/articles/16/189/2025/esd-16-189-2025.html
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: review
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
critscan_fix:
  date: 2026-12-14
  found: "Open peer review on the EGUsphere discussion page (https://egusphere.copernicus.org/preprints/2023/egusphere-2023-2241/, opened 2026-12-14): a community comment (CC1, Sibel Eker) and Referee 1 raised definition and search-transparency problems; Referee 3 in the second round warned that stressing a 20-25% critical mass as general could mislead. Also a 2026 conceptual critique of fixed social-tipping thresholds (Ejsing, Environmental Science and Policy, doi 10.1016/j.envsci.2026.104439, abstract read at OpenAlex) that cites this paper."
  changed: "Replaced 'no critique found' in Replication and critique with the review points and the 2026 critique; narrowed the absence claim with a searched list. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. EGUsphere discussion page re-opened: CC1 by Sibel Eker 8 Feb 2024 (definition of social tipping, network question, S-curve question, objectives too ambitious), RC1 anonymous 15 Apr 2024 (search cut to 33 studies, hasty writing), editor major revisions 5 Jun 2024, Eker recommends publication 25 Sep 2024, anonymous Referee 3 on 12 Oct 2024 (point 3 on a 20-25% range), publication subject to technical corrections 12 Oct and 19 Nov 2024; all as the note says. Ejsing abstract re-opened at OpenAlex (Environmental Science and Policy 182, 104439, July 2026): genealogy critique, thresholds usually 25% to 40%, drift toward control; matches. OpenAlex lists it among 18 citing works, re-run 2026-12-14. Fixed in place: one run shared with the Referee 3 report reworded; retraction line given a searched list."
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata match; no retraction flag."
    - "Publisher full text opened: 33 plus 27 studies, nine modelling and five experimental datasets, 86 results from 13 papers, 59 tipping events, 24%, 27% (abstract) and 28% (main text), 21% over all results, 36% and 56%, and the 10% to 43% band all found."
    - "evidence_type review stands: no weighted effect sizes, so not a meta-analysis."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
---
## Thesis
Across models and experiments on norm diffusion, rapid take-off tends to start when about a quarter of a susceptible population has adopted. The range is wide, and tipping is possible, not assured.

## Method
Literature review with a pooled comparison of published trajectories. The search found 33 studies, and 27 more came from reference lists. For the quantitative part the authors gathered datasets of two kinds: nine from models and five from experiments. For each adoption curve they took the adopter share at the point of fastest acceleration as the tipping threshold. The full open-access text was opened. Authors and pages cross-checked at https://api.crossref.org/works/10.5194/esd-16-189-2025.

## Key findings
- The pooled figure covers 86 model and empirical results from 13 papers; 59 of them count as tipping events, meaning more than 50% finally adopted.
- Average tipping point: 24% in models and 27% in empirical data according to the abstract. The main text gives 28% for empirical data.
- Tipping was possible across a range of 10% to 43%.
- 36% of empirical and 56% of modelled tipping events happened at or before a 25% adopter share.
- Several models gave very low critical masses that the empirical studies did not reproduce.
- Trust, clustering and social proximity were the factors most consistently reported to help.

## Replication and critique
No retraction or correction (searched: OpenAlex `is_retracted` field and Crossref update relations, 2026-12-14). Published January 2025 after open review in EGUsphere (discussion paper egusphere-2023-2241, page opened 2026-12-14). The public review raised points that bear on how the result is used:
- A community comment (CC1, Sibel Eker, February 2024) questioned how the paper defines social tipping. It asked whether tipping needs a network at all and whether a plain S-shaped adoption curve counts as tipping. It also noted that the stated aims claim more than a review of a few network studies can deliver.
- Referee 1 (April 2024) asked how a large literature search was cut to the 33 starting studies, and found the writing hasty in places.
- The editor asked for major revisions in June 2024. In the second round, an anonymous referee listed as Referee #3 (October 2024) warned that presenting 20-25% as a general critical mass could mislead, since contexts may have no common range. Eker recommended publication after the revision, and the editor then asked only for technical corrections. The authors' replies and tracked changes are attached on that page and were not read here, so how far the final text answers each point is not verified.
- A 2026 essay, Ejsing, "Social tipping points revisited" (Environmental Science and Policy, doi 10.1016/j.envsci.2026.104439, abstract read at OpenAlex, OpenAlex lists it as citing this paper), argues that the social-tipping field has drifted toward fixed thresholds, usually 25% to 40%, and toward promises of control that the original complexity idea did not support. It is a conceptual critique, not a reanalysis.
No other comment, reply or reanalysis was found (searched: OpenAlex works citing this DOI, 18 records, titles scanned on 2026-12-14; Crossref has-review relations).

Three limits matter. First, the threshold measured is the adopter share at take-off, not the size of a committed minority that refuses to yield, so it is not the quantity tested in [[centola-2018-tipping-points]]. Second, it is not a formal meta-analysis: no effect sizes are weighted, some curves were read off figures, and only five experimental datasets are included, the 2018 study among the sources. Third, the roughly 25% average covers tipping events only; over all results, including curves that did not tip, the main text gives 21%. It is typed review for these reasons. It cites [[andreoni-2021-social-tipping]] and [[xie-2011-committed-minorities]] among its inputs.

## What it changes in the map
It shows that "about 25%" is a rough centre of a 10% to 43% band for take-off in systems that do tip. It does not confirm a 25% law for committed minorities.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[critical-mass]]`; claims: `[[committed-minorities-flip-conventions]]`; frontier: `[[frontier-movements-and-mobilization]]`, `[[hypothesis-identity-tags-block-tipping]]`, `[[review]]`; synthesis: `[[unified-model]]`.

Committed minorities and tipping. Threshold models. Social tipping in climate action.
