---
id: doyen-2012-behavioral-priming
type: source-note
title: "Behavioral Priming: It's All in the Mind, but Whose Mind?"
authors: ["Doyen, Stéphane", "Klein, Olivier", "Pichon, Cora-Lise", "Cleeremans, Axel"]
year: 2012
venue: "PLoS ONE, 7(1), e29081"
doi_or_url: 10.1371/journal.pone.0029081
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0029081
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: replication
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: added that the original author disputed the replication, flagged as not verified"
    - "none; record re-fetched and abstract compared with the note"
    - "red-team 2026-12-13 (second pass): Thesis said the effect may come from expectations and not from the words; the abstract says both contribute. Thesis softened and the authors' reading added to Key findings"
redteam_fix_r1: {date: 2026-12-26, changed: "deps line: the stale planned-claim line replaced by the claim that cites the note today"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line: only the deps line changed. Grep of map, ledger, cases, mind, methods, frontier, synthesis, applications and exams: the claim behavioural-priming lists the note under opposing, and no card or methods file cites it. OpenAlex record and abstract re-opened today: Thesis and Key findings agree, no retraction flag.", verdict: pass}
---
## Thesis
The famous finding that elderly-related words make people walk slowly may depend on the experimenter's expectations and not on the words alone.

## Method
Two experiments that reran the elderly-priming walking study from [[bargh-1996-automaticity-social-behavior]]. Abstract read via OpenAlex. Experiment 1 used automated timing in place of a person with a stopwatch, and a larger sample than the original. Experiment 2 manipulated what the experimenters believed: half were told primed participants would walk slower, half were told the opposite. The abstract gives no sample sizes.

## Key findings
- Experiment 1 found no priming effect on walking speed.
- Experiment 2 found slower walking only when experimenters believed participants would slow down.
- The authors read this as showing that the primes and the experimenters' expectations both play a part. They do not claim that expectations explain everything.
- Debriefing suggested that participants had some awareness of the primes.
- The authors conclude that the effect, where it appears, works through different routes than automatic stereotype activation.

## Replication and critique
This is the best-known failed direct replication in the priming debate. It was followed by Kahneman's 2012 open letter to priming researchers, reported in [[yong-2012-kahneman-priming-letter]]. Later large projects point the same way: [[odonnell-2018-professor-priming-rrr]] and [[klein-2014-many-labs]]. OpenAlex does not flag a retraction. The original first author publicly disputed this replication in 2012; that reply was not opened for this note, so it is not verified and its content is not summarised here. Limit: this is one lab, and experimenter belief was manipulated in one experiment only.

## What it changes in the map
It supplies a rival explanation for behavioural priming results: experimenter expectancy and participant awareness. It moves the walking-speed claim from textbook fact to failed replication.

## Cards that depend on it
As of 2026-12-26 these files cite the note: claim [[behavioural-priming]]. No card cites it.
