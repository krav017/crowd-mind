---
id: seed-adoption-of-a-costly-behaviour
type: playbook
title: "Seed adoption of a costly behaviour"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-27
r6_p8: {date: 2026-12-27, changed: "When to use: the network half is stated as one experiment from one lab with no replication with people found, the exercise result carries its change of sign, and the two seeding trials are described apart (exposures per farmer not randomized in one; in the other the number of treated contacts fully random only in the randomly targeted buildings, a secondary analysis), as the alexander-2022 note and the synthesis have it; Step 5: the strong influencer form now has its one near test with its limits, and the mixed seeding trials, from the claim as it stands; Step 9: the second group's minority is named as bots, its smaller study added, and the held experiment in which party labels blocked tipping added with its limit; Common errors: the network-contagion line carries the held assigned-roommate studies (weight: one positive, two negative; happiness: none) and the easiest-converts line is marked as a model result"}
skeptic_r6_p8: {date: 2026-12-27, checked: "git diff e38ced7, five changed places. When to use against the claim complex-contagion and the aral-2017, beaman-2021 and alexander-2022 notes (count of friends vanished and turned negative once structural diversity was controlled, abstract re-opened at OpenAlex; exposures per farmer not randomized; treated contacts fully exogenous only in the randomly targeted buildings, a secondary analysis). Step 5 against the claim influencers-start-cascades and the deverna-2024, kim-2015 and beaman-2021 notes. Step 9 against the claim committed-minorities-flip-conventions and the ye-2021, mlakar-2026 and ehret-2022 notes. Common errors against the claim network-contagion-of-obesity-and-happiness (three held roommate studies of weight, one positive and two negative; one of happiness, no spread) and the committed-minorities card (easiest converts: a model result). Lead r6-o3 line 48: label holds, reason rightly completed. Whole file: 13 grade labels equal today's grades; kept thinness lines tried against the cards critical-mass, homophily and simple-versus-complex-contagion. Agrees with synthesis links 4 and 5 and section 7 row 4, 5. wording_check offline cross: 0 prose hits.", verdict: minor, fixes: ["Step 9: the smaller bot study ran the 25% share as well as shares below and above it (ye-2021 note, Method: 17%, 25%, 33%); the sentence now says so"]}
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: two body places changed (When to use; step 9). When to use compared with ledger/claims/complex-contagion.md (independent studies tested cheap acts; the 2026-12-13 search paragraph) and with the aral-2017-exercise-contagion note, Key findings (the link with the number of running friends disappeared once structural diversity was controlled; verified true); the two seeding trials are alexander-2022 and beaman-2021 as the claim names them, neither with randomized sources per person. Step 9 compared with ledger/claims/committed-minorities-flip-conventions.md and the mlakar-2026-consistent-minorities-tipping note (a different lab and game, a fixed 25 percent share, 37 of 56 groups tipped, 30 on the preregistered outcome; verified true): many groups but not all. No share or count added. Step 10 asks for a logged forecast as a test of the plan and does not say tipping can be forecast. Rule 6: only real adopters may be shown. validate.py: no grade-label warning. wording_check --offline --cross --paths mind/playbooks: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "All 13 grades beside links opened and matched (all contested). The clustered-network half is stated as resting mainly on one lab, as the card and the ledger claim say; a spread-seed arm hedges it."
    - "Card statements checked: independent studies tested cheap acts, strong influencer form has no direct test, one experiment carries the committed-minority claim and critical sizes disagree, clustering real and causal step not established."
    - "No number in the file and no tipping share quoted. Only real adopters may be shown. Six sections present with content; steps are concrete and ordered. No buy or sell instruction."
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'Claims complex-contagion and committed-minorities-flip-conventions (Why this grade); notes aral-2017-exercise-contagion and mlakar-2026-consistent-minorities-tipping (Key findings; verified: true).'
  changes:
  - 'absence: When to use, the line on what the independent studies tested now follows the claim file: cheap acts in the independent tests of reinforcement, one costly repeated behaviour where the count effect vanished, and two seeding trials without randomized sources. No number added.'
  - 'absence: Step 9 now says one experiment carries the best-known figure and records the second research group''s result, without a share or a count.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
# Seed adoption of a costly behaviour

## When to use

Use this when the behaviour you want to spread costs the adopter something: money, effort, reputation or risk.

Do not use it for cheap things such as a link or a piece of news. Those can pass on a single contact.

Hold the core idea loosely. The card [[simple-versus-complex-contagion]] is `contested`, and so is the ledger claim [[complex-contagion]]. One half has support from several teams: more adopting contacts go with more adoption. The other half, that clustered networks therefore spread costly behaviour better, rests on one experiment from one lab; per the claim, no replication with people was found. The independent tests of reinforcement used cheap acts. On one costly, repeated behaviour, exercise, the effect of the number of adopting friends vanished, and turned negative, once the variety of their social groups was controlled. Two seeding trials fit reinforcement, and neither is a clean test of it. One, on a costly farm technique, did not randomize the number of sources per farmer. In the other, on a fortified salt, the number of treated contacts was fully random only in the buildings targeted at random, and the reinforcement estimate is a secondary analysis ([[alexander-2022-seeding-urban-india]]).

## Inputs needed

- The behaviour and its cost to the adopter, in plain terms.
- A map of who is connected to whom in the target population, even a rough one.
- A list of people who have genuinely adopted already.
- A way for adoption to be seen by an adopter's contacts.
- A measure of adoption that comes from a log, not a survey.

## Steps

1. **Classify the contagion.** Ask: would one exposure be enough for a typical person? If yes, this is the wrong playbook. If people say "I will wait and see who else does it", continue.
2. **Name the cost and the doubt.** Is the barrier credibility, legitimacy, coordination or pure effort? More exposures do not fix effort. Reduce the effort first. In [[critical-mass]] (`contested`), the cost of moving first does much of the work.
3. **Map clusters.** Use [[clustering-and-weak-ties]] (`contested`). Find groups whose members know each other.
4. **Concentrate some seeds, and hedge.** Place several seeds inside one cluster, so their shared contacts see more than one adopter. Keep a second arm with seeds spread widely. The claim that clustering wins is `contested`, and variety of sources may matter more than their number, per [[simple-versus-complex-contagion]].
5. **Do not bet on stars.** [[network-degree-and-hubs]] is `contested`. A high tie count does not make a reliable starter of cascades. The ledger claim [[influencers-start-cascades]] is `contested`. Its strong form, that a few people start most cascades, has one near test. For one class of content on one platform, a small set of accounts named in advance was the source of most of what was later retweeted. That study counted retweets, not cascades, and the set includes large broadcasters. Seeding trials are mixed on who the right seeds are. In one randomised trial, registered after the villages were treated, the best-connected villagers did no better than random seeds. In another field experiment, seeding network-central farmers mattered. Test the seed rule; do not assume it.
6. **Mix the seeds.** [[threshold-models]] (`contested`) says people differ in how many adopters they need to see. A seed group made only of enthusiasts leaves a gap before the cautious majority. Include respected ordinary members.
7. **Make adoption visible and true.** Show real adopters to their own contacts. Never display adopters who have not adopted. See [[08-ethics-line]].
8. **Plan the exit from the cluster.** Dense seeding can trap the behaviour inside one community, and [[homophily]] (`contested`) makes sorted clusters stop at their border. Choose a next cluster joined to the first by several ties, not one.
9. **Do not quote a tipping share.** The ledger claim [[committed-minorities-flip-conventions]] is `contested`. One experiment carries the best-known figure. A second research group, using bots as the committed minority in a different game, saw a minority of the same share tip many groups but not all. In its smaller study, with that share and shares below and above it, the rate did not rise with the share. The critical sizes reported across models and experiments disagree. The size depends on payoffs, group structure and who the minority are. Tipping can also fail outright. In one experiment, groups whose options carried party labels stayed in disagreement, at a cost to their members, after a change that moved neutrally labelled groups to the new norm ([[ehret-2022-group-identities-tipping]]). The trigger there was a payoff change for about half of each group, not a planted minority. If the behaviour marks a faction, do not count on tipping.
10. **Log a forecast.** State which cluster passes majority adoption first, and by when. Use [[write-a-forecast]].
11. **Measure by cluster.** Track adoption in seeded clusters, in neighbouring clusters and in an unseeded comparison cluster.
12. **Decide to extend or stop.** Extend only if adoption moved past the seeds to their contacts. If only the seeds adopted, the mechanism did not fire.

## Checks

- Non-seed adopters had adopting contacts before they adopted. Check the order of events in the log.
- Adoption in the seeded cluster rose faster than in the comparison cluster over the same dates.
- Every adopter shown as proof can be confirmed as an adopter.
- The spread followed ties you mapped. If it jumped to unconnected people, a broadcast or outside event drove it.

## Common errors

- **Calling selection influence.** Friends who adopt together may simply be alike. The ledger claim [[network-contagion-of-obesity-and-happiness]] is `contested`: the clustering is real and the causal step is not established. Assigning the tie is the test, and it has not settled the case. Among college roommates assigned to each other, the three held studies of weight disagree in sign, one positive and two negative, and the one held study of happiness found no spread. Roommates are not chosen friends. Work through [[04-rival-explanations]].
- **Ignoring a common signal.** A price change or a rule change can make everyone adopt at once with no social spread. That is independent response to one signal.
- **Recruiting only the easiest converts.** The count rises and the resistant majority may not move. That is a model result, per [[committed-minorities]] (`contested`).

## Worked example

Illustrative case, not data.

A hospital wants nurses to use a new handover checklist. It adds time to each shift change, so it is costly. Pilots with one volunteer per ward failed.

Step 1: nurses say they will use it "when the others on my shift do". Step 2: the doubt is legitimacy, plus some effort. The team first shortens the checklist.

Steps 3 and 4: wards and shift teams are the clusters. On one ward the team recruits most of one shift team. On a second ward it recruits the same number of nurses spread across all shifts. Step 7: the completed checklist is clipped to the handover board, where the next shift sees it. Step 8: nurses who work across two wards form the bridge. The next ward is chosen because several such nurses link it to the first.

Forecast logged: the clustered ward passes majority use before the spread ward and before any unseeded ward.

Rivals stay open. A ward manager's instruction could explain the rise, so the team checks for one. A keen ward may have been more willing from the start, which is selection. If use collapses when the project nurse leaves, the cause was supervision, not spread.
