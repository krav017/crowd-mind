---
id: cialdini-principles
type: model-card
title: Cialdini's principles of influence
branch: 2
grade: contested
sources: [cialdini-2021-influence, genschow-2021-door-in-the-face-replication, feeley-2012-door-in-the-face-meta, barton-2022-scarcity-meta, wilson-1993-source-effects-meta, goldstein-2008-room-viewpoint, bohner-2014-towel-reuse-revisited, kalla-2018-minimal-persuasive-effects, bergquist-2019-social-norms-field-meta, maier-2022-nudging-publication-bias, coppock-2020-political-advertising, shapiro-2021-tv-advertising, scheibehenne-2016-towel-reuse-synthesis, rhodes-2020-changing-norms, dellavigna-2022-rcts-to-scale, balliet-2014-ingroup-favoritism-meta, haslam-2012-contesting-conformity, kalla-2020-exclusionary-attitudes, szaszi-2022-no-large-consistent-nudge-effects]
related: [social-proof, source-credibility, elaboration-likelihood-model, inoculation-theory, descriptive-and-injunctive-norms, obedience-to-authority, heuristics-and-biases, epistemic-vigilance, shared-fate, loss-aversion-model]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. The 2025 door-in-the-face update recorded in the feeley-2012 note was checked against its abstract at OpenAlex: r = .14 over 89 and r = .08 over 53, behavioural effects larger in later work, not retracted. Compared with the notes: wilson-1993 (9% and 16%), barton-2022, balliet-2014 (.32), haslam-2012, kalla-2020 (.04 to .08), rhodes-2020 with the Melnyk pool it records, scheibehenne-2016, dellavigna-2022, szaszi-2022. The count of four principles was recounted. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
glossary:
  compliance cue: A feature of a request, such as a gift or a deadline, that raises the chance of a yes without adding a reason.
  door-in-the-face: Asking for something large, taking the refusal, then asking for the smaller thing actually wanted.
  verbal compliance: Saying yes to a request, as distinct from later carrying it out.
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "All eight cited notes are verified: true and status: verified after this batch."
    - "Abstracts re-fetched: Genschow 2021 and Feeley 2012 (OpenAlex). r = .126 (k = 78), r = .052 (k = 39), 416 effect sizes, 131 studies, 9% and 16%, 724 and 204 observations, 40 and nine experiments all trace to verified notes."
    - "Grade contested holds: the founding source is an unopened trade book, pooled support exists for two of seven principles only, and the related ledger claims are contested or dead."
    - "Counter-evidence is fair: the behavioural null and the rival social responsibility account are stated in numbers. Ethics and no-trading-advice rules are met. Ten sections, three rivals, five diagnostic questions."
carryback_p8: {date: 2026-12-26, added: [bergquist-2019-social-norms-field-meta, maier-2022-nudging-publication-bias, coppock-2020-political-advertising, shapiro-2021-tv-advertising], thin_lines_changed: 1, r2_sign: {date: 2026-12-27, added: [scheibehenne-2016-towel-reuse-synthesis, rhodes-2020-changing-norms, dellavigna-2022-rcts-to-scale, balliet-2014-ingroup-favoritism-meta, haslam-2012-contesting-conformity, kalla-2020-exclusionary-attitudes, szaszi-2022-no-large-consistent-nudge-effects], thin_lines_changed: 1, changed: "2012 behavioural null dated and set against the recorded 2025 follow-up; harder-request limit marked unsettled; significant-only caveat kept to the 9% figure; disputed towel pooling, second norm pool and nudge-unit trials added; count of principles with pooled support is four; grade untouched; conversation experiments by the campaign-contact authors added; range given by the nudge pool's own authors added"}}
---
## Claim
A short list of cues (reciprocation, commitment, social proof, liking, authority, scarcity, unity) raises agreement to requests, but each cue has its own evidence record and most measured effects are small.

## Mechanism
1. A person gets a request and has little time or motive to weigh it in full.
2. The person falls back on a shortcut that is usually sound: repay favours, stay consistent, do what similar people do, trust experts, value what is running out, help people who are "one of us".
3. The requester adds a cue that triggers one shortcut. A concession triggers reciprocation. A deadline triggers scarcity.
4. The cue raises the chance of a yes. It adds no new argument about the offer.
5. The shortcut is general, so the cue should work across products and causes. [[cialdini-2021-influence]]

The list is a taxonomy, not one theory. Each principle stands or falls alone.

## Boundary conditions
- Works best for cheap, quick choices. See [[elaboration-likelihood-model]].
- Whether cues shrink as requests get harder is not settled. The 2025 door-in-the-face follow-up, recorded in the note, reports larger effects on spoken agreement where fewer people agreed without the technique (abstract opened 2026-12-27). The 2012 review seems to report the opposite, but its abstract can be read either way. [[feeley-2012-door-in-the-face-meta]]
- Verbal agreement moves more than later action.
- The best scarcity cue depends on the product type. [[barton-2022-scarcity-meta]]
- The library holds no pooled evidence that commitment, liking or unity raises compliance (searched 2026-12-27: library for foot-in-the-door, commitment, liking and unity; no meta-analysis of requests found). The nearest for unity is a pool of cooperation games, where people favoured their own group by d = 0.32. That is a game with partners, not a request. [[balliet-2014-ingroup-favoritism-meta]]

## Evidence
- Reciprocation: a direct replication of the 1975 door-in-the-face study, 45 years later and on another continent, found compliance rates close to the original. A refused large request beat both the target request alone and a small-request-first control. [[genschow-2021-door-in-the-face-replication]]
- Reciprocation, pooled: verbal compliance r = .126 across k = 78 cases. The note records a 2025 follow-up by the same first author, with no note of its own, that gives r = .14 across 89 comparisons. [[feeley-2012-door-in-the-face-meta]]
- Scarcity: a meta-analysis pooled 131 studies with 416 effect sizes and found that scarcity cues generally raise purchase intentions. No pooled effect size was verified. [[barton-2022-scarcity-meta]]
- Authority: source manipulations explained 9% of variance on average, a figure from studies with significant results only. Expert against non-expert sources did best, at 16%. [[wilson-1993-source-effects-meta]] See [[source-credibility]]. The book also leans on Milgram, whose interpretation is contested. [[haslam-2012-contesting-conformity]] See [[obedience-to-authority]].
- Social proof: hotel signs saying most guests reuse towels beat the standard environmental sign in two field experiments. [[goldstein-2008-room-viewpoint]] See [[social-proof]].
- Social proof, pooled: across 91 field experiments with 227,730 participants, norm messages beat no-treatment controls on pro-environmental behaviour. The comparison is against no message, the easier test, and no pooled effect size was verified. [[bergquist-2019-social-norms-field-meta]] An independent pool of 110 articles on several topics found effects that tended to be small and varied a lot. [[rhodes-2020-changing-norms]] The book's note also records a meta-analysis of 297 studies, with no note of its own, in which descriptive norms acted on behaviour more than injunctive norms did.

Grade: contested. The founding source is a trade book whose text was not opened. Four principles have pooled support (reciprocation, scarcity, authority, social proof), and the pooled effects are small, unsized or drawn from significant results only. The related ledger claims are no higher: [[social-proof-messaging-effects]] and [[nudges-reliably-change-behaviour]] are contested, and [[mass-persuasion-is-easy]] is dead.

## Best counter-evidence
- The same door-in-the-face meta-analysis found behavioural compliance at r = .052 across k = 39 cases, not significant. The note records that the 2025 follow-up gives r = .08 across 53 behavioural comparisons, now significant and growing over time. So the 2012 null is not final, though the effect on behaviour is still smaller than the effect on a spoken yes. The authors of the 2012 review favour a social responsibility account over reciprocity. [[feeley-2012-door-in-the-face-meta]]
- The towel result did not replicate cleanly. In two German hotels (724 and 204 observations) norm signs beat no sign but not the plain environmental sign. [[bohner-2014-towel-reuse-revisited]] A Bayesian pooling of seven towel studies, the original and this one included, was presented as favouring a norm effect. Its method is disputed, and by the authors' own reply slightly different priors leave the evidence inconclusive. Its text was not read. [[scheibehenne-2016-towel-reuse-synthesis]]
- The scarcity outcome is stated intention, not sales, and whether the pooled estimate survives a publication-bias correction was not verified. [[barton-2022-scarcity-meta]] In the neighbouring nudge literature such a correction cut a pooled d of 0.43 to 0.04; the authors call the overall evidence undecided. [[maier-2022-nudging-publication-bias]] The pool's own authors put the average between d = 0.08 and 0.31, depending on how strong the bias is, and a second team's letter also lands near zero. [[szaszi-2022-no-large-consistent-nudge-effects]] Trials run by two United States nudge units averaged 1.4 percentage points against 8.7 in academic journals, small and not zero. [[dellavigna-2022-rcts-to-scale]] The authority figure excludes null results. [[wilson-1993-source-effects-meta]]
- In the field, 40 earlier experiments and nine new ones on campaign contact averaged zero effect on candidate choice in United States general elections. [[kalla-2018-minimal-persuasive-effects]] The same authors later got small lasting attitude shifts, d = 0.04 to 0.08, from two-way talks that traded personal stories; arguments alone did nothing. [[kalla-2020-exclusionary-attitudes]] A different team's survey experiments on political advertisements found small average effects with little variation behind them. [[coppock-2020-political-advertising]] Its note records a 2026 Canadian repeat, with no note of its own, that also found very small effects.
- In commerce, a study of television advertising for 288 established brands found elasticities well below the earlier literature and a negative marginal return for more than 80% of brands. The data are observational. It tests advertising in general, not any single cue. [[shapiro-2021-tv-advertising]]

## Rival explanations
- Any second request works. Asking twice, or simply paying attention to the person, may raise compliance. The replication's small-request-first control argues against this for door-in-the-face.
- Independent people responding to the same signal. A scarcity or popularity cue can carry real information about quality. Each buyer may reason alone from that information, with no shortcut being exploited.
- Selection, not influence. Published studies and book anecdotes are the cases that worked. Customers who respond to a deadline offer may be those who were about to buy anyway.

## Real example
In 1975 Cialdini and colleagues asked people for a large favour, were refused, then asked for a smaller one. Compliance with the smaller request rose. In 2021 a team led by Oliver Genschow ran the same three-condition procedure again in another country and found compliance rates about as high as the original. The outcome in both was a spoken yes.

## How to use it
- Marketing and sales: use the list as a checklist of true things to state. Match the scarcity cue to the product: demand-based for utilitarian goods, supply-based for experiences, time-based for high-involvement goods. False scarcity and invented social proof are deception and out of scope.
- Expect a small lift on intentions and a smaller one on behaviour. Test against a plain, well-written request, not against nothing.
- Trading: read "limited allocation", "selling fast" and expert endorsements in promotions as cues, not as information about value.

## How it fails or backfires
- Stacked cues read as pressure, and vigilant audiences discount the sender. See [[epistemic-vigilance]].
- A yes obtained by a cue may not be followed by action.
- A social-proof figure that is low tells people the behaviour is rare.
- A scarcity claim that proves false costs trust in every later message.

## Diagnostic questions
1. Which cue is present, and does it add any reason to accept the offer?
2. Is the measured outcome a spoken yes, a stated intention or real behaviour?
3. Would a plain request have done as well? Was that comparison run?
4. Is the cue true? Can the stock limit, the customer count or the credential be checked?
5. How costly is the choice for the target? Do not assume the cue holds for a costly one; the evidence on that point is split.
