---
id: becker-2021-crowd-classification
type: source-note
title: "The Crowd Classification Problem: Social Dynamics of Binary-Choice Accuracy"
authors: ["Becker, Joshua Aaron", "Guilbeault, Douglas", "Smith, Edward Bishop"]
year: 2021
venue: "Management Science, 68(5), 3949-3965"
doi_or_url: 10.1287/mnsc.2021.4127
verified: true
verified_via: https://api.openalex.org/works/doi:10.1287/mnsc.2021.4127
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: centola-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref and OpenAlex re-fetched: metadata and dates match; no retraction flag. All findings are in the abstract; no numbers used."
librarian_fix_l5:
  date: 2026-12-20
  agent: librarian
  answers: "work/gate5/sweep-r6-g4.md F2-1 and F2-2 (Requests): design and numbers from the preprint; the three reanalysed datasets; after-the-fact thresholds; no no-exchange control; the chat data (p. 26); deposit."
  opened:
    - "https://arxiv.org/pdf/2104.11300 (HTTP 200, 1,114,437 bytes): preprint marked forthcoming in Management Science, last updated 4 March 2021; 41 PDF pages, text layer on all; pp. 40 and 41 (under 600 characters) are interface screenshots. Read pp. 1-27, e-companion pp. A30, ec33-ec39. Page 16 rendered and read by eye for Table 1 (counts are an image)."
    - "https://export.arxiv.org/api/query?id_list=2104.11300 (HTTP 200): one version, 22 April 2021, comment '41 pages incl. title and Appendix'; no journal reference."
    - "https://api.openalex.org/works/doi:10.1287/mnsc.2021.4127 (HTTP 200): published 2 September 2021, is_retracted false; publisher version and UCL Discovery copy marked not open; arXiv copy marked submitted version."
    - "https://api.osf.io/v2/nodes/nj2tz/ (HTTP 401, authentication required): the deposit named in EC.1 is not public without the review link; not opened further."
  changes:
    - "Method: vote-only experiment (preregistered, 60 trials of 20, 5 tasks x 3 thresholds x 4 replications, thresholds chosen by inspection from 150 pilot answers) and the reanalysis (three named data sets, thresholds set after the fact at every percentile, no no-exchange comparison)."
    - "Key findings: 6.3 and 9.3 points, Table 1 counts, 81% and 7.8 points, 100% and 12.4 points, revision rates, 47% to 74% example; fit 79%, 76%, 84%; mean improved in 72%, 55%, 68%; over 50%; 21% of answers between median and mean; calorie example; chat data comparable (p. 26)."
    - "Replication and critique: three data teams, two with library notes; Gurcay 2015 has no note; preregistration figure coding error; version caveat."
    - "status verified to draft; reviewer_agent cleared."
  not_confirmed:
    - "The Management Science version of record (paywalled); differences from the 4 March 2021 preprint are unknown."
    - "The OSF deposit contents (HTTP 401)."
    - "Gurcay, Mellers and Baron 2015 itself: no library note; described only as the preprint describes it."
  wording_check: "Script check of the whole file against the preprint text: no run of 7 or more words shared apart from the title. No quotation used."
review_r6sign:
  date: 2026-12-20
  verdict: pass
  reviewer: skeptic
  opened:
    - "https://api.openalex.org/works/doi:10.1287/mnsc.2021.4127 (HTTP 200): title, Becker, Guilbeault, Smith, Management Science 68(5) 3949-3965, published 2021-09-02, is_retracted false; open access green via arXiv; publisher version not open."
    - "https://api.crossref.org/works/10.1287/mnsc.2021.4127 (HTTP 200): same volume, issue and pages; no update or relation."
    - "https://export.arxiv.org/api/query?id_list=2104.11300 (HTTP 200): one version, 2021-04-22, comment '41 pages incl. title and Appendix', no journal reference."
    - "https://arxiv.org/pdf/2104.11300 (HTTP 200, 1,114,437 bytes): 41 pages, text on all (183 to 3,578 characters; pp. 40 and 41 are screenshots). Printed page numbers equal PDF page numbers. Read pp. 15-23 and 26, A30, ec33-ec36 and ec39; p. 16 rendered at 110 dpi and Table 1 read by eye."
  checked:
    - "p. 15: preregistered; 'Above 60%' example; paid for accuracy; 20 subjects per trial; 5 tasks x 3 thresholds x 4 replications = 60; pilot to estimate switching, simulation preregistered; N = 26, -6.3 points, P < 0.02; N = 33, +9.3 points, P < 0.001; split group omitted. p. 16 Table 1: 27/0/6, 4/17/5, split 0/1/0; 81% and 7.8 points; 100% and 12.4 points; 21% against 13% revised, P < 0.001. p. 17: 53% wrong majority to 74%; three reanalysed data sets; Gurcay chat and confidence. pp. 18-19: thresholds at every percentile 1 to 99 of pre-discussion answers. p. 19: 79% (2%), 76% (1%), 84% (2%). pp. 20-21: 21% of answers between first median and final mean; mean improved in 72%, 55%, 68% of trials; condition met in over 50% of trials; calories example (600 cut, truth 729, 74% to 84%, mean 435 to 466). pp. 22-23 and 26: recommend independent votes, against voting for accuracy; p. 26 chat data comparable, problem statistical. A30: OSF review link, Harvard Dataverse on publication. ec33-ec34: two revisions, one question per subject, five tasks, 150 pilot answers, thresholds by inspection after percentile targeting proved imprecise. ec35: coding error in the preregistered Figure 2 script; R-squared 0.41 and 0.25. ec36: pilot 9 conditions, 50 each, 450. ec39 Table A1: 74% to 82% at 0.05 and 0.10 steps."
    - "Absence: no no-exchange comparison. Searched the flattened text for control, no exchange, no-exchange, without social, without exchange, no social, independent condition, baseline: no hit describes such a comparison group."
    - "Own words: no run of 7 or more tokens shared with the preprint text apart from the title (script, whole file). No quotation."
    - "evidence_type primary-study, access open (arXiv copy; version of record paywalled and stated as unread), independence_group centola-lab, the same as becker-2017-network-dynamics-wisdom and guilbeault-2018-complex-contagions-review: correct."
librarian_fix_r6l2:
  date: 2026-12-20
  agent: librarian
  trigger: "Coordinator request: Replication and critique said Gurcay and colleagues 2015 had no library note. That was wrong: gurcay-2015-social-influence-estimation exists, is verified, and carries independence group tetlock-forecasting."
  opened:
    - "https://arxiv.org/pdf/2104.11300 (HTTP 200, 1,114,437 bytes), re-fetched 2026-12-20: the reference list gives Gurcay, Mellers and Baron (2015), The power of social influence on estimation accuracy, J. Behav. Decis. Mak. 28(3):250-261. That matches the title, venue, volume, issue and pages of gurcay-2015-social-influence-estimation (DOI 10.1002/bdm.1843), so the note covers the reanalysed data set."
  changes:
    - "Replication and critique, second bullet: the plain-text mention with the no-note remark replaced by a link to [[gurcay-2015-social-influence-estimation]], with its lab (Penn, tetlock-forecasting group), which is unrelated to the Becker authors. The count of three data teams, two of them unrelated to the authors, is unchanged."
    - "The librarian_fix_l5 lines that say Gurcay 2015 has no note (changes, third item; not_confirmed, third item) are kept as the record of that date and are superseded by this block."
    - "status verified to draft; reviewer_agent cleared for skeptic signing."
  grade_effect: "none; no finding or number changed."
review_r6sign2:
  date: 2026-12-20
  verdict: pass
  reviewer: skeptic
  scope: "librarian_fix_r6l2 (Gurcay 2015 link in Replication and critique) and a consistency read of the whole note"
  opened:
    - "https://arxiv.org/pdf/2104.11300 (HTTP 200, 1,114,437 bytes; 41 pages, text layer on all, 265 to 3,884 characters a page; pp. 40 and 41 are the low-text interface screenshots already read by eye in review_r6sign). Searched the flattened text for Gurcay and its accented forms."
    - "https://api.openalex.org/works/doi:10.1287/mnsc.2021.4127 (HTTP 200): Becker (UCL), Guilbeault (UC Berkeley), Smith (Northwestern); 68(5) 3949-3965; is_retracted false."
    - "https://api.openalex.org/works/doi:10.1002/bdm.1843 (HTTP 200): Gurcay, Mellers, Baron, all University of Pennsylvania; 28(3) 250-261; online 2014-11-03; is_retracted false."
    - "https://api.crossref.org/works/10.1002/bdm.1843 (HTTP 200): same title, journal, volume, issue, pages and three authors; no update-to or relation."
    - "https://api.openalex.org/works?filter=author.id:A,author.id:B for all nine author pairs (A5016248092, A5036032919, A5010472844 against A5049755852, A5058343329, A5055562401) (HTTP 200): 0 co-authored works for every pair."
  checked:
    - "Reference list: exactly one Gurcay entry, Gurcay B, Mellers BA, Baron J (2015), The power of social influence on estimation accuracy, J. Behav. Decis. Mak. 28(3):250-261. Every in-text Gurcay mention (eleven in the flattened text: sections 1.1, 1.2, 4.3, 5.1, 5.2, 6 and the e-companion; the twelfth hit is the reference itself) points to it. It is the paper of gurcay-2015-social-influence-estimation (DOI 10.1002/bdm.1843, same title, journal, volume, issue and pages)."
    - "Independence: no author overlap between the two papers, and no co-authored work in OpenAlex for any of the nine author pairs. gurcay-2015 carries independence_group tetlock-forecasting with authors Gurcay, Mellers and Baron at Penn; this note carries centola-lab. 'Unrelated to the authors' holds at the level of authorship and lab. Becker 2017 shares Becker and stays counted as the authors' own data, so the count of three data teams, two unrelated, is right."
    - "Consistency: Method (Gurcay data with chat and visible confidence, preprint pp. 17 and 26) agrees with the gurcay note (online chat in groups of 8 to 10). The librarian_fix_l5 'no note' lines are dated history, superseded by librarian_fix_r6l2 as that block says. Frontmatter, thesis, findings and map section unchanged and still match review_r6sign."
    - "Own words: 7-word shingle script of the whole file against the preprint text and both OpenAlex abstracts: the only shared runs are the paper's title and the bibliographic string of the Gurcay reference inside librarian_fix_r6l2. No prose run shared. No quotation."
  fixes: []
---
## Thesis
Exchange that improves a crowd's numbers can worsen its votes. On yes-or-no questions, influence tends to grow whichever side is already ahead, right or wrong.

## Method
Read from the arXiv preprint marked forthcoming in Management Science, last updated 4 March 2021 (https://arxiv.org/pdf/2104.11300). The version of record (Management Science 68(5), 3949-3965; record checked on OpenAlex and Crossref) is paywalled and was not read; page numbers below are the preprint's.

**New experiment: votes only** (section 4.1, p. 15; EC.4, pp. ec33-ec35).
- Preregistered. Mechanical Turk subjects saw a numeric question with two answer options either side of a threshold (for example, above or below 60%) and were paid for accuracy.
- A trial was 20 subjects on one question. After an independent answer, each saw the list of others' choices and a vote tally, and could revise twice. No numbers were exchanged.
- 5 tasks (candies in a jar, calories in a dessert, an employment share, attitudes to technology, Coca-Cola's market value) x 3 thresholds x 4 replications = 60 trials. Each subject answered one question.
- Thresholds were first aimed at set percentiles of 150 pilot answers per question; this proved imprecise, so they were chosen by inspecting the answer spread, aiming for majority right, majority wrong and an even split (p. ec34).
- A pilot of 450 subjects (9 levels of agreement from 10 simulated peers, 50 per level) estimated how often people switch, to calibrate a model whose predictions were preregistered (EC.5).

**Reanalysis: numbers exchanged, then a vote imagined** (section 5.1, pp. 17-19).
- Three published data sets in which people gave a number, saw others' numbers and revised: Lorenz and colleagues 2011, Gurcay, Mellers and Baron 2015, and Becker, Brackbill and Centola 2017. In the Gurcay data people could also chat freely and see each other's confidence.
- These data have no decision threshold. The authors set one after the fact at every percentile from 1% to 99% of each trial's first answers, scored the imagined vote before and after exchange, and checked each trial-threshold pair against their model's prediction (pp. 18-19).
- Neither analysis compares groups that exchanged with groups that answered twice without seeing others (searched the preprint for control, no exchange, without social).

## Key findings
From the 4 March 2021 preprint.
- **Votes only** (section 4.2, pp. 15-16). Groups whose first majority was wrong (N = 26) lost 6.3 points of accuracy on average (P < 0.02); groups that started right (N = 33) gained 9.3 points (P < 0.001). One evenly split group was dropped from this test.
- Table 1 (p. 16, read from the rendered page): started right, 27 improved, 0 worsened, 6 unchanged; started wrong, 4 improved, 17 worsened, 5 unchanged; the split group worsened. Among wrong-start groups that moved, 81% got worse, by 7.8 points on average; every right-start group that moved got better, by 12.4 points.
- Revision (p. 16): 21% of initially wrong and 13% of initially right individuals changed their answer (P < 0.001). That link between being wrong and switching was not enough to make the vote more accurate.
- Example (p. 17): a trial that began 53% wrong ended 74% wrong after exchange.
- Model fit (EC.4.3, pp. ec35-ec36): R-squared 0.41 for a simple right-start against wrong-start split, 0.25 for the preregistered model; the authors note a coding error found in review in the script behind the preregistered figure, with both versions deposited (EC.4.2).
- **Reanalysis** (section 5.2, pp. 19-21). The model's prediction matched on average 79%, 76% and 84% of trial-threshold pairs in the Lorenz, Gurcay and Becker 2017 data (standard errors 1 to 2 points); coarser threshold steps gave 74% to 82% (Table A1, p. ec39). The mean estimate improved in 72% (Lorenz), 55% (Gurcay) and 68% (Becker 2017) of trials. The condition behind the case of a better mean with a worse vote held in over 50% of trials across the three sets. 21% of all answers fell between the group's first median and final mean, the only zone where the model expects the majority to shrink.
- Worked example (p. 21), Becker 2017 data, calories with truth 729: with a cut at 600, 74% would first have voted wrongly for "fewer", rising to 84% after exchange, while the mean moved from 435 to 466, toward the truth.
- **Chat** (p. 26). The Gurcay data, with free discussion and shared confidence, gave outcomes comparable to the two sets without chat. The authors read the problem as statistical rather than behavioural, so they expect behavioural fixes to help little with numeric exchange.
- The authors advise against voting when accuracy is the aim, and suggest independent votes where a vote is required (pp. 22-23, 26).

## Replication and critique
- No retraction in OpenAlex (2026-12-20) or Crossref. No outside replication found.
- One analysing team. Becker is first author of [[becker-2017-network-dynamics-wisdom]], whose data are one of the three reanalysed sets, and Becker and Guilbeault co-wrote [[guilbeault-2018-complex-contagions-review]] with Centola; hence the centola-lab group. The numeric data come from three teams: [[lorenz-2011-social-influence-wisdom]] (unrelated to the authors), [[gurcay-2015-social-influence-estimation]] (the Penn group of Mellers and Baron, independence group tetlock-forecasting, also unrelated to the authors) and Becker 2017.
- The vote-only experiment exchanged no numbers, so it cannot show a mean improving while the vote worsens. That split rests on the reanalysis alone, with thresholds set after the fact, no no-exchange comparison, a fit share and one worked example.
- Small vote-only sample: 60 groups, 5 questions, thresholds picked by inspection. The preregistered model fitted worse than a simple two-group split.
- The data deposit named in EC.1 is an OSF review link; the OSF project returned HTTP 401 here. The preprint says materials would move to Harvard Dataverse on publication; not checked.
- Fits [[frey-2021-sequential-wisdom]], an unrelated team that found wrong majorities stay wrong on hard items when votes are visible. Limits [[becker-2019-wisdom-partisan-crowds]]: a better mean does not guarantee a better majority.

## What it changes in the map
The benefit of exchange is specific to averaged numeric estimates. For votes, influence tends to amplify the first majority: shown directly for vote-only exchange in one preregistered experiment, and inferred for numeric exchange from three reanalysed data sets, including one with chat.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[wisdom-of-crowds]]`; claims: `[[crowd-wisdom-needs-independence]]`, `[[exchange-after-first-estimates-helps]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[hypothesis-exchange-helps-mean-hurts-vote]]`, `[[review]]`; other notes: `[[becker-2017-network-dynamics-wisdom]]`.

Wisdom of crowds. Majority amplification. Voting and group decisions.
