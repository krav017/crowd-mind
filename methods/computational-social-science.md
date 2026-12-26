---
id: computational-social-science
type: note
title: "Computational social science: reading studies built on platform data"
status: verified
author_agent: modeler
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "every stated grade compared with the linked card or claim; all match"
    - "every number traced to the linked source note or claim file"
  fixes:
    - "section 3: 'the windows were 3 months or 6 weeks' implied a duration for nyhan-2023 that its note does not give; durations now tied to the studies whose notes state them"
    - "section 3: 'the Meta studies changed whether an algorithm ranked at all' was true of one study only; reworded to say what each changed"
    - "section 3: 'share of' political content changed to 'amount of'; the note reports more content, not a share"
    - "section 4: 'two protest events' changed to 'two contentious political events', the wording the gonzalez-bailon-2021 note supports"
    - "section 5: 'both rest on such counts' removed; neither note states a dictionary word count, both state scoring of wording"
    - "section 7: checklist numbering jumped from 7 to 10; renumbered 8 and 9"
modeler_fix_p8:
  - date: 2026-12-26
    agent: modeler
    item: "R5, work/cross-triage-rest.md, methods/computational-social-science.md, row at line 55 (class reword)"
    location: "section 3, first bullet under 'What they could identify', sentence on the time-ordered feed"
    change: "Sentence rewritten in own words from the Key findings of the guess-2023-feed-algorithms note. Meaning, hedges and link unchanged: less time on the platform, more political content, more content from untrustworthy sources."
    status_change: "verified to draft; reviewer_agent cleared pending a skeptic recheck"
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: one body sentence changed (section 3, time-ordered feed). Compared with the Key findings of the guess-2023-feed-algorithms note and with the abstract re-fetched at https://api.openalex.org/works/doi:10.1126/science.abp9364 (200, not retracted): less time on the platforms, more political content and more untrustworthy content on both platforms. Direction, link and scope unchanged from the old sentence; no number in it. Grade labels: validate.py reports no mislabelled link. wording_check --offline --cross --paths: 0 prose hits. The cited note is verified: true; its status is still draft (signature owed from the g-k batch).", verdict: pass}
---
# Computational social science: reading studies built on platform data

Digital crowds leave records. This guide says what those records can show, what they cannot, and how to read a platform study. It follows [[evidence-literacy]] and [[networks]]. Every example is a note in the library.

## 1. Digital trace data

Trace data are logs of what people did on a platform: posts, shares, follows, clicks. Nobody was asked a question. That is the strength and the weakness.

- **Strength: scale and behaviour.** [[gonzalez-bailon-2023-ideological-segregation]] describes the news exposure of 208 million US Facebook users. No survey reaches that.
- **Weakness: the log records an act, not a state of mind.** A share is not a belief. An emotion word is not a feeling. See section 5.
- **Weakness: the platform sits in the middle.** A ranking system chooses what each user sees, so a log mixes what users wanted with what they were shown ([[goldenberg-2020-digital-emotion-contagion]], [[engagement-ranking]]).
- **Weakness: size hides bias.** [[burton-2021-reconsidering-moral-contagion]] warns that significance tests suit huge, noisy datasets poorly.

Networks add a further trap. Connected people act alike for three reasons: influence, similar people linking up, and shared outside events. [[shalizi-2011-homophily-contagion]] shows that observation alone cannot in general separate them. [[aral-2009-influence-homophily]] found that earlier methods overstated peer influence by 300% to 700% in one messaging network.

## 2. Platform experiments

Random assignment removes those rivals. Four designs appear in the library.

1. **Platform-run experiment.** The company changes the product for a random group. [[kramer-2014-facebook-emotional-contagion]] cut emotional posts from feeds. [[huszar-2022-algorithmic-amplification-politics]] kept nearly 2 million accounts on a time-ordered feed as a control.
2. **Platform and academic collaboration.** The Meta 2020 election studies: [[guess-2023-feed-algorithms]], [[guess-2023-reshares]], [[nyhan-2023-like-minded-sources]] and [[allcott-2024-deactivation-2020-election]].
3. **Independent audit.** Researchers alter the feed from the user's side with no help from the company. [[piccardi-2025-feed-reranking]] reranked the real feeds of 1,256 participants on X for 10 days.
4. **Researcher-built world.** [[salganik-2006-music-lab]] ran parallel worlds on its own music site.

The fallback is a natural experiment. [[coviello-2014-detecting-emotional-contagion]] used rain as an outside push on the tone of posts.

## 3. What the large platform studies identified

Read the Meta 2020 studies as one source. They share one collaboration, one platform and one election.

**What they could identify**

- Changing the feed changes exposure. A time-ordered feed cut time on the platform, and its users saw more political content and more from untrustworthy sources ([[guess-2023-feed-algorithms]]). Removing reshares cut political news seen, and news knowledge fell ([[guess-2023-reshares]]).
- Most of what users see comes from like-minded sources. Cutting that content by about one third, among 23,377 users, moved none of eight preregistered attitude outcomes ([[nyhan-2023-like-minded-sources]]).
- Six weeks of deactivation left polarization, perceived legitimacy and turnout near zero change, and lowered online political participation ([[allcott-2024-deactivation-2020-election]]).

**What they could not identify**

- Long-run effects. The feed and reshare studies ran for 3 months and the deactivation study for 6 weeks.
- Society-wide effects. A treated user still lives among untreated users.
- Effects outside one election, one country and one company.
- Anything an outsider can rerun. A published letter, recorded in the notes, objects that the team relied on Meta's internal classifiers and that Meta changed its ranking during the study window.
- [[gonzalez-bailon-2023-ideological-segregation]] is observational. It describes segregation and does not show its effect on beliefs.

**How the reranking study fits.** [[piccardi-2025-feed-reranking]] moved hostile political posts up or down and shifted feeling toward the other party by about 2 points on a 100-point scale. One Meta study switched the ranking algorithm off, and the others removed reshares or cut like-minded content. None found attitude change. The two sets fit if hostile content matters and the presence of an algorithm does not. That reading is untested. The ledger grades [[algorithms-drive-polarization]] as contested, and so are [[engagement-ranking]] and [[echo-chambers]].

**The emotional contagion claim.** [[emotional-contagion-through-feeds]] is contested. [[kramer-2014-facebook-emotional-contagion]] is the only randomized test. It shows that wording follows the feed. It does not show that feelings do. The card [[digital-emotion-contagion]] makes the same split.

## 4. Access, bots and sampling

**Access.** Data reach researchers by four routes: the company's own logs, a collaboration, a public data interface (API), and tools run by participants. The route decides who can check the result. Outside teams cannot rerun [[huszar-2022-algorithmic-amplification-politics]], the Meta studies or [[cheng-2014-cascades-predicted]], which rests on private logs. The audit in [[piccardi-2025-feed-reranking]] needed no permission, which is why its note counts it as a new method. The library holds no verified source note on the loss of API access for researchers, so no dates or details are given here. Treat a study built on an interface as a study of that interface at that time.

**Bots.** Automated accounts are in the data. Presence is not influence.

- [[ferrara-2016-rise-social-bots]] is the origin of the alarm. Only its record was opened.
- [[gonzalez-bailon-2021-bots-less-central]] found verified accounts far more visible than bots in two contentious political events. Bot labels came from a classifier and carry error.
- [[vosoughi-2018-true-false-news]] repeated its analysis with bots removed and found that bots sped up true and false stories equally.
- [[monsted-2017-twitter-bots]] used coordinated bots as an experimental tool. See [[synthetic-consensus]], graded hypothesis.
- [[troll-farms-shift-opinion]] is contested, and the best direct tests found no shift.

**Sampling.** Ask how each row got into the dataset.

- *Selection by a third party.* [[vosoughi-2018-true-false-news]] holds only stories that fact-checkers chose to check. The note on [[juul-2021-cascade-size-matching]] records a later study, [[drolsbach-2023-community-fact-checked]], in which the direction flips under a different selection of posts.
- *Elite accounts.* [[rathje-2021-outgroup-animosity]] studied news outlets and members of Congress, not ordinary users.
- *Concentration.* A platform average hides a small heavy minority. In [[grinberg-2019-fake-news-twitter]], 1% of people received 80% of exposures to fake news sources. See [[fake-news-exposure-is-concentrated]].
- *Volunteers.* Experiments recruit people who agree to join. [[allcott-2015-site-selection-bias]] shows the problem for sites: early adopters overstated later effects.
- *Size as a confound.* [[juul-2021-cascade-size-matching]] matched cascades on size, and most of the structural gap between false and true news vanished.

## 5. Text as data

Dictionary methods count words from a fixed list: emotion words, moral words, out-group words. They are cheap and they fail in known ways.

- **Words are not feelings.** [[kross-2019-counting-emotion-words]] compared emotion words in Facebook posts with the same people's reported feelings. Neither predicted the other. Human judges' ratings of the posts did predict feelings. [[kramer-2014-facebook-emotional-contagion]] and [[ferrara-2015-measuring-emotional-contagion]] both score the wording of posts, not reported feelings.
- **A word-count model may predict no better than nonsense.** [[brady-2017-moral-contagion]] reported about 20% more diffusion per moral-emotional word. [[burton-2021-reconsidering-moral-contagion]] found the model did no better than an implausible benchmark model. [[brady-2025-moral-contagion-replication]], from the original lab, reports the opposite and a pooled ratio of 1.13. No third party has settled it. See [[moral-outgroup-content-spreads-further]], graded contested, and [[virality-drivers]].
- **Mood indexes invite data snooping.** [[bollen-2011-twitter-mood]] claimed that Twitter mood forecasts a stock index. Its note records a failed reproduction.

Good practice: validate the measure against human judgment, test out of sample, compare against a nonsense predictor, and report every reasonable specification.

## 6. Ethics of platform experiments

- **Consent.** The journal attached a notice of concern to the Facebook emotion experiment: [[verma-2014-expression-of-concern-kramer]]. Users may not have consented or had a chance to opt out. The notice does not question the data.
- **Validity is an ethical matter too.** [[panger-2015-reassessing-facebook-experiment]] argues the design could not answer the well-being question it raised. An experiment on people that cannot answer its question carries the cost without the benefit.
- **Consented designs exist.** The notes on [[guess-2023-feed-algorithms]] and [[guess-2023-reshares]] record that the treated users had consented. The claim file [[emotional-contagion-through-feeds]] names a rerun of the feed manipulation with informed consent, through a browser tool, as the test that could raise its grade.
- **Repository rule.** Bots that pose as people are described so they can be detected, never built.

## 7. Checklist for reading a platform study

1. Who held the data, and can an outside team rerun the analysis?
2. Was treatment randomly assigned? If not, which design rules out homophily and shared events?
3. Did participants consent? Who is missing because they did not?
4. How did each account or post enter the sample?
5. Is the outcome exposure, engagement, wording, attitude or behaviour? Do not let one stand in for another.
6. How was text scored, and was the score validated against human judgment?
7. What is the effect size in units, and over how many days?
8. Is there a preregistration, and does a nonsense model do as well?
9. Do the papers that agree share a team, a platform or a dataset? If yes, count them once.
