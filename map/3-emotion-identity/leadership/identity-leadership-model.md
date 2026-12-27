---
id: identity-leadership-model
type: model-card
title: Identity leadership
branch: 3
grade: contested
sources: [haslam-2020-leadership, hogg-2001-social-identity-leadership, steffens-2021-leader-prototypicality, barreto-2017-prototypical-leaders, van-dick-2018-identity-leadership-global, antonakis-2010-causal-claims, bos-2020-populist-identity-framing, haslam-2019-rethinking-cruelty, letexier-2019-debunking-spe, zimbardo-2020-dehumanizing-environments, birney-2022-toxic-science, antonakis-2021-charismatic-speech]
related: [social-identity-theory, self-categorization-theory, engaged-followership, charisma, demagoguery, freud-leader-identification, ingroup-and-outgroup, uncertainty-identity, source-credibility, collective-action-framing]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 against the notes: birney-2022 (two experiments for, one not; the three outside tests, with the 70-person preregistered null read in the accepted manuscript), antonakis-2021 (about 17%, mixed later tests), steffens-2021, barreto-2017, van-dick-2018. The no-failed-replication line is narrowed to prototypical leaders, carries its search, and held against a library grep. Replication and critique sections, carryback at score 3 and the linked ledger claim (contested today) read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [letexier-2019-debunking-spe, zimbardo-2020-dehumanizing-environments], thin_lines_changed: 0, r2_sign34: {date: 2026-12-27, added: [birney-2022-toxic-science, antonakis-2021-charismatic-speech], thin_lines_changed: 1, changed: "no failed replication: narrowed to the prototypicality link, with the search on record; the nearest miss added"}, r7_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "Second meta-analysis no longer called another lab's: with barreto-2017 linked to hogg-2001 it counts with steffens-2021 as one source; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Changed bullet against the barreto-2017 and hogg-2001 author lists at OpenAlex: Hogg senior on one and first on the other, so the pool and steffens-2021 count as one source. Contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
glossary:
  leader group prototypicality: How far followers see a leader as embodying what the group is and stands for.
  identity entrepreneurship: A leader's work of defining what "we" means so that the leader's project fits it.
  common-method variance: Inflated correlation that arises when one person rates both cause and outcome at one time.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands and matches ledger claim identity-leadership. Both meta-analyses come from the theory's own tradition; no neutral or preregistered test exists."
    - "Abstracts of Steffens 2021, Barreto and Hogg 2017, Hogg 2001 and Bos 2020 re-fetched on OpenAlex; Antonakis 2010 on HAL. k = 128, N = 32,834, 35 studies, N = 6,678, r = .49, .60, .35, N = 7,286 and 66% to 90% all match."
    - "No fix needed. The Stanford Prison Experiment example is framed as a disputed reanalysis by authors with a stake."
    - "Caution kept as written: Bos 2020 tests a message frame, not a leader, so it is indirect support."
---
## Claim
A leader gains influence over a group to the degree that members see the leader as one of them, acting for them, and shaping what "we" means.

## Mechanism
1. People define themselves as members of a group. See [[social-identity-theory]] and [[self-categorization-theory]].
2. Members hold a picture of the typical or ideal member, the prototype. They rank each other by fit to it. [[hogg-2001-social-identity-leadership]]
3. The best-fitting member looks influential at first only because everyone conforms to the same prototype. [[hogg-2001-social-identity-leadership]]
4. Members like prototypical members more. Liking produces agreement and compliance, so the influence becomes real. [[hogg-2001-social-identity-leadership]]
5. Followers explain the leader's standing by personality. They build a charismatic character for the leader. See [[charisma]].
6. The leader is not passive. The later theory names four tasks: create a shared identity, represent it, advance its interests, and embed it in structures and rituals. [[haslam-2020-leadership]]

## Boundary conditions
- It needs a group that matters to its members. The effect is stronger among followers who identify more with the group. [[steffens-2021-leader-prototypicality]]
- It is stronger when the prototype is the group's ideal type, not its average member. The note records a 2024 repeat of this result by four of the same five authors; it is not independent and has no source note. [[steffens-2021-leader-prototypicality]]
- It is stronger in long-lived groups and for formal leaders. [[steffens-2021-leader-prototypicality]]
- Visible group-serving acts partly replace prototypicality. An outsider who delivers for the group can still lead. [[steffens-2021-leader-prototypicality]]
- It says little about leading people who share no identity.

## Evidence
- Meta-analysis, k = 128, N = 32,834: prototypicality improved both evaluations of leaders and behavioural outcomes, by an amount the authors rate moderate to large. The pooled coefficient is not verified. The authors are the theory's own builders. [[steffens-2021-leader-prototypicality]]
- Meta-analysis by other authors, 35 studies, N = 6,678: overall r = .49. Correlational studies gave r = .60; experiments gave r = .35. The senior author founded the theory, and his 2001 founding paper ties this pool to the one above, so the two count as one source. [[barreto-2017-prototypical-leaders]]
- Survey of 5,290 employees in more than 20 countries: the four-part questionnaire kept its structure across cultures and predicted self-reported outcomes beyond rival leadership scales. Cross-sectional, one rater. [[van-dick-2018-identity-leadership-global]]
- Experiment in 15 countries, N = 7,286: a message that framed ordinary people as an in-group harmed by elites persuaded. No effect size verified. The note records a companion experiment by two of the same team in which such messages widened the perceived divide only in some cases, with small effects. [[bos-2020-populist-identity-framing]]
- The ledger claim [[identity-leadership]] is graded contested. This card follows it.

## Best counter-evidence
No failed replication of the link between prototypical leaders and influence was found (searched 2026-12-27: `library/` for prototypical, identity leadership and failed replications). The nearest miss comes from the theory's own circle. People told that an online, Milgram-type task served a more typical kind of science completed more trials in two experiments and not in a third, and the authors explained the miss after the fact. That varies the science, not the leader. [[birney-2022-toxic-science]] The note records three outside tests of the same followership idea, none with a source note: two found no effect, one of them preregistered with 70 people, and one found support. The larger weakness is the evidence base itself. Most studies are surveys in which the same follower rates the leader and the outcome. A field-wide audit found leadership studies ignored 66% to 90% of the conditions that block a causal reading. [[antonakis-2010-causal-claims]] That audit names no specific theory; applying it here is an inference. The drop from r = .60 in surveys to r = .35 in experiments fits it. [[barreto-2017-prototypical-leaders]] Nearly all tests come from one research tradition. No adversarial or large preregistered test by outsiders exists in the library.

## Rival explanations
- **Reverse causation.** Followers like a leader for other reasons, such as results, and then rate that leader as "one of us".
- **Selection, not influence.** Groups pick leaders who already hold the group's views. The leader then looks influential while only voicing what members believed.
- **Independent people responding to the same signal.** Leader and followers react to the same threat or opportunity. Their agreement needs no leadership at all.
- **Speech, not identity.** How a leader talks can move effort without any test of who fits the group. In a field experiment, temporary workers who heard a charismatic speech produced about 17% more than those who heard a standard one. The note records mixed later tests, with an effect in person and none online. [[antonakis-2021-charismatic-speech]] See [[charisma]].
- **Exchange.** Followers back whoever delivers benefits. The substitution finding leaves room for this. [[steffens-2021-leader-prototypicality]]

## Real example
The Stanford Prison Experiment was long read as guards turning cruel by role alone. Archival work shows the experimenters urged guards to act tough and framed toughness as service to a worthy shared cause. The authors read this as identity leadership. [[haslam-2019-rethinking-cruelty]] A historian working separately from the same archive reached a converging account; the two readings share their evidence. [[letexier-2019-debunking-spe]] The original team rejected part of the criticism in a three-page comment whose abstract does not rebut the coaching of the guards. [[zimbardo-2020-dehumanizing-environments]] The three authors answered in the same issue and invited others to inspect the archive. They had a prior stake in the theory.

## How to use it
- **Marketing.** A spokesperson works when the audience counts that person as one of their own. Check fit to the audience's ideal member before reach. Use real members and real proof only.
- **Sales.** A reference customer from the buyer's own trade carries more weight than a bigger name from outside it. This is a probability, not a rule.
- **Trading.** Communities of investors follow voices seen as "one of us" over credentialed outsiders. See [[finfluencers]] and [[meme-stocks]]. This describes who gets heard, not who is right.
- **Analysis.** To forecast which of two leaders a crowd will follow, ask who better embodies the crowd's ideal and who is seen to act for it.

## How it fails or backfires
- A leader seen to serve self or an out-group loses standing fast. Trust was lent by the group.
- A prototype defined against an enemy pulls the leader toward extremes. The founding paper names extremism as a risk. [[hogg-2001-social-identity-leadership]] See [[demagoguery]].
- The same process serves harmful ends. The theory is a tool, not an endorsement. [[haslam-2020-leadership]]
- Claiming membership without proof reads as pandering.

## Diagnostic questions
1. Do followers describe the leader with "we" and "us", or with "he" and "she"?
2. Does the leader match the group's ideal member, or only its average one?
3. Has the leader visibly paid a cost for the group?
4. Did followers hold these views before the leader spoke? If yes, suspect selection.
5. Is the evidence of influence a rating by followers, or behaviour measured by someone else?
6. Who defines what the group stands for, and does that definition favour one candidate?
