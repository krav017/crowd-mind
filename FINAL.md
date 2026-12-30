# FINAL: what this mind knows, where it is weakest, and how to use it

Written at the close of phase 8, 2026-12-30. This file is a summary for the owner. It adds no evidence. Every statement here points to a file that carries the sources: when this file and a card disagree, the card wins.

## 1. State at the close

| item | count | status |
|---|---|---|
| Model cards (`map/`) | 136 | all verified; 5 solid, 124 contested, 3 dead, 4 hypothesis |
| Ledger claims (`ledger/claims/`) | 84 | all verified; 7 solid, 57 contested, 14 dead, 6 hypothesis |
| Source notes (`library/`) | 1,200 | all verified, each record confirmed on a fetched page |
| Case autopsies (`cases/`) | 40 | all verified, procedure 2 |
| Reasoning files and playbooks (`mind/`) | 9 + 12 | all verified |
| Frontier files (`frontier/`) | 33 | all verified |
| Methods guides | 6 | all verified |
| Field manuals (`applications/`) | 3, with 90 rows | all verified |
| Exam questions | 100 | all verified |
| Simulations | 3 | seeded tests pass |
| Forecasts logged | 12 | none resolved yet |

- Validator: 0 errors. Tests: 346 pass.
- Gate 8: closed 2026-12-30 by owner decision with residual defects. The 10% red-team bar was not met.
- Red-team round 2 (last round, seed 20261225, 347 of 1,711 units): 61 failed, 17.6%. 29 of the 61 failed on a firm fact (8.4% of the sample); 32 were judgement calls. Round 1 (345 units) failed 20.3%.
- Every unit that failed in round 2 is repaired and signed by a second agent. So are the 39 minor units that held a wrong fact, and the other files found to repeat a corrected fact. 54 minor points of wording or missing links stay open, listed in `HANDOFF.md`, section 4b.

## 2. What the mind knows

### The model in twelve lines

The full version, with a grade and a source on every line, is `synthesis/unified-model.md`.

1. **We.** A crowd forms when a shared identity becomes active and its norms become personal.
2. **What we think others think.** People act partly on their belief about what others do and approve. That belief is often wrong.
3. **One person's update.** Each person moves part of the way toward others. In the laboratory most answers stay independent. People discount what they are told.
4. **Hidden views.** Where dissent is costly, public words can hide private views. Calm can be false.
5. **Thresholds.** People need different numbers of others before they act. The spread of those thresholds decides the outcome. No fixed share tips a group.
6. **Networks.** Paths between people are short. Cheap items spread on one contact, mostly through a few large broadcasts. Similar people are tied before they act alike, which imitates influence.
7. **Emotion.** Shared fear usually brings protective action, not flight.
8. **Amplifiers.** Feeds change what people see strongly and what they think little. Markets can let a wrong price last. At extreme density a crowd moves with nobody intending it.
9. **Feedback.** Prices, counts and coverage become inputs. A positive loop enlarges early leads.
10. **Organisation.** A surge becomes a campaign more often where organisation and resources exist.
11. **The response.** What authorities do can change who the crowd is. Force applied to everyone can unite a mixed crowd against it.
12. **The end.** The loop runs until buyers, attention, resources or shared fate run out, or a pause or an organised force intervenes. This is the weakest link: the map has no card on endings.

Three facts sit over the whole chain:

- Mass audiences are not easy to move. That claim is graded dead.
- Most measured effects are small.
- Every influence story has two standing rivals: independent people reacting to the same signal, and selection.

### What is solid

Only twelve items carry the top grade, and each one is narrow.

- Cards: in-group favouritism, small-world networks, prospect theory, framing, debunking. Each card says its effect is small, bounded or fading.
- Claims:
  - In Asch-type tasks a minority of answers yield to a wrong majority and most stay independent (laboratory only).
  - People favour their in-group even when groups are arbitrary.
  - Laboratory cascades form, and subjects follow predecessors less often than would pay.
  - Stronger identification with a group goes with more intended and reported collective action.
  - At extreme density, parts of a crowd move together with no intent and no panic.
  - Forecasting accuracy differs between people and the difference persists.
  - In United States data from 2016 and 2020, a small share of users accounted for most exposure to listed untrustworthy sources.

Everything else that is not dead is contested or a hypothesis. Read "contested" as: real evidence, one lab or one design or mixed results, hold loosely.

### What is dead

Fourteen popular claims are graded dead. Never build on them:

- the group mind; mass formation psychosis; mass panic after the 1938 War of the Worlds broadcast;
- the Stanford Prison Experiment as proof that roles create cruelty; the 38 silent Genovese witnesses;
- easy mass persuasion; subliminal advertising that controls buyers; behavioural priming of complex behaviour;
- the backfire effect; ego depletion as a tank that empties; power posing;
- the 8-second attention span; the 3.5% rule as a law; tulip mania as an economic catastrophe.

Each has a file in `ledger/claims/` that says what the evidence shows instead.

### What the mind can do

| task | procedure | where |
|---|---|---|
| Explain a crowd event | Describe, profile, pick 3 to 5 mechanisms, trace what else would be true, write the two rivals, weigh by grade, answer with a probability | `mind/01-reasoning-protocol.md`, `mind/03-mechanism-selector.md`, `mind/04-rival-explanations.md`; command `/ask`; `/autopsy` for a full case |
| Predict | Binary statement, one resolution source and date, two reference classes, counted base rate, small adjustments, the case against, a number from 1% to 99%, logged before the outcome | `mind/05-forecasting-protocol.md`, `mind/playbooks/write-a-forecast.md`; command `/forecast` |
| Act | Ten-field design sheet, real proof only, a control group, a written fallback, the seven ethics tests | `mind/06-intervention-design.md`, `mind/08-ethics-line.md` |
| Check a claim | Grade it against the ledger; audit it against its sources | `ledger/LEDGER.md`, `mind/playbooks/audit-a-pop-science-claim.md`; commands `/verify`, `/update-ledger` |

## 3. Where the mind is weakest

Ranked by how much each should lower your trust.

1. **Almost everything is contested.** 5 of 136 cards and 7 of 84 claims are solid. No link of the chain is solid end to end.
2. **Its forecasts are unscored.** 12 forecasts are logged and none has resolved. The first resolve on 2027-06-30. Until then every probability from this method has no track record.
3. **Timing, tipping and the spark are not forecastable from this map.** No threshold was measured before the event in any of the 40 cases. No card gives a date for a turn.
4. **One lab, one tradition, one country.** The crowd-identity mechanism rests on one research network. The 25% tipping share is 10 groups in one laboratory. The clustered-seeding advantage is one experiment, and two outside studies point elsewhere. Feed evidence is mostly from the United States, on individuals, over weeks to months.
5. **Laboratory to field.** Two of the seven solid claims are solid in the laboratory only.
6. **Missing cards.** Endings, risk compensation, and the step from attitude to behaviour have no card. Four of the five solid cards appear in no case.
7. **Nothing on your own trades.** The library holds no verified case of a sale, a buying committee, a product launch, a boycott or commercial scarcity in the field. Marketing and sales rows borrow from protests, evacuations and market events.
8. **Residual defects.** In the last audit about one sampled unit in six failed, and about one in twelve failed on a firm fact. Every unit that failed is repaired. Expect a similar rate in the units that were not drawn, and more in cards, cases and the reasoning files than in source notes. The typical defect is not a false citation. It is a file that has fallen behind the library: an "untested" line that a held study answers, or one fact worded two ways in two files.
9. **Many notes rest on abstracts.** A number in a note was read on an opened page, but often the page was the abstract. Open requests for full texts and missing figures are listed in `HANDOFF.md`.

Use rule: before you rely on any single line, open its card and read "Best counter-evidence" and "How it fails or backfires". That takes two minutes and removes most of the risk above.

## 4. How to use it

### The daily routine (all three trades)

1. Write what you observe as counted facts with dates. Strip words that carry an explanation (panic, mania, viral, herd).
2. Ask the repo: `/ask <question>`. It answers from the cards only and names the two strongest rivals.
3. Open the matching manual row. Read the mechanism, its grade, the move and the failure column.
4. Test the two standing rivals: common signal and selection.
5. Write a dated, checkable forecast with `/forecast` before you act.
6. After the outcome, score it (`python3 tools/score_forecasts.py`) and run `/update-ledger` if the evidence changed.

### Trading: `applications/trading/crowd-patterns-in-markets.md`

The manual describes mechanisms and probabilities. It gives no instruction to buy, sell, hold, short, size or time anything, and neither does this file.

- **Sections:** bubbles and manias; crashes, panics and bank runs; professional herding and consensus; retail attention, meme stocks and squeezes; momentum, reversal and sentiment extremes; narrative contagion.
- **Playbooks:** `explain-a-market-move`, `tell-herding-from-common-information`, `detect-a-late-stage-mania`, `detect-capitulation`, `write-a-forecast`.
- **Cases to study first:** `flash-crash-2010`, `silicon-valley-bank-run-2023`, `gamestop-2021`, `dot-com-bubble-2000`.
- **What it gives you:**
  - a named mechanism with its grade for a move you see;
  - base rates that include the quiet cases (most booms do not crash; a sharp run-up raises the chance of a crash and of further large moves);
  - the structure to look at: who is leveraged or uninsured, how concentrated holdings and deposits are, what it costs to bet against the move, who can afford to wait;
  - a falsifier, written before the outcome.
- **What it cannot give you:** direction, date or size; which mechanism caused a given move in live data; stable effect sizes.
- **The ten questions:** the diagnostic checklist at the end of the manual. Question 2 (did a public signal arrive that each actor could act on alone?) and question 10 (what dated observation would prove this reading wrong?) do most of the work.
- **Output of every session:** a probability with a resolve date in `forecasts/log.csv`, never a position.

### Marketing: `applications/marketing/crowd-patterns-in-marketing.md`

- **Sections:** social proof and norms; sharing, seeding and influencers; costly behaviours, word of mouth and adoption; identity, community, scarcity and framing; silence, backlash and boycotts; a detection section for out-of-scope tactics.
- **Playbooks:** `design-a-social-proof-message`, `break-pluralistic-ignorance`, `seed-adoption-of-a-costly-behaviour`, `explain-a-viral-event`, `detect-synthetic-consensus`.
- **Working rules:**
  - Real proof only: true counts, real customers, named people who consented.
  - Expect small effects. Test every move against a plain, well-written request with a random control.
  - A true low number advertises rarity. Check whether the number helps before you show it.
  - Broadcast a cheap behaviour. Seed clusters for a costly one, and do not build a plan that works only if that holds.
  - No fixed share tips a market. Do not plan around a percentage.
  - You cannot pick the single hit in advance. Plan for several attempts.
- **The sheet:** fill the ten fields in `mind/06-intervention-design.md` (goal, audience identity, existing norm, lever, proof, channel, seeding, measurement, failure modes, ethics check) before launch.
- **The line:** run the seven tests in `mind/08-ethics-line.md` (truth, source, disclosure, reversal, interest, exit, target). One clear failure ends the design. Fabricated social proof, fake reviews, impersonation, false scarcity and targeting of a named person are described in the repo only so they can be detected.

### Sales: `applications/sales/crowd-patterns-in-sales.md`

- **Sections:** reference customers and real testimonials; buying committees; authority, identity and commitment; peer norms, thresholds and early adopters; loss framing and objection cascades; a detection section for out-of-scope tactics.
- **Working rules:**
  - A reference customer works when the buyer counts that customer as a peer. Check that first.
  - In a committee, find out what each member says in private and what each believes the others think. A silent committee has not agreed.
  - Note who spoke first and what disagreeing with that person would cost. Collect views apart before the group meets where you can.
  - A public yes with an audience is weaker evidence than an action taken with no audience.
  - A visible motive to persuade weakens the message. Disclose ties and limits; the offer must stand with everything disclosed.
  - Effects are smallest for costly purchases and expert buyers.
- **The ten questions:** the diagnostic checklist at the end of the manual.
- **What it cannot give you:** whether a given deal closes, or how large any effect is in B2B selling. No sales case is in the library.

## 5. Keeping it true

- **Run before every commit:** `python3 tools/dependents.py && python3 tools/build_index.py && python3 tools/validate.py` (0 errors), then `python3 -m pytest tools simulations -q`.
- **2027-06-30 to 2027-12-31:** resolve the 12 forecasts and read `forecasts/calibration.md`. This is the first real test of the method.
- **When a new study lands:** add the note through the librarian, then run `python3 tools/carryback.py --unit <slug>` to find every file the note should change. A note that is added and not carried back is how this repo fell behind before.
- **Open work:** `HANDOFF.md` lists every known weak spot, every open librarian request and the leads not yet acted on. `PROGRESS.md` holds the gate table. `DECISIONS.md` holds every judgment call with its date.
