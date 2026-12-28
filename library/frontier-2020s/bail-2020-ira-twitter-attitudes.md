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
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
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
    - before: "(old wording removed 2026-12-20; see git history)"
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
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  trigger: 'New library note dutta-2021-ira-contact-behavior (phase 8, the one new note the owner allowed; HANDOFF.md W57). Lines that called the study an outside find with no note, or counted the library''s individual-level studies as two, are brought in line with it.'
  opened:
  - 'https://api.crossref.org/works/10.1145/3449164 (200): Dutta and colleagues, record.'
  - 'https://arxiv.org/pdf/2008.01273v2 (200, 5,933,487 bytes): Dutta and colleagues, full text read; page labels 90:1 to 90:22.'
  changed:
  - location: 'Replication and critique, last sentence'
    old_gist: 'Dutta and colleagues 2021 named as a study outside the library, no note.'
    new_gist: 'Cites dutta-2021-ira-contact-behavior: more posting and candidate mentions after first contact; no attitude or vote measure; no control for the election calendar.'
  - location: 'What it changes in the map, sentences 1 to 5'
    old_gist: 'One of two individual-level tests with notes; Dutta as an outside find read from its abstract (year either side of contact, no comparison group described, behaviour not attitudes); null holds for attitudes, behaviour contested by an unreviewed study.'
    new_gist: 'One of two individual-level tests on attitudes; dutta-2021-ira-contact-behavior cited with full-text locators: who was contacted and group sizes (Table 1, p. 90:8), six months each side for the tested change (p. 90:10), sentiment shift of 0.008 at most (p. 90:11), baseline of 8,023 compared on calendar-span levels only (p. 90:9), no randomization, no causal claim (p. 90:21). Nulls on attitudes (both) and vote (Eady) stand; posting behaviour rests on one uncontrolled association.'
  - location: 'What it changes in the map, searched record'
    old_gist: 'none of the three has a note'
    new_gist: 'the first now has the note dutta-2021-ira-contact-behavior; the other two have none'
  run_check: 'Whole body, lower-case letter-and-digit tokens, against the arXiv v2 full text and the OpenAlex abstract of doi 10.1145/3449164: no shared run of 7 words.'
  status_change: 'verified to draft, reviewer_agent cleared (was skeptic); the skeptic re-signs.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; wording_check offline before and after the fix: 0 prose hits, 0 quote-rule hits. Every new Dutta sentence checked against the full text opened today (https://arxiv.org/pdf/2008.01273v2, page labels 90:1 to 90:24): users contacted in all three ways (p. 90:2); 1,839 under 5,000 followers and 3,056 at 5,000 or more (Table 1, p. 90:8); tests on six months each side (p. 90:10); more tweets and more candidate tags in all four groups (pp. 90:11 to 90:13); larger percentage change for engaged users on 5 of 6 count comparisons (p. 90:20); sentiment shifts 0.008, 0.001, 0.003 and 0.004 on a -1 to 1 scale (pp. 90:9, 90:11); baseline of 8,023 has no before-and-after values (p. 90:9) and is tested on 2009-2016 and 2014-2016 (p. 90:17); no claim of cause and effect (pp. 90:4, 90:21). Minor, fixed in place: the limits sentence cited p. 90:9 for the calendar-span comparison, which is on p. 90:17; that locator is added. Two stored old wordings replaced by pointers: nothing to check.", verdict: minor}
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
No correction listed at Crossref (update filter checked 2026-12-13). The authors state the key limit themselves: the data are from late 2017, so the study cannot say whether the IRA influenced the 2016 election. It is observational, covers one platform and one month, and counts direct interaction, not passive exposure. [[eady-2023-ira-exposure-2016]], by a different team with 2016 data, reaches the same null. Among the notes in this library, the opposite reading rests on time-series correlation in [[ruck-2019-ira-twitter-polls]]. A third individual-level study, [[dutta-2021-ira-contact-behavior]], reports that heavily contacted users posted more and named the 2016 candidates more after first contact. It has no attitude or vote measure and no control for the election calendar (see What it changes in the map).

## What it changes in the map
Within this library it is one of two individual-level tests of troll influence on attitudes, with [[eady-2023-ira-exposure-2016]], and both report no meaningful effect. A third individual-level study measures posting behaviour only. [[dutta-2021-ira-contact-behavior]] followed users whom IRA accounts had retweeted, replied to and mentioned: 1,839 with under 5,000 followers and 3,056 with 5,000 or more (its Table 1, p. 90:8). It reports more tweets and more tags of the two 2016 candidates in the six months after first contact than in the six months before, in all four of its groups, with larger changes on most count measures among users who engaged back (Results, pp. 90:10 to 90:13; RQ2, p. 90:20). Overall tweet sentiment moved by 0.008 at most on a scale from -1 to 1 (p. 90:11). Its limits, from the full text: the change is tested inside contacted users only; the baseline of 8,023 users is compared on levels over calendar spans, not on change around a contact date, so it is no control for the election calendar; nothing is randomized; the outcomes are behaviour on the platform, not attitudes or vote; and the authors claim no cause and effect (Method, p. 90:9; baseline test spans, p. 90:17; Limitations, pp. 90:21 to 90:22). So the library's nulls on attitudes (both studies) and vote (Eady) stand. For posting behaviour the library holds one uncontrolled before-and-after association. (searched: OpenAlex works citing this paper, filter cites:W2991581987 with search 'Internet Research Agency', 198 hits, first 50 titles screened on 2026-12-20; abstracts opened for doi 10.1145/3449164, for a 2020 Georgetown thesis on Reddit, OpenAlex W3117097858, which reports a pro-Trump shift in comment sentiment against a synthetic control, and for a RAND report, OpenAlex W3092826416, an experiment on reactions to the propaganda; the first now has the note [[dutta-2021-ira-contact-behavior]], the other two have none.) It also supplies the mechanism for the null: selective exposure concentrates foreign content on strong partisans.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[propaganda]]`, `[[synthetic-consensus]]`; claims: `[[mass-persuasion-is-easy]]`, `[[troll-farms-shift-opinion]]`; cases: `[[ira-troll-farm-2016]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[review]]`; other notes: `[[dutta-2021-ira-contact-behavior]]`, `[[eady-2023-ira-exposure-2016]]`, `[[goldstein-2024-ai-generated-propaganda]]`, `[[howard-2018-ira-polarization-report]]`, `[[linvill-2020-troll-factories]]`, `[[mueller-2019-russian-interference-report]]`, `[[ruck-2019-ira-twitter-polls]]`, `[[ssci-2019-russian-social-media]]`, `[[stray-2026-prosocial-ranking-challenge]]`.

Troll farms and opinion change. Selective exposure. Minimal effects of political persuasion, see [[kalla-2018-minimal-persuasive-effects]].
