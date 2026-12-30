---
id: barbera-2019-who-leads-who-follows
type: source-note
title: "Who Leads? Who Follows? Measuring Issue Attention and Agenda Setting by Legislators and the Mass Public Using Social Media Data"
authors: ["Barberá, Pablo", "Casas, Andreu", "Nagler, Jonathan", "Egan, Patrick J.", "Bonneau, Richard", "Jost, John T.", "Tucker, Joshua A."]
year: 2019
venue: "American Political Science Review, 113(4), 883-901"
doi_or_url: 10.1017/s0003055419000352
verified: true
verified_via: https://api.openalex.org/works/doi:10.1017/s0003055419000352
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
    - "No numbers beyond the 113th Congress, which is in the abstract. Dataverse record 10.7910/dvn/aa96d2 opened and is the replication data."
    - "The stated limits (prediction in time is not cause; tests legislators, not newsrooms) are the right ones. No published critique found."
redteam_fix_r2: {date: 2026-12-30, changed: "written from the open full text: samples, media accounts and lags in Method; thesis limited to politicians; weak response to the general public and the lead of the media added to Key findings; the media result with its descriptive limit in Replication and critique and in the map section"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "full text PMC7672368 re-opened by NCBI efetch: Data section, Table 1 (36 outlets, 273,121 tweets), 100 topics and 46 issues, seven lags, 15-day responses, section The Role of the Media and Figure 6 text, Discussion, the descriptive-not-causal statement; every new sentence matches. The 2026-12-13 record above that calls the newsroom limit right is superseded", verdict: pass}
---
## Thesis
Politicians follow public attention more than they lead it. On this evidence politicians do not hand the agenda down to a passive public. The media are a separate matter: in the same models they lead.

## Method
An observational time-series study of Twitter messages sent by United States legislators and by citizens during the 113th Congress. An unsupervised topic model sorted the tweets into issues. Vector autoregression models then tested whose attention to an issue predicts the other group's later attention. The models include media coverage as a control. Full text read on 2026-12-30 (PMC7672368, https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7672368&rettype=xml); the online appendix was not. Legislators sent 651,116 tweets, retweets excluded. The citizen samples are about 25,000 random United States users, 10,000 attentive users (followers of at least one of five big news outlets) and 10,000 supporters of each party. The media sample is 273,121 tweets from 36 of the country's biggest news outlets, as listed by the Pew Research Center (Table 1). The topic model has 100 topics, reduced to 46 political issues for the analysis. The models use seven daily lags.

## Key findings
- Legislators were more likely to follow public discussion of issues than to lead it.
- The result held after controlling for the agenda-setting effect of the media.
- Legislators followed their own party's supporters most and the attentive public less. The authors found very little support for responsiveness to the general public (Discussion).
- The media led. A shift in media attention predicted each group's later attention more than the reverse. The media in turn followed politically engaged citizens more than they followed legislators (section "The Role of the Media", Figure 6).
- Effects are 15-day cumulative responses to a 10-point rise in attention (Figures 2 and 6). No effect size is copied here.

## Replication and critique
- OpenAlex marks the record as not retracted. The authors posted replication data and code on Harvard Dataverse (DOI 10.7910/dvn/aa96d2), a record I opened through OpenAlex.
- I found no independent replication in another country or platform.
- Prediction in time is not proof of cause. A third source, such as events, can move both groups with different lags.
- Twitter users are a small and politically engaged slice of the public.
- The study also tests the media (section "The Role of the Media", Figure 6). Shifts in media attention predicted the later attention of legislators and of every public sample more strongly than the reverse, and the authors read this as media outlets leading political attention. So the paper weakens a top-down reading for politicians, not for the media. The media result is consistent with the effect measured in [[king-2017-news-media-public-expression]]. The authors call their analysis descriptive, not causal: it cannot rule out unobserved confounders.

## What it changes in the map
It is a counterweight on who leads politicians, not on whether the media lead: in the same models the media led every group. [[mccombs-1972-agenda-setting]] and [[luo-2018-agenda-setting-meta]] rest largely on correlations that cannot show direction. This paper shows that attention can run from engaged citizens up to politicians.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[agenda-setting]]`, `[[lippmann-pseudo-environment]]`; other notes: `[[eady-2019-political-bubbles]]`, `[[king-2017-news-media-public-expression]]`, `[[luo-2018-agenda-setting-meta]]`.

Agenda setting, under best counter-evidence and rival explanations. Propaganda, as a limit on elite control of attention.
