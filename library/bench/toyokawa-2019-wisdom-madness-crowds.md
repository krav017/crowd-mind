---
id: toyokawa-2019-wisdom-madness-crowds
type: source-note
title: "Social learning strategies regulate the wisdom and madness of interactive crowds"
authors: ["Toyokawa, Wataru", "Whalen, Andrew", "Laland, Kevin N."]
year: 2019
venue: "Nature Human Behaviour, 3(2), 183-193"
doi_or_url: 10.1038/s41562-018-0518-x
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30944445&rettype=abstract&retmode=text
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
shares_authors_with: [morgan-2012-social-learning]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists of this paper and morgan-2012 opened at OpenAlex: Laland is last author of both, on when people copy others, so the link fits the last row of DECISIONS. Units of the citing cards and claims recomputed with the validator's functions, HEAD against now: as the librarian reports, no solid grade falls below the rule. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "PubMed abstract (PMID 30944445) and Crossref record re-fetched. 699 participants, 3(2), 183-193 match. No retraction flag."
    - "All five findings are in the abstract. No effect sizes claimed."
    - "No failed replication or published critique found on OpenAlex search."
librarian_twin_r6: {date: 2026-12-27, changed: "shares_authors_with set to morgan-2012 (Laland is last author of both, on the same question; author lists opened at OpenAlex and Crossref); deps line lists the citing files"}
---
## Thesis
Whether a group ends up wise or herds into a bad choice depends on the copying rules its members use. Those rules shift with task difficulty and group size, so the outcome can be predicted.

## Method
Interactive online experiment with 699 participants, per the PubMed abstract. The design varied task uncertainty and group size. Hierarchical Bayesian model fitting assigned a learning strategy to each participant. Record and abstract opened on PubMed (PMID 30944445). OpenAlex lists the paper as open access.

## Key findings
- Harder tasks drew more conformity from individuals.
- Copying rates rose with group size.
- Large groups facing uncertain tasks therefore had a high probability of herding.
- Small groups copied less, and on easier tasks social information was more often right. Under those conditions the crowd did well.
- The abstract reports no effect sizes beyond the sample size.

## Replication and critique
No retraction flag on OpenAlex. No direct replication was found. The team is at St Andrews and is not part of the Boyd, Richerson and Henrich group, although the third author, Laland, is also last author of [[morgan-2012-social-learning]]. Both papers ask when people copy others, so the two notes are linked and count as one source. It shares no author with [[efferson-2008-conformists-mavericks]]. It shares none with [[muthukrishna-2016-conformist-transmission]] either, although Morgan, who led the 2012 study, is on that paper. The strategy labels come from model fits to one online task. The key caution for the card: this study shows conformity can make a group worse, which cuts against the view that conformist copying is reliably adaptive.

## What it changes in the map
It links an individual copying rule to a crowd-level outcome. Conformity rises with uncertainty and group size, and that is exactly where herding appears. It supports the existence of conformist copying and limits its benefits in the same result.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[conformist-transmission]], [[tarde-imitation]], [[wisdom-of-crowds]]; claims [[conformist-and-prestige-biased-learning]], [[conformity-under-ambiguity-and-unanimity]], [[crowd-wisdom-needs-independence]].
