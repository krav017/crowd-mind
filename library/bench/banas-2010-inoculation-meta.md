---
id: banas-2010-inoculation-meta
type: source-note
title: "A Meta-Analysis of Research on Inoculation Theory"
authors: ["Banas, John A.", "Rains, Stephen A."]
year: 2010
venue: "Communication Monographs"
doi_or_url: 10.1080/03637751003758193
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/03637751003758193
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: meta-analysis
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the decay comparison with the two Maertens notes now gives their own timescales; deps line lists citing files"}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: the later-decay comparison now covers three papers that share authors, with capewell-2024 (effect gone at 48 hours without an immediate test) added and the timescale of each tied to its retesting"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Whole diff against 81371a7. OpenAlex abstracts opened today: 10.1111/jasp.13049 (d = 0.416 at once, d = 0.010 at 48 hours), 10.1037/xap0000315 (stable for 3 months with retesting, gone at 2 months without), 10.1038/s41467-025-57205-x (one month for text and video, faster for games) and 10.1080/03637751003758193. Author lists confirm the three later papers share Maertens, Roozenbeek and van der Linden. No run of 7 words shared with the abstracts.", verdict: pass}
---
## Thesis
Warning people of a coming persuasive attack and giving them a weak version to rebut makes their attitudes harder to change. The meta-analysis confirms this and tests the theory's finer predictions.

## Method
A meta-analysis of 54 cases from the classic inoculation literature. These are studies of resistance to persuasion on attitudes, done before the misinformation games and videos existed. Record and abstract were read via OpenAlex; volume 77, issue 3, pages 281 to 311 via Crossref.

## Key findings
- Inoculation beat both supportive messages and no treatment at conferring resistance.
- Rebutting the same arguments as the later attack and rebutting different ones worked equally well.
- Threat and involvement did not raise resistance, against the theory's predictions.
- Resistance was equal at immediate and moderate delays, then decayed after two weeks.
- The abstract gives no pooled effect size, so none is recorded here.

## Replication and critique
No retraction found. It is independent of the Cambridge misinformation group. The outcomes are attitudes after a persuasive attack, not discernment of false news, so transfer to modern prebunking is an inference. Later work on misinformation interventions also finds decay, and its speed depends on testing. In [[maertens-2021-long-term-inoculation]] the effect was no longer significant after about two months without retesting; with regular testing it lasted at least three. [[maertens-2025-booster-shots]] reports that text and video can stay effective for one month and that games fade sooner. [[capewell-2024-decay-without-posttest]] finds much faster loss when nobody is tested right after the intervention. At 48 hours the video group with no immediate test did not differ from control (d = 0.010, p = .854); the group with one still did (d = 0.416, p = .007). A game gave much the same picture. Maertens, Roozenbeek and van der Linden are authors on all three papers, so they count as one team. Whether the pool was checked for publication bias was not verified.

## What it changes in the map
Supports the basic effect of inoculation as replicated across decades. It also supplies the first meta-analytic evidence against durability: protection fades after about two weeks.

## Cards that depend on it
As of 2026-12-26 these files cite the note: cards [[inoculation-theory]], [[prebunking]]; claim [[prebunking-durability]]; frontier files [[frontier-misinformation-and-correction]], [[review]].
