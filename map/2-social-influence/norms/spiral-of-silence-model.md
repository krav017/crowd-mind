---
id: spiral-of-silence-model
type: model-card
title: Spiral of silence
branch: 2
grade: contested
sources: [noelle-neumann-1984-spiral-of-silence, matthes-2018-spiral-silence-meta, scheufele-2000-spiral-of-silence-review, hampton-2014-social-media-spiral, glynn-1997-spiral-silence-meta]
related: [pluralistic-ignorance, preference-falsification, normative-conformity, echo-chambers, agenda-setting, pile-ons, threshold-models, homophily]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7, every changed sentence, against the noelle-neumann-1984 note (survey of 217 adults: family and friends predicted speaking out, society at large did not; worded as recorded in the note, not counted) and the hampton-2014 note (1,801 adults; 86%; 42%; 14% and 0.3%). Thin line holds: none of the seven notes on the topic is a panel test of the loop, and matthes-2018 says the same. carryback.py: no candidate at 4 or more. Grade contested, level with claim spiral-of-silence.", verdict: pass}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two body sentences changed (Evidence, national survey bullet); listed in work/fix-theorist-4-handoffs.md as a departure from the triage text. Compared with the Method and Key findings of the hampton-2014-social-media-spiral note (verified true; status draft only because its g-k signature is not yet written): 1,801 adults and 86% unchanged; 42% is the share of Facebook and Twitter users willing to post about the story; for Facebook users who felt their network agreed, the likelihood of joining a discussion there was about double. The departure is right: the triage clause named a place for the posting that the old card sentence did not state. Stated willingness, both figures and the link are kept. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches the ledger claim spiral-of-silence. The book is framed as the historical statement, not as a test."
    - "Abstract of Matthes 2018 re-fetched on OpenAlex: 66 studies, more than 27,000 participants, r = .10 and r = .34 match. No edits."
glossary:
  opinion climate: A person's impression of which views are gaining or losing public support.
  fear of isolation: The expected social cost of voicing a view that others reject.
  obtrusive issue: An issue people meet directly in daily life, not only through media.
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): spiral-of-silence-model, 2 rows (reword)'
  opened:
  - 'Note hampton-2014-social-media-spiral read (Method; Key findings; verified true, note status draft): 42% among users of the two platforms; likelihood about double on Facebook.'
  changes:
  - 'Evidence, national survey bullet: the 42% sentence and the Facebook sentence reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
carryback_p8: {date: 2026-12-26, added: [], thin_lines_changed: 1, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "Best counter-evidence, last bullet: the half of the 1998 survey that supports the theory added from the noelle-neumann-1984 note; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Changed bullet against the noelle-neumann-1984 note and the abstract of the 1998 survey of 217 adults (Moy and colleagues 2001, opened at OpenAlex): both halves of the result now stand. Contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
---
## Claim
People who believe their opinion is losing public support speak out slightly less, and the theory adds that this silence makes the opinion look rarer and feeds on itself; the first step has weak support and the second has no direct test.

## Mechanism
1. People fear social isolation.
2. They scan their surroundings and the media for which opinions are gaining and which are losing.
3. Those who sense that their view is losing become less willing to voice it in public.
4. Those who sense that their view is winning speak more freely.
5. The losing side becomes less visible than its real size. The perceived climate shifts further against it.
6. More holders of the view fall silent. The loop repeats.

## Boundary conditions
- The theory expects the effect on moral, value-laden issues, with mass media shaping the perceived climate.
- The measured link is strongest with family, friends and neighbours on obtrusive issues. The reference group matters more than the national climate.
- Results depend on how willingness to speak is measured and on culture. Studies define the theory in different ways. [[scheufele-2000-spiral-of-silence-review]]
- Most evidence concerns stated willingness to speak, not observed speech.

## Evidence
- Origin: a book built on West German opinion surveys from the Allensbach institute. It states the theory. No figures from the book were verified. Treat it as the historical statement, not as a test. [[noelle-neumann-1984-spiral-of-silence]]
- Meta-analysis: 66 studies with more than 27,000 participants. The correlation between perceived opinion support and political expression was r = .10. The largest effect, r = .34, appeared when people talk with family, friends or neighbours about obtrusive issues. [[matthes-2018-spiral-silence-meta]]
- National survey: 1,801 United States adults on the 2013 Snowden revelations. 86% were willing to discuss the story in person. Among Facebook and Twitter users, 42% said they would post about the story. On Facebook, a user who thought the network shared their view had roughly double the likelihood of taking part in a discussion there. [[hampton-2014-social-media-spiral]]
- An earlier meta-analysis of survey studies exists. Only its record was opened, so it is cited for existence and not for any number. [[glynn-1997-spiral-silence-meta]]

Grade: contested, matching the ledger claim [[spiral-of-silence]]. A narrower claim, that people speak slightly less when they expect disagreement, is closer to what the evidence supports.

## Best counter-evidence
- Size: r = .10 means the perceived climate explains about 1% of the variance in expression. The strong popular version is not supported. [[matthes-2018-spiral-silence-meta]]
- The loop is untested. The meta-analysis covers the silencing step only. No source in the library follows a group over time to show silence shifting the perceived climate (searched 2026-12-26: library and ledger for spiral of silence; seven notes, none a panel test of the loop).
- A conceptual review after 25 years found inconsistent definitions and measures, and argued that these explain much of the variation in results. [[scheufele-2000-spiral-of-silence-review]]
- The strongest effect sits among close ties, not in the anonymous public that the theory describes. The founding note records one 1998 survey of 217 adults, with no note of its own, in which agreement with family and friends predicted speaking out and agreement with society at large did not. The same survey also has a result on the theory's side: fear of isolation did hold people back from voicing what they took to be a minority view. [[noelle-neumann-1984-spiral-of-silence]]

## Rival explanations
- Selection, not influence. People choose discussion partners and networks that agree with them. Those in agreeable settings talk more because the setting was chosen, not because a climate pushed them. See [[homophily]].
- Reverse causation and projection. People who speak a lot come to believe that others agree with them. Confident people both speak more and assume support.
- Independent people responding to the same signal. A real shift in events or arguments moves many people's private views at once. Fewer people defend the old view because fewer hold it. No fear of isolation is needed.
- Conflict avoidance. People skip arguments to keep the peace with specific others, without monitoring public opinion.

## Real example
In 2013 the public was split over the Snowden surveillance revelations. A Pew survey asked 1,801 United States adults where they would discuss the story. Most would talk in person. Fewer than half of social media users would post about it. Of the 14% unwilling to discuss it in person, 0.3% would post about it. The authors state it cannot show causation.

## How to use it
- Research and polling: treat volume of public expression as a biased sample of opinion. Silence is not consent and not agreement. Measure privately before concluding.
- Marketing and community management: a few loud critics or fans can make a view look larger than it is. Check with anonymous surveys and behaviour data.
- Trading: the tone of public commentary can overstate consensus, because holders of the unpopular view post less. Sentiment built from posts inherits that bias. Expect a small distortion, not a hidden majority. See [[sentiment-measures]].
- Ethics: do not manufacture a false climate to silence others. Staged consensus is [[synthetic-consensus]] and is described only for detection.

## How it fails or backfires
- Overestimating it. The average effect is small.
- Committed minorities may keep speaking, or speak louder, when they feel outnumbered. See [[committed-minorities]].
- Online, people move to like-minded spaces instead of going silent. The result can be [[echo-chambers]], not a spiral.

## Diagnostic questions
1. Is silence being measured as observed speech or as stated willingness?
2. Which audience do people fear: close ties, colleagues or the anonymous public?
3. Did private opinion change, or only its expression?
4. Did people choose their audience, so that agreement and talk go together by selection?
5. Is there evidence over time that the perceived climate moved after expression fell?
