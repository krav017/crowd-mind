---
id: mccabe-2024-deplatforming-january-6
type: source-note
title: "Post-January 6th deplatforming reduced the reach of misinformation on Twitter"
authors: ["McCabe, Stefan D.", "Ferrari, Diogo", "Green, Jon", "Lazer, David M. J.", "Esterling, Kevin M."]
year: 2024
venue: "Nature, 630(8015), 132-140"
doi_or_url: 10.1038/s41586-024-07524-8
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38840016&rettype=abstract&retmode=text
verified_on: 2026-12-13
unverified_reason:
access: paywalled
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
    - "abstract re-fetched on PubMed (PMID 38840016): 70,000 accounts, panel of more than 500,000 users, the admitted confound and the voluntary exits all found; metadata re-checked at https://api.openalex.org/works/doi:10.1038/s41586-024-07524-8 (Nature 630(8015), 132-140, not retracted)"
    - "the Buntain abstract re-opened at https://api.openalex.org/works/doi:10.51685/jqd.2023.004: Gab engagement up and more toxic, Parler down, as stated"
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  reason: "The line on Buntain and colleagues was looser than their abstract. The case qanon-2017-2021 cites it."
  opened: "https://api.openalex.org/works/doi:10.51685/jqd.2023.004 (HTTP 200): Cross-Platform Reactions to the Post-January 6 Deplatforming; Buntain, Innes, Mitts and Shapiro; Journal of Quantitative Description: Digital Media, volume 3, 2023; not retracted; abstract read in full. Only the abstract was read, not the article."
  correction: "The old line said engagement with Gab rose. The abstract measures engagement with Gab as seen on Twitter, on Reddit and in Google search, not activity on Gab itself. The old line also left out that toxic language on Reddit and Twitter rose briefly and then returned to normal, and that the abstract describes platform-level patterns, with no panel following the same users across platforms."
  status_note: "Status set to draft and reviewer cleared for a skeptic re-check. Buntain and colleagues have no source note in the library yet."
review_2026_12_19c:
  verdict: minor
  date: '2026-12-19'
  reviewer: skeptic
  scope: The Replication and critique lines on Buntain and colleagues, changed by librarian_fix_2026_12_19, checked against the abstract word by word. The rest was re-read against the McCabe abstract.
  opened:
  - 'https://api.openalex.org/works/doi:10.51685/jqd.2023.004 (HTTP 200): four authors, Journal of Quantitative Description: Digital Media, volume 3, 2023, not retracted; abstract read in full. The article was not read.'
  - McCabe abstract on PubMed (PMID 38840016) and the OpenAlex record (Nature 630(8015), 132-140, not retracted).
  checks:
  - 'Engagement: the abstract reports a sustained rise in engagement with Gab, counted across Twitter, Reddit and Google search, after the bans. It gives no figure for activity on Gab for this measure. The note says this correctly.'
  - 'Toxic language: brief rise on Reddit and Twitter, then back to normal; Gab more toxic. Correct.'
  - The abstract uses preceded and may; it claims no isolated effect and reports no cross-platform user panel. Correct as far as the abstract goes.
  fixes:
  - Event scope. The note said the same removals as McCabe. The abstract speaks of several major platforms banning thousands of accounts and never names Twitter's 70,000. Now stated.
  - Announcements. The abstract reports users announcing an intent to join other platforms. The note said they were moving. Narrowed to stated intent.
  - Parler. The abstract says Parler saw a steep decline in engagement and does not say where that is counted. The note implied the same three outside places. Now stated as not given.
  - Design. The note said the study follows platforms, not people. Only the abstract was read, so this is now limited to what the abstract reports.
  - Fairness. The authors' own hedged reading, that bans can push users toward less regulated platforms, was missing. One sentence added.
  - 'Method: a nine-word run shared with the McCabe abstract (the panel size phrase) reworded.'
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
---
## Thesis
Twitter's mass removal of accounts after the 6 January 2021 attack on the United States Capitol cut the circulation of misinformation on the platform, both from the removed accounts and from those who followed them.

## Method
Natural experiment. Twitter abruptly removed 70,000 accounts it classed as misinformation traffickers. The authors follow a panel of active Twitter users, more than 500,000 of them, before and after. Abstract opened on PubMed (PMID 38840016).

## Key findings
- Misinformation sharing fell among the removed accounts' followers as well as from the accounts themselves.
- Many heavy sharers of misinformation who were not removed left Twitter on their own after the purge.
- The authors state that they cannot size the causal effect, because the removals coincided with the events around 6 January.

## Replication and critique
No retraction found (OpenAlex record opened). The confound is admitted in the abstract: the riot, the inauguration and the ban of a sitting president all fell in the same days. The study covers one platform. Buntain, Innes, Mitts and Shapiro (2023, Journal of Quantitative Description: Digital Media, doi 10.51685/jqd.2023.004; abstract opened on OpenAlex on 2026-12-19, article not read) describe what happened across platforms after the wave of bans that followed 6 January 2021. Their abstract speaks of several large platforms banning thousands of accounts. It does not name Twitter's 70,000 or give a count per platform, so their event is wider than the one McCabe and colleagues study. It reports three patterns:
- Announcements. Many users who bridged the two worlds told their audiences on mainstream platforms that they meant to join alternative ones. That is stated intent, not a count of who joined or who left.
- Engagement. Engagement with Gab rose and stayed up after the removals. It is counted in three outside places: Twitter, Reddit and Google search. The abstract does not report activity on Gab itself for this measure. Parler's engagement fell steeply; the abstract does not say where that is counted.
- Toxic language. On Reddit and Twitter it rose briefly and then went back to normal. On Gab it rose.

What this does and does not show. The abstract is descriptive and says the removals came before these changes; it does not claim to have isolated their effect. The authors' own reading is hedged with may and can: a ban may come before less of the targeted talk on one platform, yet can push users toward alternative platforms with looser rules and often more extreme talk. As far as the abstract goes, it measures platforms, not a panel of people: it reports no panel that tracks the same users from Twitter to another site. The article was not read and may hold more. So it is consistent with a move elsewhere, and with a rise in interest in Gab, but it does not show that the removed accounts or their followers were the ones who moved, or how many did. Read with McCabe and colleagues, the fair summary is that a fall on Twitter may be partly a move elsewhere, size unknown. The abstract does not say how many of the 70,000 accounts were QAnon accounts: not verified.

## What it changes in the map
It is the best measured account of how the largest QAnon-era purge changed one platform. It supports "removal lowers reach on the platform" and leaves open the net effect across platforms.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cases: `[[capitol-january-6-2021]]`, `[[qanon-2017-2021]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-superspreader-supply-substitution]]`, `[[review]]`; other notes: `[[horta-ribeiro-2023-parler-deplatforming]]`, `[[mitts-2022-anti-vaccine-removal]]`.

Platform migration after bans; exposure concentration; the QAnon 2017-2021 case autopsy.
