---
id: braghieri-2022-social-media-mental-health
type: source-note
title: "Social Media and Mental Health"
authors: ["Braghieri, Luca", "Levy, Ro'ee", "Makarin, Alexey"]
year: 2022
venue: "American Economic Review, 112(11), 3660-3693"
doi_or_url: 10.1257/aer.20211218
verified: true
verified_via: https://api.crossref.org/works/10.1257/aer.20211218
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. OpenAlex author lists: Braghieri, Levy and Makarin here; Allcott, Braghieri, Eichmeyer and Gentzkow on the deactivation trial; one shared author, other data and design, as the text says. No link set: accepted, no grade depends on it. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "(old wording removed 2026-12-20; see git history)"
      after: "- Student mental health was negatively affected when Facebook was rolled out"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; no run of 7 or more tokens in the body is shared with it."
librarian_twin_r5: {date: 2026-12-27, changed: "the overlap with allcott-2020 stated exactly: one shared author, other data, so no link; deps line lists the citing files"}
---
## Thesis
When Facebook arrived at a US college, student mental health there got worse. The likely channel is unfavourable social comparison.

## Method
A natural experiment. Facebook opened to US colleges one after another in its early years. The authors pair that staggered rollout with survey data on student mental health from the same period and use a generalized difference-in-differences design: colleges that already had Facebook are compared with those that did not yet. Record and abstract read at Crossref and OpenAlex. Sample size and effect sizes are not in the abstract: not verified.

## Key findings
- Student mental health was negatively affected when Facebook was rolled out at a college.
- More students reported that poor mental health had impaired their academic performance.
- Additional evidence points to unfavourable social comparisons as the mechanism.

## Replication and critique
No retraction on the OpenAlex record. Limits follow from the design. The subjects are college students in Facebook's first years, not younger adolescents, and the product then differed from today's feeds. Difference-in-differences rests on the assumption that colleges would have followed parallel trends without Facebook; the rollout was not a randomized trial. [[haidt-2024-anxious-generation]] and [[haidt-2026-social-media-harm]] argue for harm on a broader evidence base. Randomized abstinence studies give a weaker picture: [[lemahieu-2025-social-media-abstinence]] and [[ferguson-2025-social-media-experiments]]. A deactivation experiment did find a well-being gain: [[allcott-2020-welfare-effects-social-media]]. Braghieri is an author of both papers and no other author is shared (author lists opened at OpenAlex, 2026-12-27). The data and designs differ, so the notes are not linked in the frontmatter, but the two are not fully separate voices.

## What it changes in the map
It is the strongest quasi-experimental supporting source, and it tests arrival of a platform in a whole community, which individual abstinence studies cannot. It supports harm among young adults; extension to teenagers is an inference.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): claims [[social-media-harms-teen-mental-health]]; frontier files [[hypothesis-network-level-feed-effects]].
