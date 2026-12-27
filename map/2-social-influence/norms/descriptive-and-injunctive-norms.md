---
id: descriptive-and-injunctive-norms
type: model-card
title: Descriptive and injunctive norms
branch: 2
grade: contested
sources: [cialdini-1990-focus-theory, schultz-2007-power-social-norms, bergquist-2019-social-norms-field-meta, rhodes-2020-changing-norms, allcott-2011-social-norms-energy, allcott-2015-site-selection-bias, bohner-2014-towel-reuse-revisited, foxcroft-2015-social-norms-alcohol, allcott-2014-short-long-run, reintgen-kamphuisen-2026-dynamic-norms-meta, maier-2022-nudging-publication-bias, scheibehenne-2016-towel-reuse-synthesis, dellavigna-2022-rcts-to-scale, szaszi-2022-no-large-consistent-nudge-effects, goldstein-2008-room-viewpoint, bursztyn-2020-misperceived-norms, bursztyn-2022-misperceptions-about-others, mertens-2021-effectiveness-of-nudging]
related: [social-proof, normative-conformity, informational-conformity, dynamic-norms, pluralistic-ignorance, cialdini-principles, conformist-transmission]
status: verified
author_agent: theorist
reviewer_agent: skeptic
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 0345544 read in full. Compared with the notes: scheibehenne-2016 (seven towel studies, method disputed, inconclusive under other priors, text not read), dellavigna-2022 (126 trials, 1.4 against 8.7 points), szaszi-2022 (0.08 to 0.31; second letter near zero), goldstein-2008, bursztyn-2020 and 2022, reintgen-2026, now above the Grade paragraph. carryback.py at score 3 read. Wording check: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Downgrade solid to contested. The ledger claim social-proof-messaging-effects covers this card with the same sources and is contested; a card may not out-grade its ledger claim. The ledger asks for a bias-corrected pooled effect or a large preregistered multi-site trial before solid."
    - "Fixed: the Grade paragraph said no ledger claim covers the card. It now cites social-proof-messaging-effects."
    - "Fixed: added one counter-evidence bullet for the 2021 preregistered replication of the littering studies (n = 1,798, abstract re-fetched on OpenAlex), which reversed the single-piece-of-litter result."
    - "Numbers checked against source notes and re-fetched abstracts: 91 experiments and 227,730 participants, 110 articles, 600,000 households and 2.0 percent, 70 trials and 44,958 students, 111 trials and 8.6 million households, 724 and 204 observations."
    - "Orchestrator: log this downgrade in ledger/changelog.md."
glossary:
  descriptive norm: What most people in a group actually do.
  injunctive norm: What most people in a group approve or disapprove of.
  boomerang effect: A norm message that moves better-than-average people toward the worse average.
  norm salience: Whether attention is on a given norm at the moment of choice.
carryback_p8: {date: 2026-12-26, added: [allcott-2014-short-long-run, reintgen-kamphuisen-2026-dynamic-norms-meta, maier-2022-nudging-publication-bias], thin_lines_changed: 0, r2_sign: {date: 2026-12-27, added: [scheibehenne-2016-towel-reuse-synthesis, dellavigna-2022-rcts-to-scale, szaszi-2022-no-large-consistent-nudge-effects, goldstein-2008-room-viewpoint, bursztyn-2020-misperceived-norms, bursztyn-2022-misperceptions-about-others], thin_lines_changed: 0, changed: "disputed pooling of the towel studies, nudge-unit trials, second bias letter and the held approval-norm field experiment added; dynamic-norm bullet moved above the grade paragraph; grade untouched"}, r7_twins: {date: 2026-12-27, added: [mertens-2021-effectiveness-of-nudging], thin_lines_changed: 0, changed: "Publication-bias bullet: norm messages belong to the information category, and their own corrected average in the nudge pool added; grade untouched"}}
skeptic_twin_r7: {date: 2026-12-27, checked: "Nudge bullet against the mertens-2021 note, its correction notice (PMC9171817) and the reply (PMC9351449): 0.43, social reference 0.36 (0.27 to 0.46), 0.08 to 0.31. Units 13 to 14; contested stands. Sources, links and grade labels by script; wording_check offline: 0 prose hits", verdict: pass}
---
## Claim
Telling people what others do (descriptive norm) or approve of (injunctive norm) shifts their behaviour toward that norm by a small average amount, and only while attention is on the norm.

## Mechanism
1. A person faces a choice and is unsure what is sensible or acceptable.
2. A cue makes one norm salient. The cue can be a message ("most guests reuse towels") or the setting itself (a clean or a littered floor).
3. A descriptive cue works as a shortcut: if many do it, it is probably the effective thing to do. See [[informational-conformity]].
4. An injunctive cue works through expected approval or disapproval. See [[normative-conformity]].
5. The person moves toward the salient norm. A norm that nobody is attending to does little.
6. The two norms can conflict. "Many people litter here, please do not" states a bad descriptive norm and a good injunctive norm at once. The descriptive half can win.

## Boundary conditions
- The supported part is the small average effect of norm messages against no message. The evidence does not cover the claim that norm wording beats any other good request.
- Effects are larger for people far from the norm on the costly side, such as heavy energy users.
- Effects shrink in less receptive populations and when baseline compliance is already high.
- The reference group matters. The evidence that closer groups work better is inconsistent across replications.

## Evidence
- Founding study: five field experiments on littering. Behaviour followed whichever norm had been made salient. The abstract gives no effect sizes. [[cialdini-1990-focus-theory]]
- Meta-analysis of field experiments: 91 experiments, 227,730 participants, pro-environmental behaviour. Norm messages beat no-treatment controls. No pooled effect size was verified. [[bergquist-2019-social-norms-field-meta]]
- Independent meta-analysis across health, drinking and other topics: 110 articles. Norm manipulations worked across outcomes. Effects tended to be small and varied a lot. Injunctive norms may do more than had been thought. [[rhodes-2020-changing-norms]]
- Large randomised field programmes: letters comparing a household with its neighbours, about 600,000 households. Average energy use fell 2.0%. The top tenth of users cut 6.3%, the bottom tenth 0.3%. [[allcott-2011-social-norms-energy]]
- Persistence in the same programme: early reports produced a cycle of action and backsliding. When reports stopped after two years, the effect decayed at 10% to 20% a year. Same data source as the study above, so not an independent check. The claim's "only while attention is on the norm" fits one-off messages better than two years of repeated mailings. [[allcott-2014-short-long-run]]
- Boomerang: in a smaller field experiment, a bare descriptive message made low users consume more. An approval signal removed that shift. [[schultz-2007-power-social-norms]]
- A meta-analysis of the newer dynamic form of norm messages found very small effects on pro-environmental behaviour, r = .03 to .10, and found that a descriptive plus an injunctive appeal beat a descriptive appeal alone. [[reintgen-kamphuisen-2026-dynamic-norms-meta]] See [[dynamic-norms]].
- Approval alone: in Saudi Arabia, most men backed women working outside the home and underestimated how many others did. Men who were told the true figure became more willing to help their wives look for work, and months later the wives had applied more often. One country, one norm. [[bursztyn-2020-misperceived-norms]] The same first author's review finds that such corrections often change behaviour only right after the message. [[bursztyn-2022-misperceptions-about-others]]

Grade: contested, matching the ledger claim [[social-proof-messaging-effects]], which rests on the same sources. Two independent meta-analyses and a separate large randomised programme agree that norm information moves behaviour a little. Neither pooled effect was verified against publication bias, which is the ledger's condition for solid.

## Best counter-evidence
- Publication bias in the wider nudge literature: a reanalysis of a large nudge meta-analysis cut the pooled effect from d = 0.43 to d = 0.04 (interval 0.00 to 0.14) after adjustment. Evidence against an average effect was clear for information nudges, the category that norm messages belong to. The reanalysis gives norm messages no figure of their own; in the pool itself they averaged d = 0.36 (interval 0.27 to 0.46) after a publisher correction and before any bias adjustment. [[mertens-2021-effectiveness-of-nudging]] The authors of the reanalysis call the overall evidence undecided, and bias corrections can over-correct. It does not re-pool the norm meta-analyses cited here. [[maier-2022-nudging-publication-bias]] The pool's own authors put the average between d = 0.08 and 0.31, depending on how strong the bias is, and a second team's letter also lands near zero. [[szaszi-2022-no-large-consistent-nudge-effects]] Small is not zero: 126 trials run by two United States nudge units averaged 1.4 percentage points, against 8.7 in academic journals. [[dellavigna-2022-rcts-to-scale]]
- A Cochrane review of 70 trials with 44,958 students found that drinking-norm feedback moved outcomes by standardised mean differences of -0.06 to -0.21 at four months or more. The authors judged that too small to matter. [[foxcroft-2015-social-norms-alcohol]]
- A preregistered replication of the littering studies (total n = 1,798) confirmed less littering in clean settings but reversed the single-piece-of-litter result. See the replication section of [[cialdini-1990-focus-theory]].
- A German replication of the hotel towel experiments (724 and 204 observations) found that norm signs beat no sign but did not beat a plain environmental appeal, as the United States original had reported. [[bohner-2014-towel-reuse-revisited]] [[goldstein-2008-room-viewpoint]] A Bayesian pooling of seven towel studies, both of these included, was presented as favouring a norm effect. Its method is disputed: a 2017 comment says Bayes factors from pooled data do not replace a Bayesian meta-analysis, and by the authors' own reply slightly different priors leave the evidence inconclusive. Its text was not read. [[scheibehenne-2016-towel-reuse-synthesis]]
- Across 111 energy-report trials covering 8.6 million households, results from the first 10 sites substantially overstated effects at later sites. [[allcott-2015-site-selection-bias]]
- In the large energy programme, the injunctive categories did not significantly hold back low users. The boomerang remedy is therefore less certain than the original study suggests. [[allcott-2011-social-norms-energy]]

## Rival explanations
- Any reminder works. Part of the effect is attention to the behaviour, not the norm content. The towel replication supports this reading.
- Independent people responding to the same signal. The message may carry plain information ("this action is cheap and feasible") that each person uses alone, with no social pressure.
- Selection, not influence. Early trial sites and heavy users were chosen because they respond. Measured effects describe them, not the general population.

## Real example
United States utilities mailed Home Energy Reports that compared each household's electricity use with its neighbours'. Randomised evaluation found an average cut of 2.0%, equal to the effect of a short-run price rise of 11% to 20%. Later rollouts to other utilities produced smaller effects than the first sites predicted.

## How to use it
- Marketing and sales: state true figures about what comparable customers do. Use real data only. Fabricated social proof is out of scope and is fraud.
- Align the two norms. Never advertise that the unwanted behaviour is common.
- Add an approval signal when part of the audience already does better than the average.
- Trading: published positioning and flow figures act as descriptive norms for investors. Expect a small pull toward the reported majority, strongest among uncertain participants. This describes a tendency, not a signal to act on.

## How it fails or backfires
- Boomerang: people who were better than the norm drift toward it.
- Normalising the problem: "so many people do X" teaches that X is normal.
- Ceiling: when most people already comply, a norm message adds little.
- Scale-up: effects from keen early sites do not transfer in full.

## Diagnostic questions
1. Which norm is salient at the moment of choice: what people do or what people approve?
2. Do the two norms point the same way in this setting?
3. Who is already better than the stated average, and what will the message do to them?
4. Is the comparison against no message, or against another well-written request?
5. Was the audience selected because it was likely to respond?
