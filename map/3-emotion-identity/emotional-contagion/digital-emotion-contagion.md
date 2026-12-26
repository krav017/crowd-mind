---
id: digital-emotion-contagion
type: model-card
title: Digital emotion contagion
branch: 3
grade: contested
sources: [kramer-2014-facebook-emotional-contagion, goldenberg-2020-digital-emotion-contagion, coviello-2014-detecting-emotional-contagion, kross-2019-counting-emotion-words, panger-2015-reassessing-facebook-experiment, ferrara-2015-measuring-emotional-contagion, rosenbusch-2019-emotion-transfer-youtube, verma-2014-expression-of-concern-kramer, flick-2015-informed-consent-facebook, meyer-2015-two-cheers-corporate-experimentation]
related: [emotional-contagion-mimicry, emotional-contagion-appraisal, engagement-ranking, homophily, moral-outrage, virality-drivers, echo-chambers, parasocial-bonds, pile-ons, sentiment-measures, attention-economy, collective-effervescence]
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-26
carryback_p8: {date: 2026-12-26, added: [flick-2015-informed-consent-facebook, meyer-2015-two-cheers-corporate-experimentation], thin_lines_changed: 0}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: two body sentences changed (Evidence, Twitter bullet); listed in work/fix-theorist-4-handoffs.md as a departure from the triage text. Compared with the Method and Key findings of the ferrara-2015-measuring-emotional-contagion note (verified) and with the abstract re-fetched at OpenAlex (doi 10.1371/journal.pone.0142390, 200, not retracted): one week in September 2014, observational; exposure to negative content 4.34% above baseline before a negative post, and to positive content 4.50% above baseline before a positive post. Both figures, the unit, the direction and the link are kept. The abstract states both figures as averages; the old card sentence carried no such words either, so no hedge was lost in this pass. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
glossary:
  digital emotion contagion: People who see emotion expressed on digital media come to express more similar emotion themselves.
  expression versus experience: The gap between the emotional words a person posts and what the person feels.
  mediated contagion: Transfer in which a ranking system chooses which expressions each user sees.
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: abstracts of Kramer 2014, Ferrara 2015, Kross 2019 and Coviello 2014 re-fetched on OpenAlex; numbers match"
    - "689,003 is not in the Kramer abstract. Confirmed in the significance statement at https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4066473&retmode=xml"
    - "Community management line stated an untested effect as fact; marked as an extrapolation."
    - "The only randomized test narrowed to the only randomized test in the library; no opened source supports the universal. Rosenbusch 2019, Panger 2015 (OpenAlex) and Goldenberg 2020 (PubMed) abstracts also re-fetched; they match."
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/cross-triage-rest.md (item R5, copied wording): digital-emotion-contagion, 1 row (reword)'
  opened:
  - 'Note ferrara-2015-measuring-emotional-contagion read (Method; Key findings): 4.34% and 4.50% above baseline.'
  changes:
  - 'Evidence, Twitter bullet: the two exposure sentences reworded in my own words. Meaning, numbers, names, hedges and links unchanged.'
  run_check: 'python3 tools/wording_check.py --offline --cross on this file after the edit: no prose hit on a changed line.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
## Claim
Seeing emotional posts in a feed shifts the emotional tone of what a user posts next by a small amount; whether it shifts what the user feels is not shown.

## Mechanism
1. Users post text, images and video that carry emotional tone.
2. A ranking system chooses which posts each user sees. It is a third party with its own incentives. [[goldenberg-2020-digital-emotion-contagion]]
3. The user reads the selected posts. No face or voice is needed.
4. The user's next posts move toward the tone of what was seen.
5. Those posts enter other users' feeds. If ranking favours emotional content, the loop tightens. See [[engagement-ranking]].

Step 4 is observed. Its cause is open: changed mood, re-judged events ([[emotional-contagion-appraisal]]), or tone matching without feeling.

## Boundary conditions
- Shown for expression in posts, on Facebook, Twitter and YouTube.
- Users differ. One study split them into highly and scarcely susceptible groups, and positive tone was adopted more readily than negative. [[ferrara-2015-measuring-emotional-contagion]]
- Raw similarity of emotion among connected users overstates contagion, because part of it is sorting. [[rosenbusch-2019-emotion-transfer-youtube]]
- Nothing here shows real-time synchrony or intensity like a physical gathering. See [[parasocial-crowds-synchronize-like-physical-ones]], graded hypothesis.

## Evidence
- The only randomized test in the library. Facebook lowered the share of positive or negative posts in the News Feeds of 689,003 users. With fewer positive posts, users wrote fewer positive and more negative words, and the reverse. No effect size is verified. The sample size is from the paper's significance statement as recorded in [[goldenberg-2020-digital-emotion-contagion]]. [[kramer-2014-facebook-emotional-contagion]]
- A natural experiment. Rain in a user's city changed the tone of that user's status updates, and also of friends' updates in dry cities. About one to two further people were affected for each person affected directly. It shares an author and a data source, Facebook's internal data, with the experiment: one group. [[coviello-2014-detecting-emotional-contagion]]
- Twitter, observational, one week in September 2014. Before a negative post, the negative content a user had seen ran 4.34% above baseline. Before a positive post, the positive content seen ran 4.50% above baseline. [[ferrara-2015-measuring-emotional-contagion]]
- YouTube, observational, 2,083 vlogs from 110 vloggers. The emotion in a given video predicted emotion in its comments. So did the channel's usual tone, read as homophily. [[rosenbusch-2019-emotion-transfer-youtube]]

Grade: contested. The ledger claim [[emotional-contagion-through-feeds]] is graded contested, and a card may not out-grade it. Three independent groups agree on direction, but none is a replication, a meta-analysis or a large preregistered study. No replication of the feed experiment was found. Spread of moral-emotional content is a separate claim, [[moral-outgroup-content-spreads-further]], also contested.

## Best counter-evidence
- The measure may not measure feeling. Across 4 experience-sampling studies of young adults, emotion-word counts in Facebook posts did not predict self-reported feelings, and feelings did not predict word counts. Human judges' ratings of the same posts did predict feelings. In simulations with very large samples, 3 of 6 models gave significant links with the wrong sign. [[kross-2019-counting-emotion-words]]
- All four supporting studies infer emotion from text. The feed experiment and the rain study class posts by counting emotion words, the measure tested above. The Twitter study scored tweets with the SentiStrength sentiment algorithm, a close relative that the test did not cover, so for it the result is a caution, not a refutation.
- A critique argues the feed experiment's design cannot settle whether Facebook use affects well-being. [[panger-2015-reassessing-facebook-experiment]]
- The journal attached an Editorial Expression of Concern about consent. It does not question the data. [[verma-2014-expression-of-concern-kramer]]
- The field's main review treats proof of real transfer as unsettled. [[goldenberg-2020-digital-emotion-contagion]]

## Rival explanations
- Independent people responding to the same signal. A match result, a storm or a news story reaches connected users at once. Their posts match with no transfer between them.
- Selection, not influence. Similar people link up, and audiences gather around creators whose usual tone fits their own. See [[homophily]].
- Topic, not mood. A sad story draws sad words in reply without anyone catching sadness.
- Tone matching. Users follow the local norm of expression. A grieving thread is no place for a joke.

## Real example
The Facebook News Feed experiment, published in 2014. The platform changed the feeds of nearly 700,000 users to shift the emotional mix they saw, and the wording of their own posts moved the same way. Public criticism centred on consent, and the journal issued a notice of concern. The paper was not retracted. The dispute over whether words in posts show feelings remains open. [[kramer-2014-facebook-emotional-contagion]] [[verma-2014-expression-of-concern-kramer]] [[panger-2015-reassessing-facebook-experiment]] The ethics dispute has two held sides. One argues that oversight fell between the company and the university and that users never gave informed consent. [[flick-2015-informed-consent-facebook]] The other argues that consent can be waived when risk is minimal, and that a ban on such tests protects no one from the untested feed. [[meyer-2015-two-cheers-corporate-experimentation]] The argument is normative, so evidence cannot settle it.

## How to use it
- Marketing: the tone of a brand's posts raises the probability of replies in a matching tone. That is a change in conversation, not proof of changed feelings or sales. Use real content only.
- Community management: if later posts drift toward the tone of earlier ones, honest, calm first responses should make calm follow-ups somewhat more likely. This is an extrapolation from feed studies, not a tested result.
- Trading: text-based mood indexes count emotional words. Word counts are a poor proxy for feeling, and shared news moves both posts and prices. See [[sentiment-measures]]. This is a caution about a measure, not a signal.

## How it fails or backfires
- Reading word counts as mood leads to wrong conclusions, sometimes with the wrong sign.
- Negative tone spreads too, not only positive. See [[pile-ons]].
- Seeding feeds with fake emotional posts or fake accounts is out of scope. Detect it; never build it. See [[synthetic-consensus]].

## Diagnostic questions
1. Is the outcome words in posts, or a direct report of feeling?
2. Did an outside event hit all these users at the same time?
3. Were these users similar in tone before they connected?
4. Who chose what they saw: the users, or a ranking system?
5. How large is the shift, and would it matter outside the platform?
