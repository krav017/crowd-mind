---
id: payoff-biased-learning
type: model-card
title: Payoff-biased learning
branch: 5
grade: contested
sources: [schlag-1998-why-imitate, mcelreath-2008-payoff-frequency-strategies, molleman-2014-learning-strategy-differences, morgan-2012-social-learning, atkisson-2012-prestige-arrowheads, deffner-2020-dynamic-social-learning, brand-2020-prestige-online, chellappoo-2020-rethinking-prestige]
related: [prestige-bias, conformist-transmission, informational-cascades, diffusion-of-innovations, retail-herding, cumulative-advantage, social-proof, wisdom-of-crowds, attention-driven-trading]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 and 884960f. Sign-5 fail cured: the abstract of Cruz y Celis Peniche 2024 (OpenAlex, 10.1163/15685373-12340196) opened today; the card now gives its direction, equivalence with direct payoff bias only under a high correlation of cues and payoffs. brand-2020, atkisson-2012, mcelreath-2008, molleman-2014 and chellappoo-2020 lines match their notes. Watson 2021 abstract opened: payoff bias found, effect called small. Carryback at score 3 read. wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  payoff-biased learning: Choosing whom or what to copy by the observed results, also called success-biased copying.
  proportional imitation: Copying a better performer with a probability that grows with the size of the payoff gap.
  decision-based learner: A person who attends to what others do and disregards how they fared.
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Grade contested stands. Two independent labs (McElreath 2008, Molleman 2014) each supply one primary study; no replication, meta-analysis or large preregistered study. No ledger claim is specific to this model, so the card out-grades nothing."
    - "Abstracts of McElreath 2008 (Crossref, OpenAlex), Molleman 2014 (PubMed) and Schlag 1998 (RePEc) re-fetched. The only number, 237, traces to the Deffner abstract."
    - "Fix: one boundary bullet credited payoff copying with a finding that Morgan 2012 and Atkisson 2012 report for social learning in general. Sentence corrected."
    - "Fix: 'virtual' removed from the real example; the opened abstract does not say it."
    - "Red-team re-audit 2026-12-13, verdict minor, two fixes. (1) Mechanism step 6 gave an order, payoffs first and frequency second, that the McElreath abstract does not state. Order removed. (2) A boundary bullet asserted that learners fall back on counts or prestige with no source. Marked as an inference. Abstracts of McElreath 2008, Molleman 2014, Schlag 1998, Atkisson 2012, Morgan 2012 and Deffner 2020 re-fetched; the real example matches the Atkisson abstract. Two more fixes in the same pass. (3) 'laboratory' removed from the Molleman bullet; the abstract says only that the work is experimental. (4) The Watson 2021 small-effect result, recorded in the Schlag note and re-opened on OpenAlex, was missing from the counter-evidence; added."
    - "Not in the library yet: Watson et al. 2021 (DOI 10.3390/g12040089) supports payoff bias but calls the effect small, and Mesoudi 2011 (DOI 10.1016/j.evolhumbehav.2010.12.001) says by its title that payoff copying is underused. Request to librarian for source notes."
    - "Request to skeptic and librarian: a ledger claim specific to payoff-biased learning. No buy or sell instruction; return chasing is described as a mechanism only."
carryback_p8: {date: 2026-12-26, added: [brand-2020-prestige-online, chellappoo-2020-rethinking-prestige], thin_lines_changed: 1, r2_sign5: {date: 2026-12-27, added: [], thin_lines_changed: 1, changed: "direction of the 2024 modelling paper corrected from its abstract (10.1163/15685373-12340196, opened 2026-12-27): the equivalence with direct payoff bias needs a high correlation"}}
---
## Claim
Some people choose what to copy by the results they see others get, and when many do so, better-paying options spread through the group; many people use the rule only partly or not at all.

## Mechanism
1. A learner tries an option and sees its payoff.
2. The learner observes another person's option and that person's payoff.
3. The learner compares. If the other did better, the learner may switch.
4. In the formal rule, the chance of switching grows in step with the payoff gap. The learner never copies a worse performer [[schlag-1998-why-imitate]].
5. Across a population, options that pay more gain users each round. The aggregate moves approximately like the replicator dynamic, the way fitter types spread under selection [[schlag-1998-why-imitate]].
6. In practice people often layer rules, using both the average payoffs they observe and how common an option is [[mcelreath-2008-payoff-frequency-strategies]]. The opened abstract does not say which comes first.

## Boundary conditions
- Payoffs must be visible and comparable. With hidden or delayed results the rule has nothing to work on. Learners then have only other cues, such as counts or prestige. This follows from the rule's definition; no source in the library tests it. See [[conformist-transmission]] and [[prestige-bias]].
- Observed payoffs must reflect the option, not luck. With noisy payoffs and few observations, the rule chases lucky outcomes.
- Not universal. A recognisable group of people disregards payoffs and watches only behaviour, and keeps that style across contexts [[molleman-2014-learning-strategy-differences]].
- Social information in general is used more when the learner's own results are poor and when learning alone is costly [[morgan-2012-social-learning]], [[atkisson-2012-prestige-arrowheads]]. Neither abstract isolates payoff copying on this point.

## Evidence
- [[schlag-1998-why-imitate]]: mathematical theory from economics. Among limited-memory rules that improve expected payoffs under any payoff distribution, proportional imitation of better performers is the best. These are proofs, not measurements.
- [[mcelreath-2008-payoff-frequency-strategies]]: an evolutionary model plus a group experiment in which social information came from the participants' own choices. Most participants appeared to use a layered strategy drawing on average observed payoffs and on frequencies.
- [[molleman-2014-learning-strategy-differences]]: experiments from an independent lab. Payoff-based learners attended to peers' success. Decision-based learners did not.
- [[morgan-2012-social-learning]]: use of social information depended on how well the subject and the demonstrators had performed, in the adaptive direction.
- [[deffner-2020-dynamic-social-learning]]: preregistered, 237 participants. After a change, people gave more weight to experienced group members. Experience is a proxy for success, so this is indirect support.

McElreath and Molleman are independent labs, but each is a single primary study. No replication, meta-analysis or large preregistered study is in the library. No effect sizes are verified. No ledger claim is specific to this model. The nearest, [[conformist-and-prestige-biased-learning]], is graded contested and treats payoff copying as the baseline that the other two rules are measured against.

## Best counter-evidence
- [[molleman-2014-learning-strategy-differences]]: some people ignored payoff information that was available to them. Payoff copying is a strategy of some, not a human constant.
- [[atkisson-2012-prestige-arrowheads]]: participants used a prestige cue as much as a success cue although the success cue was the more useful one in that task. People underuse payoff information. Two held notes limit this reading. A later online quiz from the same research group found prestige cues used when direct success information was missing, which sits uneasily with equal use here [[brand-2020-prestige-online]]. A critique from outside those labs argues that time spent looking at a model is not prestige in the ordinary sense [[chellappoo-2020-rethinking-prestige]].
- [[mcelreath-2008-payoff-frequency-strategies]]: pure payoff copying was not the modal strategy; most mixed in frequency information.
- Size. An online social dilemma experiment (Watson and colleagues 2021) found payoff bias but called the effect small next to people's general tendency to cooperate. It has no source note yet; it is recorded in the replication section of [[schlag-1998-why-imitate]]. That section also records a 2011 paper by Mesoudi whose title calls payoff-biased learning adaptive but underused; only its record was opened.

## Rival explanations
- Independent people responding to the same signal. Each person learns from their own trials that an option pays. All converge without watching anyone.
- Selection, not influence. Users of a worse option quit, fail or leave. The better option's share rises although nobody switched.
- Prestige or popularity copying. Success, fame and adoption counts move together, so the learner may be following attention or numbers. See [[prestige-bias]]. The [[chellappoo-2020-rethinking-prestige]] note records a 2024 modelling paper on the formal side (Cruz y Celis Peniche, doi 10.1163/15685373-12340196; abstract opened 2026-12-27; no source note yet). It argues that existing models of prestige and success bias carry assumptions that make them act like copying payoffs directly. The two are equivalent, and such copying can be called adaptive, only where success or prestige cues track the model's payoffs closely.
- Survivor display. Only winners show their results, so observers copy what is displayed, not what pays on average.

## Real example
In the arrowhead experiment by Atkisson and colleagues, adults designed arrowheads in a laboratory task and were scored on hunting returns in calories. They could learn alone or copy a model, and they could see both how successful a model was and how much attention it had drawn. People turned to copying most when their own returns were poor. They used success information, but no more than prestige information, although success was the better guide [[atkisson-2012-prestige-arrowheads]].

## How to use it
- Marketing and sales: where buyers can compare results, show real, checkable outcomes from users in conditions like the buyer's. Case results with full context serve payoff-based learners. Counts and endorsements serve the decision-based group.
- Trading: this is the mechanism of return chasing. Visible recent gains attract copiers, and the copied result may be luck. See [[retail-herding]] and [[attention-driven-trading]].
- Forecasting: estimate the mix. A crowd with few payoff watchers adopts a better option slowly.

## How it fails or backfires
- Luck copying. Short, noisy track records make lucky people look skilled.
- Survivorship. Losers are silent, so displayed payoffs overstate the option.
- Crowding. If the payoff falls as more people adopt, late copiers get less than the result they copied.
- Faked results. Staged returns or testimonials are fabricated proof. They are out of scope here and are listed so they can be detected.

## Diagnostic questions
1. Could adopters see other people's results, or only their choices?
2. Did switching rise with the size of the visible payoff gap?
3. How many observations stand behind the displayed result, and are losers visible too?
4. Did the option's share grow by switching or by the exit of users of the alternatives?
5. What share of this crowd watches payoffs and what share watches only behaviour?
