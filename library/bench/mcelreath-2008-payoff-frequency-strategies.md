---
id: mcelreath-2008-payoff-frequency-strategies
type: source-note
title: "Beyond existence and aiming outside the laboratory: estimating frequency-dependent and pay-off-biased social learning strategies"
authors: ["McElreath, Richard L.", "Bell, Adrian Viliami", "Efferson, Charles M.", "Lubell, Mark N.", "Richerson, Peter J.", "Waring, Timothy Michael"]
year: 2008
venue: "Philosophical Transactions of the Royal Society B: Biological Sciences, 363(1509), 3515-3528"
doi_or_url: 10.1098/rstb.2008.0131
verified: true
verified_via: https://api.openalex.org/works/doi:10.1098/rstb.2008.0131
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: efferson-richerson-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Crossref and OpenAlex records and abstract re-fetched. 363(1509), 3515-3528, six authors match. No sample size in the abstract and none in the note. No retraction flag."
    - "independence_group efferson-richerson-lab is right: Efferson, Lubell, Richerson and McElreath are on both papers."
    - "Added by skeptic: Watson et al. 2021 as a partly conflicting result."
  red_team_2:
    - "red-team 2: three Key findings bullets tracked the last sentence of the abstract too closely; reworded. Record, abstract and Watson 2021 re-fetched; all match."
librarian_twin_r4: {date: 2026-12-27, changed: "the order of the two cues removed in two places, since the re-opened abstract gives none; deps line lists the citing files"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Whole diff against HEAD: two sentences and the deps line. OpenAlex abstract opened: most participants used a hierarchical strategy with average observed pay-offs as well as frequency; no order of the two is given, so removing the order is right. No other line of the body states an order. Watson 2021 abstract (10.3390/g12040089) opened: payoff bias, not prestige or conformity. Deps line equals a grep of the repo; the voter-model card names the note only in a change record. wording_check 0 prose hits.", verdict: pass}
---
## Thesis
Showing that social learning exists is no longer enough. The useful question is which rule a learner follows. In this study most people followed a layered rule that used both how well options paid others and how many others chose them.

## Method
Two parts, per the abstract. First, an evolutionary model of several social learning heuristics, built to predict which should win under which conditions. Second, a group experiment in which the social information came from the participants' own choices, as it does outside the laboratory, with no experimenter-scripted demonstrators. The authors built statistical models to tell strategies apart from such uncontrolled data. Record and abstract opened on OpenAlex. The abstract gives no sample size.

## Key findings
- The best-fitting rule for the majority of participants was layered, not a single cue.
- It combined two inputs: how well each option had paid the people observed, on average, and how many people chose it.
- The evolutionary model had picked out this same rule as the winner under most of the conditions it explored.
- No effect sizes in the abstract.

## Replication and critique
No retraction flag on OpenAlex. Four authors also wrote [[efferson-2008-conformists-mavericks]], so the two papers are one lab's work and count once. No independent replication of the hierarchical-strategy result was found. Watson and colleagues (2021), Games 12(4), 89, DOI 10.3390/g12040089, abstract opened on OpenAlex, found payoff bias but no conformity in an online social dilemma game, which does not match a rule shared by most people that uses both cues. A partly conflicting result from another lab: [[molleman-2014-learning-strategy-differences]] sorted people into payoff-based and decision-based learners, which is a split between individuals more than one shared layered rule. The match between model prediction and data comes from the same team that wrote the model.

## What it changes in the map
It shows payoff bias and conformity are not rivals inside one head. Most people here used both cues. The abstract, re-opened on OpenAlex on 2026-12-27, does not say which cue comes first; the full text could not be opened (publisher 403, PubMed Central bot check). Cards on either bias should not treat evidence for one as evidence against the other.

## Cards that depend on it
As of 2026-12-27 these files cite the note: cards [[conformist-transmission]], [[payoff-biased-learning]]; claim [[conformist-and-prestige-biased-learning]].
