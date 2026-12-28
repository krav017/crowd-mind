---
id: lewandowsky-2019-science-by-social-media
type: source-note
title: "Science by social media: Attitudes towards climate change are mediated by perceived social consensus"
authors: ["Lewandowsky, Stephan", "Cook, John", "Fay, Nicolas", "Gignac, Gilles E."]
year: 2019
venue: "Memory & Cognition, 47(8), 1445-1456"
doi_or_url: 10.3758/s13421-019-00948-y
verified: true
verified_via: https://api.crossref.org/works/10.3758/s13421-019-00948-y
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: lewandowsky-bristol
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at Crossref (Memory and Cognition 47(8), 1445-1456) and OpenAlex abstract: crossed post and comment stance; rejecting comments lowered perceived reader consensus; consensus partly shaped beliefs; no numbers. Correction 10.3758/s13421-019-00965-x confirmed at Crossref (update-to this DOI) and its text at Europe PMC (PMID 31372845): figure intervals and lines omitted in production. All match."
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "blog posts that either supported the scientific consensus on climate change or"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "sweep-r6-g1 finding F3-1 (note written from the abstract; full text is open)"
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6823293 (HTTP 200): full text of PMC6823293. Read: Methods (Design, Stimuli, Participants and procedure), Tables 1 to 3, Results, Discussion, Appendix A, footnotes 1 to 4, Author Note, change history."
    - "https://api.crossref.org/works/10.3758/s13421-019-00948-y (HTTP 200): record unchanged; one publisher correction listed, no retraction."
    - "https://api.openalex.org/works/doi:10.3758/s13421-019-00948-y (HTTP 200): not retracted. https://api.openalex.org/works?filter=cites:W2951296833,title.search:replication|comments (HTTP 200): one hit, a commentary on another paper."
  changes:
    - "Thesis narrowed: comments moved perceived reader agreement and support for the post; the effect on climate attitudes is an indirect path in a mediation model, with no total effect in the full sample."
    - "Method rewritten from the full text: who wrote the posts and comments, ten invented commenter names per thread, unanimous threads, four cells with no no-comment cell, one session, item wording, sample and exclusions, link to data and stimuli."
    - "Key findings rewritten from the full text: Table 3 means, F tests, footnote 4, mediation estimates. The old bullet that rejecting comments lowered perceived consensus was true only for the re-scored measure and is replaced."
    - "Replication and critique: design limits added. Map section rewritten."
    - "status set to draft and reviewer_agent cleared."
  computed_by_note:
    - "15.7 points = 63.5 minus 47.8 (Table 3). 0.36 and 0.39 points = 3.46 minus 3.10 and 3.44 minus 3.05 (Table 3)."
  not_confirmed:
    - "The GitHub repository with data and stimuli was not opened; only the link in the article was read."
    - "The sweep wrote that the research team wrote the stimuli. The article says the Skeptical Science blog team created them and that co-author Cook prepared them; the note follows the article."
  wording_check: "Script check of the body and this block against the PMC full text and the OpenAlex abstract: no shared run of 7 or more tokens."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: pass
  opened:
    - "https://api.crossref.org/works/10.3758/s13421-019-00948-y (HTTP 200): title, four authors, Memory & Cognition 47(8), 1445-1456; updated-by correction 10.3758/s13421-019-00965-x of 2019-08-01."
    - "https://api.crossref.org/works/10.3758/s13421-019-00965-x (HTTP 200): correction, 48(1), 171."
    - "https://api.openalex.org/works/doi:10.3758/s13421-019-00948-y (HTTP 200): W2951296833, not retracted, 173 citing works."
    - "https://api.openalex.org/works?filter=cites:W2951296833,title.search:replication|comments (HTTP 200): one hit, a comment on Constantino et al. 2022."
    - "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31372845 (HTTP 200): correction text, Fig. 1 intervals and lines omitted in production."
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6823293 (HTTP 200): full text incl. Methods, Tables 1-3, Results, SEM, Discussion, Appendix A, footnotes 1-4, Author Note."
  checked:
    - "Methods: Skeptical Science team created posts and comments; ten unique fictitious identities per thread; uniform threads; civility; Table 1 word counts 888 and 989-999; three comprehension items; no reading time limit; Author Note says J.C. prepared stimuli; GitHub link."
    - "Sample: Qualtrics 2014, 400 contracted, 403 records, 10 dropped, 393 (198 men, 195 women, mean age 46), cells 91-102, 183 careful readers at 100-1,800 s. No preregistration term in the text."
    - "Table 3 means (47.8, 63.5, 64.7, 48.1; 3.10, 3.46, 3.44, 3.05); F(1,389) = 50.44, eta .115; F = 10.75, eta .027; AGW F = 14.28 and 1.59; careful readers F(1,179) = 6.58; SciCons F(1,388) = 12.96 and 4.56 with Bayes reversal; Unaffected M = 3.02."
    - "SEM: reflected reader consensus; no direct comment effect; indirect b = .09, p = .001; 7.7%; footnote 4: 16.64 points, .74 SD, .13 scale points. Computed 15.7, 0.36 and 0.39 re-derived."
    - "Discussion open questions on dissent and hidden base rates; self-report limit. Own words: 0 shared 7-token runs in body against PMC text and OpenAlex abstract. evidence_type primary-study, access open (CC BY), group lewandowsky-bristol: right."
  notes:
    - "The librarian_wording_r6 'before' entry records removed text that shares a 9-token run with the abstract. It is a change record, not note text; left as is."
---
## Thesis
Comments under a blog post change how many other readers a person thinks agree with the post. They also change how much the person backs the post. In the full sample the comments did not move climate attitudes directly. The paper's route from comments to climate attitudes is a small indirect path through perceived reader agreement, estimated in a mediation model.

## Method
One online experiment, run in 2014 by the survey firm Qualtrics on a United States panel (Methods, Participants and procedure). Full text read on 2026-12-19 as PMC6823293 through NCBI efetch.

- **Design.** Two by two, between participants. Factor one: a blog post that endorsed or rejected human-caused global warming. Factor two: a comment thread that endorsed or rejected it (Methods, Design). That gives four cells. No cell showed a post without comments, so there is no no-comment baseline.
- **Who wrote the material.** The team of the Skeptical Science blog wrote both posts and all comments for the study; the Author Note says co-author Cook prepared the stimuli (Methods, Stimuli; Author Note). Each post had two threads. Each thread held ten comments under ten different invented commenter names. One thread only endorsed the science and the other only rejected it. So every participant read a unanimous thread of ten planted comments, written by people. All text was kept civil. Each post ran 888 words; the threads ran 989 to 999 words (Table 1).
- **Procedure.** One session. A participant read the post, answered three comprehension questions, read the thread with no time limit, then answered the test items (Methods, Stimuli; Participants and procedure).
- **Outcomes** (Table 2). Perceived reader agreement, labelled ReaderCons: the participant estimated how many of every 100 readers of the post back its basic argument, on a slider from 0 to 100. Own support for the post's basic argument, on a 1 to 5 scale. A five-item climate attitude scale, 1 to 5. Perceived agreement among climate scientists, 0 to 100. One item asked whether comments leave one's opinion of a post untouched.
- **Sample.** The contract asked for 400 people. 403 complete records came back. Ten people got fewer than two of the three comprehension questions right and were dropped. 393 were analysed: 198 men, 195 women, mean age 46. Cells held 91 to 102 people (Participants and procedure; Results, Data preprocessing). A subset of 183 "careful readers" spent 100 to 1,800 seconds on the comments. The paper reports the full sample and says where the subset differs.
- **Data and stimuli.** The article gives a public link for both: https://github.com/StephanLewandowsky/Blog-comments (Methods, Stimuli; Results, Data preprocessing). The repository was not opened for this note.
- **Preregistration.** None is mentioned (searched the full text for "preregist" and "registered": no hit).

## Key findings
All from the full text. N = 393 unless stated.

- **Perceived reader agreement** (Table 3, means on the 0 to 100 item). Post rejecting the science: 47.8 with endorsing comments, 63.5 with rejecting comments. Post endorsing the science: 64.7 with endorsing comments, 48.1 with rejecting comments. Neither factor had a main effect. The post-by-comment interaction was F(1, 389) = 50.44, partial eta squared .115 (Results, Tests of experimental effects).
- **Size.** Footnote 4 puts the gap between the two comment conditions under the science post at 16.64 points, or .74 of a standard deviation. Under the contrarian post the gap is 15.7 points (computed by this note from Table 3: 63.5 minus 47.8).
- **Own support for the post** (Table 3, 1 to 5 scale). Rejecting post: 3.10 with endorsing comments, 3.46 with rejecting comments. Endorsing post: 3.44 and 3.05. Interaction F(1, 389) = 10.75, partial eta squared .027. Comments that agreed with the post raised support for it by 0.36 and 0.39 points (computed by this note from Table 3).
- **Perceived share against own support.** The same ten comments produced a larger interaction on the perceived share of agreeing readers than on the reader's own support: partial eta squared .115 against .027. The two items use different scales, so raw points cannot be compared.
- **Climate attitudes** (five-item mean). The post mattered, F(1, 389) = 14.28. The comments did not, F(1, 389) = 1.59, and there was no interaction. Among the 183 careful readers the comments did have a main effect, F(1, 179) = 6.58 (Results, Tests of experimental effects).
- **Perceived agreement among scientists** followed the post, F(1, 388) = 12.96. A weak comment effect, F(1, 388) = 4.56, was not supported by the Bayesian analysis (Results; Appendix A).
- **Self-insight.** The item on being unaffected by comments averaged 3.02, the scale midpoint, and did not differ across cells.
- **Mediation** (Results, structural equation modelling; Fig. 3). The authors re-scored perceived reader agreement as perceived reader support for mainstream science. Comment type had no direct effect on the climate attitude factor. It had an indirect effect through the re-scored measure, b = .09, p = .001. The model explained 7.7% of the variance in climate attitudes. Footnote 4 turns the 16.64-point gap into an expected fall of .13 on the 5-point attitude scale after contrarian comments.
- **Limits the authors name** (Discussion). Every thread was uniform, so the study cannot say how much dissent breaks an impression of agreement. The authors ask, as an open question, whether telling readers how many people read a post without commenting would weaken the effect. Outcomes are self-reports, not behaviour.

## Replication and critique
Correction: Crossref links a publisher correction, doi 10.3758/s13421-019-00965-x, Memory & Cognition 48(1), 171, dated 1 August 2019 (record at https://api.crossref.org/works/10.3758/s13421-019-00965-x). Its text, read at Europe PMC (PMID 31372845), says confidence intervals and regression lines had been left out of Figure 1 during production and the article was corrected. It changes no result. No retraction (Crossref and OpenAlex, re-opened 2026-12-19).

No direct replication found. OpenAlex lists 173 citing works; a title search among them for "replication" or "comments" returned one commentary on a different paper (searched 2026-12-19). This is a title search, not a full review.

Limits that follow from the design, read in the full text:

- No no-comment cell. The 16-point gap is between endorsing and rejecting threads. The study cannot say which thread moved readers away from a neutral starting point.
- Ten comments in every thread, all on one side. There is no dose and no mixed thread.
- One session with no follow-up. Readers could not reply.
- The comments were written by a blog team that defends mainstream climate science, under invented names. The article does not say that participants were told the names were invented.
- The route to climate attitudes rests on a mediation model in which the mediator and the outcome were measured together, after treatment. The total effect of comments on climate attitudes was not significant in the full sample.
- The sample is one United States panel from 2014.

Lewandowsky also co-authored [[simchon-2024-ai-political-microtargeting]]; same lab group.

## What it changes in the map
It is an experiment with planted comments, written by people under invented names, and it measured the perceived share of agreeing readers directly. Ten unanimous comments moved that perceived share by about 16 points out of 100 in one sitting, and moved it more than they moved the reader's own support for the post. This is the mechanism behind astroturfed comments, which the map describes only so it can be detected. The study does not test comments written by AI, a varied number of accounts, mixed threads, repeated exposure or a forum where readers answer back.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[synthetic-consensus]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-synthetic-majority-perception]]`, `[[review]]`; mind: `[[detect-synthetic-consensus]]`; synthesis: `[[unified-model]]`; other notes: `[[go-2026-coordinated-llm-comments]]`, `[[simchon-2024-ai-political-microtargeting]]`.

Perceived consensus. Pluralistic ignorance online. Detection of synthetic consensus.
