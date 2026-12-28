---
id: horta-ribeiro-2023-parler-deplatforming
type: source-note
title: "Deplatforming did not decrease Parler users' activity on fringe social media"
authors: ["Horta Ribeiro, Manoel", "Hosseinmardi, Homa", "West, Robert", "Watts, Duncan J."]
year: 2023
venue: "PNAS Nexus, 2(3), pgad035"
doi_or_url: 10.1093/pnasnexus/pgad035
verified: true
verified_via: https://api.crossref.org/works/10.1093/pnasnexus/pgad035
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: penn-css-nielsen-panel
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
o3_p8: {date: 2026-12-27, added: [horta-ribeiro-2020-youtube-radicalization], changed: "Replication and critique, Independence: one sentence pair on the 2020 YouTube comment study by the same first author, which links to this note and counts in the same unit, on other data and with another team apart from West; the no-source-note line on the three related studies re-checked by library grep and kept"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read; note read whole. The two added sentences against the author fields of this note and of horta-ribeiro-2020-youtube-radicalization (shared: Horta Ribeiro and West; no other held note has Ottoni, Virgilio Almeida or Meira in its authors field, by grep), the OpenAlex record of 10.1145/3351095.3372879 (five authors) and the author rule in DECISIONS.md. Unit recomputed with independence_units from tools/validate.py: five notes, this one, the 2020 comment study, hosseinmardi-2021, allen-2020 and allen-2024. Impact bullet cured; no frontmatter link added here, as the impact file asks. The line that the three related studies have no source note tried by grep of library/ for the three DOIs and first authors: holds. wording_check offline and cross: 0 prose hits. Advisory, not a fault of this change: the Within the library bullet names mccabe-2024 only, and the library also holds thomas-2023-disrupting-hate-deplatforming and mitts-2022-anti-vaccine-removal, which both link here.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Record re-opened at Crossref (four authors, PNAS Nexus 2(3), pgad035, 1 March 2023) and the correction pgad159 at OpenAlex (it corrects pgad035). Full text re-opened at Europe PMC (PMC10029837) and every number checked: desktop N 76,677, mobile N 36,028, combined 112,705; December 2020 against 11 January to 25 February 2021; 3-minute rule; 135 and 209 treated, 265 and 387 controls, 400 and 596 matched; Parler daily active share 0.12% and 0.25%, 0.83% and 1.54%, 0.96% and 3.5%; -7.4 and -17.6 points with their intervals; +10.9 points (5.9 to 15.9 in the abstract, 5.8 to 15.9 in Results) and +15.9 points (10.2 to 21.7); net fringe effect small and not significant; mainstream use roughly constant."
    - "Related studies re-opened at OpenAlex and match: Mekacher 2023 (5 times as active), Horta Ribeiro 2025 (165 events, 101 influencers, -63% and -43%), Buntain and Snegovaya 2025 (only conservative-leaning respondents less likely to stay active). Own words; no trading advice."
---
## Thesis
When Amazon cut off hosting for Parler after the 6 January 2021 Capitol attack, Parler's own users did not use fringe social media less. They moved to other fringe sites, and the gain there roughly offset the loss on Parler. Removing one fringe platform on its own did not shrink the fringe audience.

## Method
Record confirmed at Crossref (https://api.crossref.org/works/10.1093/pnasnexus/pgad035) and OpenAlex (https://api.openalex.org/works/doi:10.1093/pnasnexus/pgad035, W4328054190, `is_retracted: false`, open access under CC BY 4.0). Full text read at Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10029837/fullTextXML). It is a short brief report.

- Data: two Nielsen panels of paid volunteers whose devices log their browsing and app use. Desktop panel N = 76,677, mobile panel N = 36,028, August 2020 to June 2021, weighted to represent US desktop and mobile users (Introduction). The abstract gives the combined N as 112,705.
- Fringe platforms counted: Locals, Gab, Rumble, BitChute, 8kun, Telegram, 4chan, MeWe, DLive, Minds and Parler, following the "alt-tech" definition of Freelon and colleagues (Materials and methods, "Labeling social media platforms"). Mainstream sites are those in Pew's 2021 social media survey.
- Activity means visiting the site or opening the app on a given day. It captures passive viewing, not only posting.
- Design: difference-in-differences (Results; Materials and methods). Pre-period: December 2020. Post-period: 11 January to 25 February 2021, when Parler was offline until it relaunched on another host. Treated users spent more than 3 minutes on Parler in December 2020; controls spent more than 3 minutes on other fringe sites and less than 3 minutes on Parler. Groups were balanced with coarsened exact matching on demographics and prior activity; standard errors clustered by user. Matched samples: 400 desktop users (135 treated, 265 control) and 596 mobile users (209 treated, 387 control), 996 in all.
- Checks: parallel pre-trends shown in Fig. 2, placebo tests in the supplement, and a falsification test on mainstream sites.

## Key findings
- Aggregate (Results, Fig. 1): Parler's daily active share rose more than six-fold from its October 2020 high to the week after the election (desktop 0.12% to 0.83%; mobile 0.25% to 1.54%) and rose again after 6 January (desktop 0.96%; mobile 3.5%). During the shutdown, other fringe sites gained so much that total fringe activity was higher than before. Mainstream use stayed roughly flat.
- Causal estimate (Results, Fig. 2E): for prior Parler users, the shutdown cut the daily chance of visiting Parler by 7.4 percentage points on desktop (95% CI -10.4 to -4.4) and 17.6 points on mobile (95% CI -21.7 to -13.5).
- The same users became more likely to visit other fringe sites on a given day: +10.9 points on desktop and +15.9 points on mobile (95% CI 10.2 to 21.7). The desktop interval reads 5.9 to 15.9 in the abstract and 5.8 to 15.9 in the Results text; the gap is rounding-sized.
- Net effect on all fringe sites, Parler included: small and not statistically significant (Results). The paper reports no point estimate for this in the text.
- Mainstream-site activity: small, non-significant effects, as expected for a falsification test (Results).
- The authors read this as consistent with earlier work finding that online hate networks survive interventions that hit only part of the ecosystem. They suggest coordinated action across several fringe platforms (Discussion).

## Replication and critique
- No retraction. OpenAlex `is_retracted: false` (record opened 2026-12-13). Europe PMC also marks it not retracted.
- One correction, PNAS Nexus pgad159 (Crossref record https://api.crossref.org/works/10.1093/pnasnexus/pgad159 and text at Europe PMC PMC10195033 opened). It fixes a typo in the study window's start year in the PDF abstract (2020 changed to 2021). Results are unchanged.
- Limits the authors state (Discussion): one event, the removal of a whole platform, during exceptional unrest. Bans of single accounts or communities may act differently. Causal claims rest on the parallel-trends assumption.
- Limits from the design: the outcome is daily visiting, not time spent or posting. The study window is short, about six weeks after the shutdown, so it cannot say whether migration lasted. Treated groups are small (135 and 209 users). Panel data cannot be shared; the journal exempted the paper from its data policy (Data Availability). An outside team therefore cannot re-run the analysis.
- No failed replication or direct rebuttal found (searched: OpenAlex works citing W4328054190 with "deplatforming", 47 results, 2026-12-13). Related studies point in different directions, which places this result rather than overturning it. All abstracts below were opened at OpenAlex; none has a source note yet.
  - Mekacher, Falkenberg and Baronchelli 2023, PNAS Nexus, doi 10.1093/pnasnexus/pgad346: users banned from Twitter stayed longer on Gettr and were about 5 times more active there than matched users who used both. This agrees that bans push users to alternatives.
  - Horta Ribeiro, Jhaver and colleagues 2025, Proc. ACM HCI, doi 10.1145/3710960: across 165 bans of 101 influencers, attention to them on Google and Wikipedia fell after 12 months (-63% and -43%). Same first author and the same West lab, so not independent. It shows that removing a person can work even when removing a platform does not.
  - Buntain and Snegovaya 2025, PNAS Nexus, doi 10.1093/pnasnexus/pgaf333: after the January 2021 Twitter removals, only conservative-leaning survey respondents became less likely to stay active on Twitter.
- Within the library, [[mccabe-2024-deplatforming-january-6]] finds that Twitter's removals cut misinformation on Twitter itself. The two results fit together: removal can lower reach on the platform that acts while total fringe use holds up elsewhere.
- Independence: Hosseinmardi and Watts, the Penn Computational Social Science Lab and Nielsen panel data also underlie [[hosseinmardi-2021-radical-content-youtube]] and [[allen-2020-fake-news-ecosystem]]. Treat them as one independence group, not separate confirmations. The first author of this paper also wrote [[horta-ribeiro-2020-youtube-radicalization]], which links to this note under the author rule of 2026-12-27 (`DECISIONS.md`) and so counts in the same unit. That paper studies YouTube commenters, on other data and with another team, West apart (author fields compared, 2026-12-27).

## What it changes in the map
It answers part of the open question about where removed users go. For a whole-platform removal, the best measured answer is that prior users went to other fringe sites within weeks, and total fringe use did not fall. Platform-level removals in isolation should be treated as reach displacement, not reach reduction, unless several venues act together. It gives no evidence on bans of single accounts or on effects beyond six weeks.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cases: `[[capitol-january-6-2021]]`, `[[qanon-2017-2021]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-superspreader-supply-substitution]]`, `[[review]]`; other notes: `[[allen-2020-fake-news-ecosystem]]`, `[[horta-ribeiro-2020-youtube-radicalization]]`, `[[hosseinmardi-2021-radical-content-youtube]]`, `[[mitts-2022-anti-vaccine-removal]]`, `[[thomas-2023-disrupting-hate-deplatforming]]`.

Platform migration after bans; the frontier note on movements and mobilization (the item on where removed accounts go); the QAnon 2017-2021 and 6 January case autopsies where they discuss deplatforming.
