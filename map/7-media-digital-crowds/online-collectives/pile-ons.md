---
id: pile-ons
type: model-card
title: Pile-ons
branch: 7
grade: contested
sources: [rost-2016-online-firestorms, sawaoka-2018-paradox-viral-outrage, marwick-2021-networked-harassment, johnen-2018-digital-outcry, brady-2021-social-learning-outrage, postmes-1998-deindividuation, brady-2023-overperception-outrage, huang-2016-anonymity-conformity-meta, lindstrom-2021-reward-learning-social-media, chu-2026-anonymity-cyber-aggression]
related: [moral-outrage, deindividuation-and-side, descriptive-and-injunctive-norms, normative-conformity, status-seeking, engagement-ranking, virality-drivers, spiral-of-silence-model, threshold-models, pluralistic-ignorance, fandoms]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD: the reward bullet against the brady-2021 note and the abstract opened at OpenAlex: two preregistered observational studies, 7,331 users, 12.7 million tweets, positive social feedback and later outrage, experiments with 240 people: match, and the causal wording is gone. Grade contested unchanged. All 10 sources verified and cited, 9 units. carryback.py at score 3 read. wording_check offline cross: 0 prose hits.", verdict: pass}
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Boundary conditions: the content analysis of user comments in johnen-2018 counted among the quantitative evidence (abstract opened); grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "the changed boundary line against the Johnen abstract (OpenAlex: one experiment and one content analysis of user comments) and the card's own Evidence, rost-2016 and sawaoka-2018 included; the scope words on pile-ons keep the general outrage and anonymity studies outside it; grade contested unchanged; wording_check --offline --cross: 0 prose hits", verdict: pass}
skeptic_carryback_p8: {date: 2026-12-27, checked: "diff against 81371a7 read. The ten cited notes opened; the added sentences (huang-2016 r = 0.16, 13 articles; lindstrom-2021; chu-2026 r = .463, 80 studies, 57,725 people) compared with the notes. Carryback list from score 3, replication sections, sibling cards and claims, and absence lines tried. wording_check --offline --cross: 0 prose hits. Fixed in place, to agree with the chu-2026 bullet the card already carried: the rival-explanation line on anonymous disinhibition and the community-design line on removing anonymity; the line that no note tests slower spread or hidden counts now says against pile-ons, because guess-2023-reshares tested removing reshares on other outcomes.", verdict: minor}
glossary:
  pile-on: a burst of hostile messages from many accounts at one target after a perceived norm violation
  online firestorm: a sudden wave of negative comment against a person or organisation on social media
  selective incentive: a private reward, such as approval or status, for taking part in group action
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested confirmed. Matches the ledger grades for outrage-is-socially-reinforced-online and anonymity-makes-crowds-antisocial. No independent replication of Rost, Johnen or Sawaoka found."
    - "Abstracts of Rost 2016, Johnen 2018 and Sawaoka 2018 re-fetched; 532,197 comments, 1,612 petitions, 3,377 participants in six studies match. 60 studies, 7,331 users, 12.7 million tweets and 240 people match their verified notes."
    - "Fix: the card said the Johnen study 'found' the two motives. The abstract presents them as the authors' argument; sentence corrected."
    - "Fix: added one line of counter-evidence from an independent experiment on anonymity, now recorded in the Rost note."
    - "Ethics: the card is framed for detection and resistance and gives no guidance on running a pile-on."
carryback_p8: {date: 2026-12-27, added: [huang-2016-anonymity-conformity-meta, lindstrom-2021-reward-learning-social-media, chu-2026-anonymity-cyber-aggression], thin_lines_changed: 2, r3_twins: {date: 2026-12-27, added: [], thin_lines_changed: 0, changed: "Reward bullet: positive social feedback in place of likes and shares, and the Twitter part marked as observational"}}
---
## Claim
A pile-on is norm enforcement by a visible group: members attack a target to punish a perceived violation and to show membership, and anonymity is not the main driver.

## Mechanism
1. A member of a network accuses a target of breaking the network's norms.
2. Readers who share the norm feel [[moral-outrage]].
3. Outrage makes a hostile message feel justified. Each sender sees one message, not the total.
4. Sending does two jobs. It affirms the norm and it signals membership to the in-group ([[status-seeking]]).
5. Approval from peers rewards the sender. Visible replies set the tone, and later posts match it ([[normative-conformity]]).
6. Sharing and ranking carry the accusation to more readers ([[engagement-ranking]]).
7. As the crowd grows, fewer new viewers add a comment, and those who do sound more alike.
8. The target, and onlookers who might dissent, go quiet ([[spiral-of-silence-model]]).
9. Outside observers start to see the crowd as bullying and feel sympathy for the target.

This card exists so pile-ons can be detected and resisted. Designing one is out of scope.

## Boundary conditions
- It needs a shared norm, a named target and an audience that rewards enforcement.
- The quantitative evidence on pile-ons comes from one petition platform, one content analysis of user comments, and experiments with mock posts.
- The sender side is thin. The interview study spoke to targets and platform staff, not senders.
- Crowd size cuts both ways: more uniform tone, but lower willingness to join per viewer.

## Evidence
- Named users are harsher. On a petition platform, 532,197 comments on 1,612 petitions over three years were analysed. In firestorm settings, users posting under their names were more aggressive than anonymous users. The gap grew with selective incentives ([[rost-2016-online-firestorms]]). Users chose their own anonymity. Effect size: not verified.
- Anonymity and norms. A meta-analysis of 60 studies found that anonymity and group immersion move people toward the local norm, not toward lawlessness ([[postmes-1998-deindividuation]]). Its authors favour the model it supports. An outside team pooled 13 articles on online groups and found the same direction: anonymity went with a little more conformity to the group norm, r = 0.16 (95% interval 0.08 to 0.24), carried by visual anonymity alone ([[huang-2016-anonymity-conformity-meta]]). See [[deindividuation-and-side]].
- Sequence. A qualitative model from interviews with 28 people who had been harassed and 9 trust and safety workers: accusation, outrage, wave of messages, then self-censorship by the target ([[marwick-2021-networked-harassment]]). It builds a model and does not test it.
- Why people join. One team ran an experiment and analysed real user comments. Its authors argue that moral judgment and a wish for recognition drive participation. Their reported results concern crowd size and moral arousal: higher moral arousal raised perceived similarity with earlier participants, which shaped whether and how people posted ([[johnen-2018-digital-outcry]]). Sample sizes: not verified.
- Reward. In two preregistered studies of 7,331 Twitter users and 12.7 million tweets, positive social feedback on an outraged post went with more outrage later; these are observational, and experiments with 240 people tested the same learning ([[brady-2021-social-learning-outrage]]). It concerns outrage in general, not pile-ons. A separate lab found that likes shape how often people post, without testing outrage ([[lindstrom-2021-reward-learning-social-media]]).

## Best counter-evidence
- The snowball picture is too simple. A larger number of earlier participants lowered willingness to comment ([[johnen-2018-digital-outcry]]).
- Scale costs legitimacy. In six experiments with 3,377 participants, the same commenter was judged more negatively when many others had posted similar outrage, and sympathy for the offender rose ([[sawaoka-2018-paradox-viral-outrage]]).
- The crowd may look angrier than it is. Readers infer more outrage than authors report feeling ([[brady-2023-overperception-outrage]]).
- Users chose whether to sign. People who expect approval may be the ones who do.
- Anonymity may matter more than this card's claim allows. A 2026 meta-analysis of 80 studies and 57,725 participants found that anonymity and cyber aggression go together, r = .463 (95% interval .342 to .568) ([[chu-2026-anonymity-cyber-aggression]]). It is a correlation: aggressive users may seek anonymity. Its abstract does not say whether group norms were coded, and it covers cyber aggression in general, not pile-ons.
- An independent laboratory experiment, recorded in the note for [[rost-2016-online-firestorms]], found no direct effect of anonymity on aggressive wording, though conformity to an aggressive norm tended to be stronger under anonymity. The finding that named users are harsher rests on one platform and was not reproduced there.
- No independent replication of the Rost, Johnen or Sawaoka results is in the library, and no meta-analysis of pile-ons as such.
- The ledger grades [[outrage-is-socially-reinforced-online]] and [[moral-outgroup-content-spreads-further]] as contested. This card is contested too.

## Rival explanations
- Independent people responding to the same signal. A truly offensive act, widely shown, draws many separate angry replies. No group process is needed.
- Selection, not influence. A small set of habitually hostile accounts joins every pile-on. The crowd does not make them hostile; it gathers them.
- Anonymous disinhibition. The classic story. The pooled studies of group norms and the petition data here run against it. The 2026 pool of correlations fits it (see Best counter-evidence).
- Coordination. Some waves are organised or use fake accounts; see [[synthetic-consensus]].

## Real example
The petition platform studied by Rost and colleagues is the documented case. Over three years, users commented on petitions about public affairs. In the firestorm settings, commenters who gave their names wrote the more aggressive comments ([[rost-2016-online-firestorms]]). The authors read them as people enforcing a norm in public, not as a hidden mob.

## How to use it
- Marketing and communications: before replying to a wave, separate the norm claim from the volume. Count distinct accounts and check how many are customers. A real fault needs a real correction with proof. Volume alone is a poor measure of what bystanders think.
- Trading: a pile-on against a firm is an attention event. Its link to sales or value is not established by these sources.
- Community design: on the petition data, removing anonymity looks like a weak remedy, though the 2026 correlation leaves that open. Slowing spread and hiding counts aim at the mechanism, and no note in the library tests either against pile-ons. The experiments on crowd size suggest hiding counts could cut both ways: a larger visible crowd put new commenters off ([[johnen-2018-digital-outcry]]) and made observers judge each commenter more harshly ([[sawaoka-2018-paradox-viral-outrage]]).

## How it fails or backfires
- For participants: observers judge them as bullies once the crowd is large.
- For the norm: the offender gains sympathy, so the punishment weakens the norm's standing with outsiders.
- For analysts: reading volume as public opinion. Onlookers self-censor, and readers overperceive anger ([[pluralistic-ignorance]]).

## Diagnostic questions
1. What norm is the target accused of breaking, and whose norm is it?
2. Are senders named and visible to their own in-group?
3. Do later messages match the tone of earlier ones?
4. How many distinct accounts are active, and how many are habitual joiners?
5. Is the new-joiner rate per viewer falling as the thread grows?
6. What do people outside the network say about the crowd?
