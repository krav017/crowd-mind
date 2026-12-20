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
No correction listed at Crossref (update filter checked 2026-12-13). The authors state the key limit themselves: the data are from late 2017, so the study cannot say whether the IRA influenced the 2016 election. It is observational, covers one platform and one month, and counts direct interaction, not passive exposure. [[eady-2023-ira-exposure-2016]], by a different team with 2016 data, reaches the same null. The opposite reading rests on time-series correlation in [[ruck-2019-ira-twitter-polls]].

## What it changes in the map
It is one of two independent individual-level tests of troll influence, and both find no meaningful effect. It also supplies the mechanism for the null: selective exposure concentrates foreign content on strong partisans.

## Cards that depend on it
Troll farms and opinion change. Selective exposure. Minimal effects of political persuasion, see [[kalla-2018-minimal-persuasive-effects]].
