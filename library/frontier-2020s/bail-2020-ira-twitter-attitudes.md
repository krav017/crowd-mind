---
id: bail-2020-ira-twitter-attitudes
type: source-note
title: "Assessing the Russian Internet Research Agency's impact on the political attitudes and behaviors of American Twitter users in late 2017"
authors: ["Bail, Christopher A.", "Guay, Brian", "Maloney, Emily", "Combs, Aidan", "Hillygus, D. Sunshine", "Merhout, Friedolin", "Freelon, Deen", "Volfovsky, Alexander"]
year: 2020
venue: "Proceedings of the National Academy of Sciences, 117(1), 243-250"
doi_or_url: 10.1073/pnas.1906420116
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.1906420116
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- No evidence that interaction with IRA accounts substantially changed any of"
      after: "- The authors found no evidence of a substantial change, from interaction"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; one shared run of 8 tokens remains in Method: the sample size with the sample's label (borderline). The sentence is built differently from the abstract's. Reported to the orchestrator."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "A longitudinal panel of 1,239 Republican and Democratic Twitter users surveyed in late 2017."
      after: "A longitudinal panel of 1,239 Twitter users, Republicans and Democrats, surveyed in late 2017."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: minor
  opened:
    - "https://api.openalex.org/works/doi:10.1073/pnas.1906420116 (200)"
    - "https://api.crossref.org/works/10.1073/pnas.1906420116 (200)"
  checked:
    - "Record: Crossref (verified_via) and OpenAlex match title, eight authors, PNAS 117(1), 243-250, online 25 November 2019, print 7 January 2020; is_retracted false; CC BY-NC-ND."
    - "Reworded Method line (r6b): 1,239 users, Republicans and Democrats, late 2017, same as before-line and abstract. Reworded Key findings line (r6): no evidence of substantial change on 6 measures, same meaning."
    - "Held run from review_wording_r6 (8 tokens, sample size with label, in Method) is broken. 7-word run check of the body (quoted spans removed) against the OpenAlex and Crossref abstracts re-fetched today: no run of 6 or more after the fixes below."
    - "evidence_type primary-study, access open: right."
  fixes:
    - "Thesis said interaction 'did not measurably change Americans'' attitudes. The abstract reports no evidence of a substantial effect, in Twitter users in late 2017. Narrowed to 'showed no substantial effect on the political attitudes or behaviour of the American users studied', with 'in late 2017'."
    - "Key findings: 'the trolls failed to sow discord' dropped the abstract's hedge ('might have'). Now 'may have sown little discord because they mostly preached to the already convinced'."
    - "What it changes in the map: 'both find nothing' narrowed to 'both find no meaningful effect', matching the two abstracts."
redteam_r7:
  verdict: fail
  date: '2026-12-20'
  reviewer: skeptic
  opened:
  - 'https://api.crossref.org/works/10.1073/pnas.1906420116 (200): PNAS 117(1) 243-250; no update-to, updated-by or relation; updates filter empty.'
  - 'https://api.openalex.org/works/doi:10.1073/pnas.1906420116 (200): eight authors, is_retracted false; abstract rebuilt; 1,239 users, 6 measures, one month, late 2017 match.'
  - Title screen of the 282 works citing it on OpenAlex (first 200 returned) for IRA, troll, Russia and influence terms; abstracts opened for doi 10.1145/3449164, 10.7249/rra704-3, 10.1093/jcmc/zmab022 and 10.1093/joc/jqac037.
  reasons:
  - 'What it changes in the map: ''It is one of two independent individual-level tests of troll influence, and both find no meaningful effect.'' No search backs the count, and it is false as stated. Dutta, Hanscom, Zhang and Han 2021 (Proceedings of the ACM on Human-Computer Interaction, CSCW, doi 10.1145/3449164; abstract opened at OpenAlex) compared Twitter users'' behaviour in the year before and after first contact from an IRA account and report statistically significant changes on most measures (tweet count, sentiment, mentions of the two 2016 candidates), larger for users who engaged with the IRA. Bail''s six measures include behaviours, so this is the same kind of outcome. A reader is told every individual-level test is null.'
  - The same gap weakens 'The opposite reading rests on time-series correlation in [[ruck-2019-ira-twitter-polls]]' in Replication and critique.
  - 'Fix needed: scope both sentences to the library (''one of two individual-level tests with notes in the library''), and name Dutta 2021 as an outside find, not support, with its design limit (a before-and-after comparison of contacted users, behaviour not attitudes, no randomisation). Twins to check: frontier/frontier-generative-ai-and-synthetic-crowds.md Shown 3 (says attitude, so it holds), ledger/claims/troll-farms-shift-opinion.md, library/bench/mueller-2019-russian-interference-report.md, howard-2018 and ssci-2019 Replication and critique (''Individual-level studies found no ...'').'
  checked: All other statements match the abstract; no 6-word run shared with the abstract.
  not_changed: Body not edited.
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  opened:
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200): title, seven authors, Proceedings of the ACM on Human-Computer Interaction, 2021; abstract rebuilt and read; is_retracted false.'
  - 'https://api.crossref.org/works/10.1145/3449164 (200): volume 5, issue CSCW1, pages 1-24, published 13 April 2021, seven authors.'
  - 'https://api.openalex.org/works?filter=cites:W2991581987&search=Internet%20Research%20Agency&per-page=50 (200): 198 citing works; first 50 titles screened.'
  - 'https://api.openalex.org/works?filter=cites:W2991581987&search=Reddit%20propaganda%20opinions&per-page=3 (200): abstracts of W3117097858 and W3092826416 read.'
  changed:
  - location: What it changes in the map, first sentence
    old_gist: 'One of two independent individual-level tests of troll influence; both find no meaningful effect.'
    new_gist: 'Scoped to the library (two tests with notes, this and eady-2023, both null). Dutta et al. 2021 CSCW named as an outside find with no note and not support: before-and-after behaviour change in contacted users, larger for those who engaged; limits per its abstract (contacted users only, no comparison group described, behaviour not attitude). Searched record added.'
  - location: Replication and critique, last sentence
    old_gist: 'The opposite reading rests on time-series correlation in ruck-2019.'
    new_gist: 'Scoped to the library notes; points to the outside find in What it changes in the map.'
  run_check: 'Whole body (frontmatter excluded) against the Bail abstract (OpenAlex, re-fetched 2026-12-20) and the Dutta abstract (OpenAlex), lowercase word tokens: no shared run of 6 or more words.'
  author_count: 'The brief named Dutta, Hanscom, Zhang and Han; the OpenAlex and Crossref records list seven authors (also Lehman, Lv, Mishra). The record wins; all seven named.'
skeptic_fix_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: minor
  second_key_needed: librarian
  status_note: 'Status kept draft: the skeptic edited the body, so a second key from another agent is needed before verified (two-key rule; recheck brief 2026-12-20).'
  scope: librarian_fix_r7 (What it changes in the map, Replication and critique) and the whole note
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.1906420116 (200): abstract rebuilt; is_retracted false.'
  - 'https://api.crossref.org/works/10.1073/pnas.1906420116 (200): PNAS 117(1) 243-250; no update-to or relation.'
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200) and https://api.crossref.org/works/10.1145/3449164 (200): seven authors, 5(CSCW1) 1-24, 13 April 2021; abstract rebuilt.'
  - 'https://api.openalex.org/works/W3117097858 and https://api.openalex.org/works/W3092826416 (200): the two other outside abstracts in the searched record.'
  checked:
  - 'Dutta sentence matches its abstract: before-and-after behaviour of contacted users over the year after first contact; tweet count, sentiment, and frequency and sentiment of candidate mentions; significant changes on most measures, larger for those who engaged; no comparison group in the abstract.'
  - Searched-record summaries of W3117097858 (Reddit, treatment against synthetic control, more favourable Trump and fewer favourable Clinton comments) and W3092826416 (RAND report on reactions to the propaganda, counter-effect of labels) match their abstracts. Outside finds are named, not cited as support.
  - Scope holds and agrees with ruck-2019, mueller-2019, howard-2018, ssci-2019, the generative-AI theme, review.md and the case.
  - 'Copied-run check, body against the Bail, Dutta, W3117097858 and W3092826416 abstracts: no shared run of 7 words.'
  - 'Strict YAML loader: no duplicate keys.'
  changed:
  - location: What it changes in the map, Dutta paragraph
    old: 'Its design limits, as the abstract states them:'
    new: 'Its design limits, as read from the abstract:'
    why: The abstract describes the design; it does not list limits.
second_key_r7:
  date: '2026-12-20'
  agent: librarian
  verdict: pass
  scope: skeptic_fix_r7 (one phrase in What it changes in the map)
  opened:
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200): Dutta et al. abstract rebuilt and read; is_retracted false.'
  - 'https://api.openalex.org/works/doi:10.1073/pnas.1906420116 (200): Bail abstract rebuilt; is_retracted false.'
  - 'https://arxiv.org/pdf/2008.01273 (200, 5,933,487 bytes): Dutta et al. preprint, Data and Method sections read for context.'
  checked:
  - 'Edit, "as read from the abstract": the Dutta abstract states the goal and the before-and-after design and the results; it lists no limits. The new wording, which marks the limits as the reader''s inference from the abstract, is accurate.'
  - 'Context from the full text, not a change: the preprint uses 12 months before and 12 months after first contact, so "the year on either side" holds; it also has a random baseline of 8,023 uncontacted users compared by KS test, which the abstract does not describe. The note says "no comparison group described", scoped to the abstract, so it stays accurate. Reported to the orchestrator.'
  - 'Copied-run check, body (frontmatter and quoted spans excluded) against the Bail and Dutta abstracts: no shared run of 6 or more words.'
  status_change: 'draft to verified, reviewer_agent skeptic: the skeptic recheck passed and this is the second key from another agent.'
---
## Thesis
Interacting with Russian troll accounts on Twitter in late 2017 showed no substantial effect on the political attitudes or behaviour of the American users studied. The trolls mostly reached people who were already polarized.

## Method
A longitudinal panel of 1,239 Twitter users, Republicans and Democrats, surveyed in late 2017. Their attitudes and online behaviour were merged with non-public Twitter data identifying Internet Research Agency (IRA) accounts. Bayesian regression tree models estimated the effect of interacting with those accounts over one month. The article went online in November 2019 and was printed in January 2020. Abstract read at Crossref.

## Key findings
- The authors found no evidence of a substantial change, from interaction with IRA accounts, in any of 6 measures of political attitudes and behaviour.
- Interaction was most common among users with ideologically uniform networks, high political interest and heavy Twitter use.
- The authors' reading: the trolls may have sown little discord because they mostly preached to the already convinced.

## Replication and critique
No correction listed at Crossref (update filter checked 2026-12-13). The authors state the key limit themselves: the data are from late 2017, so the study cannot say whether the IRA influenced the 2016 election. It is observational, covers one platform and one month, and counts direct interaction, not passive exposure. [[eady-2023-ira-exposure-2016]], by a different team with 2016 data, reaches the same null. Among the notes in this library, the opposite reading rests on time-series correlation in [[ruck-2019-ira-twitter-polls]]. Outside the library, an individual-level study of contacted users reports behaviour change (Dutta and colleagues 2021, no note; see What it changes in the map).

## What it changes in the map
Within this library it is one of two individual-level tests of troll influence that have notes, with [[eady-2023-ira-exposure-2016]], and both report no meaningful effect. Outside find, no note, not cited as support: Dutta, Hanscom, Zhang, Han, Lehman, Lv and Mishra 2021, Proceedings of the ACM on Human-Computer Interaction 5(CSCW1), doi 10.1145/3449164. Per its OpenAlex abstract, it compared the Twitter behaviour of users over the year on either side of the moment an IRA account first reached them, and reports statistically significant changes on most measures (how much they tweeted, the tone of their tweets, and how often and in what tone they named the two 2016 candidates), larger among users who engaged with the IRA. Its design limits, as read from the abstract: a before-and-after comparison of contacted users only, with no comparison group described, and outcomes that are behaviour on the platform, not attitudes. So the library's null holds for attitudes; for behaviour it is contested by a study the library has not reviewed. (searched: OpenAlex works citing this paper, filter cites:W2991581987 with search 'Internet Research Agency', 198 hits, first 50 titles screened on 2026-12-20; abstracts opened for doi 10.1145/3449164, for a 2020 Georgetown thesis on Reddit, OpenAlex W3117097858, which reports a pro-Trump shift in comment sentiment against a synthetic control, and for a RAND report, OpenAlex W3092826416, an experiment on reactions to the propaganda; none of the three has a note.) It also supplies the mechanism for the null: selective exposure concentrates foreign content on strong partisans.

## Cards that depend on it
Troll farms and opinion change. Selective exposure. Minimal effects of political persuasion, see [[kalla-2018-minimal-persuasive-effects]].
