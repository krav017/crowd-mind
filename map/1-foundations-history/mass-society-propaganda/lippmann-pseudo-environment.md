---
id: lippmann-pseudo-environment
type: model-card
title: "Lippmann: pseudo-environment and stereotypes"
branch: 1
grade: contested
sources: [lippmann-1922-public-opinion, mccombs-1972-agenda-setting, luo-2018-agenda-setting-meta, jussim-2015-stereotype-accuracy, bursztyn-2022-misperceptions-about-others, sparkman-2022-false-social-reality, kalla-2018-minimal-persuasive-effects, borch-2012-politics-of-crowds, king-2017-news-media-public-expression, barbera-2019-who-leads-who-follows, coppock-2020-political-advertising, andre-2024-climate-action-support, guess-2023-feed-algorithms, gauthier-2026-x-feed-algorithm, dellavigna-2007-fox-news, amsalem-2020-framing-meta-analysis]
related: [bernays-engineering-consent, ellul-total-propaganda, agenda-setting, framing-effects, pluralistic-ignorance, echo-chambers, propaganda, epistemic-vigilance, heuristics-and-biases, narrative-economics, attention-economy, what-died-and-why]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: the two added sentences against the king-2017 note (2.3 points toward the articles' side, not sized for that outcome, read by the authors as a change in the mix of voices) and the OpenAlex abstract for the rest of the bullet: match. The no-replication line holds in the note. Three grade labels equal the linked grades; sources verified and cited; carryback.py at score 5 read. wording_check --cross: 0 prose hits.", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. Compared with the notes: guess-2023, gauthier-2026 (0.11, 0.08 and 0.12), dellavigna-2007 (0.4 to 0.7 points), amsalem-2020, coppock-2020 with its recorded Canadian repeat, andre-2024, the Neuman 2014 and Geiger 2025 items recorded in cited notes. The absence line on obtrusive issues was tried by grep over library/ and holds. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
glossary:
  pseudo-environment: "Lippmann's term for the simplified picture of the world that stands between a person and events they cannot see."
  stereotype (Lippmann): "A ready-made picture of a group or situation that saves effort and protects the holder's position."
  issue salience: "How important the public rates an issue, as distinct from which side people take on it."
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; all are verified: true and passed review. Re-fetched the abstracts of Luo 2018 and McCombs 1972 (OpenAlex) and Jussim 2015: 67 studies, 0.487 and 0.51 match. Bursztyn (434 perceptions, over one million observations), Sparkman (6,119; 66 to 80%; 37 to 43%) and Kalla (40 plus 9, average zero) match their verified notes."
    - "Grade contested stands. Salience alone has a meta-analysis plus an independent first study, but the pooled studies are mostly correlational, a 2014 study (Neuman, abstract opened) finds two-way attention, the card also covers stereotypes and opinion control, and the agenda-setting card is contested. No ledger claim is out-graded."
    - "Lippmann is framed as history with no data. Counter-evidence (stereotype accuracy, minimal persuasion) is fair. Four rivals, ten sections, six usable diagnostic questions. No close wording, no trade instructions."
  fixes:
    - "Evidence: \"the first test\" was not traceable; now \"an early and much-cited test\"."
    - "Evidence: \"most studies are cross-sectional\" is not in the Luo abstract; marked as the note's reading."
carryback_p8: {date: 2026-12-26, added: [king-2017-news-media-public-expression, barbera-2019-who-leads-who-follows, coppock-2020-political-advertising, andre-2024-climate-action-support], thin_lines_changed: 0, r2_sign: {date: 2026-12-27, added: [guess-2023-feed-algorithms, gauthier-2026-x-feed-algorithm, dellavigna-2007-fox-news, amsalem-2020-framing-meta-analysis], thin_lines_changed: 1, changed: "two feed experiments replace the not-established line, with the limit that they varied ranking; held studies in which views or votes moved added beside the nulls; recorded two-way attention, Canadian and 11-country studies added; grade untouched"}, late_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "king-2017 line: the shift of about 2.3 points in the opinions voiced added, with its limits; grade untouched"}}
---
## Claim
Lippmann argued in 1922 that people act on pictures of a world they mostly cannot see, so whoever supplies the pictures steers attention; the salience part has measured support, the "distorting stereotype" part is disputed, and the step from pictures to controlled opinion is not supported.

## Mechanism
The steps are Lippmann's argument in [[lippmann-1922-public-opinion]]. He reported no data.

1. Most public events happen out of sight. Citizens learn of them only through reports.
2. Reports are selected and compressed. News signals that an event happened. It is not the full truth about it.
3. People fit each report into stereotypes: ready-made pictures that save effort and defend their position.
4. The result is a pseudo-environment, a picture in the head that stands in for the world.
5. People act on the picture. The consequences land in the real world.
6. Whoever selects the reports and the symbols can therefore shape what a public attends to.

The modern, testable version of step 6 is agenda setting: coverage moves which issues people call important. It is a weaker claim than persuasion.

## Boundary conditions
- Strongest for remote matters people cannot check: foreign affairs, national statistics, what strangers think.
- Weak for matters people meet directly, such as prices or their own street. Both lines follow from the argument. No held note compares media influence on near and distant matters (searched 2026-12-27: library for obtrusive issues and direct experience; the one pool that varied how close an issue is, on the spiral of silence, measured speaking up).
- Holds best for attention. It is a poor guide to which side people take, though small shifts in views and votes are on record (see Best counter-evidence).
- The pooled agenda-setting evidence ends in 2015. Two field experiments on feeds bear on what came after. On Facebook and Instagram in 2020, 3 months on a time-ordered feed changed what users saw and not their measured attitudes ([[guess-2023-feed-algorithms]]; two errata unread). On X, about 7 weeks on the ranked feed moved users' policy priorities 0.11 standard deviations toward the conservative agenda, and the reverse switch had no comparable effect ([[gauthier-2026-x-feed-algorithm]]). Both varied ranking, not the volume of coverage, so they bear on feeds without testing agenda setting directly.

## Evidence
- [[mccombs-1972-agenda-setting]]: an early and much-cited test. It compared what news outlets stressed in an election campaign with what voters ranked as important. The design is a correlation at one point in time. Sample size and correlations: not verified.
- [[luo-2018-agenda-setting-meta]]: meta-analysis of 67 studies from 1972 to 2015. Grand mean effect 0.487. Studies that correlated across content categories averaged 0.51. Correlations over a few issue categories can overstate the effect on any one person, and cross-sectional designs cannot show direction. These two limits are the source note's reading; the abstract does not state them.
- Two held studies bear on direction. [[king-2017-news-media-public-expression]]: a randomized field experiment with 48 mostly small news outlets that published on assigned subjects on randomly assigned dates. Twitter discussion of the broad policy area rose by about 62.7% of one day's volume over the week. The mix of opinions voiced there shifted too, by about 2.3 percentage points toward the side the articles took. The study was not sized for that result, and its authors do not read it as people changing their minds. One experiment, no replication, and the outcome is posting, not survey salience. [[barbera-2019-who-leads-who-follows]]: an observational time-series study of one United States Congress. Legislators were more likely to follow public discussion of issues than to lead it, with media coverage controlled. The luo-2018 note records a 2014 study of 29 political issues, with no note of its own, in which attention also ran both ways between traditional and social media. So coverage can cause attention, and attention also runs upward from the public.
- [[bursztyn-2022-misperceptions-about-others]]: review pooling 434 elicited perceptions and more than one million observations. Pictures of what other people think are often wrong, lean to one side, and are worst for out-groups. This supports step 4 for one class of facts.
- [[borch-2012-politics-of-crowds]]: history of crowd and mass theory. Context, not a test.

Two different first authors and one meta-analysis would meet the formal rule for `solid` on salience alone. The card covers more than salience, and most of the pooled studies cannot show direction. The grade stays `contested`. No ledger claim covers agenda setting or stereotype accuracy.

## Best counter-evidence
- [[jussim-2015-stereotype-accuracy]]: a narrative review arguing that beliefs about groups often match measured group differences, and that this is among the most replicable results in social psychology. If so, stereotypes are often compressed information, not distortion. The review gives no pooled effect in its abstract, and the claim is itself disputed: the note records a 2017 commentary, read as an abstract only, which separates generic from statistical beliefs about groups and leaves the rationality question open.
- [[kalla-2018-minimal-persuasive-effects]]: 40 earlier field experiments plus 9 new ones found an average effect of campaign contact on candidate choice of about zero in United States general elections. Supplying pictures does not hand over opinions. A different team found the same for advertising: 59 randomized experiments with 49 real advertisements on about 34,000 people, small effects throughout ([[coppock-2020-political-advertising]]). That note records a 2026 Canadian repeat, with no note of its own, that also found very small effects. The ledger grades [[mass-persuasion-is-easy]] `dead`.
- Some held studies did see views or votes move, by small amounts. The X switch above also moved views on two current events, by 0.08 and 0.12 standard deviations, while affective polarization did not move ([[gauthier-2026-x-feed-algorithm]]). Towns that gained Fox News between 1996 and 2000 shifted 0.4 to 0.7 percentage points toward its party ([[dellavigna-2007-fox-news]], observational; its note records a second team with another design that points the same way). A meta-analysis puts framing effects on political attitudes at medium size, but small when frames compete and negligible for behaviour ([[amsalem-2020-framing-meta-analysis]]). So a supplied picture can shift opinion a little; none of this is control of opinion.
- People are not sealed inside one picture. The ledger grades [[echo-chambers-enclose-most-users]] `contested`, leaning dead.

## Rival explanations
- Independent people responding to the same signal. A war or a price shock makes editors and citizens rank the same issue high without one leading the other.
- Reverse causation. Media follow audience interest. Cross-sectional designs cannot rule this out.
- Selection, not influence. People choose outlets that match what they already care about.
- Accurate compression. A stereotype may match the group average and lose only detail.

## Real example
Climate policy support in the United States. [[sparkman-2022-false-social-reality]] surveyed 6,119 adults. True support for major climate policies was 66 to 80%. The average guess of that support was 37 to 43%. Underestimates appeared in every state and demographic group assessed. No one in the sample could see the whole country. Each person answered from a picture, and the pictures were wrong in the same direction. A different team found the same direction of error in a survey across 125 countries ([[andre-2024-climate-action-support]]). Part of such a gap may be a response artefact, since percentage guesses drift toward 50%.

## How to use it
- Trading: prices react to the picture traders hold, which lags and simplifies the facts. Ask what the consensus picture is, who supplies it, and which checkable fact would break it. See [[narrative-economics]]. Mechanism only.
- Marketing: coverage and visibility buy attention, not agreement. Measure salience and preference separately. See [[agenda-setting]].
- Sales: find the buyer's existing picture of the category before presenting. A true, checkable fact that corrects a wrong picture of what peers do can move belief. It need not move conduct: the sparkman-2022 and andre-2024 notes record a 2025 test in 11 countries, with no note of its own, where telling people the true consensus was largely ineffective for climate action. The ledger grades [[pluralistic-ignorance-is-common-and-correctable]] `contested`, because behaviour often moves little and briefly.

## How it fails or backfires
- Treating the audience as passive. People check messages against what they know. See [[epistemic-vigilance]].
- Assuming every stereotype is false, then "correcting" a belief that was roughly right.
- Reading a salience correlation as proof that media caused the opinion.
- Lippmann's remedy, expert bodies supplying facts, assumes experts hold no pseudo-environment of their own.

## Diagnostic questions
1. Can the people involved observe this matter directly, or only through reports?
2. Who selects the reports, and what is left out?
3. Did attention move, or did positions move? Which was measured?
4. Did coverage rise before public concern, or after it?
5. Is there an outside measure to test the picture against, such as a survey or a count?
6. Is the shared belief wrong, or is it a rough but accurate summary?
