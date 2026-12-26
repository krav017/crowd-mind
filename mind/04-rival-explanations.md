---
id: 04-rival-explanations
type: note
title: "Rival explanations"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_mind_final_p8: {date: 2026-12-26, checked: "git diff 6cdd6ba: Procedure step 5 gained five words and step 8 is new. Step 5 against cases/README.md rule 4 (an absence statement lists what was searched). Step 8 against rule 5: the strongest official or primary account that disagrees, cited at a location, with where it disagrees and where it agrees; the README does not let it replace the rivals section, which the case template keeps as its own heading. No fact, number, grade or absence claim about the world was added. wording_check --offline --cross --paths mind: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "2026-12-13 theorist update: exchange-after-first-estimates-helps taken out of the list of solid influence results and labelled `contested` after the ledger downgrade, with one clause on why (averaged peer estimates well supported, discussion one study). No other change. Status reset to draft for skeptic re-sign."
  recheck:
    - "Re-review of the 2026-12-13 label fix. Ledger claim exchange-after-first-estimates-helps opened: grade contested; its Why this grade says the averaged-peer-information route meets the solid rule (Becker 2019 preregistered with internal replication, Jayles 2017 independent) and small-group discussion rests on Navajas 2018 alone. The influence paragraph now names asch-minority-yields-to-wrong-majority and lab-cascades-form-but-subjects-under-follow as the solid lab results (both solid, verified) and labels the exchange claim contested with an accurate reason. Validator: no label warning for this file; every other grade label checked by the validator matches its target."
mind_final_p8:
  date: '2026-12-26'
  agent: theorist
  brief: work/brief-mind-final.md
  opened:
  - 'cases/README.md (rules 4 and 5).'
  changes:
  - 'procedure: Procedure step 5, an untested rival now says what was searched.'
  - 'procedure: Procedure step 8 added: in a case autopsy the strongest counter-account gets its own section and does not replace the five rivals.'
  run_check: 'python3 tools/wording_check.py --offline --cross --paths mind after the edits: 23 files scanned, 0 prose hits, 0 long quotes.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
---
# Rival explanations

Version 2. This file serves step 5 of [[01-reasoning-protocol]]. It shows how to generate alternatives to a social-influence story and how to kill them. Mechanisms are links to their cards. Grades in backticks were read from the card or ledger claim on the date above. Every card named is `contested` unless another grade follows it.

## Why rivals come first

Most crowd explanations claim influence: people did it because others did it. Influence is hard to prove. Five other processes produce the same surface pattern of many people doing the same thing in a short time.

The ledger shows why this matters. Most influence claims in it are `contested`, and in many of those the opposing sources argue one of the five rivals below.

Two rivals are mandatory in every answer: common signal, and selection. The other three are checked whenever the data allow.

## The five rivals

### 1. Common signal

**The story.** Each person received the same information and responded alone. No one needed to watch anyone else. A weather warning empties a beach.

**Generate.** Ask what public event came just before the behaviour.

**Test.** Compare people who could see others with people who could not, given the same signal. Influence predicts a difference. Common signal predicts none. Also look at timing: a common signal gives one sharp, simultaneous step, while influence gives a chain that passes along ties.

**What kills it.** Behaviour spreads in the order of social ties, or it differs between groups who had the same signal but different views of others.

**Cards where it bites hardest.** [[informational-cascades]], [[institutional-herding]], [[retail-herding]], [[analyst-herding]], [[narrative-economics]], [[digital-emotion-contagion]]. Broadcast is a close cousin: [[structural-virality]] finds that most large online events grow through a few big broadcasts, not long chains. [[agenda-setting]] describes how coverage becomes a common signal. Market version: [[tell-herding-from-common-information]].

### 2. Selection and homophily

**The story.** The people who look influenced were already alike. Similar people become friends and join the same forums. Or only one kind of person was observed.

**Generate.** Ask how members came to be connected and how the sample was collected. Ask who is missing.

**Test.** Check whether similarity came before the tie or after it. Compare adopters with non-adopters on traits measured before exposure. The strongest test is random assignment of exposure.

**What kills it.** Randomised exposure still produces adoption. Or people who were different before the tie converge after it, while matched people without the tie do not.

**Cards where it bites hardest.** [[homophily]] is the rival's own card. It is the reason [[network-contagion-of-obesity-and-happiness]] is `contested`. It weakens [[echo-chambers]], where a small partisan minority sorts itself; [[finfluencers]], where followers choose voices that match their optimism; [[deindividuation-and-side]], where aggressive people may choose anonymous settings; and [[collective-effervescence]], where the already bonded may be the ones who attend. It is also the reading on the cards [[demagoguery]] and [[propaganda]] (both `contested`): each is argued to gather people who already lean that way more than to convert others.

### 3. Incentives

**The story.** People acted alike because the same payoffs or rules pushed them. Traders at the same limit sell together. Staff follow a policy. No belief or norm moved.

**Generate.** Ask who pays, who ranks, who can punish, and who was forced by a rule, contract or limit.

**Test.** Look for a change in incentives with no change in social exposure, or the reverse. If behaviour follows the incentive change and ignores the exposure change, incentives win. Check whether behaviour stops when the rule or payoff ends.

**What kills it.** People act against their payoffs, or behaviour continues unchanged after the incentive is removed.

**Cards where it bites hardest.** [[forced-selling]], [[short-squeezes]] and [[liquidity-cascades]] are incentive mechanisms that pass for mood. [[reputational-herding]] is copying that pays. [[preference-falsification]] is public conformity bought by the cost of dissent. [[moral-outrage]] can be reward-driven: [[outrage-is-socially-reinforced-online]] is `contested`. [[obedience-to-authority]] must be separated from belief in the cause, which is [[engaged-followership]]. When the incentive is itself created by others' actions, see [[feedback-loops]] and [[reflexivity]]: there, incentives and influence are the same loop.

### 4. Measurement artefact

**The story.** The pattern is a product of how it was counted. A platform changed its metric. A camera filmed the one empty shelf. Duplicate accounts inflated the count.

**Generate.** Ask who measured, with what instrument, and what changed in the instrument. Ask for the denominator. Ask whether the record is a fact or a report.

**Test.** Find a second, independent measure of the same behaviour. Sales data against shelf photos. Archives against newspaper accounts.

**What kills it.** Two independent measures agree, and the denominator confirms the scale.

**Cards and claims where it bites hardest.** Several famous stories failed this test and are `dead`: [[war-of-the-worlds-mass-panic]], [[the-38-genovese-witnesses]], [[tulip-mania-as-economic-catastrophe]]. [[panic-myth]] records that officials and media keep expecting panic and report through that expectation. [[digital-emotion-contagion]] measures the tone of posts, not what users feel. [[engagement-ranking]] can make a small group look like everyone; so can the concentration recorded for United States data in [[untrustworthy-source-volume-is-concentrated]] (`solid`). [[synthetic-consensus]] (`hypothesis`) is an artefact built on purpose: use [[detect-synthetic-consensus]]. [[bass-diffusion-model]] warns that a fitted curve does not prove imitation.

### 5. Chance

**The story.** Nothing systematic happened. Among many posts, stocks or towns, a few show extreme patterns by luck, then drift back toward the average.

**Generate.** Ask how many similar cases existed and how this one was chosen. Ask what the normal variation looks like.

**Test.** Compare with the base rate and its spread. Ask whether the pattern repeats in fresh data or in a second period. Run a null model: shuffle the timing or the ties and see how often a pattern this strong appears. [[voter-model]] and [[agent-based-models]] supply such nulls. A simulation shows that rules are sufficient, not that they operated.

**What kills it.** The pattern replicates out of sample, or it is far outside what the null model produces.

Where popularity is visible, early luck is amplified: [[cumulative-advantage]], with the ledger claim [[social-influence-makes-hits-unpredictable]] (`contested`). There, chance is the input that influence magnifies, not a rival to it.

## Procedure

1. Write the influence story in one sentence and link its card.
2. Open that card's "Rival explanations" section. The card's own rivals come first.
3. Write one sentence for each of the five rivals, fitted to this case.
4. For each rival, name the one observation that would separate it from the influence story.
5. Collect that observation if you can. If you cannot, mark the rival "alive, untested" and say what was searched.
6. Give each explanation a share of belief. Rivals left untested keep a real share. When the influence card is `contested`, an untested rival keeps a large one.
7. Report the two strongest live rivals in the final answer, with the test that would settle them.
8. In a case autopsy, case procedure 2 in `cases/README.md` asks for one thing more: a section for the strongest counter-account. That is the strongest official or primary account that disagrees with the reading, cited at its place in the source, with where it disagrees and where it agrees. It does not replace the five rivals.

## Rules of thumb

- Simultaneous action points to a common signal. Sequential action along ties points to influence.
- Forced actors: start with incentives. One clip or headline: start with measurement. A striking case: start with chance.
- Rivals are not exclusive. A common signal can start what influence extends.
- A rival is killed by a test, not by an argument, and not by the fame of the influence story.
- A rival can itself be `contested`. The claim that people filter what they hear, [[epistemic-vigilance]], supports the common-signal reading but is not settled either.

## When the influence story wins

Accept influence as the main explanation when four things hold: exposure came before adoption; those exposed adopted more than similar people who were not; the pattern holds on a second measure; and no shared signal or rule accounts for it. Even then, state the card's grade and the confidence. The few `solid` influence results in the ledger are narrow and mostly from the lab: [[asch-minority-yields-to-wrong-majority]] and [[lab-cascades-form-but-subjects-under-follow]] (both `solid`). [[exchange-after-first-estimates-helps]] (`contested`) is close: seeing averaged peer estimates has strong lab support, but its small-group discussion route rests on one study. A field case does not inherit their grade. Common traps are listed in [[07-failure-modes]].
