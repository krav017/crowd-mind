---
id: peisakhin-2018-russian-television-ukraine
type: source-note
title: "Electoral Effects of Biased Media: Russian Television in Ukraine"
authors: ["Peisakhin, Leonid", "Rozenas, Arturas"]
year: 2018
venue: "American Journal of Political Science, 62(3), 535-550"
doi_or_url: 10.1111/ajps.12355
verified: true
verified_via: https://api.openalex.org/works/doi:10.1111/ajps.12355
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched on OpenAlex and Crossref by the skeptic. Title, authors, year, venue, volume, issue and pages match. Not retracted. No Crossref update notice."
    - "No numbers in the note; none needed tracing. Dataverse record 10.7910/dvn/hi1x4o opened and is the replication data."
    - "Wording checked against the abstract: own words."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Russian television raised average support for candidates and parties whose agenda"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
redteam_fix_r2: {date: 2026-12-30, changed: "the count of held cases split by prior belief is corrected and sourced; added the held forced-exposure experiment that finds the reverse on who is moved, with why it does not test this result; the lesson on opponents is narrowed to match"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "diff read; abstracts 10.1111/ajps.12355, 10.1093/qje/qjv030, 10.1073/pnas.1414822112 and 10.1017/psrm.2025.10040 re-fetched and compared, with the held 2025 note for selectors, same-session outcome and the non-selector gain. Fixed in place: the thesis said the broadcasts failed on opponents; the abstract says less effective and to some degree counter-effective", verdict: minor}
---
## Thesis
Openly partisan foreign television changed votes in Ukraine. It moved most the voters who already leaned strongly its way. Among those who leaned strongly against it, it persuaded less and to some degree pushed the other way.

## Method
A natural experiment. The reach of the Russian analog television signal inside Ukraine varied from place to place for reasons the authors treat as close to random. They compare places with and without reception, using fine-grained results from the 2014 presidential and parliamentary elections and a survey of their own. Only the abstract was read.

## Key findings
- Russian television raised average support for candidates and parties whose agenda was pro-Russian. The abstract calls the increase substantial.
- The authors attribute the change to persuasion, not to differences in turnout.
- The effect was largest among voters with strong pro-Russian priors.
- Among voters with strong pro-Western priors it was weaker and partly ran in reverse.
- The authors conclude that biased media can deepen polarization in a divided society.
- No effect sizes were read on the opened page.

## Replication and critique
- OpenAlex marks the record as not retracted. Replication data are on Harvard Dataverse (DOI 10.7910/dvn/hi1x4o).
- I found no independent re-analysis. The skeptic searched OpenAlex again on 2026-12-13 and found no failed replication, critique or correction.
- The design shares the weakness of [[adena-2015-radio-nazis]] and [[yanagizawa-drott-2014-propaganda-rwanda]]: signal availability is not viewing, and reception may correlate with distance to Russia and with local ties.
- The pattern by prior belief is the second held case for a broadcaster, in a different country and decade from [[adena-2015-radio-nazis]]. There, Nazi radio moved people most in places with a long record of anti-Semitism and pushed the other way in places with little. A held study of wider indoctrination, through school, youth groups and media, shows the same dependence on earlier prejudice; its abstract reports no reversal ([[voigtlander-2015-nazi-indoctrination]]). The pattern fits [[mercier-2017-how-gullible]].
- A later held experiment, which cites this paper, points the other way on who is moved. In six survey experiments in China, people made to read a state-media article moved toward the regime. The gain came from those who would have picked another article; those who chose the propaganda article did not move ([[shen-2025-forced-selective-propaganda]]). That design forces the reading, sorts people by the article they pick and not by prior leaning, and measures in the same session. So it does not test this result, but it limits the lesson below to audiences who can choose what to watch.

## What it changes in the map
It moves the conditional view of propaganda from one historical case to a modern one. Propaganda amplifies existing leanings and polarizes mixed audiences. Here it did less to persuade opponents and in part repelled them. Where reading was forced, reluctant readers did move ([[shen-2025-forced-selective-propaganda]]).

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[agenda-setting]]`, `[[epistemic-vigilance]]`, `[[propaganda]]`; claims: `[[backfire-effect]]`, `[[mass-persuasion-is-easy]]`, `[[troll-farms-shift-opinion]]`; cases: `[[ira-troll-farm-2016]]`; frontier: `[[frontier-misinformation-and-correction]]`; other notes: `[[shen-2025-forced-selective-propaganda]]`.

Propaganda. Limits of mass persuasion. Polarization, as a media-driven case.
