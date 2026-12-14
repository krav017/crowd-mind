---
id: beknazar-yuzbashev-2026-toxicity-mental-health
type: source-note
title: "Social Media Toxicity and Mental Health"
authors: ["Beknazar-Yuzbashev, George", "Capozza, Francesco", "Rutherford, Kylan", "Stalinski, Mateusz"]
year: 2026
venue: "CESifo Working Papers, No. 12855; also Warwick Economics Research Papers, No. 1624"
doi_or_url: 10.65864/d815h2wtjp
verified: true
verified_via: https://api.crossref.org/works/10.65864/d815h2wtjp
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: beknazar-stalinski-toxicity-extension
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-14
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Record re-fetched at Crossref (report, CESifo Working Papers 12855, 4 authors, issued 22 July 2026) and OpenAlex (W7171648479, is_retracted false, 0 citing works)."
    - "Every finding checked against the abstract, the only text the note claims to have read: N = 664, six weeks, two waves (one during the 2024 campaign); +0.15 s.d. on the GAD-7 and PHQ-8 index; about 12 percentage points more above the moderate cutoff; about 158 US dollars per treated participant; loneliness and relative moral self-view as potential channels."
    - "Independence: Beknazar-Yuzbashev, Rutherford and Stalinski are also authors of stray-2026-prosocial-ranking-challenge (arXiv author list re-checked). Group with the 2025 paper is correct."
    - "Retraction and comment search: no citing works yet. Working paper, not peer reviewed; the note says so and asks for replication."
    - "Close wording: no 7-word run shared with the abstract."
---
## Thesis
Hiding toxic posts and comments, while leaving platform access unchanged, made users' anxiety and depression scores worse, not better. Hiding the same amount of content at random did not. The authors read this as a social loss: toxic content often arrives through peers and political communities, and removing it raised loneliness. Most of the toxic political posts users saw leaned toward their own party, so the filter took away content tied to their own side, not only attacks from the other side.

## Method
Locators below are printed page numbers in the Warwick version (Warwick Economics Research Paper 1624, dated 22 July 2026), opened in full on 2026-12-14 at https://wrap.warwick.ac.uk/id/eprint/202363/1/WRAP-twerp-1624-Stalinski-26.pdf. OpenAlex lists it as a location of the same work as the CESifo DOI; the abstract, date and authors match. The CESifo PDF was not opened.

- **Tool.** A desktop browser extension for Chromium browsers edited the page to remove flagged posts and comments on Facebook, X and Reddit, closing the gap so nothing showed (section 2.1, pp. 6-7). On Facebook a hidden comment showed a "Deleted comment" placeholder instead. Ads, direct messages and the user's own posts were never touched (p. 7).
- **Four arms** (section 2.2, p. 8; Figure 2, p. 9). Users were first split 60% treatment and 40% control, then each half split evenly. Treatment A hid any item with a Perspective toxicity score above 0.33. Treatment B also hid items scoring above 0.7 on Perspective's experimental Alienation attribute. Control C hid nothing and only logged content. Control D hid content at random, at a rate set to approximate the treatment arms, so the amount hidden and any side effect of hiding itself are held constant. The preregistered headline pools both treatments against both controls (pp. 8-9).
- **Timeline and sample** (section 2.3, pp. 9-10). Recruitment used paid ads on Facebook and X plus the CloudResearch online panel; eligible people were English-speaking US residents using Chrome on desktop. The ads did not say what the extension did. Surveys at baseline, at week 6 (the preregistered primary endpoint) and at week 12 (a follow-up the authors planned as a suggestive robustness check because of attrition). Two waves with the same design: 16 July to 5 November 2024, across the US election campaign, and, for wave 2, 8 May to 6 September 2025, with no campaign running. 1,394 people enrolled, that is, installed the extension and finished the baseline survey (p. 10). The primary analysis keeps the 664 who finished the week-6 survey and showed extension activity on a covered platform (section 2.4, p. 10). Whether hiding continued between week 6 and week 12 is not stated plainly in the sections read.
- **Outcomes and estimation.** GAD-7 (anxiety) and PHQ-8 (depression), combined in a standardized index (section 3.1, p. 11). Difference-in-differences with person and cohort-by-time fixed effects (Introduction, p. 2).
- **Preregistration.** AEARCTR-0013987 (title-page footnote). The Online Appendix (section I, p. 32) lists deviations: loneliness, fear of missing out and anger were added on 21 October 2024, after the wave-1 week-6 results were seen; the loneliness index uses two of the three planned items; the follow-up moved from week 10 to week 12; the second wave started in May 2025 rather than autumn 2024; a planned engagement cross-randomization in the control arms was dropped.
- **Funding.** Civic Health Project and Jigsaw, which builds the Perspective classifier used to define toxicity (title-page footnote).

**Companion trial on political attitudes.** One shared set-up (extension, random assignment, recruitment and survey) also served a separately preregistered trial, AEARCTR-0013997, run by an overlapping set of investigators and meant for separate publication (section 2.3, p. 10). This paper uses the political items only as baseline covariates. The registry entry, opened on 2026-12-14 at https://www.socialscienceregistry.org/trials/13997 (doi 10.1257/rct.13997-1.0), is titled "Social Media Toxicity and Political Attitudes". Principal investigator Stalinski, with Beknazar-Yuzbashev, Budak, Kamin, Rutherford and Stray; first published 16 July 2024. Its four primary outcomes are dehumanization, support for partisan violence, affective polarization and political knowledge, each measured at baseline, midline and endline. Its post-trial section lists no papers and no public data. No results paper was found in OpenAlex or Crossref (searched 2026-12-14: "Social Media Toxicity and Political Attitudes"). Results are therefore not yet reported. The public text of neither registry entry names the other trial's ID, although the paper says they cross-reference; this may sit in fields hidden until the trial ends.

## Key findings
- Main effect: the anxiety-and-depression index rose by 0.15 s.d. (s.e. 0.05, p = 0.0030) (Introduction, p. 2; section 4.1, p. 19). The anxiety sub-index rose 0.13 s.d. and the depression sub-index 0.16 s.d. In raw points, GAD-7 rose 0.7 on its 21-point scale (p. 2).
- Screening cutoff: the share at or above the moderate-symptom threshold on any scale rose by 12.1 percentage points (p = 0.0006) (Introduction, p. 2).
- Random hiding alone: -0.08 s.d. (s.e. 0.08) against the no-hiding control, a null (section 6.2, p. 31). Toxicity hiding against the random-hiding arm: 0.20 s.d. (p = 0.002) (Introduction, p. 5).
- Persistence: 0.17 s.d. at week 6 and 0.13 s.d. at week 12, the second less precise (section 6.2, p. 32). The two waves gave similar effects (Introduction, p. 4).
- Welfare: a QALY-based calibration gives about 158 US dollars per treated participant (Introduction, p. 2).
- Channels: loneliness index up 0.34 s.d. (p = 0.003); relative moral self-view down 0.19 s.d. (p = 0.037) (Introduction, p. 3; section 5.1, p. 25). Loneliness was added after wave-1 results (see Method).
- Who bears the cost: 0.19 s.d. for Democrats, 0.16 for Republicans, 0.03 for independents; 0.17 for mainly-Facebook users, 0.21 for mainly-X users, 0.01 for mainly-Reddit users (Introduction, p. 3). The authors call these interactions descriptive, not identified (Table 2 notes, p. 29).
- Own side: among toxic political posts whose partisan side could be classified, most leaned toward the user's own party (Introduction, p. 4; section 5.3, p. 27). Figure 7b (p. 28) gives congruent versus incongruent shares of 48% versus 11% on Facebook, 44% versus 15% on X and 37% versus 9% on Reddit; 41% to 55% were ambiguous. Two limits on reading this (Online Appendix H, pp. 27-28): sides were labelled by GPT-5, and a post hostile to one party was coded as congenial to the other. So "own side" means content favouring the user's party, which includes attacks on the out-party; it does not mean co-partisan authors. Figure 7b describes toxic political posts in feeds over days 1 to 42. Political posts were a minority of toxic posts: about 9% on Facebook and 25% to 34% on X (Online Appendix H.1, p. 28).

## Replication and critique
Working paper, not peer reviewed as of 2026-12-14. No retraction; OpenAlex lists no citing works. No replication.

Limits, from the full text:
- Attrition: 664 of 1,394 enrolled (about 48%) are in the primary sample. The authors report no differential attrition by arm and a similar inverse-probability-weighted estimate (section 6.1, pp. 30-31). Attrition this large still limits generalization.
- Sample: desktop users who volunteered to install an extension, a selected group, as the authors say (section 2.5, p. 11).
- Mechanisms: the loneliness channel was added after the adverse result was seen and uses a shortened index, so it is exploratory (Online Appendix I, p. 32).
- Estimand: the effect on the viewer only. It says nothing about the people targeted by toxic speech or offline harm (Conclusion, p. 34).
- Funding from Jigsaw, maker of the classifier. The result runs against a simple pro-moderation reading, which lowers the worry of a funder-friendly bias, but the point should be stated.

Independence: same lead authors and the same extension approach as [[beknazar-yuzbashev-2025-toxic-content-engagement]]; Beknazar-Yuzbashev, Rutherford and Stalinski are also authors on [[stray-2026-prosocial-ranking-challenge]]; the title-page footnote thanks Budak, Kamin and Stray for jointly built experimental infrastructure. independence_group beknazar-stalinski-toxicity-extension.

## What it changes in the map
Demoting toxic content can carry a mental-health cost for the users shielded from it, and the random-hiding arm ties that cost to toxicity rather than to missing content. The party-congruence result means a toxicity filter mostly removes hostile content favouring the user's own side, so it may not cut exposure to out-party attacks as much as expected. Political effects of the same intervention are preregistered (affective polarization among them) but unreported. Until they appear, this study cannot say whether hiding toxic content cools partisan feeling. One working paper is not enough to treat the mental-health harm as established.

## Cards that depend on it
[[engagement-ranking]], [[moral-outrage]].
