---
id: spiral-of-silence
type: claim
claim: People who think they hold a minority view fall silent, which makes the view look rarer
grade: contested
supporting: [noelle-neumann-1984-spiral-of-silence, matthes-2018-spiral-silence-meta, hampton-2014-social-media-spiral]
opposing: [matthes-2018-spiral-silence-meta, scheufele-2000-spiral-of-silence-review]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
carryback_p8: {date: 2026-12-27, added: [scheufele-2000-spiral-of-silence-review], thin_lines_changed: 1, note: "Moy, Domke and Stamm 2001 worded as recorded in the noelle-neumann-1984 note, not counted", r5_twins: {date: 2026-12-27, added: [], changed: "both halves of the 2001 abstract given (re-read today at OpenAlex, not retracted): fear of isolation held people back, and agreement with close ties, not society, predicted speaking out; still not counted; units 3 for, 2 against, 4 in all"}}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All five notes opened with their critique sections; abstracts of Matthes, Scheufele and Moy, and of Moy, Domke and Stamm 2001, re-opened at OpenAlex and they match. Units by hand: 3 for (Noelle-Neumann; Matthes; Hampton), 2 against (Matthes; Scheufele). Contested stands. Carryback at 3: no candidate. Absence lines tried by grep of library/ for spiral, silence and self-censor: no panel or test of the return loop. Card spiral-of-silence-model agrees. wording_check --offline --cross: 0 prose hits.", verdict: pass, r5_twins_sign: {date: 2026-12-27, checked: "Abstract of Moy, Domke and Stamm 2001 re-opened at OpenAlex (200, not retracted): 217 adults, October 1998, fear of isolation held people back, agreement with family and friends and not with society predicted speaking out. Both halves match the claim and the noelle-neumann-1984 note. Units 3 for, 2 against, 1 on both sides, 4 in all. wording_check offline cross on the whole file and a 7-word run test on the pages opened: 0 prose hits in the new text.", verdict: pass}}
---
## Why this grade

The claim has two steps. Step one: people who sense little support speak less. Step two: their silence makes the view look rarer, and the loop feeds itself. Step one has weak support. Step two has no direct test in the library.

The theory comes from [[noelle-neumann-1984-spiral-of-silence]]. That note records the theory's claims, not tested results.

The best evidence is [[matthes-2018-spiral-silence-meta]]. It pooled 66 studies with more than 27,000 participants. The correlation between perceived opinion support and political expression was r = .10. That is positive and reliable, and it is small: about 1% of variance. The link was not weaker online. The largest effect, r = .34, appeared when people talked with family, friends or neighbours about obtrusive issues. So the effect is strongest among close ties, not in the anonymous public the theory describes. This is why the same source sits on both sides. A 1998 survey of 217 adults on affirmative action cuts both ways (Moy, Domke and Stamm 2001, doi 10.1177/107769900107800102; abstract only, recorded in the [[noelle-neumann-1984-spiral-of-silence]] note, no note of its own). Fear of isolation did hold people back from voicing what they saw as a minority view, as the theory says. But what went with speaking out was agreement with family and friends, not with society at large.

[[hampton-2014-social-media-spiral]] fits step one. In a survey of 1,801 United States adults, 86% would discuss the Snowden story in person and 42% of Facebook and Twitter users would post about it. People who felt their audience agreed were more willing to speak. It is one issue, one country, one time point, and the authors say it cannot show causation.

Four limits keep the grade at contested. Studies do not share one definition or one measure, and cross-national tests leave out what differs between cultures; a conceptual review after 25 years of research, [[scheufele-2000-spiral-of-silence-review]], suspects that this explains much of the spread in results. Most studies are correlational. Many measure stated willingness to speak, not observed speech. Nothing in the library follows a group over time to show that silence shifts the perceived climate.

[[glynn-1997-spiral-silence-meta]] is an earlier meta-analysis. Only its record could be opened, so it is not counted on either side.

## What would change the grade

Up to solid:
- A verified panel or experimental study that measures actual expression, then shows the perceived opinion climate moving in response over at least two later waves.
- A second meta-analysis or large preregistered study, from a different team, that confirms step one with behavioural measures.

Down to dead:
- Large preregistered experiments that manipulate perceived support and find no change in observed expression.
- Or panel data showing that perceived climate does not track changes in who speaks.

A narrower claim, "people speak slightly less when they expect disagreement, most of all among close ties", is closer to what the evidence supports.
