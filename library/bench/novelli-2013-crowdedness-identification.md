---
id: novelli-2013-crowdedness-identification
type: source-note
title: "Crowdedness Mediates the Effect of Social Identification on Positive Emotion in a Crowd: A Survey of Two Crowd Events"
authors: ["Novelli, David", "Drury, John", "Reicher, Stephen", "Stott, Clifford"]
year: 2013
venue: "PLoS ONE, 8(11), e78983"
doi_or_url: 10.1371/journal.pone.0078983
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0078983
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: reicher-crowd-identity
shares_authors_with: [drury-2015-averting-disaster-music-event]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Re-fetched https://api.openalex.org/works/doi:10.1371/journal.pone.0078983 on 2026-12-13: title, authors, year, venue, volume and pages match; not retracted. n = 48 and n = 112 and both indirect effects are in the abstract."
    - "Evidence type primary-study is honest. Same-lab status is recorded in independence_group reicher-crowd-identity. Small samples and cross-sectional mediation are stated."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Method rewritten from the PLOS full text (Study 1 was an online recall questionnaire in 2011 about a 2002 event; Study 2 details added); recall limit added; shares_authors_with joins the note to the 2015 music-event paper by three of the same authors; deps line lists citing files"}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "PLOS full text opened: Study 1 online in March 2011, 48 people, 5 pounds, free beach event of 13 July 2002; Study 2 on 3 November 2007, 112 people, 56 at each point; both limitations as stated; no mention of a second use of the data. OpenAlex abstract of the 2015 music-event paper opened: N = 48, event not named. shares_authors_with confirmed from both author lists. No shared run of 7 or more words with the full text. Deps line matches a grep.", verdict: pass}
---
## Thesis
Dense crowds are not unpleasant in themselves. People who identify with the crowd feel less crowded, move to its densest part and enjoy it more.

## Method
Two surveys. Study 1 was not taken at the event. It was an online questionnaire in March 2011, completed by 48 people who had been at a free Fatboy Slim beach event in Brighton on 13 July 2002. They answered from memory more than eight years later and were paid 5 pounds each. Study 2 was a cross-sectional survey of 112 people at a trade-union march and rally for the National Health Service in central London on 3 November 2007; data were collected at the assembly point and again at the rally, 56 people each time. Each study measured identification with the crowd, felt crowdedness or position in the crowd, and positive emotion, then tested indirect effects. The full text was read on PLOS on 2026-12-26 (https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0078983&type=manuscript).

## Key findings
- Music event: stronger identification predicted feeling less crowded, and through that, more positive emotion.
- Identification also moderated how strongly feeling less crowded was linked to positive emotion.
- March: stronger identification predicted standing in the central, densest part, and through that, more positive emotion.
- Positive emotion rose over the course of the march.
- The authors say the results cannot easily be explained by a fixed need for personal space.

## Replication and critique
- No retraction; OpenAlex marks the record as not retracted.
- Study 1 rests on recall after more than eight years. The authors name this as its first limitation: memories may have faded. Their second is that its crowdedness measure was a wish for more space, not a location in the crowd.
- Samples are small, 48 and 112, and the data are self-reports from people who chose to attend. Mediation in cross-sectional surveys does not prove causal order. This is the librarian's assessment.
- The study comes from the same research group as [[reicher-2001-crowd-dynamics]], so it is not independent of that line. Three of its four authors (Drury, Novelli, Stott) wrote [[drury-2015-averting-disaster-music-event]], which reports a questionnaire survey with N = 48 at an outdoor music event (OpenAlex record opened 2026-12-26). Whether those are the same 48 respondents as Study 1 here is not confirmed: the 2015 abstract does not name the event and this paper does not mention a second use of the data. Drury is also an author of [[alnabulsi-2014-hajj-density-safety]]. Count all of these as one unit.
- Density has a hard physical limit that identity does not change: [[helbing-2007-crowd-disasters]].
- No failed replication was found in the Crossref searches run for this note.

## What it changes in the map
It tests the opening idea of [[canetti-1960-crowds-power]]: that the crowd reverses the fear of being touched. The reversal appears, but only for those who identify with the crowd. Canetti's universal claim becomes a conditional one.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[canetti-crowd-types]]`, `[[collective-effervescence]]`, `[[collective-euphoria]]`, `[[festival-crowds]]`; other notes: `[[alnabulsi-2014-hajj-density-safety]]`, `[[drury-2015-averting-disaster-music-event]]`.
