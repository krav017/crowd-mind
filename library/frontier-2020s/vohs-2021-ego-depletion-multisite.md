---
id: vohs-2021-ego-depletion-multisite
type: source-note
title: "A Multisite Preregistered Paradigmatic Test of the Ego-Depletion Effect"
authors: ["Vohs, Kathleen D.", "Schmeichel, Brandon J.", "Lohmann, Sophie", "Gronau, Quentin F.", "Finley, Anna J.", "and 123 further authors listed in Crossref"]
year: 2021
venue: "Psychological Science, 32(10), 1566-1581"
doi_or_url: 10.1177/0956797621989733
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/0956797621989733
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group:
shares_authors_with: [hagger-2016-ego-depletion-rrr, hagger-2010-ego-depletion-meta-analysis]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "none; record re-fetched and abstract compared with the note"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
librarian_twin_r1: {date: 2026-12-27, changed: "shares_authors_with set for hagger-2016 and hagger-2010 (Hagger and Chatzisarantis are among the 128 authors; Crossref and OpenAlex lists opened today); the range statement limited to the estimates of 2016 and 2021; Dang and colleagues 2025 added from its abstract and open full text; map line and deps line follow"}
skeptic_twin_r1: {date: 2026-12-27, checked: "git diff HEAD read, each changed sentence against a source opened today. Crossref author lists compared by script: 128 and 64 names, ten on both, the eight named ones right; Hagger and Chatzisarantis on the 2010 paper; Muraven on the 1998 paper; no Carter 2015 author here. Range 0.04 to 0.16 matches the 2016 and 2021 papers. Dang 2025 full text at HAL: first tasks mostly under ten minutes in the three earlier projects (p. 2), five of 14 samples preregistered (pp. 3, 5), d 0.35 and 0.31 (p. 6), measures are errors, reaction times and self-ratings. Unit counts run on HEAD and on the working tree: claim ego-depletion, opposing 3 to 2. Fixed in place: 'both authors of' the 2010 paper read as if it had two authors; now 'two of the four authors of'.", verdict: minor}
o3_p8: {date: 2026-12-27, added: [dang-2025-revisiting-ego-depletion], changed: "Replication and critique: the 2025 study is linked as a held note; its two estimates are now given apart, each with its control task and sample count; registration tied to five samples and the long-control contrast; no pooled registered figure in the article text; its null moderator result added"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read; every changed sentence of Replication and critique against the dang-2025 note and the paper. Dang 2025 full text fetched again today from HAL (hal-05355563v1) and read at p. 2 (first tasks under ten minutes), pp. 3 and 5 (four steps, which were registered), Table 1 (my sums: 815, 800, 463; five registered samples 551 of 1,615; short contrast 482 against 463), Table 2 p. 6 (0.35, 0.31, 0.01, intervals, I2 = 0), Table 3 p. 7 (0.19, 0.81, 0.39, 1.38), p. 7 (no moderation in five samples), p. 9 (visual load); OpenAlex W4415250348 (not retracted, 8 citing works, titles read: no outside repeat of the task pair); Crossref author lists compared by script (eight shared with dang-2021, Zerhouni alone with hagger-2016, none with vohs-2021). Impact bullets cured: link in place of the inline citation; the two estimates given apart (0.35, 14 samples, 815 against 800; 0.31, ten samples); registration tied to five samples and the long-control contrast; no pooled registered figure in the article text; the optional moderator line agrees with Key findings here and with p. 7. Whole file: grade words agree with today's claims; no no-note line left. wording_check offline cross: 0 hits. Fixed in place, mechanical: the deps line gains the new claim, which lists this note as opposing.", verdict: minor}
---
## Thesis
A large preregistered test, built around procedures chosen to be fair to the theory, did not find the effect in its confirmatory analyses.

## Method
A preregistered multi-lab project, abstract read via OpenAlex. Crossref lists 128 authors. Thirty-six laboratories with 3,531 participants took part. Each lab ran one of two procedures meant to tax self-control, then a second self-control measure. The team calls this a paradigmatic replication. Analyses were frequentist and Bayesian, with an informed prior centred on 0.30.

## Key findings
- Confirmatory result: d = 0.06, not significant.
- By the Bayesian test, the null made the data 4 times more likely than the informed alternative did.
- Exploratory analysis of the full sample, ignoring exclusion rules: d = 0.08, significant, with Bayesian evidence about even.
- Exploratory: the effect looked larger in participants who reported more fatigue.
- Trait self-control, willpower beliefs and action orientation did not moderate it.

## Replication and critique
This agrees with [[hagger-2016-ego-depletion-rrr]] and [[carter-2015-depletion-meta-analysis]]. Only the second is a separate team. Hagger and Chatzisarantis, the first two authors of the 2016 report and two of the four authors of [[hagger-2010-ego-depletion-meta-analysis]], are among the 128 authors here. Eight more names are on both multi-lab papers: Schmeichel (second author here), Fennis, Finley, Inzlicht, Koole, Miyake, Schütz and vanDellen (Crossref and OpenAlex author lists, opened on 2026-12-27). The data are separate, but the two projects count as one independent unit. It matters more than most replications because the team picked two procedures that it judged to be proper manipulations of self-control, so the usual objection about unsuitable tasks has less force. The origin study is [[baumeister-1998-ego-depletion]]; one of its four authors, Muraven, is also an author here. The partial counterweight is [[dang-2021-ego-depletion-multilab]], with d = 0.10. The three multi-lab estimates of 2016 and 2021 sit between 0.04 and 0.16. A later study falls outside that range: [[dang-2025-revisiting-ego-depletion]]. Its authors argue that most first tasks in those three projects, this one included, ran under ten minutes and were too mild (p. 2). With a hard first task of 30 to 40 minutes they found d = 0.35 against an equally long easy task, in 14 samples with 815 people against 800, and d = 0.31 against a short easy task, in ten samples. Registration covers five of the 14 samples and the first contrast only. The article text prints no pooled figure for those five; the supplement and the OSF files were not opened. As in this project, trait self-control, willpower beliefs and action orientation did not moderate the effect, in the five samples that measured them (p. 7; tables in the unopened supplement). The first author also led the 2021 Dang study. If they are right, the null here speaks to short first tasks only. OpenAlex does not flag a retraction.

## What it changes in the map
It narrows one escape route, the argument that earlier replications used the wrong tasks. It leaves another open, that the first task was too short and too mild. The map should state the effect as near zero to very small with short first tasks, and as about a third of a standard deviation in one later study with a long, hard one. The fuel-tank model stays unsupported: that later study recorded errors, reaction times and self-rated effort and tiredness, not a resource.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[ego-depletion]]`, `[[mental-effort-lowers-later-self-control]]`; methods: `[[evidence-literacy]]`; synthesis: `[[unified-model]]`; other notes: `[[baumeister-1998-ego-depletion]]`, `[[carter-2015-depletion-meta-analysis]]`, `[[dang-2021-ego-depletion-multilab]]`, `[[dang-2025-revisiting-ego-depletion]]`, `[[hagger-2010-ego-depletion-meta-analysis]]`, `[[hagger-2016-ego-depletion-rrr]]`.
