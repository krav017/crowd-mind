---
id: granovetter-1978-threshold
type: source-note
title: "Threshold Models of Collective Behavior"
authors: ["Granovetter, Mark"]
year: 1978
venue: "American Journal of Sociology, 83(6), 1420-1443"
doi_or_url: 10.1086/226707
verified: true
verified_via: https://api.crossref.org/works/10.1086/226707
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: D
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'No page: link-only change; each DOI in the sentence was matched to the doi_or_url field of the linked note.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; link-only change: Each DOI in the old sentence equals the doi_or_url of the linked note (script, then read). No number dropped or added (script).", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
The model gives each person a threshold: how many others, as a count or a fraction, must already be acting before that person joins. At that level the gains from joining start to outweigh the costs for that individual. What a crowd ends up doing depends on the whole distribution of thresholds, not on the average attitude. Two groups with nearly the same average preferences can end up with very different outcomes, for example a full riot in one and a single act in the other.

## Method
A formal model paper. It covers two-option choices in which what each option is worth depends on how many other people take it. Given the spread of thresholds in a group, the model works out where participation settles. It then asks whether that resting point survives when the spread of thresholds is altered. The abstract was read at https://api.openalex.org/works/doi:10.1086/226707. There is no new empirical dataset.

## Key findings
- The final count of participants follows from the exact shape of the threshold distribution.
- Small changes in that distribution can produce large changes in the outcome.
- So an aggregate result is a poor guide to what individuals wanted. A riot does not prove a riot-minded crowd.
- An outcome need not mean the group agreed on a norm.
- The author proposes uses for riots, strikes, voting, migration, and the spread of innovations and rumours.
- The paper itself raises the problems of measuring thresholds and of falsifying the model.

## Replication and critique
No retraction is flagged in OpenAlex. The model is a classic and still in use, with known limits. It is a formal theory: it shows what could happen, and it is not itself evidence that real crowds behave this way. First, the original version assumes everyone sees everyone. [[centola-2007-complex-contagions]] put thresholds on networks and showed that behaviours needing confirmation from several contacts spread through wide, clustered bridges; long weak ties can slow them down. Second, thresholds are rarely observed directly, so the model is often fitted after the event. Third, the sharp sensitivity to one missing person depends on fixed, exact thresholds; noise in thresholds would soften it. That third point is the reviewer's own reasoning from the model's assumptions, not a finding from an opened source. Watts's 2002 cascade model on random networks is the other major extension; it was not opened in this batch.

## What it changes in the map
It is the base model for tipping. It tells the analyst to ask about the spread of thresholds and about who moves first, not about average mood. Grade the mechanism as a sound theory with partial empirical support; grade point predictions from it as contested.

## Cards that depend on it
Threshold model of collective action. Tipping points and critical mass. First movers and instigators. Complex contagion. Aggregate outcomes do not reveal individual preferences. Companion to [[schelling-1978-micromotives]] and base for [[kuran-1995-private-truths]].
