---
id: diffusion-of-innovations
type: model-card
title: Diffusion of innovations (Rogers)
branch: 4
grade: contested
sources: [rogers-2003-diffusion-innovations, greenhalgh-2004-diffusion-service-organizations, van-den-bulte-2001-medical-innovation-revisited, van-den-bulte-2004-contagion-income-heterogeneity, banerjee-2013-diffusion-microfinance, centola-2010-online-network-experiment, watts-2007-influentials, aral-2009-influence-homophily, wan-2025-reach-reinforcement, ugander-2012-structural-diversity, aral-2017-exercise-contagion, sultan-1990-meta-analysis-diffusion-models, beaman-2021-network-targeting, aral-2012-influential-susceptible, kim-2015-network-targeting-trial]
related: [bass-diffusion-model, cumulative-advantage, threshold-models, critical-mass, simple-versus-complex-contagion, network-degree-and-hubs, homophily, social-proof, tarde-imitation, informational-cascades]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7: the added sentences on ugander-2012, aral-2017, sultan-1990 (213 applications, 15 articles), beaman-2021, aral-2012 and kim-2015 (32 villages, highest-indegree seeds no better than random), each compared with its note. The line that no meta-analysis or preregistered test of the adopter categories is held was tried by grep and holds. Two ledger grade labels match. Sources verified and cited; wording_check 0 prose hits.", verdict: pass}
carryback_p8: {date: 2026-12-26, added: [ugander-2012-structural-diversity, aral-2017-exercise-contagion, sultan-1990-meta-analysis-diffusion-models, beaman-2021-network-targeting, aral-2012-influential-susceptible, kim-2015-network-targeting-trial], thin_lines_changed: 1}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: three sentences added to the Centola 2010 bullet in Evidence and one source added. Compared with the Method and Key findings of the wan-2025-reach-reinforcement note (verified; evidence_type theory) and with the abstract re-fetched at OpenAlex (doi 10.1073/pnas.2422892122, 200, not retracted): a model with probabilistic adoption and reinforcement; in most cases random networks spread behaviour as far as clustered ones or farther, even with reinforcement; no human data. The card states it as a model that disputes how general the experiment is, not as a failed replication. Grade contested unchanged. Grade labels: no mislabelled link. wording_check --offline --cross --paths: 0 prose hits in this file.", verdict: pass}
glossary: {adopter categories: "five labels for people sorted by how early they adopt, from innovators to laggards", S-curve: "cumulative adoption over time that starts slowly, speeds up, then levels off", perceived attributes: "features of an innovation as potential adopters see them, such as relative advantage", opinion leader: "a person whose example or advice others in a system follow more than average", pro-innovation bias: "the assumption that an innovation should be adopted by everyone"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "removed 'antibiotic' and 'four towns in the 1950s', not in an opened page"
    - "qualified the tetracycline reanalysis as a single observational reanalysis"
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - 'absence-triage-T1: X0089 (downstream)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1073/pnas.2422892122 (200): Wan abstract.'
  - Note wan-2025-reach-reinforcement read.
  changes:
  - 'Evidence, Centola 2010 bullet: added the later model that limits the clustered-network result when adoption is probabilistic; pointer to the contagion card.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - wan-2025-reach-reinforcement
---
## Claim
New ideas and products spread through a social system over time along an S-shaped curve, with people adopting at different moments, but the framework's causal story that interpersonal influence from opinion leaders drives the curve is only partly supported.

## Mechanism
The steps below are the framework as stated in [[rogers-2003-diffusion-innovations]]. They are a description, not a tested causal chain.
1. An innovation enters a social system. Few people know about it.
2. People judge it by its perceived attributes, such as relative advantage over what they use now.
3. A small group adopts first. Their timing sorts later adopters into five categories: innovators, early adopters, early majority, late majority, laggards.
4. News of the innovation travels by mass channels. The decision to adopt is said to depend more on interpersonal channels and on opinion leaders.
5. Each adoption adds one more visible example. Adoption speeds up.
6. The pool of non-adopters shrinks. Adoption slows. The cumulative count traces an S-curve.

The categories are cut-points on a continuous distribution of adoption times. They label; they do not explain.

## Boundary conditions
- The S-curve describes adoption after the fact. It does not say why any one person adopted.
- Inside organizations, spread depends on context beyond the traits of the innovation and the adopter ([[greenhalgh-2004-diffusion-service-organizations]]).
- Behaviours that need reinforcement from several contacts spread differently from plain information ([[centola-2010-online-network-experiment]]). See [[simple-versus-complex-contagion]].
- When advertising reaches everyone at once, the peer-influence step may add little ([[van-den-bulte-2001-medical-innovation-revisited]]).
- The framework assumes a one-way flow from change agent to receiver and assumes adoption is good. Both are known criticisms.

## Evidence
- [[rogers-2003-diffusion-innovations]]: a synthesis book, first published in 1962. It supplies the vocabulary. The library note records that the book itself was not opened, so it counts as history, not as evidence.
- [[greenhalgh-2004-diffusion-service-organizations]]: a systematic narrative review for health service organizations. It proposes a model and lists gaps. It pools no effect sizes and does not test the adopter categories.
- [[van-den-bulte-2004-contagion-income-heterogeneity]]: a meta-analysis of published Bass model fits. Variation in the fitted parameters across countries and products supports contagion in part and heterogeneity in part.
- [[banerjee-2013-diffusion-microfinance]]: a field study in 43 villages in India. The network centrality of the first informed people predicted later take-up. Participants were seven times as likely as non-participants to pass the news on. Seeding was not randomized.
- [[centola-2010-online-network-experiment]]: a controlled online experiment. A health behaviour spread further and faster in clustered networks than in random ones. A later model disputes how general this is: when adoption is probabilistic, random networks carry a behaviour at least as far as clustered ones in most of the conditions modelled, even with reinforcement ([[wan-2025-reach-reinforcement]]). No human data in that model. Two large observational studies cut against a plain count of adopting contacts ([[ugander-2012-structural-diversity]], [[aral-2017-exercise-contagion]]). See [[simple-versus-complex-contagion]].

No meta-analysis or preregistered test of the adopter categories or of the perceived attributes is in the library. The two held meta-analyses concern Bass parameters: the one above, which gives a mixed result, and an earlier pool of 213 applications from 15 articles ([[sultan-1990-meta-analysis-diffusion-models]]). The grade is therefore contested. The related ledger claims [[influencers-start-cascades]] and [[complex-contagion]] are both graded contested.

## Best counter-evidence
- [[van-den-bulte-2001-medical-innovation-revisited]] reanalysed the classic study of tetracycline adoption by doctors. Once drug makers' advertising was controlled, the contagion effect disappeared. A founding case for interpersonal influence does not hold on this reanalysis, which is one team's work on observational data.
- [[watts-2007-influentials]] is a simulation. Under most conditions tested, large cascades came from a critical mass of easily influenced people, not from opinion leaders. Field evidence since then points both ways. Choosing network-central farmers as first recipients mattered for getting a farm technique started across 200 Malawian villages ([[beaman-2021-network-targeting]]), and a randomized Facebook experiment found stable differences between people in influence ([[aral-2012-influential-susceptible]]). In a randomised trial in 32 Honduran villages, seeding the most connected villagers did no better than random seeding ([[kim-2015-network-targeting-trial]]). See [[network-degree-and-hubs]].
- [[banerjee-2013-diffusion-microfinance]] found that a neighbour's participation did not significantly change a household's decision once information passing was accounted for. Non-participants carried about one-third of the spread.
- [[aral-2009-influence-homophily]] found that earlier methods overestimated peer influence on one app's adoption by 300% to 700%.

## Rival explanations
- Independent people responding to the same signal. Advertising, price cuts or news reach everyone at once. Adoption then clusters in time with no copying.
- Selection, not influence. Friends are alike. Similar people adopt at similar times. Homophily explained more than 50% of apparent contagion in [[aral-2009-influence-homophily]]. See [[homophily]].
- Heterogeneity. People differ in income or readiness. As price falls or quality rises, they adopt in order of readiness. This alone yields an S-curve ([[van-den-bulte-2004-contagion-income-heterogeneity]]).

## Real example
Tetracycline, a new drug, spread among doctors. The original study read the adoption pattern as doctors copying colleagues. The 2001 reanalysis added advertising data and found aggressive marketing and no remaining contagion effect ([[van-den-bulte-2001-medical-innovation-revisited]]). The same curve supported two stories until the common outside influence was measured.

## How to use it
- Marketing: use the categories as a vocabulary for timing, not as fixed segments. Ask which perceived attribute blocks the next group.
- Marketing: seed position can matter ([[banerjee-2013-diffusion-microfinance]]). Much of the spread still runs through ordinary people.
- Sales: show real adoption by people the buyer counts as peers. Use real figures only. See [[social-proof]].
- Trading: an adoption S-curve describes users, not prices. Early readings of the ceiling are unreliable. See [[bass-diffusion-model]].

## How it fails or backfires
- Reading an S-curve as proof of word of mouth. Then money goes to influencers when advertising or price did the work.
- Treating the five categories as real types of people with fixed shares.
- Pro-innovation bias: counting non-adoption as a flaw in the person when the product is a poor fit.

## Diagnostic questions
1. What outside signal reached everyone at the same time: advertising, price, news?
2. Do adopters' contacts adopt more than matched people without adopter contacts?
3. Did readiness to adopt, such as income or need, change over the period?
4. Does adoption need one exposure or several?
5. Who informed the adopters: other adopters or non-adopters?
