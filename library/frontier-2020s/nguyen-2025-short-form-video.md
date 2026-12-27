---
id: nguyen-2025-short-form-video
type: source-note
title: "Feeds, feelings, and focus: A systematic review and meta-analysis examining the cognitive and mental health correlates of short-form video use"
authors: ["Nguyen, Lan", "Walters, Jared", "Paul, Siddharth", "Monreal Ijurco, Shay", "Rainey, Georgia E.", "Parekh, Nupur", "Blair, Gabriel", "Darrah, Miranda"]
year: 2025
venue: "Psychological Bulletin, 151(9), 1125-1146"
doi_or_url: 10.1037/bul0000498
verified: true
verified_via: https://api.crossref.org/works/10.1037/bul0000498
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: deps line only; the three citing claims equal a fresh grep of the nine folders. Critique section read; no absence line that a held note answers. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the later meta-analysis is no longer called independent; it is described as the work of a different team that likely pools many of the same primary studies, as its held note says; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. Records and abstracts of this paper (10.1037/bul0000498) and of Tang 2026 (10.2196/82503) opened at Crossref and OpenAlex: no shared author, so a different team; the contrast between problematic-use scales and plain time or frequency of use matches the Tang abstract. The overlap sentence is hedged as likely and agrees with the held Tang note; the two lists of primary studies were not compared. Dependents line compared with grep. No shared run of 7 words with either abstract.", verdict: pass}
librarian_twin_r5: {date: 2026-12-27, changed: "deps line lists the citing files; body unchanged"}
---
## Thesis
People who use short-form video more (TikTok, Douyin, Reels, Shorts) score worse on measures of cognition and of mental health. The link with cognition is the stronger of the two.

## Method
A systematic review and meta-analysis of correlational results. The abstract reports 71 studies with 98,299 participants. Effects are pooled as correlations between amount of use and each outcome. The record was opened at Crossref and the abstract was read at OpenAlex (https://api.openalex.org/works/doi:10.1037/bul0000498). The full text was not opened.

## Key findings
All numbers are from the abstract.
- Cognition overall: r = -0.34. Attention: r = -0.38. Inhibitory control: r = -0.41.
- Mental health overall: r = -0.21. Stress: r = -0.34. Anxiety: r = -0.33.
- No association with body image or self-esteem.
- The pattern held in youth and adult samples and across platforms.
- Few studies tested memory or reasoning.

## Replication and critique
No retraction or correction is listed in the records opened. A meta-analysis by a different team, [[tang-2026-short-form-video]], also finds links with depression, anxiety and stress, but shows that they come mostly from "problematic use" scales, while plain time or frequency of use shows weak and unstable links. That matters here: addiction-style scales share wording with distress scales, which can inflate correlations. The two reviews likely pool many of the same primary studies, as the Tang note says, so they are not fully independent of each other. The pooled data are correlations, so they cannot show that video use causes poor attention; people with weak attention control may simply watch more. No formal published rebuttal was found in an OpenAlex search of citing works on 2026-12-13. The paper is already cited in the World Happiness Report 2026: [[haidt-2026-social-media-harm]] lists it in an endnote on harm to cognitive development. That is a citation by one side of the debate, not a test of the result.

## What it changes in the map
It gives the short-video debate a pooled estimate where before there were only single studies. It supports an association claim, graded no higher than contested for any causal reading.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): claims [[short-form-video-shortens-attention]], [[social-media-harms-teen-mental-health]], [[the-8-second-attention-span]].
