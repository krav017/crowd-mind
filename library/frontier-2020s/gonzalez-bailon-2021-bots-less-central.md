---
id: gonzalez-bailon-2021-bots-less-central
type: source-note
title: "Bots are less central than verified accounts during contentious political events"
authors: ["González-Bailón, Sandra", "De Domenico, Manlio"]
year: 2021
venue: "Proceedings of the National Academy of Sciences, 118(11), e2013443118"
doi_or_url: 10.1073/pnas.2013443118
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2013443118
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
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "Visibility of bots was compared with ordinary human accounts, verified accounts and"
      after: "Visibility of bots was compared with mainstream news outlets, verified accounts and"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'wording-flags-2 (W44)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2013443118 (200): abstract read.'
  - 'https://api.crossref.org/works/10.1073/pnas.2013443118 (200): significance statement read.'
  changed:
  - 'Key findings: the comparison with unverified bots is now stated for visibility only, as in the abstract; centrality is attributed to the significance statement and the title.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; Abstract (OpenAlex): more visible than unverified bots. Significance statement (Crossref): more visible and central, bots not named. Title. All three attributions right.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
r6t_p8: {date: 2026-12-27, changed: "Thesis: the size word for the visibility gap is now the abstract's (significantly, against unverified bots), in line with Key findings; who the verified accounts are is taken from the open full text (PMC7980437)"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read. OpenAlex abstract of 10.1073/pnas.2013443118: verified accounts significantly more visible than unverified bots: match with Thesis and Key findings. Europe PMC full text PMC7980437 opened: Data section and the Fig. 1 legend define the media category as accounts with bot-like behaviour that the platform verified, among them news organizations, journalists and public figures; the Discussion repeats it. No size word left without a source. wording_check offline cross: 0 prose hits; 7-word run test against abstract and full text: 0 hits", verdict: pass}
---
## Thesis
In two mass political mobilizations, bots were not the central voices. Verified accounts were significantly more visible than unverified bots. The verified group is the paper's media category: accounts that act like bots but carry the platform's verified mark, among them news organizations, journalists and public figures (full text, Data section and Fig. 1, Europe PMC PMC7980437, opened 2026-12-27).

## Method
Observational network study of two contentious political events in two countries and periods. The authors combined millions of posts from a microblogging platform with web-tracking data. Network analysis, language processing and machine learning were used to map how content spread, what it said and who sent it. Visibility of bots was compared with mainstream news outlets, verified accounts and ordinary human accounts. Abstracts read at Crossref and OpenAlex.

## Key findings
- Verified accounts were significantly more visible than unverified bots (abstract). The significance statement adds that verified accounts were significantly more central, without naming bots in that sentence; the title ranks bots below verified accounts on centrality.
- Bots did attract more attention than ordinary human accounts.
- Social media and the wider web differ a lot in which news sources dominate.
- The authors say the results cast doubt on the impact of bot activity on coverage of these events.

## Replication and critique
No correction listed at Crossref (update filter checked 2026-12-13). The study measures visibility, not persuasion, so it bounds reach and says nothing direct about opinion change. Bot labels come from a classifier and carry error. Two events on one platform are a narrow base. The second finding cuts the other way: bots outdrew average humans. The result fits the null effects in [[eady-2023-ira-exposure-2016]] and tempers the alarm in [[ferrara-2016-rise-social-bots]].

## What it changes in the map
It shifts attention from bots to elites. In a contentious event, look first at verified accounts and media when asking who shaped the flow.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[synthetic-consensus]]`; claims: `[[troll-farms-shift-opinion]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[hypothesis-ai-persuasion-attention-cap]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[ferrara-2016-rise-social-bots]]`.

Social bots. Elite versus peripheral influence in cascades. Presence versus influence.
