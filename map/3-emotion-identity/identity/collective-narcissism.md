---
id: collective-narcissism
type: model-card
title: Collective narcissism
branch: 3
grade: contested
sources: [golec-de-zavala-2009-collective-narcissism, sternisko-2021-national-narcissism, fatfouta-2021-collective-narcissism-replication, brewer-1999-ingroup-love, balliet-2014-ingroup-favoritism-meta]
related: [ingroup-and-outgroup, identity-fusion, social-identity-theory, conspiracy-belief, misinformation-spread, moral-outrage, demagoguery, affective-polarization, significance-quest, status-seeking, propaganda]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Real example and the matching Evidence bullet: readiness to share conspiracy theories is tied to the two national surveys that measured it, and the 56-country data to belief only (full text of Sternisko 2021, Study 3 Measures and General Discussion); grade untouched"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "Evidence and Real example against the OpenAlex abstract and the full text of Sternisko 2021 in the auditor's saved copy of 2026-12-28 (PMC answered with a captcha on 2026-12-30): Hypotheses, Study 3 Measures, General Discussion. Belief was linked in Studies 1 to 3; sharing was measured and linked in Studies 1 and 2 only", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [balliet-2014-ingroup-favoritism-meta], thin_lines_changed: 1}
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: the balliet-2014 sentence matches its note (favouring the in-group, not harming the out-group); the 2022 review by the founding author is worded as the golec-de-zavala-2009 note records it, in-house and with no pooled number (abstract re-opened on OpenAlex). Absence lines tried by library grep for narcissism: no independent meta-analysis is held and the only replication is the failed one. Two outside meta-analyses of conspiracy belief (Psychological Bulletin 2023 and 2025, abstracts opened on OpenAlex) do not name collective narcissism in the abstract, so they do not change the line. Same-network line holds: one author sits on both supporting papers. Sources all verified and cited; wording check clean.", verdict: pass}
glossary:
  collective narcissism: The belief that one's group is exceptional and is not given the recognition it is owed.
  national narcissism: Collective narcissism with the nation as the group.
  mask model: The idea that loud group pride covers hidden doubt about the group's worth.
  implicit group esteem: A person's automatic evaluation of their group, measured with reaction-time tasks.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. The two supporting papers share an author; the only independent replication is a failed one, on the mask sub-claim. No ledger claim exists yet; the skeptic owes one."
    - "Abstracts of Golec de Zavala 2009 and Sternisko 2021 re-fetched on OpenAlex; Fatfouta 2021 on Semantic Scholar. N = 950, N = 50,757, 56 countries and N = 481 match."
    - "OpenAlex search found one meta-analytic review, by the founding author (DOI 10.1016/j.copsyc.2022.101360). It is in-house and does not lift the grade."
    - "No fix needed. The failed mask model is stated plainly and the null is not overstated."
---
## Claim
People who believe their group is great and denied its due recognition report more perceived threat from other groups, more hostility toward them and more belief in conspiracy stories, but the evidence is correlational and from one research network, and the idea that this pride hides secret doubt failed a preregistered test.

## Mechanism
1. A person holds an inflated view of the group and is emotionally invested in others acknowledging it. [[golec-de-zavala-2009-collective-narcissism]]
2. Outside recognition never matches the claim. The person watches for slights.
3. Ambiguous acts by outsiders are read as insults or threats to the group.
4. Perceived threat and insult then carry the link to support for aggression and to unwillingness to forgive. [[golec-de-zavala-2009-collective-narcissism]]
5. In a crisis, stories that blame hostile outsiders fit this outlook. Belief in them, and readiness to pass them on, are higher. [[sternisko-2021-national-narcissism]]

The founding paper added a deeper step: the pride compensates for a low automatic evaluation of the group. That step is not supported. The order of steps is theory. The data are cross-sectional.

## Boundary conditions
- The construct is separate from plain attachment to a group. Group love does not imply hostility to outsiders. [[brewer-1999-ingroup-love]] A meta-analysis of cooperation experiments supports the split for behaviour: the gap between groups came from favouring the in-group, not from harming the out-group. [[balliet-2014-ingroup-favoritism-meta]]
- Outcomes are attitudes, beliefs and stated intentions. None is observed behaviour.
- The trait may not be one thing. A replication found distinct agentic and communal forms. [[fatfouta-2021-collective-narcissism-replication]]

## Evidence
- Founding paper: five studies that build and validate a scale. Collective narcissism predicted intergroup aggressiveness, and individual narcissism did not. It predicted perceived threat, unwillingness to forgive and preference for military aggression beyond three related traits. No sample or effect sizes in the abstract. [[golec-de-zavala-2009-collective-narcissism]]
- Large correlational test: two national surveys in the United States and United Kingdom with a combined N of 950, and a secondary analysis of a 56-country dataset with N = 50,757. National narcissism was positively linked to belief in COVID-19 conspiracy theories in all three samples, and to readiness to spread them in the two national surveys, the only ones that measured it. No effect sizes in the abstract. [[sternisko-2021-national-narcissism]]
- Preregistered replication, N = 481, by an independent team: the low implicit group esteem result of the founding paper did not replicate. [[fatfouta-2021-collective-narcissism-replication]]

Grade: contested. The two supporting papers share an author and count as one network. The only replication in the library is a failed one, on a sub-claim. No independent meta-analysis is in the library. The founding note records a 2022 review led by the founding author that reports meta-analytic support for the conspiracy link and says the link varies with the content of the theory; it is in-house, has no source note, and its abstract gives no pooled number. The link to hostile and conspiratorial beliefs is contested. The hidden-insecurity mechanism is unsupported. No ledger claim exists yet.

## Best counter-evidence
- The mask model failed. A preregistered study larger than the original did not reproduce the low implicit group esteem result. Before it, only one published study had shown that split. Implicit measures have reliability limits, so the null is not final proof. [[fatfouta-2021-collective-narcissism-replication]]
- Every link is correlational.
- Scale and outcomes are close in meaning: missing recognition on one side, threat from outsiders on the other. That can inflate the link.

## Rival explanations
- Real grievance. Members of a badly treated group will agree that it lacks recognition and will distrust outsiders. That is an accurate report, not a trait.
- Independent people responding to the same signal. In a crisis, citizens hear the same leaders and media blame outsiders. Each person can take up both the pride and the conspiracy story from that source.
- Selection, not influence. People prone to suspicion may be drawn to grandiose group stories and to conspiracy stories alike.
- A known trait relabelled. The founding paper controlled for three related traits. No independent pooled test of that is in the library.

## Real example
The COVID-19 pandemic. In survey answers from 50,757 people in 56 countries, those who scored higher on national narcissism reported more belief in conspiracy theories about the virus. That dataset did not ask about sharing them (open full text, Study 3, Measures). Readiness to share was measured only in the two national surveys, one American and one British (combined N = 950), where it also rose with national narcissism. Belief in those theories went with fewer health behaviours. The outcome is what people said, not what they did. [[sternisko-2021-national-narcissism]]

## How to use it
- Detection: rhetoric that pairs "we are the greatest" with "they refuse to respect us" is the signature. See [[demagoguery]] and [[propaganda]].
- Risk communication: in a crisis, expect conspiracy uptake to be higher where this outlook is common. Respect the group without flattering it, and do not hand it an outside culprit. See [[conspiracy-belief]] and [[prebunking]].
- Marketing: pride in a real shared achievement is legitimate. Selling on invented disrespect is out of scope.

## How it fails or backfires
- Used as an insult. Calling opponents collective narcissists supplies the very slight the model says they watch for.
- Applied to individuals. A survey correlation does not diagnose a person.
- Treating real grievance as pathology. That feeds the sense of disrespect.
- Assuming hidden insecurity. The mask model is not supported.

## Diagnostic questions
1. Does the group's talk combine greatness with a complaint about missing recognition?
2. Are neutral or ambiguous acts by outsiders described as insults?
3. Is there a real record of mistreatment that would explain the complaint?
4. Did the hostility or the conspiracy story come from a leader or outlet that everyone in the group follows?
5. Is the evidence observed behaviour or survey answers?
6. Does plain group attachment, without the grievance, predict the same outcome?
