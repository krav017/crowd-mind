---
id: ni-2014-ice-bucket-transmissibility
type: source-note
title: "Transmissibility of the Ice Bucket Challenge among globally influential celebrities: retrospective cohort study"
authors: ["Ni, Michael Yuxuan", "Chan, Brandford H. Y.", "Leung, Gabriel Matthew", "Lau, Eric H. Y.", "Pang, Herbert"]
year: 2014
venue: "BMJ, 349, g7185"
doi_or_url: 10.1136/bmj.g7185
verified: true
verified_via: https://api.openalex.org/works/doi:10.1136/bmj.g7185
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "OpenAlex, Crossref and PubMed records re-fetched. R0 1.43 (1.23-1.65), serial interval 2.1 days (median 1), OR 1.63 (1.06-2.50), 8 index cases, 99 participants, five generations all traced to the abstract."
    - "Added the publication date and an unverified flag about the issue type."
librarian_wording_p8: {date: 2026-12-20, runs: 2, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
librarian_twin_r7: {date: 2026-12-27, changed: "full text read (Europe PMC PMC4267700): number of nominations and their spread, null results for likes and followers, sampling and missing data added; the lines that the Christmas series and the number of nominations were unknown are corrected; deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Full text PMC4267700 opened: 247 nominations, 12 already in, 24.2, 32.3, 26.3 and 17.2%, both odds ratios, the 24% missing net worth and the Christmas series match. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
The nomination chain of the Ice Bucket Challenge can be measured like an infection. Among famous participants it spread at a moderate rate, and richer people passed it on more.

## Method
A retrospective cohort built from public posts on YouTube, Facebook, Twitter and Instagram. Eight famous participants, two of them fictional characters, served as index cases. The authors followed nominations for up to five generations and enrolled 99 participants. They fitted a branching process to fully observed chains. Record and abstract opened on OpenAlex. The full text was read on 2026-12-27 at Europe PMC (PMC4267700). The eight were picked at will from a small pool of eligible celebrities; collection ended on 13 September 2014; a nominee with no response found online was counted as having declined.

## Key findings
The first four points are in the abstract; the rest are from the full text.
- Mean reproduction number 1.43 (95% CI 1.23 to 1.65): each participant produced about 1.4 new participants.
- Mean time from one person's video to the next person's: 2.1 days; the median was 1 day.
- With age and sex adjusted for, higher net worth predicted transmission: odds ratio 1.63 per tenfold increase (95% CI 1.06 to 2.50).
- The authors place the spread rate in the range of the 2009 pandemic influenza.
- Nominations (Results): 247 in all from the 99 participants; 12 of these named someone who had already taken part. 24.2% of participants brought in nobody, 32.3% one person, 26.3% two and 17.2% three. Nine did the challenge without nominating anyone (Discussion).
- Facebook likes (odds ratio 1.23, 95% CI 0.87 to 1.72) and Twitter followers (1.46, 0.96 to 2.22) did not significantly predict transmission; nor did age, sex or occupation (Table 2).

## Replication and critique
No replication found in OpenAlex searches on 2026-12-13; no retraction flag. PubMed lists no comment or erratum. The paper is dated 16 December 2014; the full text files it under the journal's series "Christmas 2014: Media Studies", and parts of it are playful in tone. The cohort is 99 celebrities picked from eight seeds, so it says nothing about ordinary users. The authors say the same: the sample is not representative, power for personal traits is limited, and uneven reporting online could bias the link with wealth. Net worth figures came from public websites and were missing for 24% of participants (Results; Methods). Net worth may stand in for some other kind of reach, though the counts of likes and followers did not explain it here. Donations were not measured. For lasting effects see [[fazio-2023-ice-bucket-prosocial]].

## What it changes in the map
It gives a rare measured reproduction number for a named-nomination cascade. A value just above 1 fits a fast rise and a fast burnout.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): case [[ice-bucket-challenge-2014]].
