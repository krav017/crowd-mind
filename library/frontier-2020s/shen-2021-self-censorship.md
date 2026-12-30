---
id: shen-2021-self-censorship
type: source-note
title: "In Search of Self-Censorship"
authors: ["Shen, Xiaoxiao", "Truex, Rory"]
year: 2021
venue: "British Journal of Political Science"
doi_or_url: 10.1017/s0007123419000735
verified: true
verified_via: https://api.openalex.org/works/doi:10.1017/s0007123419000735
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
  fixes:
    - "added two contrary studies (Robinson and Tannenberg 2019; Tannenberg 2021)"
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [tannenberg-2021-autocratic-bias], changed: "Replication and critique: the 2021 African study is linked to its note and restated from it (three answer families, observational, no size in points, its own finding of no systematic extra silence, its relation to this paper narrowed to what low nonresponse shows), with the contrary eight-country study that note records; the silence-not-lying limit now points to the held note; What it changes in the map: the opposing-evidence line carries that limit"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read whole, note read whole. Opened today: the OpenAlex abstracts of this paper and of Tannenberg 2021; the Figshare appendix PDF of Tannenberg 2021 (Appendix E, Tables 18 and 21 to 23, Appendix G, Figure 6); both HAL records and the Semantic Scholar record of Calvo 2019. Each added sentence compared with the held note and those pages: design, 228,000 and 37 (abstract), rounds 2 to 7, three answer families, no size in points, 6 of 34 interactions at p < 0.05 with 5 negative (recounted from the three tables), the Table 18 differences, the wording on this paper in Appendix E, and the eight-country null all hold. All three impact bullets cured, none over-corrected. No file in library for Robinson 2019 or Calvo 2019. Fixes in place, wording only: (1) the first mention of the held study now carries its condition, more autocratic countries; (2) the count of negative interactions now says what the sign means, from Tables 21 to 23. wording_check offline cross: 0 hits; own 6- and 7-word check against the four abstracts and the appendix: 0 runs.", verdict: minor}
---
## Thesis
If citizens of authoritarian states hide their views, they should dodge survey questions about the regime more than harmless questions. The authors look for that signature across countries and mostly do not find it.

## Method
A cross-national analysis of existing surveys. The authors compare item nonresponse on regime assessment questions with nonresponse on non-sensitive questions. The difference forms a self-censorship index. It allows comparison between countries, between subgroups and over time. The number of countries and surveys was not in the abstract opened. Crossref gives online publication in March 2020 and print in October 2021, volume 51, issue 4.

## Key findings
- In many authoritarian systems, citizens do not skip regime questions at higher rates than citizens of democracies.
- The authors conclude such questions may not be very sensitive in many places.
- This casts doubt on the idea that authoritarian citizens widely fake support for regimes they secretly despise.
- Self-censorship was higher under regimes with no electoral competition for the executive.
- No index values were read on the opened page.

## Replication and critique
OpenAlex lists no retraction. The key limit is that nonresponse catches only one form of concealment. A respondent who gives a false positive answer, the behaviour described in [[kuran-1995-private-truths]], leaves no trace in a nonresponse index. So the paper bounds evasive silence, not lying. A held study now gives observational evidence for that gap: in [[tannenberg-2021-autocratic-bias]], described below, in more autocratic countries answers were more favourable among people who thought the state was asking, without systematic extra silence. [[jiang-2016-lying-or-believing]] finds a divergence between expressed and actual support after a purge. The list experiments in [[frye-2017-putin-popularity]] and the meta-analysis [[blair-2020-sensitivity-bias]] address lying more directly and also find modest bias.

One study cuts against the reassuring reading on size. Robinson and Tannenberg (2019, Research & Politics, DOI 10.1177/2053168019856449, abstract read on OpenAlex, no note yet) ran four list experiments in a web survey in China and estimate self-censorship of regime support at 24.5 to 26.5 percentage points.

A second study narrows what this paper's result can show. [[tannenberg-2021-autocratic-bias]] is an observational multilevel analysis of Afrobarometer surveys, rounds 2 to 7: more than 228,000 people across 37 countries in Africa, by its abstract. The exposure is the respondent's own belief that the government, not an independent body, ordered the survey. Nobody assigned it. In more autocratic countries that belief goes with more favourable answers on trust, approval and corruption perceptions. Where rule is more democratic it does not. The abstract calls the bias substantial and gives no size; no figure in percentage points is on an opened page. That note was written from the abstract and the online supplement, not the full text. On silence the study agrees with this paper. Appendix E of its supplement reports no systematic sign that people who name the government refuse or answer don't know more often in autocracies (6 of 34 interactions significant at p < 0.05; 5 of them are negative, which on those five items means more skipping where democracy is lower). It names this paper and presents its answer-based measure as a complement and a contrast. Its argument is that a frightened respondent gives the safe answer instead of none. So it does not cut against the nonresponse finding. It cuts against reading low nonresponse as sincere support. Its limits travel with it: people who hold the belief are more rural, less schooled and poorer than those who do not, and a regime supporter may both see the state behind the survey and trust the state (the librarian's caution in that note, not the source's). The same note records a contrary study with no note of its own: Calvo, Razafindrakoto and Roubaud (2019, World Development, DOI 10.1016/j.worlddev.2019.104609, abstract read on 2026-12-27 at HAL, record hal-03355118) used Afrobarometer data from eight African countries and found no systematic difference in answers by sponsor belief. Its abstract does not say the test was split by regime type. It carries no weight here.

## What it changes in the map
It is leading opposing evidence for the claim that large hidden opposition is the normal state of autocracies, with one limit. It speaks to silence only. [[tannenberg-2021-autocratic-bias]], a held observational study, finds more favourable answers among people who thought the government was asking, without systematic extra silence, in more autocratic African countries. So low nonresponse and shaded answers can both be true. It also gives a boundary condition: concealment is greater where the executive faces no electoral competition.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[preference-falsification]]`; claims: `[[preference-falsification-and-sudden-cascades]]`; other notes: `[[frye-2017-putin-popularity]]`, `[[jiang-2016-lying-or-believing]]`, `[[kuran-1991-now-out-of-never]]`, `[[kuran-1995-private-truths]]`, `[[shen-2025-forced-selective-propaganda]]`, `[[tannenberg-2021-autocratic-bias]]`.

Preference falsification. Self-censorship under threat. Measuring hidden opinion. Regime stability illusion.
