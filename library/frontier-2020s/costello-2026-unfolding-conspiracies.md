---
id: costello-2026-unfolding-conspiracies
type: source-note
title: "Reducing belief in conspiracy theories as they unfold using large language models"
authors: ["Costello, Thomas H.", "Rabb, Nathaniel", "Stagnaro, Michael Nicholas", "Pennycook, Gordon", "Rand, David G."]
year: 2026
venue: "Proceedings of the National Academy of Sciences, 123(48), e2628011123"
doi_or_url: 10.1073/pnas.2628011123
verified: true
verified_via: https://api.crossref.org/works/10.1073/pnas.2628011123
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: pennycook-rand-ai-dialogues
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched at Crossref, OpenAlex, PubMed or arXiv; metadata, numbers and wording compared with the opened abstract"
redteam_fix_r1: {date: 2026-12-26, changed: "Thesis cut back to what the abstract says (abstract re-opened on OpenAlex today); the inference from the fact-sheet control is marked as the note's own reading and tied to the same lab's held mechanism study; dependents line regenerated."}
redteam_refix_r1: {date: 2026-12-27, changed: "Full text opened today: the follow-ups are now described as measuring different, later conspiracy beliefs, with their samples and estimates; the statements that they show weak durability and contrast with the 2-month persistence of the 2024 paper are removed; map line changed to weak evidence of spillover"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. arXiv record and full text of 2608.06151 version 2 (19 October 2026) opened today: dates and preregistration of both experiments, 270 and 872 returning believers, odds ratios 0.52 and 0.48 and their weighted values, b = -0.46, -3.33 and -2.34 with p values, 12% and 19%, and the authors' hedge on cause all match. The treated belief was not measured again. No run of 7 words shared with the text.", verdict: pass}
---
## Thesis
AI debunking also works on fresh conspiracy theories, in the first days after a shock event.

## Method
Two experiments with US adults who held conspiratorial views about a crisis event. Experiment 1 (N = 472) ran after the July 2024 attempt on Donald Trump's life. Experiment 2 (N = 1,042) ran after the September 2025 killing of Charlie Kirk. Treated participants held a multi-turn conversation with a model prompted to reduce the belief. Controls either chatted with a model about an unrelated topic or read a static fact sheet. Abstract read at OpenAlex. The full text was opened on 2026-12-27 as arXiv 2608.06151, version 2 (revised 19 October 2026); the follow-up details below come from it. It dates Experiment 1 to 16 to 24 July 2024, 3 to 11 days after the attack, and Experiment 2 to 16 to 18 September 2025, 6 to 8 days after the killing. Experiment 1 was not preregistered; the main analyses of Experiment 2 were.

## Key findings
- The conversation lowered conspiracy belief in both experiments, relative to both controls.
- The follow-ups 1 to 2 months later did not ask again about the belief that had been treated. They asked the returning believers about other conspiracy beliefs, and the results are mixed.
- Experiment 1, about two months on, not preregistered, 270 returning believers, asked about the second attempt on Trump's life. Those who had held the debunking talk were less likely to expect the truth to stay with a small elite (odds ratio 0.52, p = .009) or to be kept from the wider public (odds ratio 0.48, p = .004). Both results held after weighting for who came back.
- Experiment 2, about one month on, preregistered, 872 returning believers. Conspiracy beliefs about a church shooting in Michigan did not differ (b = -0.46 on a 100-point scale, p = .75). General conspiracy beliefs were lower (b = -3.33, p = .044), but not reliably after weighting (b = -2.34, p = .16).
- In a further analysis of Experiment 2, about 12% of a person's immediate change showed up in the later beliefs about the church shooting (p = .019) and 19% in the general ones (p < .001). The authors call all of this suggestive carry-over, which may work like prebunking, and they say this last analysis does not identify a cause.
- Reading of this note, not a statement in the abstract: beating a static fact sheet suggests the conversation adds something to a fixed list of facts. The abstract reports the comparison and calls the treatment information-focused; it draws no such conclusion. On what carries the effect, see the same lab's [[costello-2025-just-the-facts]]: taking out facts and argument cut the effect sharply, and a single tailored message also worked.

## Replication and critique
No correction listed at Crossref (checked 2026-12-13). Same lab as [[costello-2024-ai-conspiracy-dialogues]]. This paper does not test durability. It reports no later measurement of the treated belief, so it neither supports nor weakens the 2-month persistence reported in the 2024 paper. Its follow-ups test spillover to new beliefs, and that evidence is weak. No independent replication found.

## What it changes in the map
It extends the effect from long-standing theories to breaking events. It adds weak evidence that the effect spills over to later, different conspiracy beliefs. How long the treated belief about a fresh event stays lower is not known.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[conspiracy-belief]]`; claims: `[[ai-dialogue-reduces-conspiracy-belief]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-fresh-falsehood-discernment-gap]]`, `[[review]]`; other notes: `[[costello-2024-ai-conspiracy-dialogues]]`.
