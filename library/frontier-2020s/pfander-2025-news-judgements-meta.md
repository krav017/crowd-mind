---
id: pfander-2025-news-judgements-meta
type: source-note
title: "Spotting false news and doubting true news: a systematic review and meta-analysis of news judgements"
authors: ["Pfänder, Jan", "Altay, Sacha"]
year: 2025
venue: "Nature Human Behaviour, 9(4), 688-699"
doi_or_url: 10.1038/s41562-024-02086-1
verified: true
verified_via: https://api.openalex.org/works/doi:10.1038/s41562-024-02086-1
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
shares_authors_with: [altay-2023-misinformation-on-misinformation]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "It pooled 303 effect sizes, taken from 67 experimental articles in which"
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Accuracy ratings were higher for true news than for false news,"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_wording_p8: {date: 2026-12-20, runs: 3, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits Two stored old wordings were replaced by pointers.", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "The meta-analysis is no longer presented as a test from outside the founding group: the prose states the authors' ties, from the OpenAlex and Crossref records opened today, and a shared-author link to the second author's other held note is added; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. OpenAlex records opened: Pfander at the Institut Jean Nicod; Sperber and Origgi listed there on the 2010 paper. Crossref reference list opened: 13 and 14 are Altay with Mercier. Altay is an author of altay-2023, so the shared-author link is right. Full text opened (PMC12018262, NCBI efetch): the acknowledgements do thank Mercier, which confirms the line the librarian could not re-open. No solid card or claim uses this note, so the link moves no grade. Dependents line compared with grep. No shared run of 7 words with the abstract or the full text.", verdict: pass}
---
## Thesis
Ordinary readers can separate true news from false news that has been fact-checked. When they err, they err toward doubt, not toward belief.

## Method
A systematic literature review with a preregistered meta-analysis. It pooled 303 effect sizes, taken from 67 experimental articles in which participants rated the accuracy of true headlines and of false headlines that fact-checkers had flagged. The pooled sample is 194,438 participants from 40 countries on 6 continents.

## Key findings
- Accuracy ratings were higher for true news than for false news, with Cohen's d = 1.12, interval 1.01 to 1.22.
- People were better at rejecting false news than at accepting true news: d = 0.32, interval 0.24 to 0.39.
- Whether a story matched the reader's politics did not change discernment.
- Readers were more sceptical of stories that clashed with their politics: d = 0.78, interval 0.62 to 0.94.
- The authors conclude that the larger room for gain lies in raising acceptance of true news.

## Replication and critique
OpenAlex and Crossref list no retraction or correction. Limits follow from the design. The false items were all fact-checked, so they may be easier to spot than fresh falsehoods. Ratings were made in survey experiments, not while scrolling a feed. Accuracy ratings are not sharing behaviour. The opposing body of evidence is the repetition effect in [[dechene-2010-truth-effect-meta]]. The second author also wrote [[altay-2023-misinformation-on-misinformation]], so treat those two as one research group; the frontmatter now links them with `shares_authors_with`. The authors are also close to the group behind the vigilance thesis, though neither wrote the 2010 paper. The first author's affiliation is the Institut Jean Nicod in Paris, the affiliation of Sperber and Origgi on the 2010 paper (OpenAlex records of both papers, opened 2026-12-26). References 13 and 14 are papers Altay wrote with Mercier (Crossref reference list, opened 2026-12-26). The red-team audit of 2026-12-26 also read acknowledgements thanking Mercier in the full text (PMC12018262); Europe PMC answered with a server error on three tries today, so that line was not re-opened here.

## What it changes in the map
It gives the vigilance thesis of [[sperber-2010-epistemic-vigilance]] a large quantitative test by authors who did not write the 2010 paper but are close to its group (see Replication and critique). It is not an arm's-length test. It also supports crowd-based fact-checking, as in [[drolsbach-2023-community-fact-checked]].

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[bernays-engineering-consent]]`, `[[ellul-total-propaganda]]`, `[[epistemic-vigilance]]`, `[[misinformation-spread]]`; claims: `[[mass-persuasion-is-easy]]`; frontier: `[[frontier-collective-intelligence-and-forecasting]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-fresh-falsehood-discernment-gap]]`, `[[review]]`; other notes: `[[dechene-2010-truth-effect-meta]]`, `[[mercier-2020-not-born-yesterday]]`, `[[sperber-2010-epistemic-vigilance]]`, `[[sun-2025-prebunking-ipd-network-meta]]`, `[[tay-2026-short-format-claims]]`.
