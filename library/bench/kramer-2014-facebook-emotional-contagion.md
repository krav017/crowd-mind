---
id: kramer-2014-facebook-emotional-contagion
type: source-note
title: "Experimental evidence of massive-scale emotional contagion through social networks"
authors: ["Kramer, Adam D. I.", "Guillory, Jamie E.", "Hancock, Jeffrey T."]
year: 2014
venue: "Proceedings of the National Academy of Sciences"
doi_or_url: 10.1073/pnas.1320040111
verified: true
verified_via: https://api.openalex.org/works/doi:10.1073/pnas.1320040111
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: facebook-emotion-2014
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "added the Panger 2016 design critique to Replication and critique"
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0055 (L-A), X0185 to X0188 (L-B); Appendix A'
  opened:
  - 'https://api.openalex.org/works/doi:10.1080/1369118X.2015.1093525 (200): Panger, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1037/emo0000416 (200): Kross and colleagues, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1177/1747016115599568 (200): Flick, abstract read.'
  - 'https://api.openalex.org/works/doi:10.1073/pnas.1412469111 (200): Verma, record read; no abstract served.'
  changed:
  - 'Replication and critique: the Panger critique, the Expression of Concern and the Flick ethics critique are now linked to their notes; the stale no-note sentence is cut.'
  - 'Replication and critique: one bullet added for the Kross 2019 test of emotion-word counts against self-reported feeling (4 experience-sampling studies).'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; Kross 2019, Flick 2015 and Panger 2015 abstracts at OpenAlex; Verma and Panger DOIs equal their notes.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
librarian_twin_r7: {date: 2026-12-27, changed: "Method: sample size and the author-contribution line read in the paper's own front matter and footnotes (PMC4066473); Key findings: size as the first author later described it, from the jouhki-2016 note; deps line lists the citing files"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Record PMC4066473 opened (abstract, significance statement and author line; it does not serve the body): N = 689,003 and the author contributions line match. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
Emotion can pass between people through text in a feed, with no face-to-face contact and no nonverbal cues. The authors present this as experimental proof of emotional contagion at network scale.

## Method
A field experiment on Facebook, in volume 111, issue 24, pages 8788 to 8790. The platform lowered the share of positive or of negative posts shown in users' News Feeds. The outcome was the emotional wording of the users' own later posts. Abstract read on OpenAlex. The sample size, 689,003 users, stands in the paper's significance statement, read on 2026-12-27 at PMC4066473 through the NCBI service, which gives the front matter and the author footnotes but not the body. The author-contribution line there credits all three with the design and the writing, and Kramer alone, who worked at Facebook, with running the experiment and with the analysis.

## Key findings
- Fewer positive posts in the feed led to fewer positive and more negative posts by the user.
- Fewer negative posts led to the opposite pattern.
- The authors conclude that in-person contact is not required for contagion.
- The abstract reports no effect size, and the body was not read, so none is recorded. In a public post the first author later put it at about one emotional word fewer per thousand words, as quoted in [[jouhki-2016-facebook-experiment-research-ethics]].

## Replication and critique
- Not retracted. The journal published an Editorial Expression of Concern about consent, [[verma-2014-expression-of-concern-kramer]], also recorded in [[goldenberg-2020-digital-emotion-contagion]]. [[flick-2015-informed-consent-facebook]] is an ethics critique: it argues that oversight was too thin and that the users never gave informed consent.
- The outcome is word counts in posts. It does not measure felt emotion.
- [[kross-2019-counting-emotion-words]] tested the measure this study relies on. In 4 experience-sampling studies, how people said they felt did not predict the emotion words in their Facebook posts, and the words did not predict the feelings. Judges' ratings of the same posts did track the feelings. A change in word counts is therefore weak evidence of a change in feeling.
- A published critique argues that the design was too weak to settle whether Facebook use affects well-being ([[panger-2015-reassessing-facebook-experiment]]).
- An observational Twitter study found a pattern in the same direction: [[ferrara-2015-measuring-emotional-contagion]].
- The review [[goldenberg-2020-digital-emotion-contagion]] treats measurement of real emotional transfer online as unsettled.

## What it changes in the map
It is the only large randomized test showing that feed content shifts users' expressed emotion. It supports contagion of expression online. It says nothing about synchrony in real time, joint action, or how the online effect compares with a physical crowd.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[digital-emotion-contagion]]`, `[[mcdougall-group-emotion]]`; claims: `[[emotional-contagion-through-feeds]]`, `[[network-contagion-of-obesity-and-happiness]]`, `[[parasocial-crowds-synchronize-like-physical-ones]]`; cases: `[[facebook-emotional-contagion-2014]]`; frontier: `[[hypothesis-network-level-feed-effects]]`; methods: `[[computational-social-science]]`; other notes: `[[coviello-2014-detecting-emotional-contagion]]`, `[[ferrara-2015-measuring-emotional-contagion]]`, `[[flick-2015-informed-consent-facebook]]`, `[[fowler-2008-spread-happiness]]`, `[[garcia-2019-collective-emotions-paris]]`, `[[goldenberg-2020-digital-emotion-contagion]]`, `[[jouhki-2016-facebook-experiment-research-ethics]]`, `[[kross-2019-counting-emotion-words]]`, `[[panger-2015-reassessing-facebook-experiment]]`, `[[rosenbusch-2019-emotion-transfer-youtube]]`, `[[shalizi-2011-homophily-contagion]]`, `[[verma-2014-expression-of-concern-kramer]]`.
