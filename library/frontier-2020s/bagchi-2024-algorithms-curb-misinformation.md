---
id: bagchi-2024-algorithms-curb-misinformation
type: source-note
title: "Social media algorithms can curb misinformation, but do they?"
authors: ["Bagchi, Chhandak", "Menczer, Filippo", "Lundquist, Jennifer", "Tarafdar, Monideepa", "Paik, Anthony", "Grabowicz, Przemyslaw A."]
year: 2024
venue: "arXiv preprint 2409.18393; Science eLetter, 26 September 2024"
doi_or_url: https://arxiv.org/abs/2409.18393
verified: true
verified_via: http://export.arxiv.org/api/query?search_query=all:%22curb+misinformation%22+AND+au:Bagchi&max_results=3
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
redteam_round5:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  checked:
    - "Gate 5 red-team round 5, part B (seed 20261221), from scratch. arXiv API record re-fetched (https://export.arxiv.org/api/query?id_list=2409.18393) and the verified_via search URL re-run: title, six authors, v1 posted 2024-09-27 with no later version, journal reference Science eLetter 26 Sep 2024, Zenodo DOI 10.5281/zenodo.13787981 (Zenodo API: same six authors, published 2024-09-26). Thesis and every Key findings line match the abstract. evidence_type critique is right."
    - "Critique and revision search: OpenAlex record W6893182032 (25 citing works listed, all titles read): no reply, comment, correction or later version. No retraction. The team's reply is cited in freiling-2025 (Crossref reference list: Guess and colleagues, Science eLetter 2024) and stays unread, as the note says."
    - "Citing files checked: cases/digital/meta-election-studies-2020, frontier-misinformation-and-correction, frontier-feeds-and-polarization, frontier/review.md, thorp-2024 and freiling-2025 all say only what the abstract and this note say."
  fixes:
    - "Key findings bullet 1 shared a 7-word run with the abstract (the phrase on the series of temporary emergency changes); reworded, meaning unchanged."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "arXiv record 2409.18393 re-fetched: six authors, posted 2024-09-27, journal reference Science eLetter 26 Sep 2024, Zenodo DOI as stated. All Key findings lines are in the abstract."
    - "The note states that data and effect sizes were not opened. No numbers to remove. Cite as a critique, not as a tested result."
---
## Thesis
The Meta 2020 feed experiment compared a chronological feed with a default algorithm that was not the normal one. Emergency changes made after the election lowered misinformation in the control group. Readers may therefore draw the wrong lesson about the everyday algorithm.

## Method
A short critique of [[guess-2023-feed-algorithms]], posted on arXiv on 27 September 2024. The arXiv record gives a journal reference to a Science eLetter dated 26 September 2024 and a Zenodo DOI (10.5281/zenodo.13787981). The authors examine misinformation exposure in the control group against the timing of Facebook's temporary ranking changes. Only the arXiv abstract was read. The data and effect sizes were not opened and are not verified here.

## Key findings
- After the 2020 US presidential election, Facebook changed its feed ranking several times on a temporary, emergency basis. The changes were meant to slow voter-fraud misinformation.
- The original paper did not account for these changes in its reporting or conclusions.
- The changes systematically cut misinformation in the control group, which used the algorithmic feed.
- The result may not describe the algorithm used outside the study period.

## Replication and critique
No retraction. This is an eLetter and preprint, not a peer-reviewed article. The original team replied. A later PNAS letter reports that the reply concedes results might have differed under other ranking choices: [[freiling-2025-industry-control-reply]]. The team's reply itself was not opened. Science revisited the papers in an editorial: [[thorp-2024-context-matters]]. The critique bears on the feed-ranking paper most. It bears less on [[allcott-2024-deactivation-2020-election]].

## What it changes in the map
It limits the reach of the null result. The finding holds for one platform, one election and one unusually cautious version of the algorithm.

## Cards that depend on it
Algorithmic amplification and polarisation. External validity of platform experiments.
