---
id: meta-election-studies-2020
type: case
title: "Meta 2020 US election experiments: feeds changed what users saw, not what they thought"
domain: digital
event_date: 2020
mechanisms: [engagement-ranking, echo-chambers, homophily, affective-polarization, misinformation-spread]
sources: [guess-2023-feed-algorithms, guess-2023-reshares, nyhan-2023-like-minded-sources, gonzalez-bailon-2023-ideological-segregation, allcott-2024-deactivation-2020-election, bagchi-2024-algorithms-curb-misinformation, freiling-2025-industry-control-reply, thorp-2024-context-matters]
status: verified
author_agent: analyst
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Re-opened the two load-bearing critique sources (arXiv record for Bagchi, PNAS letter text for Freiling) and the Thorp editorial record. The five study notes were already verified and their numbers match the case: 19,857 and 15,585 users, 6 weeks, 3 months, 23,377 users, one-third cut, eight outcomes, 208 million users."
    - "All five mechanism cards exist, are graded contested and are labelled contested. Ledger grades cited match the ledger."
    - "Fixed: 'Outside critics moved last' ignored the independence commentary recorded in the study notes. Narrowed to the control-condition critique."
    - "Fixed: 'for its own reasons' replaced with the purpose the critique gives. 'Academics joined on the company's terms of access' replaced with what the PNAS letter supports."
    - "Fixed: the claim that emergency changes cut misinformation in the control group is now attributed to the critique, whose data were not opened."
    - "Fixed: the Thorp editorial was said to frame the results as context-bound. The passage read does not say that."
    - "Erratum dates (5 December 2024, 19 March 2026) come from the verified feed-paper note. Crossref gives 2024-12-06 as the issue date of the first; the one-day gap is online versus print and is left as recorded."
    - "The popular account is tested. The team's defence is known only second-hand and the case says so. Five papers are counted as one source."
---
## Timeline

The event is a set of experiments on Facebook and Instagram users, not a spontaneous crowd event. The five study notes share one project, one company and one election. They count as one independent source. No regulator or official inquiry report on these studies is in the library.

- 2020, before the US election: 19,857 Facebook users and 15,585 Instagram users are assigned to deactivate for 6 weeks ([[allcott-2024-deactivation-2020-election]]).
- 2020, election period, 3 months: consenting users are randomly moved to a newest-first feed ([[guess-2023-feed-algorithms]]). Others get feeds with all reshares removed ([[guess-2023-reshares]]). For 23,377 users, content from like-minded sources is cut by about one third ([[nyhan-2023-like-minded-sources]]).
- After the election: Facebook makes temporary emergency changes to feed ranking to slow voter-fraud misinformation ([[bagchi-2024-algorithms-curb-misinformation]]). Exact dates are not established in the library.
- July 2023: Science publishes three papers; Nature publishes the fourth in 2023.
- 2024: the deactivation study appears.
- 26 September 2024: the eLetter on the emergency changes. 27 September 2024: a Science editorial revisits the papers ([[thorp-2024-context-matters]]).
- 5 December 2024 and 19 March 2026: Science errata to the feed paper. Their text was not opened.
- 17 November 2025: a PNAS letter on company control of measures ([[freiling-2025-industry-control-reply]]).

## Who moved first

Meta moved first. It owned the feed, the data and the classifiers, so only it could assign users to conditions. Academics depended on the company for data and for how key variables were measured ([[freiling-2025-industry-control-reply]]). Users moved only by consenting. After the election Meta also changed live ranking, to slow voter-fraud misinformation, according to the critique in [[bagchi-2024-algorithms-curb-misinformation]]. The critique of the control condition came last, more than a year after publication. The critics say the papers did not mention the emergency changes. A commentary on the project's independence is recorded in the study notes, but only its record was opened and its date is not in the library.

## Mechanisms that fired

**[[engagement-ranking]]** (`contested`). The card says ranking changes exposure strongly while effects on attitudes are small or undetected. Evidence: users on the newest-first feed spent substantially less time on the platforms. They saw more political content and more content from untrustworthy sources, and on Facebook less uncivil content. Issue polarization, affective polarization and political knowledge did not change significantly. If the card holds, exposure should move and attitudes should not. Both were seen. The caveat: the default feed in the comparison may have been an unusually cautious version.

**[[echo-chambers]]** (`contested`). Like-minded sources supplied the majority of what users saw, yet political news was a small fraction of it. Segregation in political news was high and rose from potential exposure, to actual exposure, to engagement ([[gonzalez-bailon-2023-ideological-segregation]], 208 million users, observational). If like-minded exposure polarized, cutting it by a third should lower polarization. It did not, on eight preregistered outcomes.

**[[homophily]]** (`contested`). Segregation was already present in what users' own networks could show them, before ranking. Engagement, the user's own choice, was the most segregated layer. This points to sorting by users as well as by the feed.

**[[affective-polarization]]** (`contested`). This was the outcome under test. Feed order, reshares, like-minded share and six weeks of deactivation all left it without a significant change or with an estimate near zero. The mechanism did not respond to these levers at these doses.

**[[misinformation-spread]]** (`contested`). Removing reshares substantially cut exposure to political news, including from untrustworthy sources. Beliefs and attitudes did not shift. News knowledge fell. Most content rated as misinformation sat in a corner of the news ecosystem seen almost only by conservatives. That label depends on which items Meta's fact-checking partners chose to rate.

## Rival explanations

1. **Popular account: feed algorithms drive polarization.** The experiments are the main evidence against it. The ledger claim [[algorithms-drive-polarization]] stays `contested`, because other teams report small effects on feelings.
2. **Selection, not influence.** People choose like-minded friends, pages and clicks. The feed then reflects them. The rising segregation at the engagement step supports this. Verdict: alive and strong.
3. **Common signal.** Every user lived through the same election, the same television news and the same campaigns. Attitudes set by those signals would not move when one feed changes. Treated users also stayed among untreated friends. Verdict: alive; the designs cannot separate it.
4. **Measurement artefact.** Ideology scores and misinformation labels came from Meta's internal classifiers, which outsiders cannot audit. The critique says emergency ranking changes cut misinformation in the control group; only its abstract was read, so the size of that cut is not verified. The null may describe a calmer algorithm than the everyday one. The critic letter says the team's reply accepts results might have differed under other ranking choices. That reply was not opened, so the defence is represented only second-hand.
5. **Dose and duration.** Three months, six weeks and a one-third cut cannot show slow or network-wide effects. Verdict: alive, untested.

## What was foreseeable

- Small attitude effects. The ledger claim [[mass-persuasion-is-easy]] is `dead`: attitudes resist short message changes.
- Strong exposure effects from ranking, per [[engagement-ranking]].
- That an individual-level treatment cannot test a network-level change. The reshare note states this limit: friends kept sharing.

The editorial notes the null surprised observers who believed Facebook deepened division ([[thorp-2024-context-matters]]). Against the persuasion base rate, it should not have.

## What stayed unpredictable

- That the newest-first feed would raise exposure to untrustworthy sources.
- That removing reshares would lower news knowledge.
- That a possible drop in self-reported Trump votes after deactivation would miss the preregistered threshold.
- That the platform would alter live ranking during the study window, and that this would go unreported in the papers.
- The asymmetry: a conservative-only news corner with no liberal match.

## Lessons

1. Ranking moves exposure far more than attitudes ([[engagement-ranking]], [[algorithms-drive-polarization]], both `contested`).
2. Prevalent like-minded content is not the same as people sealed off or polarized by it ([[echo-chambers]], [[echo-chambers-enclose-most-users]]).
3. Five papers from one project are one source. The null is one data point for one platform, one election and one version of the algorithm.
4. Ask who defined the measures and what the control condition was. A clean randomised design still inherits the platform's classifiers.
5. A null at one dose and one season does not rule out slow or network-wide effects ([[affective-polarization]]).

## Sources

- [[guess-2023-feed-algorithms]]: newest-first feed experiment; exposure and time changed, attitudes did not; two errata.
- [[guess-2023-reshares]]: reshare removal; less political news and knowledge, no attitude change.
- [[nyhan-2023-like-minded-sources]]: one-third cut in like-minded content; precise nulls on eight outcomes.
- [[gonzalez-bailon-2023-ideological-segregation]]: observational map of asymmetric news segregation.
- [[allcott-2024-deactivation-2020-election]]: six-week deactivation; participation fell, polarization near zero.
- [[bagchi-2024-algorithms-curb-misinformation]]: critique that emergency changes altered the control feed. Preprint and eLetter; abstract only.
- [[freiling-2025-industry-control-reply]]: critique of reliance on unauditable company classifiers. One side of an exchange.
- [[thorp-2024-context-matters]]: the journal's own editorial one year on. Only its opening passage was read. Editorial, not evidence.
