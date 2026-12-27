---
id: hagger-2016-ego-depletion-rrr
type: source-note
title: "A Multilab Preregistered Replication of the Ego-Depletion Effect"
authors: ["Hagger, Martin S.", "Chatzisarantis, Nikos L. D.", "and 62 further authors listed in Crossref"]
year: 2016
venue: "Perspectives on Psychological Science, 11(4), 546-573"
doi_or_url: 10.1177/1745691616652873
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/1745691616652873
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: large-preregistered
independence_group: hagger-ego-depletion
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "replaced hearsay about the originators' objection with the confirmed record of their reply; its content stays unverified"
librarian_twin_r1: {date: 2026-12-27, changed: "Replication and critique and map line: Dang and colleagues 2025 added from its abstract and open full text; the ten authors shared with the 36-lab project recorded, so the two count as one unit; deps line lists citing files"}
skeptic_twin_r1: {date: 2026-12-27, checked: "git diff HEAD read, each changed sentence against a source opened today. Crossref author lists (64 and 128 names) compared by script: ten on both, Hagger and Chatzisarantis among them. Dang 2025 full text at HAL: the three earlier multi-lab projects, this one named, used first tasks mostly under ten minutes (p. 2); 30-40 minute task, d 0.31 to 0.35, 14 samples, 2,078 people, five samples preregistered (pp. 3, 5, 6); same first author as the 2021 paper. Deps line matches a grep, forecasts file included.", verdict: pass}
---
## Thesis
A standard ego-depletion procedure, run to one preregistered protocol in many labs, produced an effect that cannot be told apart from zero.

## Method
A Registered Replication Report, abstract read via OpenAlex. Crossref lists 64 authors. Twenty-three laboratories with 2,141 participants in total ran a sequential-task protocol based on a study by Sripada and colleagues. Results were pooled by meta-analysis.

## Key findings
- Pooled effect: d = 0.04, 95% confidence interval from -0.07 to 0.15.
- The interval includes zero.
- The authors frame the project as a response to conflicting meta-analyses, one finding a medium effect and later ones questioning it.

## Replication and critique
The result matches the bias-corrected analysis in [[carter-2015-depletion-meta-analysis]]. The originators of the theory published a reply in the same issue (Baumeister and Vohs, 2016, 'Misguided Effort With Elusive Implications', DOI 10.1177/1745691616652878, record opened at https://api.openalex.org/works/doi:10.1177/1745691616652878). It has no abstract in any index opened, so its argument is not summarised here; the common account, that it called the chosen tasks an unfair test, is not verified. The task objection was answered in practice by [[vohs-2021-ego-depletion-multisite]], where two other procedures were used and the confirmatory effect was d = 0.06. That project is not a separate team. Ten authors are on both papers, Hagger and Chatzisarantis among them (Crossref and OpenAlex author lists, opened on 2026-12-27), so the two count as one independent unit. [[dang-2021-ego-depletion-multilab]] found d = 0.10 with other tasks. The objection has since been put in another form: that the first tasks were too mild. Dang and colleagues (2025, Journal of Pacific Rim Psychology 19, DOI 10.1177/18344909251386084; abstract on OpenAlex and full text in the author copy at https://hal.science/hal-05355563, both opened on 2026-12-27; no note here) say that most first tasks in the three earlier multi-lab projects, this one included, took under ten minutes (p. 2). With a first task of 30 to 40 minutes they found d = 0.31 to 0.35 in 14 samples with 2,078 participants, five of the samples preregistered. The first author is that of the 2021 paper. So the near-zero result here stands for a short task and does not settle what a long, hard one does. The first author also wrote the supporting meta-analysis [[hagger-2010-ego-depletion-meta-analysis]]. OpenAlex does not flag a retraction.

## What it changes in the map
It is one of two large preregistered studies that the ego-depletion grade rests on. The two share ten authors and count as one unit. It sets the plausible size of the effect at close to zero for this paradigm.

## Cards that depend on it
As of 2026-12-27 these files cite the note: claim [[ego-depletion]]; methods guide [[evidence-literacy]]; synthesis file [[unified-model]]; forecast file `forecasts/reasoning-2026-12.md`. No card cites it.
