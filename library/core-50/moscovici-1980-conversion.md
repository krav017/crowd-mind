---
id: moscovici-1980-conversion
type: source-note
title: "Toward a Theory of Conversion Behavior"
authors: ["Moscovici, Serge"]
year: 1980
venue: "Advances in Experimental Social Psychology, vol. 13, pp. 209-239 (Academic Press / Elsevier)"
doi_or_url: 10.1016/S0065-2601(08)60133-1
verified: true
verified_via: https://api.crossref.org/works?query.bibliographic=Moscovici+Toward+a+theory+of+conversion+behavior+1980&rows=4
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: C
evidence_type: theory
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'library notes wood-1994-minority-influence-meta-analysis (DOIs match the ones named here; statements compared with each note).'
  changed:
  - 'Studies named by DOI or record address are now links to their notes: wood-1994-minority-influence-meta-analysis. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line. Links that replace a DOI or record address: doi_or_url of each linked note matches the DOI removed; the sentences about those studies are otherwise unchanged. Checked: 10.1037/0033-2909.115.3.323. wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "The line that left Martin and Hewstone unopened is replaced by what the held, verified note on their 2003 experiments says, with its limits; the founding 1969 experiment is linked; the rival single-process models are stated as having no note, with the search; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Martin and Hewstone 2003 abstract opened at https://api.openalex.org/works/doi:10.1002/ejsp.146 (200) and compared with the held note: experiment 1, strong against weak arguments differ for the minority source only; experiment 2, with a negative personal outcome only the majority source produced systematic processing, without it only the minority; self-interested defensive processing named as the moderator. Martin 1995 abstract (doi 10.1002/ejsp.2420250402) opened: it reports earlier failures to replicate the afterimage finding. Absence line tried: grep of library/ for Latane and Wolf, Tanford and Penrod finds this note only. The auditor's finding is cured and the limits (one lab, two experiments, no preregistration) are kept. 7-word scan against the three opened abstracts (these two and Wood 1994): no run. The chapter itself was not opened, as the note says.", verdict: pass}
---
## Thesis
Moscovici's 1980 proposal, treated here as a historical theory and not as settled fact, is that majorities and minorities change people by two different routes. A majority triggers social comparison: people look at who disagrees with them and go along in public, often without changing what they privately think. A consistent minority triggers validation: people look at the issue itself to work out why the minority holds its view. That closer look can shift private judgment even when nobody admits it in public. Moscovici calls this hidden, delayed shift conversion.

## Method
A theory chapter in an annual review series. It pulls together the author's earlier laboratory work on minority influence, including colour-judgment tasks where confederates gave a deviant answer, and sets out the comparison-versus-validation distinction. The Crossref and OpenAlex records carry no abstract. The summary here rests on the bibliographic record plus a secondary description of conversion theory (https://en.wikipedia.org/wiki/Conversion_theory_of_minority_influence). That secondary page carries a banner saying it lacks inline citations, so it is weak support. The chapter itself was not opened. Every finding below is a prediction of the theory as reported second-hand, not a result read in the chapter.

## Key findings
- These are the theory's predictions, not measured results.
- Majority influence is predicted to show up mainly as public compliance.
- Minority influence is predicted to show up mainly on private, indirect or delayed measures.
- Consistency over time is the minority's main lever.
- No effect sizes are given here. None were read on an opened page of the chapter.

## Replication and critique
No retraction is flagged in OpenAlex (https://api.openalex.org/works/doi:10.1016/s0065-2601(08)60133-1). The strongest test is the meta-analysis by Wood and colleagues (1994, [[wood-1994-minority-influence-meta-analysis]]), which pooled 97 minority-influence experiments (abstract opened at https://api.openalex.org/works?search=Minority+influence+a+meta-analytic+review+of+social+influence+processes). It found minority impact strongest on measures that were private and only indirectly tied to the message, weaker on direct private measures and on public ones. Consistent minorities did better. That fits the private-over-public pattern Moscovici predicted. It is one meta-analysis, not a preregistered replication. The reviewers read the weak direct effects as people avoiding alignment with a deviant source, which is a normative account rather than a pure dual-process one. The library holds one direct test of the processing claim, [[martin-2003-source-status-processing]] (Martin and Hewstone 2003, two laboratory experiments). In the first, argument quality mattered only when the source was a minority, the sign of careful processing that conversion theory predicts. In the second, when the message argued for an outcome that was bad for the recipient, only the majority source produced careful processing; without that personal cost, only the minority did. The authors name defensive, self-interested processing as the moderator. So the two-process account holds under a boundary condition and reverses under personal stakes. That evidence is two experiments from one lab, without preregistration, and its note found no independent replication. The experiment behind the theory is [[moscovici-1969-consistent-minority]]; its note records failed attempts to reproduce the related afterimage finding (Martin 1995). Rival single-process models (Latané and Wolf's social impact account; Tanford and Penrod's model) have no source note here (library grep for Latané and Wolf, Tanford and social impact, 2026-12-26); do not cite them as support or opposition.

## What it changes in the map
It adds the slow channel of influence. Public headcounts understate what a persistent minority has already moved in private. Grade the two-process mechanism as contested; grade the weaker claim, that consistent minorities shift private and indirect attitudes, as better supported.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[minority-influence-and-conversion]]`; claims: `[[consistent-minorities-convert-private-judgment]]`; other notes: `[[martin-2003-source-status-processing]]`, `[[moscovici-1969-consistent-minority]]`, `[[wood-1994-minority-influence-meta-analysis]]`.
