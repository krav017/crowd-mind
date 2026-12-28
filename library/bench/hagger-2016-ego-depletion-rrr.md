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
o3_p8: {date: 2026-12-27, added: [dang-2025-revisiting-ego-depletion], changed: "Replication and critique: the 2025 study is linked as a held note; its two estimates are now given apart, each with its control task and sample count; registration tied to five samples and the long-control contrast; no pooled registered figure in the article text; one shared author named"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read; every changed sentence of Replication and critique against the dang-2025 note and the paper. Dang 2025 full text fetched again today from HAL (hal-05355563v1) and read at p. 2 (first tasks under ten minutes), pp. 3 and 5 (four steps, which were registered), Table 1 (my sums: 815, 800, 463; five registered samples 551 of 1,615; short contrast 482 against 463), Table 2 p. 6 (0.35, 0.31, 0.01, intervals, I2 = 0), Table 3 p. 7 (0.19, 0.81, 0.39, 1.38), p. 7 (no moderation in five samples), p. 9 (visual load); OpenAlex W4415250348 (not retracted, 8 citing works, titles read: no outside repeat of the task pair); Crossref author lists compared by script (eight shared with dang-2021, Zerhouni alone with hagger-2016, none with vohs-2021). Impact bullets cured: link in place of the inline citation; the two estimates given apart with their sample counts; registration tied to five samples and the long-control contrast; no pooled registered figure in the article text. The added shared-author line (Zerhouni) confirmed at Crossref; no independence link set, as in the 2025 note. Whole file: grade words agree with today's claims; the unopened 2016 reply is still stated as unopened; no no-note line left about the 2025 paper. wording_check offline cross: 0 hits. Fixed in place, mechanical: the deps line gains the new claim, which lists this note as opposing.", verdict: minor}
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
The result matches the bias-corrected analysis in [[carter-2015-depletion-meta-analysis]]. The originators of the theory published a reply in the same issue (Baumeister and Vohs, 2016, 'Misguided Effort With Elusive Implications', DOI 10.1177/1745691616652878, record opened at https://api.openalex.org/works/doi:10.1177/1745691616652878). It has no abstract in any index opened, so its argument is not summarised here; the common account, that it called the chosen tasks an unfair test, is not verified. The task objection was answered in practice by [[vohs-2021-ego-depletion-multisite]], where two other procedures were used and the confirmatory effect was d = 0.06. That project is not a separate team. Ten authors are on both papers, Hagger and Chatzisarantis among them (Crossref and OpenAlex author lists, opened on 2026-12-27), so the two count as one independent unit. [[dang-2021-ego-depletion-multilab]] found d = 0.10 with other tasks. The objection has since been put in another form: that the first tasks were too mild. Dang and colleagues (2025; [[dang-2025-revisiting-ego-depletion]]) say that most first tasks in the three earlier multi-lab projects, this one included, took under ten minutes (p. 2). With a hard first task of 30 to 40 minutes they found d = 0.35 against an equally long easy task, in 14 samples with 815 people against 800, and d = 0.31 against a short easy task, in ten samples. Five of the 14 samples were preregistered, and for the first contrast only. The article text prints no pooled figure for those five; the supplement and the OSF files were not opened. The first author is that of the 2021 paper, and one of the 2025 authors, Zerhouni, is also an author here. So the near-zero result here stands for a short task and does not settle what a long, hard one does. The first author also wrote the supporting meta-analysis [[hagger-2010-ego-depletion-meta-analysis]]. OpenAlex does not flag a retraction.

## What it changes in the map
It is one of two large preregistered studies that the ego-depletion grade rests on. The two share ten authors and count as one unit. It sets the plausible size of the effect at close to zero for this paradigm.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[ego-depletion]]`, `[[mental-effort-lowers-later-self-control]]`; methods: `[[evidence-literacy]]`; synthesis: `[[unified-model]]`; other notes: `[[baumeister-1998-ego-depletion]]`, `[[carter-2015-depletion-meta-analysis]]`, `[[dang-2021-ego-depletion-multilab]]`, `[[dang-2025-revisiting-ego-depletion]]`, `[[hagger-2010-ego-depletion-meta-analysis]]`, `[[reasoning-2026-12]]`, `[[vohs-2021-ego-depletion-multisite]]`.
