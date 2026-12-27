---
id: maruyama-1963-second-cybernetics
type: source-note
title: "The Second Cybernetics: Deviation-Amplifying Mutual Causal Processes"
authors: ["Maruyama, Magoroh"]
year: 1963
venue: "American Scientist, 1963, pp. 164-179"
doi_or_url: https://openalex.org/W2150985179
verified: true
verified_via: https://api.openalex.org/works/W2150985179
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: theory
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
redteam_fix_r1: {date: 2026-12-26, changed: "the whole linked copy was read today: the line on when amplification stops is corrected from pp. 7, 14 and 15, two Key findings bullets on limits added, Method says what was read; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line against the linked copy, opened today (HTTP 200, 509,155 bytes, 16 pages: 15 of text, one of references) and read in full. p. 14: even and odd counts of negative influences, strength of each loop decides for the whole system, an amplifying loop may become a counteracting one, income tax steadies capital. pp. 14-15: a culture reaches its own equilibrium. p. 7: middling mutation rate, amplification soon gives way. No quantitative rule for the switch anywhere in the text, so the narrowed line holds. The false absence line is cured. OpenAlex record W2150985179 opened: no DOI, no retraction flag. Deps line checked by grep. No run of 6 or more words shared with the copy.", verdict: pass}
---
## Thesis
Early cybernetics studied loops that cancel a deviation, such as a thermostat. Maruyama argues that loops which enlarge a deviation are just as common and deserve their own study. He names that study the second cybernetics. Both kinds are mutual causal systems; the sign of the loop is the difference.

## Method
A conceptual essay with worked examples and no data. The OpenAlex record and abstract were opened, then the copy that record links to (http://pespmc1.vub.ac.be/books/Maruyama-SecondCybernetics.pdf). At first only its opening pages were read; the whole copy, 15 pages of text and one of references, was read on 2026-12-26, and page numbers below are those printed in that copy. That copy gives the journal, year and pages. It prints the volume and issue as "5:2", which looks like a typo, so the volume is left out here. The record has no DOI.

## Key findings
- A negative loop holds a system in place. A positive loop builds structure from a small accidental push.
- Examples: capital accumulation, a crack in a rock that widens as water freezes in it, a city that grows where the first farmer happened to settle.
- The outcome is explained by the amplifying process, not by the starting conditions or by the first push. Similar starting conditions can therefore end in very different results.
- The result can be far larger than the initial push, and its direction depends on the direction of that push.
- Amplification is not unlimited. Count the negative links in a loop: an even count makes the loop amplify, an odd count makes it counteract. A real system holds both kinds, and which wins is a matter of how strong each one is (copy, p. 14).
- An amplifying loop can turn into a counteracting one. The essay's example is diminishing returns: capital grows through reinvestment until income tax weighs enough to hold its size steady (p. 14). It says a culture can settle into its own equilibrium the same way, once the counteracting parts dominate (pp. 14 to 15), and that in a population with a middling mutation rate amplification soon gives way to counteraction (p. 7).

## Replication and critique
Not an empirical paper, so there is nothing to replicate. OpenAlex shows no retraction (record and linked copy re-opened by the skeptic on 2026-12-13; every example above is in that copy). The essay does say that amplification stops: which kind of loop wins is a matter of how strong each one is, and an amplifying loop can become a counteracting one (pp. 7, 14 and 15 of the copy). What it lacks is any quantitative rule for when that happens. Later experiments test that balance from both sides: [[salganik-2006-music-lab]] shows early luck being amplified, and [[van-de-rijt-2019-self-correcting]] shows quality differences pulling outcomes back.

## What it changes in the map
It supplies the founding vocabulary for the feedback sub-branch: deviation-counteracting versus deviation-amplifying loops, and the "initial kick".

## Cards that depend on it
As of 2026-12-26 these files cite the note: card [[feedback-loops]].
