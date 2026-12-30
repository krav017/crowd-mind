---
id: brady-2017-moral-contagion
type: source-note
title: "Emotion shapes the diffusion of moralized content in social networks"
authors: ["Brady, William J.", "Wills, Julian A.", "Jost, John T.", "Tucker, Joshua A.", "Van Bavel, Jay J."]
year: 2017
venue: "Proceedings of the National Academy of Sciences"
doi_or_url: 10.1073/pnas.1618923114
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.1618923114
verified_on: 2026-12-13
unverified_reason:
access: open
tier: G
evidence_type: primary-study
independence_group: brady-van-bavel-moral-contagion
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 Appendix A'
  opened:
  - 'No page: link-only change; each DOI in the sentence was matched to the doi_or_url field of the linked note.'
  changed:
  - 'Appendix A (absence-triage-T1): study named by DOI now linked to its note; no fact changed.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; link-only change: each DOI in the old sentence equals the doi_or_url of the note now linked; every number in the sentence is the same before and after; wording_check offline: 0 prose hits, 0 quote-rule hits. Linked: burton-2021-reconsidering-moral-contagion, brady-2025-moral-contagion-replication; N = 849,266, 1.17, 27 studies, 5 labs, N = 4,821,006, 1.13 (1.06 to 1.20) all unchanged.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: candia-2026-moral-saturation (ceiling) and batson-2007-anger-at-unfairness added; What it changes: the pooled estimate attributed to the original lab, the ceiling stated, and both elite studies reported"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "the added bullets against the candia-2026 and batson-2007 notes; both elite abstracts (10.1037/xge0000532, 10.1037/xge0001247) re-opened at OpenAlex and match. Fixed in place: the flat line that more such words add no shares is now a possible ceiling from one correlational study of density, not of word counts", verdict: minor}
---
## Thesis
Political messages that use moral-emotional words get shared more. The authors call this moral contagion. The boost works mostly inside an ideological camp and weakly across camps.

## Method
Observational study of Twitter messages on three polarizing issues. The abstract reports n = 563,312 messages. Words were counted with dictionaries of moral, emotional and moral-emotional terms. Retweet counts were modelled against word counts, and retweet networks were split into liberal and conservative clusters. Record and abstract opened via OpenAlex; Crossref confirms PNAS volume 114, issue 28, pages 7313-7318.

## Key findings
- Each extra moral-emotional word was associated with about 20% more diffusion.
- The boost was stronger within liberal and within conservative networks than between them.
- The design is correlational. It shows association with sharing, not a causal effect of wording.

## Replication and critique
No retraction or correction (Crossref `updated-by` is empty). The finding has one strong critique and one large replication.
- Critique: [[burton-2021-reconsidering-moral-contagion]]. Using out-of-sample prediction, model comparison and specification curves, the authors report that the moral contagion model did no better than an implausible nonsense model, which they call XYZ contagion.
- Replication: [[brady-2025-moral-contagion-replication]], by Brady, Rathje, Globig and Van Bavel. A preregistered direct replication with N = 849,266 gave an incidence rate ratio of 1.17. A meta-analysis of 27 studies from 5 labs, N = 4,821,006, gave 1.13 with a 95% interval of 1.06 to 1.20. So the pooled effect is positive but smaller than the original 1.20. The same paper reports that moral contagion beats the XYZ model. This replication comes from the original lab, so it is not an independent confirmation, and its verdict on the XYZ model directly contradicts Burton and colleagues. Treat that dispute as open.
- Ceiling: [[candia-2026-moral-saturation]], 1,621,147 observations from Twitter, Reddit and 8chan, by four authors who did not write this paper. Engagement rose with the overall moral relevance of a post and fell as moral content was packed more densely into its words, with a peak at a density of 0.30. It is one new correlational study.
- What the words express: [[batson-2007-anger-at-unfairness]] found in two experiments that anger followed harm to oneself or to someone cared for, not unfairness as such. Moral-emotional words may therefore signal loyalty to a side more than concern for a rule. That study did not look at messages online.
- Moderators: Wang and Inbar, 2022 (doi 10.1037/xge0001247, abstract opened via OpenAlex) find the boost for political elites holds for negative moral language only, and is stronger for liberal than for conservative elites. Brady and colleagues, 2019 (doi 10.1037/xge0000532) extend the effect to 286,255 messages by US federal politicians and report the opposite asymmetry: conservative elites gained more. The two elite studies disagree on which side benefits.

## What it changes in the map
Moral-emotional wording is a real but modest correlate of sharing, around 13% per word in the original lab's own pooled estimate. There may be a ceiling. In the one held study that tested density, by other authors and also correlational, engagement was lower when moral content was packed too closely ([[candia-2026-moral-saturation]]). The boost is mostly in-group. For political elites, one study found it for negative moral language only (Wang and Inbar 2022) and another for moral-emotional language in general (Brady and colleagues 2019). All of this evidence is observational. Do not present it as a proven causal lever.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[virality-drivers]]`; claims: `[[identity-first-sorting-by-feeds]]`, `[[moral-outgroup-content-spreads-further]]`, `[[outrage-is-socially-reinforced-online]]`; methods: `[[computational-social-science]]`; other notes: `[[batson-2007-anger-at-unfairness]]`, `[[brady-2021-social-learning-outrage]]`, `[[brady-2023-algorithm-mediated-social-learning]]`, `[[brady-2025-moral-contagion-replication]]`, `[[brady-2026-redesigning-algorithms-norms]]`, `[[burton-2021-reconsidering-moral-contagion]]`, `[[candia-2026-moral-saturation]]`, `[[marwick-2021-networked-harassment]]`, `[[prollochs-2021-emotions-rumors]]`, `[[rathje-2021-outgroup-animosity]]`, `[[rebasso-2026-moral-content-selection]]`, `[[sawaoka-2018-paradox-viral-outrage]]`.

Moral contagion. Outrage and virality. In-group bounded diffusion. Emotional contagion online. Message design for sharing, and how it backfires across camps. See also [[vosoughi-2018-true-false-news]].
