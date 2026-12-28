---
id: da-2020-harnessing-wisdom-crowds
type: source-note
title: "Harnessing the Wisdom of Crowds"
authors: ["Da, Zhi", "Huang, Xing"]
year: 2020
venue: "Management Science, 66(5), 1847-1867"
doi_or_url: 10.1287/mnsc.2019.3294
verified: true
verified_via: https://api.openalex.org/works/doi:10.1287/mnsc.2019.3294
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata and dates match; no retraction flag. Every finding, including the November 2015 switch, is in the abstract; no sample or effect sizes used."
  redteam:
    - "red-team 2026-12-13 (second pass): FAIL, fixed in place: the first finding repeated a 17-word abstract sentence almost word for word (rule 3); rewritten in own words. Metadata, findings and the November 2015 date re-checked on OpenAlex and Crossref"
redteam_round3:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  scope: "gate 5 red-team round 3, part B (seed 20261219), from scratch"
  checked:
    - "Crossref (Management Science 66(5), 1847-1867, May 2020, two authors, no update-to or updated-by) and OpenAlex (verified_via; online 1 August 2019; is_retracted false; green open access through the SSRN copy) re-opened. Every finding is in the abstract: more public information viewed, less weight on private information; better individual forecasts, worse consensus; randomized restriction by stock and user gave a better consensus; blind platform from November 2015. No numbers are used. evidence_type primary-study is right."
    - "Version and critique search: the SSRN copy is the earlier working paper of the same work. All 192 OpenAlex citing works read by title, with abstracts opened for the nine that touch Estimize or herding (for example Yan and colleagues 2026, an observational study of opinion leaders on an investment platform); none is a comment, reply, reanalysis or replication. Linked notes frey-2021 and becker-2019 exist and are verified; the statements about them match."
    - "Wording: no 6-word run shared with the abstract beyond two short design phrases; no quote."
librarian_twin_r4: {date: 2026-12-27, changed: "full text opened; Thesis softened; sample, average sign, slopes, experiment counts and the before and after comparison added with pages; limits added; deps line lists the citing files"}
skeptic_twin_r4: {date: 2026-12-27, checked: "Whole diff against HEAD. The author's PDF (21 pages) opened today: sample (Table 1), 35.6% views, 0.424 (0.087), 0.150, 0.274, 0.489, 0.250 (Table 2), 0.18 (note 15), 59.24% of 2,127 releases, 0.670 and 0.113 (Table 5), 62 of 103, 13 pilot releases, 24-hour matching, Wall Street consensus visible to blind users, 56.67% and 64.11% for 1,641 stocks, note 3 on herding. A one-sided sign test on 62 of 103 recomputed: 0.024. No 7-word run with the paper. Fixes in place: Table 3 is on p. 9 and Table 7 on p. 15; the note's own reading of 0.113 against 0.274 now says the two contrasts differ, looked against could look.", verdict: minor}
---
## Thesis
Seeing others' forecasts first makes each forecaster better and the crowd worse. People who look put more weight on the public numbers, so part of what they know privately is lost from the average. They do not stop using it: even after looking, users on average still give their own information too much weight.

## Method
Field data and field experiments on Estimize.com, a platform where users post corporate earnings forecasts. Full text opened on 2026-12-27 on the first author's page (https://www3.nd.edu/~zda/Crowd.pdf, the Articles in Advance version, 21 pages; page numbers below are its own).
- Field sample: 38,115 forecasts by 2,516 users, covering 2,147 earnings releases of 730 firms from March 2012 to March 2015. Each release has at least 10 forecasts. One third of the users are financial professionals (pp. 4 to 7, Table 1).
- Exposure: whether a user opened the page that shows the current consensus before forecasting. In an average release, 35.6% of forecasts came after such a view. Opening the page was the user's own choice, so this part is observational.
- Test of weighting, the same idea as in [[chen-2006-analysts-weighting]]: regress the forecast error on the distance between the forecast and the consensus. A positive slope means too much weight on private information. A negative slope means too much weight on the consensus.
- Experiment: in the middle two quarters of 2015 the platform hid others' forecasts for randomly chosen stocks and users. Each blind forecast was matched to the closest ordinary forecast within 24 hours. The comparison covers 103 releases, 13 of them from a first pilot. Blind users could still see the Wall Street consensus (p. 11).

Record and abstract opened via OpenAlex; volume, issue and pages cross-checked at https://api.crossref.org/works/10.1287/mnsc.2019.3294. OpenAlex dates online release August 2019; the issue is May 2020.

## Key findings
- Average sign: users overweight their own information. The slope is 0.424 (SE 0.087) for forecasts made without opening the page and 0.150 for those made after it, a drop of 0.274 (Table 2, column 1, p. 8; 30,429 forecasts). With release fixed effects the figures are 0.489 and a drop of 0.250. Without the split by viewing, the slope is 0.18 (note 15, p. 20). So looking moves people toward the consensus, but not past the best weight.
- Forecasts made after looking were more accurate one by one, and the consensus built from them was worse. In 2,127 releases with both kinds, the consensus of forecasts made without looking was closer to the result 59.24% of the time (Table 3, p. 9; text, p. 10). The authors trace the loss to diversity: forecasts made after looking varied less.
- Randomized arm: the slope is 0.670 for blind forecasts and lower by 0.113 for the matched ordinary ones (Table 5, panel C). The blind consensus was more accurate in 62 of 103 releases (p. 12).
- The platform switched to a blind design from November 2015. Its consensus beat Wall Street's in 56.67% of releases before the experiment and in 64.11% after the switch, for the same 1,641 stocks (p. 14; Table 7, p. 15). That is a before and after comparison, not a randomized one.

## Replication and critique
No retraction in OpenAlex or Crossref. No replication or critique found. Four limits from the full text. The authors use "herding" for any positive weight on other people's estimates (note 3, p. 19), which is wider than the usual sense of copying against one's own information. The drop in the slope is much smaller in the randomized arm (0.113) than in the field data (0.274), so part of the field gap may come from who chooses to look. The two drops are not like for like, though: the field data compare people who looked with people who did not, and the experiment compares people who could look with people who could not (this note's reading; pp. 8 and 12). The blind users still saw the Wall Street number, so no arm was free of outside information. The paper gives a one-tail p below 0.0001 for 62 of 103 and does not name the test there; a plain sign test on that count gives about 0.02 (this note's arithmetic). The task is one domain, quarterly earnings, with a skilled and self-selected crowd. The paper does not test evenly connected networks or discussion; it tests seeing the running public record before one's own first answer. That is the sequential setting of [[frey-2021-sequential-wisdom]], from an unrelated team and with a different method, and both find the aggregate suffers. It does not conflict with [[becker-2019-wisdom-partisan-crowds]], where influence came only after an independent first estimate. This is market mechanism evidence, not guidance on any security.

## What it changes in the map
It is randomized field evidence for the harmful case: exposure before the first judgment. Together with the sequential voting experiments it locates the damage in the order of events.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[analyst-herding]]`, `[[wisdom-of-crowds]]`; claims: `[[analysts-herd-for-career-reasons]]`, `[[crowd-wisdom-needs-independence]]`, `[[exchange-after-first-estimates-helps]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-blind-first-forecast-gain]]`, `[[review]]`; mind: `[[05-forecasting-protocol]]`, `[[tell-herding-from-common-information]]`, `[[write-a-forecast]]`; methods: `[[forecasting]]`.
