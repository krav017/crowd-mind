---
id: amsalem-2020-framing-meta-analysis
type: source-note
title: "Real, but Limited: A Meta-Analytic Assessment of Framing Effects in the Political Domain"
authors: ["Amsalem, Eran", "Zoizner, Alon"]
year: 2020
venue: "British Journal of Political Science, 52(1), 221-237 (online 2020, issue dated 2022)"
doi_or_url: 10.1017/s0007123420000253
verified: true
verified_via: https://api.openalex.org/works/doi:10.1017/s0007123420000253
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  trigger: "Replication and critique said the pool is mostly survey experiments with outcomes measured minutes after exposure. Only the abstract was read, and it says nothing on timing or on the kind of experiment."
  opened:
    - "OpenAlex record, https://api.openalex.org/works/doi:10.1017/s0007123420000253 (HTTP 200): abstract; volume 52, issue 1, pages 221-237; is_retracted false; closed access, no repository copy listed."
    - "Crossref record, https://api.crossref.org/works/10.1017/s0007123420000253 (HTTP 200): same abstract; online 27 August 2020; print January 2022; no update field."
  not_opened: "The full text. OpenAlex lists no open copy, and the publisher page was not requested."
  found: "The abstract speaks of 138 experiments and of more realistic studies with frame competition. It does not say whether the experiments were surveys, where they were run or when outcomes were measured."
  change: "Replication and critique, third bullet: the sentence is withdrawn and replaced by an absence statement with its searched list. No other line changed."
  status_change: "verified to draft; reviewer_agent cleared for a skeptic re-check."
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record and abstract re-fetched on OpenAlex and Crossref by the skeptic. Title, authors, year, venue, volume, issue and pages match. Not retracted. No Crossref update notice. Crossref issued date 2020-08-27; volume 52, issue 1, pages 221-237."
    - "138 experiments matches the abstract. Medium, negligible and small are the abstract's own size labels; no numeric effect size is given there and none is in the note."
    - "evidence_type meta-analysis is honest. OpenAlex searched for a published critique: none found. The publication-bias caveat stays open."
review_2026_12_19h:
  date: 2026-12-19
  auditor: skeptic
  verdict: pass
  result: "Signed. The one changed bullet holds. No body line was edited in this check."
  opened:
    - "OpenAlex record, https://api.openalex.org/works/doi:10.1017/s0007123420000253 (HTTP 200): abstract; volume 52, issue 1, pages 221-237; is_retracted false; closed access with no open copy listed."
    - "Crossref record, https://api.crossref.org/works/10.1017/s0007123420000253 (HTTP 200): the same abstract; online 2020-08-27; print 2022-01; no update or relation field."
  not_opened: "The full text."
  checked_and_held:
    - "Replication and critique, third bullet: the abstract names no kind of experiment, no place and no time of measurement. Searched again in both copies for survey, laboratory, lab, online, field, minute, immediate, delay, later, follow-up, durab and persist, and also for short, long, time, week and day: no occurrence. The only design words are 138 experiments and more realistic studies with frame competition."
    - "The searched list covers both opened copies of the abstract, which are the only pages the note says were read. The absence claim is no wider than the search."
    - "Thesis, Method and Key findings against the abstract: three decades, 138 experiments, medium effects on attitudes and emotions, negligible on behaviour, small under frame competition, elite influence constrained. Match. No numeric effect size is in the abstract or in the note."
    - "Dates: online 27 August 2020 and print January 2022 match Crossref."
    - "Copying: no run of 7 words in the body is shared with the abstract."
  not_fixed_reported:
    - "Cards that depend on it names Propaganda and Limits of mass persuasion. map/ searched for the slug: two cards carry it, framing-effects and collective-action-framing. For the librarian."
    - "What it changes in the map says the competition limit was 'first shown' by the Chong and Druckman paper. No opened page states that priority. For the librarian."
---
## Thesis
Political framing works, within limits. Frames move what citizens say they think and feel. They barely move what citizens do, and they lose force when a rival frame is present.

## Method
A systematic meta-analysis of framing experiments in the political domain, covering about three decades of research. The combined analysis pools 138 experiments. The authors compare effects by outcome type and by design, including designs where opposing frames compete. Only the abstract was read. Numeric effect sizes were not on the opened page: not verified.

## Key findings
- Across contexts, framing has medium-sized effects on political attitudes and emotions.
- Effects on behaviour are negligible.
- Effects are small in the more realistic studies that use competing frames.
- The authors conclude that elites can influence citizens through framing, but their power to do so is constrained.

## Replication and critique
- OpenAlex marks the record as not retracted. Crossref gives online publication on 27 August 2020 and the print issue as January 2022.
- I found no published critique of this meta-analysis.
- The abstract does not say what kind of experiments were pooled, where they were run or how long after exposure outcomes were measured, so this note records nothing on how long framing effects last (searched: the abstract at OpenAlex and at Crossref, 2026-12-19, for survey, laboratory, lab, online, field, minute, immediate, delay, later, follow-up, durab and persist; no hit). An earlier version of this line said the pool is mostly survey experiments with outcomes measured minutes after exposure. No opened page says that, and the sentence is withdrawn.
- Meta-analytic averages can be inflated by publication bias. Whether and how the authors corrected for it was not on the opened page.
- The result agrees with field evidence on persuasion: [[kalla-2018-minimal-persuasive-effects]] and [[coppock-2020-political-advertising]].

## What it changes in the map
It sets the size of the framing effect for the card: real for stated attitudes, near zero for behaviour, small under competition. It confirms at scale the limit first shown by [[chong-2007-framing-competitive-democracies]].

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[bernays-engineering-consent]]`, `[[collective-action-framing]]`, `[[demagoguery]]`, `[[epistemic-vigilance]]`, `[[framing-effects]]`, `[[lippmann-pseudo-environment]]`; claims: `[[mass-persuasion-is-easy]]`; cases: `[[kony-2012]]`; synthesis: `[[unified-model]]`; other notes: `[[benford-1997-insiders-critique]]`, `[[benford-2000-framing-processes]]`, `[[chong-2007-framing-competitive-democracies]]`, `[[snow-1986-frame-alignment]]`, `[[tversky-1981-framing-decisions]]`.

Framing. Propaganda, as a bound on what message design can do. Limits of mass persuasion.
