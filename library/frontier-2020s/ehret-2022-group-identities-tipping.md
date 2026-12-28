---
id: ehret-2022-group-identities-tipping
type: source-note
title: "Group identities can undermine social tipping after intervention"
authors: ["Ehret, Sonke", "Constantino, Sara M.", "Weber, Elke U.", "Efferson, Charles", "Vogt, Sonja"]
year: 2022
venue: "Nature Human Behaviour, 6(12), 1669-1679"
doi_or_url: 10.1038/s41562-022-01440-5
verified: true
verified_via: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=36138223
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group: efferson-vogt-lab
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
librarian_fix:
  - date: 2026-12-14
    changes:
      - "Method: the reading route for the CESifo WP 9737 full text now points to the EconStor bitstream, https://www.econstor.eu/bitstream/10419/260867/1/cesifo1_wp9737.pdf, opened 2026-12-14 (PDF, 117 pages; cover page names WP 9737, the five authors and hdl.handle.net/10419/260867). Spot-checked in it: 908 participants in 77 groups, 805 in 68 after removals, osf.io/6adbx, sessions October 28 to December 16, 2020. The ifo.de URL, re-tried the same day, returned an HTML challenge page, not the PDF. Past review entries that name ifo.de are left as history."
    resolved: "2026-12-14, skeptic, verdict pass. EconStor bitstream https://www.econstor.eu/bitstream/10419/260867/1/cesifo1_wp9737.pdf re-fetched: the first request with a browser user agent returned an Anubis bot-check page (not solved); a plain request returned the PDF, 117 pages, cover naming CESifo WP 9737, the five authors and hdl.handle.net/10419/260867. Spot-checks found: 908 participants in 77 groups and 805 in 68 after removing 9 groups (Methods, Analyses; Supplementary 5.4, which also gives 35 neutral and 33 identity groups); osf.io/6adbx (Methods; Supplementary 5.8); 28 October to 16 December 2020 (Methods, Participants; Supplementary 5.3); Prolific; 10 randomly selected members; 25 post-intervention periods; Republican groups on the Trump image and Democrat groups on the Biden image. EconStor handle page re-opened. IDEAS RePEc record for ces:ceswps:_9737 confirms title, authors and series. PubMed 36138223 abstract and OpenAlex W4296689017 (not retracted; 64 citing works) re-opened; Crossref updates filter 0. No 7-word run shared with the abstract. No change needed."
redteam_round4:
  date: 2026-12-14
  verdict: minor
  auditor: skeptic
  checks:
    - "Re-audited from scratch. Crossref (Nature Human Behaviour 6(12) 1669-1679, 22 September 2022, five authors, no update or retraction notice), OpenAlex W4296689017 (not retracted) and PubMed 36138223 abstract re-fetched; thesis and findings match. The ifo.de PDF link now returns a web page; the CESifo WP 9737 PDF was re-read from the EconStor bitstream instead and confirms 908 players in 77 groups cut to 805 in 68 (35 neutral, 33 identity), osf.io/6adbx, 28 October to 16 December 2020, Prolific, 10 random members, 25 periods."
    - "No 7-word run shared with the abstract except the title; one quote, three words. evidence_type and independence_group right."
  fixes:
    - "'No replication or critique found' had no search record; the citing-work screen and three searches are now listed."
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Crossref re-fetched and PubMed abstract (PMID 36138223) opened: metadata match; no retraction flag in OpenAlex. Every finding is in the abstract; no numbers used; the one quote is three words."
    - "red-team 2026-12-13: PubMed abstract and OpenAlex record re-fetched, all confirmed; the thesis opened with a second near-quote of the abstract beside the one allowed quote and was reworded"
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Edited design section checked against CESifo Working Paper 9737 (PDF from ifo.de, opened 2026-12-13): groups of 12 via Prolific, all-Republican or all-Democrat, not told; 10 random members' prior choices; about half targeted with a payoff favouring the alternative, others told payoffs changed; 25 more periods; 908 participants in 77 groups reduced to 805 in 68 (35 neutral, 33 identity); sessions 28 October to 16 December 2020; osf.io/6adbx; all Republican groups on the Trump image, all Democrat groups on the Biden image. All match. PubMed abstract re-fetched; findings match."
---
## Thesis
Tipping can move a group fast, but it cannot be counted on. When a choice is tied to group identity, even by a label that changes no payoff, a norm that should tip stays stuck.

## Method
Coordination experiment run around the 2020 US federal elections. Participants were paid to coordinate. After a group had settled on a norm, an intervention created pressure to move to a new one. The control arm labelled the choices neutrally. The identity arm labelled them with partisan political images. Payoffs were the same in both arms. Abstract opened at PubMed (PMID 36138223); authors and pages cross-checked at https://api.crossref.org/works/10.1038/s41562-022-01440-5. Sample size, group size, the form of the intervention and preregistration status are not in the journal abstract. They were read in the working-paper version: CESifo Working Paper No. 9737 (2022), titled "Group Identities Make Fragile Tipping Points", same five authors. Record confirmed on EconStor (https://www.econstor.eu/handle/10419/260867, opened 2026-12-13 and again 2026-12-14). Full-text PDF: https://www.econstor.eu/bitstream/10419/260867/1/cesifo1_wp9737.pdf (117 pages, opened 2026-12-14). The ifo.de copy used on 2026-12-13 no longer serves the PDF. The working paper may differ in detail from the published article, which was not read.

Design details from the working paper (Experimental Design section, page 5, and Methods, page 21):
- Groups of 12, recruited on Prolific and screened by a pre-survey so that each group was all Republicans or all Democrats. Participants were not told their group shared a party. Dropouts left groups of 10 to 12.
- Players were anonymous, could not talk, and were randomly paired each period in a two-player coordination game. Each period they saw the previous choices of 10 random group members.
- The intervention targeted payoffs: about half of each group, chosen at random at the start, got a new payoff table from the intervention on that rewarded the alternative choice whatever the partner did. The rest kept their payoffs but were told that others' payoffs had changed. Play went on for 25 more periods.
- 68 groups in the analysis, 35 neutral and 33 identity, with 805 players, after removing 9 of 77 groups (908 players) that, because of dropouts, had no post-intervention period (Methods, Analyses; Supplementary Section 5.4). Sessions ran from 28 October to 16 December 2020 (Supplementary Section 5.3).
- Preregistered on OSF (osf.io/6adbx), per the working paper's Methods and Supplementary Section 5.8.
- In identity sessions every Republican group settled on the Trump label and every Democrat group on the Biden label before the intervention.

## Key findings
- Control groups formed norms slowly before the intervention and moved to the new norm rapidly after it.
- Identity groups formed norms rapidly before the intervention and then stayed in costly disagreement after it.
- The abstract's summary: a trivial link between choice and identity "destroyed tipping entirely".
- No effect sizes are in the abstract.

## Replication and critique
No retraction in OpenAlex. No replication or critique found (searched 2026-12-14: the 64 works citing it in OpenAlex, by title, with abstracts opened for the closest four, Mlakar 2026 Scientific Reports, von Flue, Vogt and Efferson 2026 JEP: General, Mlakar 2024 Journal of Conflict Resolution and Janas 2025 Current Opinion in Psychology, none a replication or critique; OpenAlex searches 'group identity social tipping experiment replication', 'partisan labels coordination norm change experiment' and 'identity tipping point coordination game polarization experiment'). The trigger for change was a payoff change for about half of each group, not a planted committed minority, so it is not a test of a critical share. Groups were politically uniform, so the identity labels marked the group's own side; mixed-party groups were not tested. It comes from the lab behind [[efferson-2019-harmful-traditions]] and is independent of [[centola-2018-tipping-points]]. It agrees with [[andreoni-2021-social-tipping]] that tipping is real in neutral coordination settings and fails when deviation is costly, here in identity terms.

## What it changes in the map
It adds an identity boundary to every tipping claim. A share that flips a neutral convention may flip nothing when the choice marks a side.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[committed-minorities]]`, `[[critical-mass]]`, `[[synthetic-consensus]]`; claims: `[[committed-minorities-flip-conventions]]`; frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[frontier-movements-and-mobilization]]`, `[[hypothesis-identity-tags-block-tipping]]`, `[[hypothesis-synthetic-majority-perception]]`, `[[review]]`; mind: `[[seed-adoption-of-a-costly-behaviour]]`; other notes: `[[centola-2018-tipping-points]]`, `[[efferson-2019-harmful-traditions]]`.

Committed minorities and tipping. Social identity and norms. Polarization as a brake on norm change.
