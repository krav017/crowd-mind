---
id: fischer-2011-bystander-meta-analysis
type: source-note
title: "The bystander-effect: A meta-analytic review on bystander intervention in dangerous and non-dangerous emergencies"
authors: ["Fischer, Peter", "Krueger, Joachim I.", "Greitemeyer, Tobias", "Vogrincic, Claudia", "Kastenmüller, Andreas", "Frey, Dieter", "Heene, Moritz", "Wicher, Magdalena", "Kainbacher, Martina"]
year: 2011
venue: "Psychological Bulletin, 137(4), 517-537"
doi_or_url: 10.1037/a0023304
verified: true
verified_via: https://api.crossref.org/works/10.1037/a0023304
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Key findings: the virtual-presence condition is now stated as the abstract gives it (OpenAlex, re-opened today); deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read. Abstract opened on OpenAlex (10.1037/a0023304): naive bystanders set against passive confederates or persons present only virtually; the reworded bullet keeps the comparison group and the direction (weaker effect), and no longer says imagined. Deps line compared with a grep of the repo: one card, two claims.", verdict: pass}
---
## Thesis
The bystander effect is real on average but moderate, and it shrinks or disappears when the emergency is clearly dangerous.

## Method
Quantitative meta-analysis of bystander research from the 1960s up to 2010, with tests of moderators. The abstract reports a fixed-effects model fitted to 105 independent effect sizes from more than 7,700 participants. Abstract read on OpenAlex.

## Key findings
- Overall effect size g = -0.35: individuals help less when others are present.
- The effect was weaker when the situation was seen as dangerous, when a perpetrator was present, and when the cost of intervening was physical.
- The effect was also weaker when bystanders were all male, when they were naive participants instead of passive confederates or people who were only virtually present, and when they were not strangers.
- The authors report non-negative effects in some dangerous emergencies, where other bystanders serve as physical support.
- They read the pattern through the arousal-cost-reward model: danger makes an emergency unambiguous and raises arousal.

## Replication and critique
No retraction listed. The headline estimate comes from a fixed-effects model, which assumes one true effect; with strong moderators that assumption is doubtful and the single number should be held loosely. The abstract says nothing about publication bias. The moderator for strangers matches [[levine-2008-responsive-bystander]], where group size inhibits helping among strangers and not among friends. The analysis measures each individual's likelihood of helping, not whether the victim gets help; [[philpot-2020-cctv-intervention]] measures the second and finds help in about 9 of 10 conflicts. [[liebst-2019-cctv-bystander]] still finds a classical individual-level effect in street violence, against the reversal suggested here. Earlier review: [[latane-1981-group-size-helping]].

## What it changes in the map
It supports a narrow claim as solid: one more bystander lowers each individual's chance of helping in ambiguous, low-danger situations among strangers. It contradicts the broad claim that groups do not help.

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[bystander-intervention]]; claims [[bystander-apathy]], [[the-38-genovese-witnesses]].
