---
id: facebook-emotional-contagion-2014
type: case
title: "Facebook emotional contagion experiment, published 2014"
domain: digital
event_date: 2014
mechanisms: [digital-emotion-contagion, engagement-ranking, moral-outrage, framing-effects]
sources: [kramer-2014-facebook-emotional-contagion, verma-2014-expression-of-concern-kramer, panger-2015-reassessing-facebook-experiment, kross-2019-counting-emotion-words, coviello-2014-detecting-emotional-contagion, ferrara-2015-measuring-emotional-contagion, goldenberg-2020-digital-emotion-contagion, schroepfer-2014-research-at-facebook, jouhki-2016-facebook-experiment-research-ethics, flick-2015-informed-consent-facebook, meyer-2015-two-cheers-corporate-experimentation]
status: verified
author_agent: analyst
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "full check run by the skeptic; Jouhki (publisher PDF) and the Schroepfer statement re-opened as the load-bearing sources; 689,003, one week in January 2012, over 3 million posts, over 122 million words, June 2014, one word per thousand, six plus 27 ethicists, 2 October 2014 and three months all read on those pages; 3 July 2014, the review board and the Common Rule trace to the verified Verma note; about 4 percent and 3 of 6 models trace to the verified Ferrara and Kross notes"
    - "all four mechanism cards opened: three contested and one solid, each described with its real grade; the framing link is marked as inference by the case itself"
    - "fixed: the case said Flick rejects terms of service as consent; her abstract does not say that, so the sentence now gives what the abstract says"
    - "limit: no direct replication and no standardised effect size in the library, as the case states"
    - "Red-team re-audit 2026-12-13, verdict minor, fixed in place. All eleven source notes and four cards opened. Re-fetched: the Jouhki publisher PDF, the Schroepfer newsroom page, the notice on PubMed Central, its Crossref record (3 July 2014), and the OpenAlex abstracts of Kramer, Meyer, Flick, Ferrara, Kross and Panger. Every number, date and attribution traced; none of the records is marked retracted. Four small fixes. (1) Who moved first said the company moved two years before anyone outside knew; two of the three authors were at a university, so it now says before the paper made the test public. (2) The Coviello study was said to share data with the experiment; the note says only that both use Facebook's internal data, now worded so. (3) The framing card calls the effect on behaviour negligible, not small; label corrected. (4) The bullet saying the direction of the result was not foreseeable sat under What was foreseeable; moved to What stayed unpredictable."
---
## Timeline

This case holds two crowds: the users whose feeds were changed, and the public that reacted to the paper.

- 2006. News Feed launches and is applied to all users without consent ([[meyer-2015-two-cheers-corporate-experimentation]]).
- January 2012, one week. Facebook lowers the share of positive or of negative posts in the feeds of 689,003 users. The exact days are not established in the library.
- The analysis covers over 3 million posts and over 122 million words ([[jouhki-2016-facebook-experiment-research-ethics]]).
- June 2014. The paper appears ([[kramer-2014-facebook-emotional-contagion]]). Criticism in blogs and the press starts almost at once.
- Soon after. The first author defends the study on his own page. By Jouhki's account he puts the effect at about one fewer emotional word per thousand words.
- 3 July 2014. The journal issues an Editorial Expression of Concern about consent and opt-out. It does not question the data ([[verma-2014-expression-of-concern-kramer]]).
- 2 October 2014. After a three-month review, Facebook announces an internal research review framework ([[schroepfer-2014-research-at-facebook]]).

Not established in the library: any regulator inquiry or finding, the paper's standardised effect sizes, and any direct replication.

## Who moved first

The company moved first, more than two years before the paper made the test public. It could move because it controlled the ranking system and its data policy was treated as consent. The university's review board judged the project outside its programme, since Facebook ran it for internal purposes. A private company was not bound by the United States Common Rule. In the second crowd, bloggers and reporters moved first; the library gives no names or days.

## Mechanisms that fired

**[[digital-emotion-contagion]]** (`contested`). The card says emotional posts in a feed shift the tone of a user's next posts by a small amount, and that a shift in feeling is not shown. That is this experiment's result. Fewer positive posts shown led to fewer positive and more negative words written, and the reverse. If the card holds, other platforms should show the same direction and a small size. Twitter data did: posts followed exposure to about 4 percent more same-tone content than baseline ([[ferrara-2015-measuring-emotional-contagion]]). A rain study on Facebook agrees, but it shares an author with the experiment and also rests on Facebook's internal data ([[coviello-2014-detecting-emotional-contagion]]). If feelings moved, word counts should track self-reported mood. A later test found they did not ([[kross-2019-counting-emotion-words]]).

**[[engagement-ranking]]** (`contested`). The card says a ranking system, not the user, sets exposure, and that it is tuned by live tests. The experiment was such a test: it changed one input of the feed for one week. The review calls the platform a third party with its own incentives ([[goldenberg-2020-digital-emotion-contagion]]).

**[[moral-outrage]]** (`contested`). The card says public moral anger is strongest when the victim is oneself or one's own. Every Facebook user could have been a subject, and none was asked. Criticism was fast. Some critics demanded investigations and retraction. The card also predicts audience reward for condemnation and a later swing of sympathy. Neither was measured. A statement by six ethicists, backed by 27 others, did push back against sweeping condemnation, as Jouhki reports.

**[[framing-effects]]** (`solid` for stated attitudes; the card calls the effect on behaviour negligible). The same act can be described as a product change or as an experiment on people. Meyer argues that the second description draws suspicion the first escapes. Jouhki finds one root of the outcry in research seen as manipulation. If framing operated, an untested feed change of equal size should draw less protest. No source tests that. This link is inference, not a measured trace.

## Rival explanations

1. **The popular account: Facebook changed the moods of nearly 700,000 people.** It predicts measured feelings. None were measured; the outcome was word counts. Verdict: not supported as stated. See [[emotional-contagion-through-feeds]] (`contested`).
2. **Selection, not influence.** Similar people link up and post alike; see [[homophily]]. Random assignment of feed changes removes this for the experiment. Verdict: dead for the experiment, alive for the observational Twitter study.
3. **Independent people responding to the same signal.** News events could move everyone's tone in the same week. Both arms lived through the same week, so this fails for the experiment. For the outcry it is strong: critics may each have read the same paper and objected alone. No source maps how the criticism spread. Verdict: dead for the experiment, alive for the outcry.
4. **Measurement artefact.** Users may match the tone of what they read without feeling it. Word counts did not predict mood in a direct test, and with very large samples that test's simulations gave significant results with the wrong sign in 3 of 6 models. Verdict: alive, and the strongest rival to any claim about feelings.
5. **Design limits.** [[panger-2015-reassessing-facebook-experiment]] holds that the design cannot settle effects on well-being. Verdict: alive; abstract only.

## What was foreseeable

- The consent gap. Company research sat outside university review and the Common Rule. The paper gave ethics two sentences.
- That a significant result would appear. With 689,003 users, very small differences pass a significance test.

## What stayed unpredictable

- The direction of the result. Earlier studies, mostly small and observational, pointed two ways: positive posts harm by comparison, or negative posts harm by contagion (Meyer). The company says the first fear was its motive; that is a self-report.
- The size and timing of the reaction. The company says it was unprepared. The experiment had sat unnoticed for over two years.
- That the dispute would stay normative. [[flick-2015-informed-consent-facebook]] holds that the study failed to obtain the informed consent it needed; Meyer argues a waiver fits minimal risk. Evidence cannot settle it.
- Hindsight guard: calling the outcry inevitable ignores the many feed tests that drew no notice. The library holds no count of those.

## Lessons

1. Separate real from large. A randomised effect of about one word per thousand is not mass mood control. See [[digital-emotion-contagion]] and [[mass-persuasion-is-easy]] (`dead`).
2. Name the outcome. Words in posts are not feelings. See [[emotional-contagion-through-feeds]] (`contested`).
3. The reaction to a study can dwarf its effect. See [[moral-outrage]] and [[outrage-is-socially-reinforced-online]] (`contested`).
4. A single unreplicated experiment stays `contested`, however large its sample.

## Sources

- [[kramer-2014-facebook-emotional-contagion]]: the experiment and its direction of effect.
- [[jouhki-2016-facebook-experiment-research-ethics]]: timeline, sizes, the author's defence and the ethicists' statement, second-hand.
- [[verma-2014-expression-of-concern-kramer]]: the journal's consent concern, dated 3 July 2014.
- [[schroepfer-2014-research-at-facebook]]: the company's own account and framework. Not an independent inquiry.
- [[panger-2015-reassessing-facebook-experiment]]: the validity critique.
- [[kross-2019-counting-emotion-words]]: word counts did not track reported mood.
- [[coviello-2014-detecting-emotional-contagion]]: rain as an outside shock; same group as the experiment.
- [[ferrara-2015-measuring-emotional-contagion]]: independent Twitter evidence in the same direction.
- [[goldenberg-2020-digital-emotion-contagion]]: review; the platform as third party; rivals named.
- [[flick-2015-informed-consent-facebook]]: the consent objection.
- [[meyer-2015-two-cheers-corporate-experimentation]]: the counter-view and the two prior fears.
