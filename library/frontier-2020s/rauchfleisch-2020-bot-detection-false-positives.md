---
id: rauchfleisch-2020-bot-detection-false-positives
type: source-note
title: "The False positive problem of automatic bot detection in social science research"
authors: ["Rauchfleisch, Adrian", "Kaiser, Jonas"]
year: 2020
venue: "PLOS ONE, 15(10), e0241045"
doi_or_url: 10.1371/journal.pone.0241045
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0241045
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: deps section only; the three citing files equal a fresh grep of the nine folders, and the two cards named as candidates do not cite the note. Critique section read; no absence line that a held note answers. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Re-opened 2026-12-14: OpenAlex abstract (n = 4,134, five datasets, three months, is_retracted false), Crossref (PLOS ONE 15(10) e0241045, 22 October 2020, no update relation) and the PLOS full text: AUC 0.85 vs 0.94; 0.76 for German politicians and bots; at the 0.76 cut-off with 15% bots, precision 0.59 (41% false flags) and recall 0.2; German set 24% precision and 90% missed; 27.2% of new bots and 7.4% of German politicians above and below the cut-off at least once; 4,583 accounts queried, 374,724 scores, 3 March to 2 June 2019. The 4,134 versus 4,583 gap is recorded honestly. Critique search: none. No 7-word run shared with the abstract."
librarian_twin_r5: {date: 2026-12-27, changed: "deps line lists the citing files; body unchanged"}
r6t_p8: {date: 2026-12-27, changed: "Key findings: the 0.76 cut-off is given as one cited study's choice (Keller and Klinger), beside 0.43 and 0.25 in two others, from the Introduction and Results of the PLOS full text opened; the paper says many studies use a high threshold"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read. PLOS full text re-opened and every occurrence of 0.76, 0.43 and 0.25 read: Introduction gives 0.43 for one study, 0.76 for Keller and Klinger and .25 on the complete automation probability for a third; Results speaks of a high threshold used by many studies with Keller and Klinger as the example, then gives precision 0.59 (41% humans) and recall 0.2 at 0.76; 27.2% of new bots and 7.4% of German politicians cross the line; the text nowhere calls 0.76 common: match. Lead cured in this note; the five twins in other folders are handed on. wording_check offline cross: 0 prose hits; a 7-word check against the full text: 0 prose runs. Page opened on 2026-12-28 UTC.", verdict: pass}
---
## Thesis
Botometer, the most used tool for counting Twitter bots in social science, gives scores that are too imprecise for counting bots in a general sample. Scores are worse outside English and drift from day to day. Any fixed cut-off will label many real people as bots and miss most real bots, so prevalence estimates built on it are unreliable and hard to replicate.

Record: OpenAlex (verified_via) gives title, two authors, PLOS ONE 15(10), e0241045, published 22 October 2020, and the abstract. Crossref (https://api.crossref.org/works/10.1371/journal.pone.0241045) agrees on title, authors, volume, issue and date. Full text read on the publisher page (https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0241045, CC BY 4.0). Locations below are section names.

## Method
- Five labelled account sets: German members of parliament (532), members of the 115th U.S. Congress (516), a list of known bots mostly from Botwiki (935), German bots (27), and a hand-labelled set built by the Botometer team with 1,747 humans and 826 bots (Data and methods).
- The abstract gives 4,134 accounts across the five sets; the data-collection paragraph gives 4,583 accounts queried. I did not find the reason for the gap in the text.
- A script pulled Botometer v3 scores for every account once a day from 3 March to 2 June 2019, giving 374,724 valid scores (Data and methods).
- Accuracy measured with ROC curves and, because bots are rare, precision-recall curves on resamples that assume 15% of accounts are bots (Data and methods; Results).

## Key findings
- Overall ROC-AUC was 0.85, below the 0.94 reported by the tool's makers; the German politicians plus German bots set scored 0.76 (Results).
- At a cut-off of 0.76, with a 15% bot share, about 41% of accounts flagged as bots would be humans, and about 80% of real bots would be missed (Results). The paper names 0.76 as the choice of one earlier study, by Keller and Klinger, beside two other choices: 0.43 in one study and 0.25 on a second Botometer score in another (Introduction). It says many studies use a high threshold, with that one study as its example, and does not call 0.76 the usual value (Results).
- On the German set at the same cut-off, about 76% of flagged accounts would be humans and about 90% of bots would be missed (Results).
- Scores moved over the three months. At the 0.76 cut-off, 27.2% of the new bots and 7.4% of German politicians crossed the line at least once (Results, change over time).
- The authors checked the 27 politicians wrongly flagged; only one showed any automation, a linked Facebook feed. Most of the rest were inactive (Discussion).
- They advise manual checks of samples, validation over time and precision-recall reporting rather than a single threshold (Discussion).

## Replication and critique
- Not retracted: OpenAlex `is_retracted` false; Crossref shows no correction or update relation (both checked 2026-12-13). Cited about 280 times in OpenAlex.
- Independent work points the same way. Martini and colleagues 2021, Big Data & Society, doi 10.1177/20539517211033566 (abstract opened at https://api.openalex.org/works/doi:10.1177/20539517211033566), ran three bot-detection methods on 122,884 accounts in five political debates and got very different bot counts. Gallwitz and Kreil 2022, doi 10.1007/978-3-031-18253-2_5 (abstract opened at http://export.arxiv.org/api/query?id_list=2207.11474), inspected hundreds of accounts that Botometer studies had counted as bots and report finding none that was a bot. Neither has a note here yet.
- The Botometer developers published usage guidance in 2022 (Yang, Ferrara and Menczer, doi 10.1007/s42001-022-00177-5, abstract opened at Europe PMC) that also warns against naive thresholds; it is a tutorial, not a rebuttal.
- Limits: Botometer v3 and the 2019 Twitter API no longer exist; ground truth uses politicians and openly declared bots, which are easy extremes, not the hard middle of covert accounts.
- Shares an author with [[rauchfleisch-2026-persuasive-intent-disclosure]], on a different question.

## What it changes in the map
- Synthetic crowds: published counts of "social bots" from score thresholds are weak evidence of how many fake accounts a debate held. Claims that bots drove an event need account-level checks.
- Detection of AI-run accounts at scale is an unsolved measurement problem, not only a reader problem.
- It does not test LLM-written accounts; it predates them.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[synthetic-consensus]]`; claims: `[[troll-farms-shift-opinion]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; mind: `[[07-failure-modes]]`, `[[detect-synthetic-consensus]]`; methods: `[[computational-social-science]]`; other notes: `[[ferrara-2016-rise-social-bots]]`.

Candidate cards, which do not cite it yet: [[synthetic-consensus]], [[misinformation-spread]]. Related older source: [[ferrara-2016-rise-social-bots]].
