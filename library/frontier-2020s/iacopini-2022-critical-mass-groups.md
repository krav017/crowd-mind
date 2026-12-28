---
id: iacopini-2022-critical-mass-groups
type: source-note
title: "Group interactions modulate critical mass dynamics in social convention"
authors: ["Iacopini, Iacopo", "Petri, Giovanni", "Baronchelli, Andrea", "Barrat, Alain"]
year: 2022
venue: "Communications Physics, 5, 64"
doi_or_url: 10.1038/s42005-022-00845-y
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s42005-022-00845-y
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: theory
independence_group: baronchelli-naming-game
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
librarian_fix:
  date: 2026-12-14
  reason: "Independence-group consistency. The group was empty although the paper shares an author, Baronchelli, with centola-2018-tipping-points (centola-lab), ashery-2025-llm-conventions and passaro-2026-network-llm-tipping (both baronchelli-naming-game)."
  checked:
    - "OpenAlex https://api.openalex.org/works/doi:10.1038/s42005-022-00845-y: Iacopini (CNRS, Aix-Marseille, Toulon, Central European University), Petri (ISI Foundation), Baronchelli (A5068182184; City, University of London and the Alan Turing Institute), Barrat (CNRS, Aix-Marseille, Toulon). Crossref https://api.crossref.org/works/10.1038/s42005-022-00845-y: same four names, Communications Physics, 18 March 2022."
    - "OpenAlex and Crossref for ashery-2025 (10.1126/sciadv.adu9368): Flint (Ashery), Aiello, Baronchelli, same OpenAlex ID A5068182184, City St George's. For centola-2018 (10.1126/science.aas8827): Centola, Becker, Brackbill at the University of Pennsylvania, Baronchelli at City, University of London, same ID. passaro-2026 lists Baronchelli, Flint and Aiello."
  decision: "Set to baronchelli-naming-game. No dataset is shared: this is a model paper. The deciding evidence is the lab and the model line. Baronchelli is the only author common to iacopini-2022, ashery-2025 and passaro-2026, and all three study committed minorities overturning a convention in a naming-game model. Counting this paper as independent of those two would double-count one research line on how large a committed minority must be. A separate group for the Iacopini and Barrat authors was rejected for that reason. The lead and second authors are at other institutions, so this is a conservative choice; the skeptic may overrule it on evidence."
  centola_2018: "centola-2018 stays in centola-lab and was not changed. Three of its four authors, including the first, are at Penn, and the experiment, platform and data are the Centola lab's; moving it would make it count as independent of the other centola-lab notes. Its one shared author with this group cannot be expressed in a single group value, so any claim or card that counts centola-2018 and a baronchelli-naming-game paper as two independent sources must treat them as one by hand."
  changes:
    - "independence_group set to baronchelli-naming-game."
    - "Replication and critique now names the group and the overlap with centola-2018."
  status: "Lowered to draft and reviewer_agent cleared so the skeptic can re-sign."
  resolved: "2026-12-14, skeptic: pass, verified; group call kept. OpenAlex W3210401123 (2022-03-18, not retracted) and Crossref re-opened: Iacopini, Petri, Baronchelli, Barrat, Communications Physics, 18 March 2022. Baronchelli carries OpenAlex ID A5068182184 here, on ashery-2025 (Flint, Aiello, Baronchelli) and on centola-2018 (Centola, Becker, Brackbill, Baronchelli), all re-opened. The first and last authors are at other institutions, so a separate group was possible; the skeptic keeps baronchelli-naming-game because the three papers share an author and one model line on the committed-minority share, and grouping them can only lower an independence count. The by-hand link to centola-2018 is stated in the note and is binding on any claim or card that counts the two."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "... very small when individuals' propensity to change their views is limited."
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
---
## Thesis
There is no single critical mass. The minority share needed to overturn a convention depends on how readily people change and on the size of the groups in which they interact.

## Method
Modelling study with no new human data. The authors extend a naming-game model of convention so that interactions happen in groups, not only in pairs, and vary people's propensity to change their view. Record and abstract opened via OpenAlex.

## Key findings
- The critical mass can be very small when individuals' propensity to change their views is limited.
- The minority's ability to overturn a norm depends on group size in a complex way.
- The authors present this as reconciling the very different critical masses reported in earlier studies.
- The abstract gives no numerical thresholds.

## Replication and critique
No retraction (OpenAlex). One author, Baronchelli, also co-wrote [[centola-2018-tipping-points]], so this is not fully independent of that experiment. He is also an author of [[ashery-2025-llm-conventions]] and [[passaro-2026-network-llm-tipping]], which study committed minorities in the same family of naming-game models. The three share the independence group baronchelli-naming-game. The 2018 experiment stays in the Centola lab's group, so its overlap with this paper must be handled by hand when counting independent sources. It weakens the popular claim by showing that the tipping share is a variable. It sits between [[xie-2011-committed-minorities]], about 10% in a pairwise model, and the roughly 25% of the human experiment. It is a model; its predictions about group size have not, as far as this search found, been tested on people.

## What it changes in the map
Use it to explain why reported tipping points range so widely, and to stop any card from quoting a quarter as a universal threshold.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[critical-mass]]`; claims: `[[committed-minorities-flip-conventions]]`; frontier: `[[hypothesis-identity-tags-block-tipping]]`; other notes: `[[ashery-2025-llm-conventions]]`, `[[centola-2018-tipping-points]]`, `[[lucchini-2022-reddit-committed-minorities]]`, `[[xie-2011-committed-minorities]]`.

Committed minorities. Critical mass. Higher-order network models. Convention change.
