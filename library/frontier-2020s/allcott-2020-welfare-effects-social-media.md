---
id: allcott-2020-welfare-effects-social-media
type: source-note
title: "The Welfare Effects of Social Media"
authors: ["Allcott, Hunt", "Braghieri, Luca", "Eichmeyer, Sarah", "Gentzkow, Matthew"]
year: 2020
venue: "American Economic Review, 110(3), 629-676"
doi_or_url: 10.1257/aer.20190658
verified: true
verified_via: https://api.crossref.org/works/10.1257/aer.20190658
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-14
review_2:
  verdict: minor
  date: 2026-12-14
  checked:
    - "Crossref re-opened (https://api.crossref.org/works/10.1257/aer.20190658): title, four authors in order, AER 110(3) 629-676; no updated-by. OpenAlex W2911601927: is_retracted false. Publisher abstract re-read at https://www.aeaweb.org/articles?id=10.1257/aer.20190658, including item (iv) that the indexed copies truncate. Each Key findings bullet matches it."
    - "librarian_fix checked: both Asimovic links resolve to notes verified today; the Bosnian sentence (lower out-group regard; lower news knowledge and anxiety) matches that study's Results in PMC8237683; the Cyprus sentence (preregistered, same team, could not reject zero) matches its abstract."
    - "Critique search: OpenAlex cites filter with title searches for replication, comment, reanalysis, deactivation and welfare effects on 2026-12-14; no comment or reanalysis of this paper; deactivation follow-ups are allcott-2024 (cited), Ventura 2025 (WhatsApp, Brazil) and a 2026 AI-deactivation preprint, none a replication of this design."
    - "Linked opposing notes lemahieu-2025 and ferguson-2025 re-read: both are verified and support 'no reliable average effect' with the dispute stated."
  fixes:
    - "Method: 'Some users were paid to deactivate' changed to 'assigned to switch off'. Payment is not in any page opened (abstract at AEA, Crossref, OpenAlex; NBER and AEA PDF returned 403); marked not verified."
    - "Method: rewrote 'for the four weeks before the 2018 midterm election', a 7-word run shared with the abstract."
  note: "independence_group is empty. allcott-2024 shares the first author and Gentzkow with this paper but sits in group meta-2020-election (shared dataset). By CLAUDE.md the two are not independent lines; any solid grade must not count them as two."
librarian_fix:
  date: 2026-12-14
  changed: "Replication and critique: the two Asimovic deactivation trials, cited before by DOI with no note, now link their notes asimovic-2021-facebook-deactivation-bosnia and asimovic-2023-deactivation-replication-cyprus; the Cyprus rerun is marked as same-team; one sentence added that the Bosnian trial also found lower news knowledge and lower anxiety (PNAS full text, PMC8237683, Results). Status lowered to draft for skeptic re-check."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added the source for the fourth finding, which the indexed abstract truncates"
    - "added the Asimovic 2021 and 2023 deactivation trials as missing counter-evidence (no notes yet)"
---
## Thesis
Leaving Facebook for a month changes how people spend time, what they know and how divided they are. The platform as a whole, not one ranking rule, is the treatment.

## Method
A randomized field experiment in the United States. Some users were assigned to switch off Facebook for a four-week stretch that ended with the 2018 midterm election. Others kept using it. Record opened at Crossref; abstract read at Crossref and OpenAlex. The sample size and any payment to participants are not in the abstract: not verified.

## Key findings
- Deactivation cut online activity and raised offline activity, such as watching television alone and time with family and friends.
- It lowered factual news knowledge and lowered political polarization.
- It raised subjective well-being.
- After the study, the deactivation group used Facebook less and valued it less. The Crossref and OpenAlex copies of the abstract drop part of this item; the full sentence was read on the publisher page (https://www.aeaweb.org/articles?id=10.1257/aer.20190658).
- The abstract gives no effect sizes. Not verified.

## Replication and critique
No retraction on the OpenAlex record. The same lead authors ran a much larger deactivation study in 2020 with the platform's cooperation, [[allcott-2024-deactivation-2020-election]]. There the effects on affective and issue polarization were close to zero. So the polarization result did not repeat in the bigger sample, while the loss of news knowledge partly did. The well-being gain is also disputed: pooled abstinence experiments in [[lemahieu-2025-social-media-abstinence]] and [[ferguson-2025-social-media-experiments]] find no reliable average effect. Participants knew their condition, so self-reports may carry demand effects. Deactivation does not always point the same way: a one-week trial in Bosnia and Herzegovina found that people who deactivated reported lower regard for ethnic out-groups ([[asimovic-2021-facebook-deactivation-bosnia]]), and a preregistered rerun in Cyprus by the same team could not reject a zero effect ([[asimovic-2023-deactivation-replication-cyprus]]). The Bosnian trial also found lower news knowledge and lower anxiety after deactivation, in line with this paper.

## What it changes in the map
It is the best early causal evidence that using a platform adds to polarization, and it is now weakened by its own larger follow-up. It tests the whole platform. It cannot separate the feed algorithm from the network, the content or the time spent.

## Cards that depend on it
Algorithmic amplification; echo chambers and polarization; social media and well-being; deactivation experiments.
