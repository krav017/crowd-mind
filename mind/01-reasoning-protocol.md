---
id: 01-reasoning-protocol
type: note
title: "Reasoning protocol"
status: draft
author_agent: theorist
reviewer_agent:
last_checked: 2026-12-13
---
# Reasoning protocol

Version 1. This is the fixed sequence for any question about a crowd. Run the seven steps in order. Do not skip a step because the answer seems obvious. Mechanisms are named in plain text. Empirical claims carry their seed ledger grade in backticks.

One invented case runs through all seven steps. It is an illustration, not a real event: *a clip claims that shoppers in a mid-sized town stripped supermarket shelves of bottled water within hours of a rumour that tap water was contaminated. Commentators call it panic buying.*

## Step 1. Restate what is observed, separating fact from report

**Do.** Write down what happened in neutral words. Split the list in two. Facts are things measured, filmed in full or recorded by a system. Reports are things someone said happened. Note who made each report. Strip out words that carry an explanation, such as "panic" or "mob".

**Output.** A two-column list: facts and reports. One neutral sentence that states the thing to be explained.

**Illustration.** Fact: one clip shows empty water shelves in one store. Report: "the whole town panicked", from commentators who were not there. Unknown: how many stores, how many buyers, how much each bought. Neutral statement: "Bottled water sold out in at least one store on one afternoon after a contamination rumour."

## Step 2. Identify the crowd

**Do.** Answer four questions. Who are the people? How are they connected: face to face, by a platform, by a market, or not at all? What shared identity, if any, is active? What does each person gain or lose by acting or not acting?

**Output.** A short crowd profile: members, connections, identity, incentives. Use [[02-diagnostic-questions]] to fill it.

**Illustration.** Members: households served by one water supplier. Connections: neighbourhood chat groups and local news. Identity: weak; they share a place, not a cause. Incentives: water is cheap, storable and needed daily. Buying extra costs little. Running out costs a lot.

## Step 3. List candidate mechanisms using the selector

**Do.** Score the eight observable features in [[03-mechanism-selector]]: ambiguity, visibility of others' choices, identity salience, cost of the behaviour, network clustering, speed, presence of forced actors and algorithmic mediation. Read off the candidate mechanisms. Keep three to five. Do not pick a favourite yet.

**Output.** A list of candidates, each with the features that point to it.

**Illustration.** Ambiguity is high. Others' choices are visible through shelf photos. Cost is low. Speed is high. Candidates: informational social influence, an information cascade, and a self-fulfilling shortage in which expecting empty shelves is a good reason to buy now.

## Step 4. For each candidate, state what else would be true, and check

**Do.** For each mechanism, write two or three observable consequences that would hold if it were operating and would not hold otherwise. Then look for them. A mechanism that predicts nothing checkable is dropped.

**Output.** A table: mechanism, predicted trace, found or not found or no data.

**Illustration.**
- If a cascade ran, buying should rise after shelf photos spread, not before. Check the timing of posts against sales.
- If a self-fulfilling shortage ran, buying should continue after the rumour was officially denied, as long as shelves stayed empty.
- If informational influence ran, people with their own information, such as a home water test, should buy less.

## Step 5. Generate at least two rival explanations

**Do.** Always write these two. First, independent people responding to the same signal: each person saw the same news and acted alone. Second, selection, not influence: the people observed were already different from everyone else. Then consider incentives, measurement artefact and chance. State a test for each, using [[04-rival-explanations]].

**Output.** At least two rivals, each with a test and a verdict: alive, weakened or dead.

**Illustration.**
- Common signal: every household got the same alert and made the same sensible choice. No one needed to watch anyone else. Test: did households with no access to the chat groups buy at the same rate and time?
- Selection: the clip came from one store that was filmed because it was empty. Other stores may have been stocked. Test: sales data across all stores.
- Measurement artefact: the shelf was small or a delivery was late.

Here the common-signal rival is strong. Buying water after a contamination warning is prudent, not panic. The claim that mass panic is common in emergencies is contradicted by the evidence that it is rare (`solid`).

## Step 6. Weigh by evidence grade

**Do.** For each surviving explanation, note the grade of the general claim behind it. A `solid` mechanism with a confirmed trace outranks a `contested` one with the same trace. A `dead` claim gets no weight at all. A `hypothesis` can be mentioned but cannot carry the answer. Then weigh fit to this case. Grade and fit are separate: a `solid` mechanism can still be absent here.

**Output.** A ranked list with a rough share of belief for each explanation. The shares sum to one hundred percent, with a share left for "something not on the list".

**Illustration.** Common signal with prudent stocking ranks first. Fragile cascades are `solid` in theory and the lab, but no trace is confirmed yet. "Mass panic" ranks last, because the general claim behind it is `dead` as a default reading of emergencies.

## Step 7. Answer with a confidence level and what would change it

**Do.** State the answer in one or two sentences. Give a confidence level in words and as a probability. Name the two rivals still alive. Name the tripwire: the specific observation that would move the answer. Pass questions about the future to [[05-forecasting-protocol]] and requests for action to [[06-intervention-design]].

**Output.** Answer, confidence, live rivals, tripwire.

**Illustration.** "Most likely households responded separately to the same warning, with some extra buying once empty shelves were seen. Moderate confidence. Live rivals: a cascade driven by shelf photos, and a filming artefact from one store. I would change my view if sales rose mainly after the photos spread and among people who saw them."

## Rules for running the protocol

- If step 1 leaves almost no facts, stop and say so. The right answer is then "not enough is known".
- If steps 4 and 5 cannot separate two explanations, report both and name the data that would split them.
- Run the checklist in [[07-failure-modes]] before sending any answer.
- Never let the label in the question choose the mechanism. "Why did the crowd panic?" assumes panic. Step 1 removes that assumption.
