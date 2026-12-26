---
id: shorter-attention-wave-half-life
type: claim
claim: "Collective attention waves have a shorter half-life than a decade ago"
grade: hypothesis
supporting: [lorenz-spreen-2019-accelerating-attention]
opposing: [candia-2019-decay-collective-memory]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-26
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one reworded sentence. The old wording is in git history at ebc3b01 and is not repeated here, since it carried the copied run. New: the mean time a hashtag spent in the hourly top 50 fell from 17.5 hours in 2013 to 11.9 hours in 2016. Same two figures, years and direction as the old sentence, and it matches the lorenz-spreen-2019 note, Key findings. No list or grade changed. Lists: 2 slugs exist, both verified true. Grade hypothesis unchanged since 2026-12-13: one direct study, no independent repeat. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: hypothesis, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-26
  agent: skeptic
  triage:
  - 'work/cross-triage-rest.md, item R5: line 16, class reword'
  opened:
  - 'library/bench/lorenz-spreen-2019-accelerating-attention.md, Method and Key findings read as they stood on 2026-12-26 (verified: true): 17.5 hours in 2013, 11.9 hours in 2016, hourly top 50.'
  changes:
  - 'Why this grade, Twitter sentence: an 8-token run shared with the source full text reworded from the note. Both figures, both years and the unit are unchanged.'
  grade_effect: 'none; hypothesis stands. No changelog row.'
  status_change: 'verified to draft; reviewer_agent cleared; needs the librarian countersign.'
---
## Why this grade
One study tests this directly. [[lorenz-spreen-2019-accelerating-attention]] measured how fast topics rise and fall in seven data sets. On Twitter, the mean time a hashtag spent in the hourly top 50 fell from 17.5 hours in 2013 to 11.9 hours in 2016. Books, film ticket sales, Google Trends and Reddit showed the same direction. The authors explain it by more content competing for fixed attention.

That is real evidence, but it has four limits.

- It is one team and one paper. The skeptic searched OpenAlex for a replication or a post-2018 rerun and found none.
- The Twitter series ends in 2016 and the others by 2018. The claim says "than a decade ago". Measured from today, that compares 2016 with 2026. No source covers that span.
- The article itself says the trend is much weaker in knowledge systems: paper citations and Wikipedia.
- Top-50 turnover also depends on platform growth and on how trending lists are built.

[[wu-2007-novelty-collective-attention]] gives a 2007 baseline for the shape of decay on one news site. It is one moment in time, so it cannot show a trend. It is not counted as support. [[candia-2019-decay-collective-memory]] limits the claim. Decay follows a stable form, and the time scale depends on the object: about 5.6 years for music, 20 to 30 years for biographies. A claim of acceleration must compare like with like.

Would `contested` fit better? A narrower claim, "attention to popular online topics turned over faster in 2016 than in 2013", would be `contested`: a single well-known study without independent confirmation. The claim as stated reaches into years with no data. So `hypothesis` stands. No direct opposing study was found.

## What would change the grade
Proposed test. Apply the Lorenz-Spreen measures (time in the top 50, slope of rise and fall, peak half-width) to data from 2019 to 2026. Use at least two platforms with stable public counts, such as Wikipedia page views and Google Trends, and one short-video or social platform. Hold the list size and sampling rule fixed across years.

- Supports the claim: mean time in the top group and peak half-width fall across years on at least two platforms, after adjusting for volume growth.
- Refutes the claim: the measures are flat or rising after 2018.
- An independent team that reproduces the 2013 to 2016 result on its own data would move the grade to `contested`. That plus a post-2018 confirmation by a second team would be needed for `solid`.
