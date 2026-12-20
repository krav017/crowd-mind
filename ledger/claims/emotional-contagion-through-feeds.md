---
id: emotional-contagion-through-feeds
type: claim
claim: "Emotions spread from person to person through social media feeds"
grade: contested
supporting: [kramer-2014-facebook-emotional-contagion, coviello-2014-detecting-emotional-contagion, ferrara-2015-measuring-emotional-contagion, rosenbusch-2019-emotion-transfer-youtube]
opposing: [panger-2015-reassessing-facebook-experiment, goldenberg-2020-digital-emotion-contagion, kross-2019-counting-emotion-words]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-20
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0185 to X0188, X0166, X0169 (L-B downstream, Kross)'
  opened:
  - 'library/bench/kross-2019-counting-emotion-words.md, read in full (verified: true; status draft for a wording fix).'
  - 'https://api.openalex.org/works/doi:10.1037/emo0000416 (200): abstract rebuilt; 4 experience-sampling studies, feelings neither predict nor are predicted by emotion-word use, judges'' ratings predict feelings; is_retracted false.'
  changes:
  - 'Against, or limiting: the direct test of the word-count measure added after the sentence that states the limit.'
  lists: 'kross-2019-counting-emotion-words added to opposing: it tests the measure that all four supporting studies rely on.'
  grade_effect: none; contested stands. The down test asks for an experiment on feeds with wording change and no mood change; this is a test of the measure, not of a feed.
  twins: 'python3 tools/twins.py --slug kross-2019-counting-emotion-words: copies in map/3-emotion-identity/emotional-contagion/digital-emotion-contagion.md, cases/digital/facebook-emotional-contagion-2014.md and methods/computational-social-science.md agree. The same limit sentence in ledger/claims/parasocial-crowds-synchronize-like-physical-ones.md is fixed in this pass.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
---
## Why this grade
The evidence shows that emotional words spread through feeds. It does not show that feelings do.

For: [[kramer-2014-facebook-emotional-contagion]] is the only randomized test. Cutting positive posts from a feed led users to post fewer positive and more negative words, and the reverse. [[coviello-2014-detecting-emotional-contagion]] used rain as an outside shock: it changed the posts of users and of their friends in dry cities, about one to two further people per person directly affected. These two share an author and Facebook's internal data, so they are one group. Two other teams add observational support on other platforms: [[ferrara-2015-measuring-emotional-contagion]] on Twitter and [[rosenbusch-2019-emotion-transfer-youtube]] on YouTube. Rosenbusch also found that part of the similarity is sorting, not transfer.

So three independent groups agree on direction. The grade still cannot be `solid`. None of the four is a replication, a meta-analysis or a large preregistered study. No direct replication of the Kramer experiment was found in OpenAlex searches. The journal's notice, [[verma-2014-expression-of-concern-kramer]], concerns consent only and leaves the data standing, but the consent problem makes a public rerun unlikely.

Against, or limiting: every study measures words in posts, not felt emotion. A person may match the tone of a feed without feeling it. [[kross-2019-counting-emotion-words]] is the one direct test of that measure in the library. In 4 experience-sampling studies of young adults, how people said they felt did not predict the emotion words in their Facebook posts, and the words did not predict the feelings. Judges' ratings of the same posts did predict feelings (note, Key findings; abstract only). So a change in word counts is weak evidence of a change in feeling. [[panger-2015-reassessing-facebook-experiment]] argues the experiment's design cannot support claims about users' well-being. [[goldenberg-2020-digital-emotion-contagion]] treats the measurement of felt emotion online as unsettled and names shared events and homophily as rivals. The observational studies cannot fully exclude those rivals.

[[hatfield-1994-emotional-contagion]] is face-to-face theory. It is background, not evidence about feeds, and is not counted. No effect size for the Kramer experiment was read on an opened page, so none is given here.

## What would change the grade
- Up to `solid` for the narrow claim ("exposure to emotional posts shifts the emotional tone of a user's own posts"): a preregistered replication of the feed manipulation with informed consent, for example by reranking feeds through a browser tool without platform cooperation, or a meta-analysis of experiments that manipulate exposure.
- Up for the claim as stated: the same kind of experiment with a direct measure of felt emotion, such as experience sampling several times a day, showing that mood and not only wording follows the feed.
- Down: a well-powered preregistered experiment that finds a change in wording with no change in reported mood would split the claim, with the felt-emotion half moving toward `dead`. A failed replication of the wording effect would move the whole claim down.
- Evidence that the Twitter and YouTube results vanish once shared events and homophily are controlled would remove the independent support and leave a single-lab finding.
