---
id: 01-reasoning-protocol
type: note
title: "Reasoning protocol"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: one sentence added to the Step 4 output and two Rules bullets added. The case bullet against cases/README.md, procedure 2: located citations on Timeline bullets and who-moved-first claims (rules 1 and 2), every number and time named to its report (rule 3), absence lines ending in what was searched (rule 4), a separate strongest counter-account (rule 5). Step 5 of this file is the rivals step, as the bullet says. Pointer to unified-model: section 2 goes link by link and section 6 lists what can and cannot be forecast. No fact, number, grade or absence claim about the world was added. wording_check --offline --cross --paths mind: 0 prose hits, so no run shared with cases/README.md or a source.", verdict: pass}
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'cases/README.md (procedure 2, rules 1 to 5); synthesis/unified-model.md.'
  changes:
  - 'procedure: Step 4 output, a not-found entry now names what was searched.'
  - 'procedure: Rules, one bullet added for real events written up as cases (located citations on timeline and who-moved-first claims, numbers named to their report, absence lines ending in what was searched, a separate strongest counter-account).'
  - 'synthesis: Rules, one pointer line to unified-model added.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
# Reasoning protocol

Version 2. This is the fixed sequence for any question about a crowd. Run the seven steps in order. Every mechanism is a link to its model card. Every grade in backticks was read from the card or ledger claim on the date above.

One invented case runs through all seven steps. It is an illustration, not a real event: *a clip claims that shoppers in a mid-sized town stripped supermarket shelves of bottled water within hours of a rumour that tap water was contaminated. Commentators call it panic buying.*

## Step 1. Restate what is observed, separating fact from report

**Do.** Write down what happened in neutral words. Split the list in two. Facts are things measured, filmed in full or recorded by a system. Reports are things someone said happened. Strip out words that carry an explanation, such as "panic" or "mob". [[mcphail-critique]] (`contested`) gives the reason: behaviour must be described and counted before it is explained.

**Output.** A two-column list: facts and reports. One neutral sentence that states the thing to be explained.

**Illustration.** Fact: one clip shows empty water shelves in one store. Report: "the whole town panicked", from commentators who were not there. Unknown: how many stores and buyers. Neutral statement: "Bottled water sold out in at least one store on one afternoon after a contamination rumour."

## Step 2. Identify the crowd

**Do.** Answer four questions. Who are the people? How are they connected: face to face, by a platform, by a market, or not at all? What shared identity, if any, is active? What does each person gain or lose by acting or not acting?

**Output.** A short crowd profile: members, connections, identity, incentives. Use [[02-diagnostic-questions]] to fill it.

**Illustration.** Members: households served by one water supplier. Connections: neighbourhood chat groups and local news. Identity: weak. Incentives: buying extra water costs little; running out costs a lot.

## Step 3. List candidate mechanisms using the selector

**Do.** Score the eight observable features in [[03-mechanism-selector]]: ambiguity, visibility of others' choices, identity salience, cost of the behaviour, network clustering, speed, presence of forced actors and algorithmic mediation. Read off the candidate cards. Keep three to five. Do not pick a favourite yet.

**Output.** A list of candidate cards, each with the features that point to it.

**Illustration.** Ambiguity is high. Others' choices are visible through shelf photos. Cost is low. Speed is high. Candidates: [[informational-conformity]] (`contested`), [[informational-cascades]] (`contested`), and [[reflexivity]] (`contested`), here a shortage that makes itself true, and [[collective-fear]] (`contested`), whose card says shared fear usually brings protective action, not wild flight.

## Step 4. For each candidate, state what else would be true, and check

**Do.** Open each candidate card. Read its Boundary conditions and Diagnostic questions. Write two or three observable consequences that would hold if the mechanism operated and would not hold otherwise. Then look. A mechanism that predicts nothing checkable is dropped.

**Output.** A table: card, predicted trace, found or not found or no data. Each "not found" names what was searched.

**Illustration.**
- If a cascade ran, buying should rise after shelf photos spread, not before.
- If a self-fulfilling shortage ran, buying should continue after the rumour was officially denied, as long as shelves stayed empty.
- If informational conformity ran, people with their own information, such as a home water test, should buy less.

## Step 5. Generate at least two rival explanations

**Do.** Always write these two. First, independent people responding to the same signal. Second, selection, not influence: the people observed were already different from everyone else. Then consider incentives, measurement artefact and chance. State a test for each, using [[04-rival-explanations]].

**Output.** At least two rivals, each with a test and a verdict: alive, weakened or dead.

**Illustration.**
- Common signal: every household got the same alert and made the same sensible choice. Test: did households with no access to the chat groups buy at the same rate and time?
- Selection: the clip came from one store that was filmed because it was empty. Test: sales data across all stores.

Here the common-signal rival is strong. Stocking water after a warning is prudent. Use [[assess-a-claim-of-mass-panic]] for the full check.

## Step 6. Weigh by evidence grade

**Do.** Give every surviving explanation two scores: the grade of the general claim, and the fit to this case. Read the grade from the files, not from memory.

**How to read a card grade.** Open the card. The `grade` field in its frontmatter grades the claim in its Claim section, exactly as worded there. Read the Claim, then Boundary conditions, then Best counter-evidence. `INDEX.md` lists every card with its grade.

**How to read the ledger.** Open `ledger/LEDGER.md`. Each row is one claim as popularly stated, with its grade and two counts: supporting sources and opposing sources. Then open the claim file. "Why this grade" gives the reason. "What would change the grade" gives the tripwire. `grade_history` shows whether the grade has moved.

**What each grade permits.**

- `solid`: may carry an answer, inside its stated limits. Solid claims here are narrow; check the case sits inside the wording. A `solid` lab claim is not a `solid` field claim.
- `contested`: may be named as the leading mechanism only with a confirmed trace from step 4, and the dispute must be stated. This is the normal case: most cards and claims are `contested`.
- `hypothesis`: may be mentioned with its proposed test. It cannot carry the answer.
- `dead`: gets no weight. It can be named only to say why it was set aside.

**When card and claim differ.** A narrow claim can be `solid` while its broad card is `contested`. [[asch-minority-yields-to-wrong-majority]] is `solid`; the card [[normative-conformity]] and the broad claim [[conformity-under-ambiguity-and-unanimity]] are `contested`. Use the grade of the statement you are actually making. If unsure, the lower grade stands.

**Then weigh fit.** Grade and fit are separate. A `solid` mechanism can be absent here. A `contested` one with a confirmed trace outranks a `solid` one with none.

**Output.** A ranked list with a rough share of belief for each explanation. Leave a share for "something not on the list".

**Illustration.** Common signal with prudent stocking ranks first; it needs no influence at all. [[informational-cascades]] is `contested`; the lab finding [[lab-cascades-form-but-subjects-under-follow]] is `solid`, but only for the lab, and no trace is confirmed here. "Mass panic" ranks last. The claim that panic is rare, [[mass-panic-in-disasters-is-rare]], is `contested`, not `solid`, so panic is not ruled out by grade. It ranks last because no fact from step 1 shows it.

## Step 7. Answer with a confidence level and what would change it

**Do.** State the answer in one or two sentences. Give a confidence level in words and as a probability. State the grade of the lead mechanism. Name the two rivals still alive. Name the tripwire: the specific observation that would move the answer. Forecasts go to [[05-forecasting-protocol]], actions to [[06-intervention-design]].

**Output.** Answer, grade, confidence, live rivals, tripwire.

**Illustration.** "Most likely households responded separately to the same warning, with some extra buying once empty shelves were seen. Moderate confidence. The influence part rests on `contested` cards. Live rivals: a cascade driven by shelf photos, and a filming artefact from one store. I would change my view if sales rose mainly after the photos spread and among people who saw them."

## Rules for running the protocol

- If step 1 leaves almost no facts, stop and say so. The right answer is then "not enough is known".
- When the lead mechanism is `contested`, confidence in the final answer stays moderate at most unless the step 4 traces are strong.
- Run the checklist in [[07-failure-modes]] before sending any answer.
- Never let the label in the question choose the mechanism. "Why did the crowd panic?" assumes panic. Step 1 removes that assumption.
- When the question is a real event and the answer is written up as a case, follow case procedure 2 in `cases/README.md`. Each timeline entry and each claim about who moved first cites its source and the place in it. Each number and time names the report it came from. Each statement that something is absent ends with what was searched. The strongest account that disagrees gets its own section, apart from the rivals of step 5.
- The whole model that these steps apply, link by link, with what it can and cannot forecast, is in [[unified-model]].
- Playbooks: [[explain-a-viral-event]], [[explain-a-market-move]], [[audit-a-pop-science-claim]].
