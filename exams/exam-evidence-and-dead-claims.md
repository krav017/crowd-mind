---
id: exam-evidence-and-dead-claims
type: note
title: "Exam: evidence and dead claims"
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-26
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: Q98 rewritten (question, model answer, common wrong answer) and one stored sentence in second_key_r7 re-ordered. Each Q98 number opened in its note, not in the claim file. 1.955: brown-2024-loss-aversion-meta-analysis, Key findings (interval 1.820 to 2.102). 1.31: walasek-2024-loss-aversion-meta, Key findings (interval 1.10 to 1.53). So both pooled intervals sit above 1. Five studies, n = 2,001, no asymmetry for small amounts: zeif-2022-loss-aversion-small-losses, Method and Key findings. About 1.07, not reliably above 1, for equal-sized and unordered items, in a 2025 re-analysis of the Brown dataset by the same lab: walasek-2024 note, Replication and critique (not significantly above 1); 'the larger pooled dataset' agrees with that note, which calls Brown the larger meta-analysis. Three teams, two of them meta-analyses: Brown, Walasek and Mrkva, as in ledger/claims/loss-aversion.md. Shrinks with knowledge: mrkva-2020 note, Key findings. Labels: loss-aversion contested, loss-aversion-model contested, prospect-theory solid, all as in the files today. second_key_r7: -0.437 and -0.252 unchanged. validate.py: no grade-label warning. wording_check --offline --cross: 0 prose hits.", verdict: pass}
theorist_fix_p8:
  date: '2026-12-26'
  agent: theorist
  triage:
  - 'work/fix-skeptic-ledger-handoffs.md, For the theorist: loss-aversion claim downgraded solid to contested on 2026-12-20 (Q98)'
  - 'work/wording-cross-report.md: frontmatter record second_key_r7, 8-token run shared with the Katsagounos full text'
  opened:
  - 'ledger/claims/loss-aversion.md read as it stands (grade contested, grade_history entry of 2026-12-20, status draft).'
  - 'Notes brown-2024-loss-aversion-meta-analysis (1.955), walasek-2024-loss-aversion-meta (1.31; the 2025 re-analysis, about 1.07), zeif-2022-loss-aversion-small-losses (five studies, n = 2,001) read. Cards loss-aversion-model and prospect-theory read. No page outside the repository opened.'
  changes:
  - 'Q98, question: it no longer says the claim is graded solid. It now asks how the two grades could differ, why the claim fell with its count of sources unchanged, and what grade the colleague''s sentence gets.'
  - 'Q98, model answer: rewritten. It keeps the first lesson (a grade attaches to the claim as worded) and adds the second (meeting the count rule is not enough when real evidence sits on both sides). Three source links added. The count of meta-analyses is two, as in the claim file.'
  - 'Q98, common wrong answer: replaced with the error the new answer guards against.'
  - 'second_key_r7, Fig. 4 line: word order changed so that it no longer shares a run with the source; numbers unchanged.'
  status_change: 'verified to draft, reviewer_agent cleared; needs the skeptic recheck.'
review:
  verdict: minor
  date: 2026-12-13
  by: skeptic
  checked: "All 20 questions, Q81 to Q100. 60 distinct links opened before fixes (64 after the Q95 rewrite) and their grade, status and procedure read; all 64 now read status verified, and all 7 cited cases carry procedure 2 (london-bombings-2005 and facebook-emotional-contagion-2014 were under re-audit during this review; both were re-checked at their current text once back at verified). Every grade label matches its file. Every dead and contested claim checked against its ledger file and grade_history (3.5% rule contested then dead; mass panic, Asch parent, committed minorities, forecasting parent and crowd-crush causes seeded solid then contested). Numbers traced: 5,000 households, about 2 percent, six hospitals, six weeks (war-of-the-worlds claim); 219 conflicts and 9 of 10 (bystander-apathy); Bahrain over 6%, Brunei about 4% (3.5% claim); 48% recount (nonviolent claim); 21 items (backfire claim); r = -0.38, 71 studies (short-form claim); r = 0.0585, 15 minutes (subliminal claim); 18 wrecks, over 15,000 people (mass-panic claim); 133 studies, 17 countries, N = 210, 33%, two thirds, 1 of 396 (Asch claims); 25%, 10%, 10% to 43% (committed-minorities claim); 12,067, 32 years, 57%, 6 to 123 (obesity claim and evidence-literacy); d = 0.62, 83 studies, 23 labs, 2,141, d = 0.04, 36 labs, 3,531, d = 0.06, 12 labs, d = 0.10 (ego-depletion claim); 10 other effects (evidence-literacy section 4); 689,003 behind 'nearly 700,000' (Facebook case); 1.955 and 1.31 (loss-aversion claim); 136 statements (Love Parade case). No trading instruction (Q86 and Q93 describe mechanisms only)."
  resolved:
    - "Q95 cites no model card. Its only links are the ledger claim ego-depletion and the note evidence-literacy, and no card in map/ discusses ego depletion, so a card cannot be added mechanically. Theorist: anchor the design-hierarchy point to a card that carries it, for example dual-process-thinking (contested), which records a 21-lab preregistered replication that overturned a single published result, or state a repo rule that exempts methods-only questions."
  fixes:
    - "Q82: 'Two independent authors worked from the case archive' and both 'found no evidence for 38, watching or inaction' overstated Kassin, who calls the 38 alleged. Narrowed: Manning found no evidence for the three parts; Kassin, independently, calls the 38 alleged."
    - "Q84: the rival 'each listener phoned alone' was wider than the case, which keeps it alive for the calls only, since some listeners tuned in after relatives called. Narrowed to the case verdict."
    - "Q85: no model card cited. Added critical-mass (contested), which records the Bahrain and Brunei failures and warns against quoting 3.5% as a rule."
    - "Q88: no model card cited. Added attention-economy (contested), which carries both ledger grades."
    - "Q93: 'no source measures the committed share' in GameStop was wider than the case's searched list. Narrowed to the three abstracts the case read."
    - "Q96: no model card cited. Added heuristics-and-biases (contested), which records that the popular priming chapter rests on studies its author later called underpowered."
    - "Q99: 'training rests on one project' omitted the parent claim's one outside item. Added the 20-minute session its authors call preliminary. [theorist note 2026-12-20: 'preliminary' is the abstract's word and overstates the result; the full text finds no significant training gain in the count of top forecasters and calls the training analysis inconclusive (katsagounos-2021 note, Key findings, training bullet); Q99 corrected, see theorist_fix_r7.]"
    - "Q100: the first statement is a case verdict, not a ledger grade; labelled so. 'Fought for the stairs' was stronger than the claim, which says witnesses described people reaching exits at others' expense; reworded to that."
  blocked_on: []
  note: "Q81 to Q94 and Q96 to Q100 pass with the fixes above. Only Q95 blocks. On a theorist rewrite of Q95 alone, the skeptic re-checks Q95 and then sets status verified. theorist fix 2026-12-13: Q95 anchored to dual-process-thinking. Skeptic recheck 2026-12-13: Q95 re-checked alone. It now cites the card dual-process-thinking (contested, verified), and its numbers (21 labs, -0.37 against 8.6 points, consistent with no causal effect, recovery only when non-compliers were dropped, read as selection bias) match the card and the verified bouwmeester-2017 source note. The ego-depletion numbers (83 studies, d = 0.62; 23 labs, 2,141 participants, d = 0.04; 36 labs, 3,531, d = 0.06; 12 labs, d = 0.10) match the verified ledger claim ego-depletion (dead), and the design ranking matches evidence-literacy section 1. Grade labels match. Q95 passes; the file verdict moves from fail to minor and status to verified."
  redteam:
    date: 2026-12-13
    seed: 20261218
    by: skeptic
    units: [Q87, Q92, Q94]
    checked: "Re-audited from scratch; earlier review lines not relied on. 9 distinct links opened; every grade label matches its file (backfire-effect dead, debunking solid, asch-minority-yields-to-wrong-majority solid, the rest contested), every file reads status verified. Every answer cites a model card (debunking; normative-conformity; homophily). Abstracts re-fetched: Guess and Coppock (three experiments, two on Mechanical Turk, one national sample, no backlash), Swire-Thompson 2022 (N = 388 and 532, 21 items, none backfired against test-retest control), Nyhan 2021 (corrections typically somewhat effective; effects decay); Bond and Smith 1996 (133 studies, 17 countries), Franzen and Mader 2023 (N = 210, 33%, 25% paid), Mori and Arai 2010 (sincere majorities, unanimity made almost no difference), Perrin and Spencer 1981 (1 of 396 critical trials); Christakis and Fowler 2007 (12,067 people, 1971 to 2003, 57%, 95% CI 6 to 123), Cohen-Cole and Fletcher 2008 (acne, headaches and height). Two thirds independent recomputed from 33%. None retracted. Evidence-literacy section 5 and networks section on assignment read."
    verdicts:
      Q87: "pass"
      Q92: "pass"
      Q94: "minor"
    fixes:
      - "Q94: '6 to 123' had no unit and no interval label; now 'the 95% interval runs from 6% to 123%', as the NEJM abstract gives it."
    fail_count: 0
theorist_fix_r7:
  date: 2026-12-20
  agent: theorist
  opened: "library/frontier-2020s/katsagounos-2021-superforecasting-reality-check.md as corrected (Method; Key findings, training bullet; What it changes in the map), and the twin ledger/claims/forecasting-skill-is-real-and-trainable.md (skeptic_fix_r7; Why this grade, half two). Read 2026-12-20."
  changes:
    - where: "Q99 model answer, half two"
      old: "'the only outside evidence is a 20-minute session that its authors call preliminary'"
      new: "The outside test named and linked ([[katsagounos-2021-superforecasting-reality-check]]): supports identifying consistent forecasters; inconclusive on training. Random assignment to standard training or standard plus about 20 minutes (section 3); 1 superforecaster per arm, top-band gaps not significant on any of 4 metrics (section 4.3, Fig. 3); only whole-distribution tests favour the trained arm (section 4.3, Fig. 5); section 5 calls the training analysis inconclusive."
      reason: "'Preliminary' is the abstract's framing; the corrected note shows the body does not support a training gain in the count it set out to test."
    - where: "Q99 model answer, last sentence"
      old: "Vendor needs a preregistered, outside, randomized trial; Katsagounos not placed against that bar."
      new: "Added: Katsagounos randomized training but was not preregistered, and its top-forecaster count showed no significant gain."
      reason: "Same misreading would let a reader count it as the trial the vendor needs. Matches the ledger twin's 'What would change the grade' note."
    - where: "Q99 grading line (Common wrong answer)"
      old: "One wrong answer only."
      new: "Second wrong answer added: citing the outside trial as preliminary evidence that 20 minutes of training finds more superforecasters."
      reason: "Grading line now catches the error the model answer used to make."
    - where: "review.fixes, Q99 entry (frontmatter, about line 23)"
      old: "'Added the 20-minute session its authors call preliminary.'"
      new: "Old text kept as the skeptic's dated record; a bracketed theorist note added that 'preliminary' is the abstract's word, the full text calls the training analysis inconclusive, and Q99 is corrected."
      reason: "Keep the review history true while stopping it from repeating the misreading."
  links: "katsagounos-2021-superforecasting-reality-check resolves and has verified: true (status draft after the librarian's correction). No other link changed."
  status_change: "verified to draft; reviewer_agent cleared; last_checked 2026-12-20."
recheck_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: pass
  status_note: 'Held at draft: the file passes, but Q99 links katsagounos-2021-superforecasting-reality-check, which carries skeptic_fix_r7 edits awaiting a librarian second key. Set verified once it is verified.'
  scope: 'theorist_fix_r7 only: review.fixes Q99 annotation (line 23), Q99 model answer, Q99 grading line'
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200): sections 3, 4.3 (Fig. 3, Fig. 5) and 5.'
  checked:
  - 'Q99: random assignment to standard or standard plus about 20 minutes (section 3; Table 2 gives 40 against 60 minutes); 1 superforecaster per arm, top-band gaps not significant on all four metrics (section 4.3, Fig. 3); only whole-distribution tests favour the trained arm (Fig. 5); inconclusive (section 5); not preregistered. Matches the full text, the katsagounos note, the card and the ledger claim.'
  - 'Grading line: the second wrong answer is correctly labelled as the abstract framing.'
  - Line 23 annotation keeps the dated record and points to the fix.
  - 'Copied-run check, whole body against the Katsagounos full text: no shared run of 7 words.'
  - 'Strict YAML loader: no duplicate keys.'
  fixes: []
  update_2026_12_20: 'Second pass, after the librarian countersigned katsagounos-2021 (second_key_r7, now verified). Q99 said only whole-distribution tests favoured the trained arm; the note now says "only tested result" and adds the untested Fig. 4 median. Q99 aligned; see skeptic_fix_r7. File kept draft for a second key.'
skeptic_fix_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: minor
  second_key_needed: theorist
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): section 4.3 re-read. Fig. 4: the sAvg_mean median is slightly lower, so better, for group B (-0.437 against -0.252); the authors call it preliminary evidence; no test is attached. Fig. 5: stochastic-dominance tests. Section 5: training analysis inconclusive.'
  changed:
  - location: Q99 model answer, Katsagounos sentence
    old: Only tests on the whole score distribution favoured the trained arm (section 4.3, Fig. 5), and the authors call the training analysis inconclusive (section 5).
    new: A boxplot shows a slightly better median score for the trained arm, with no test reported (section 4.3, Fig. 4). The only tested result that favours it is on the whole score distribution (section 4.3, Fig. 5), and the authors call the training analysis inconclusive (section 5).
    why: Matches the katsagounos-2021 note as countersigned ("only tested result"; an untested Fig. 4 median also favours the trained arm), and the ledger twin forecasting-skill-is-real-and-trainable.
  run_check: 'Whole body against the Katsagounos full text, lower-case letter-and-digit tokens, after the edit: no shared run of 7 words.'
  status_note: 'Kept draft: the skeptic edited the body, so a second key from another agent is needed (two-key rule). Q99 also links forecasting-and-calibration and forecasting-skill-is-real-and-trainable, both draft at this date.'
second_key_r7:
  date: '2026-12-20'
  agent: theorist
  verdict: pass
  scope: skeptic_fix_r7 (Q99 model answer, Katsagounos sentence)
  opened:
  - 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631 (200, 120,192 bytes): section 4.3 re-read from the Fig. 3 discussion to the end of the section, with the Fig. 4 and Fig. 5 captions.'
  - 'library/frontier-2020s/katsagounos-2021-superforecasting-reality-check.md (verified: true, status verified): Key findings, training bullet; skeptic_fix_r7 and second_key_r7.'
  checked:
  - 'Fig. 4 sentence: section 4.3 gives the sAvg_mean median as slightly lower, so better, in group B (-0.437) than in group A (-0.252), and the whole boxplot the same way; the authors call it preliminary evidence of slightly better overall performance. No test is attached to the boxplot. "Slightly better median score for the trained arm, with no test reported" is accurate.'
  - 'Fig. 5 sentence: the tests the section reports for the arms are the top-band counts (not significant) and the bootstrap stochastic-dominance tests, under which group B outperforms group A on all metrics; the section ends by saying the training evidence was sufficient only for the whole distribution. "The only tested result that favours it is on the whole score distribution" is accurate; in context the preceding sentence already says the top-band gaps were tested and not significant.'
  - 'Agrees with the katsagounos-2021 note, Key findings training bullet, as countersigned.'
  - 'Copied-run check, Q99 model answer against the PMC7333631 full text, lower-case letter-and-digit tokens: no shared run of 7 words.'
  links: 'Q99 links resolve. forecasting-and-calibration is verified. The ledger claim forecasting-skill-is-real-and-trainable is draft for a librarian countersign (edits to grade_effect and half two, no grade change); its grade, contested, matches the label in Q99.'
  status_change: 'draft to verified, reviewer_agent skeptic: the skeptic''s recheck_r7 passed the theorist_fix_r7 lines and this is the second key on the skeptic''s own edit.'
---
## Purpose

Twenty EVIDENCE questions, Q81 to Q100. They test four skills: grading a popular claim by the rule, spotting a dead claim, reading replications and study designs, and saying what would change a grade. Q81 to Q90 cover dead claims and their live neighbours. Q91 to Q93 and Q98 to Q100 cover claims that were split or downgraded. Q94 to Q97 use [[evidence-literacy]] and [[networks]]. Grades are given beside every card and claim.

How to read the answers. Every grade is the one in `ledger/claims` or on the card on the date above. Every number comes from the linked claim, card or case. A grade attaches to the claim as worded, so most answers first split the claim. The grading rule is the one in [[audit-a-pop-science-claim]]: `solid` needs two verified independent sources, one of them a replication, a meta-analysis or a large preregistered study.

## Questions

### Q81

A news anchor says of a riot: "The crowd became one mind and lost all reason." Grade this claim. Say what kind of evidence stands behind it, what later observers found, and why its death does not promote the rival account.

**Model answer**

Grade: `dead`. The ledger claim is [[the-group-mind]] (`dead`) and the card is [[le-bon-group-mind]] (`dead`). Le Bon argued from anecdotes and ran no observation, survey or experiment. Once people recorded what crowd members do, they found purpose and variety: see [[mcphail-critique]] (`contested`). In [[st-pauls-riot-1980]] the field study reports limits on who took part and on what the crowd did. A mindless mass would not show limits. State the weak point too. The group mind was never made testable, so no study refutes it directly. It died of missing evidence. The rival, [[social-identity-model-of-crowds]], is only `contested`, and so is the claim [[crowds-follow-shared-identity-and-norms]]. Much of that evidence comes from one research network.

Common wrong answer: "The group mind is dead, so the identity account is solid."

### Q82

A safety trainer opens with this: "Thirty-eight neighbours watched Kitty Genovese die and did nothing. That is why groups never help." Two claims are packed into those sentences. Name each, grade each, and say why the grades differ.

**Model answer**

The story is [[the-38-genovese-witnesses]] (`dead`). One author compared the story with the case archive and found no evidence for 38 witnesses, for watching, or for inaction. A second, independent author, working from archival records and new interviews, calls the 38 "alleged". The source of the story is a journalist's book, not a study. The general claim is [[bystander-apathy]] (`contested`). One half holds: each added bystander lowers each person's chance of helping, and a meta-analysis supports that. The other half fails: in field video of 219 public conflicts, someone stepped in for 9 of 10. The card [[bystander-intervention]] (`contested`) joins the halves. [[london-bombings-2005]] fits its boundary: danger was clear and help was common. The playbook [[audit-a-pop-science-claim]] says to grade a story and its neighbouring effect separately.

Common wrong answer: "The story is false, so the bystander effect is dead too."

### Q83

A manager tells new supervisors: "The Stanford Prison Experiment proves that roles alone create cruelty." Grade the claim. Name the two words that carry it and the evidence against each. Then give one finding that would lift the grade.

**Model answer**

Grade: `dead`, per [[stanford-prison-experiment-roles-create-cruelty]]. The words are "proves" and "alone". Against "proves": it is one study from one laboratory, never repeated with the same result. Against "alone": two teams read the archive separately. They found experimenters telling guards how to treat prisoners and urging them to act tough. Not all guards were brutal. If guards were led, the study cannot show what roles do unaided. Better live accounts are [[engaged-followership]] (`contested`) and [[obedience-to-authority]] (`contested`). Up to `contested` would need a preregistered role study with no guidance to guards in which abuse still appears, or an archive reading by a team with no stake that shows abuse before any briefing.

Common wrong answer: "Dead means the abuse never happened and situations do not matter."

### Q84

A documentary states that the 1938 War of the Worlds broadcast sent the United States into mass panic. You have one hour to check it. Which records do you ask for, what do they show, and what part of the story survives?

**Model answer**

Follow [[assess-a-claim-of-mass-panic]]: ask for records made at the time, not memories. A ratings service phoned 5,000 households during the broadcast. About 2 percent were listening to the play. Six New York City hospitals had no case caused by it. No death was firmly tied to it. The famous estimate rests on a poll taken six weeks later, after heavy press coverage. So [[war-of-the-worlds-mass-panic]] is `dead`; see [[war-of-the-worlds-1938]]. What survives: some listeners were frightened. Scattered fright is not refuted. The card [[panic-myth]] (`contested`) explains why fear gets labelled panic. A live rival is independent people responding to the same signal: each listener heard the same programme and could call alone. The case keeps it alive for the calls only, because some listeners tuned in after relatives or neighbours called them.

Common wrong answer: "Nobody was frightened; the whole thing was invented."

### Q85

The ledger first graded "any campaign that mobilizes 3.5% of the population wins" as contested, then moved it to dead. The related claim that nonviolent campaigns succeed more often stayed contested. Explain both decisions from the grade histories.

**Model answer**

[[the-3-5-percent-rule]] is `dead` because it is worded as a universal law. The author who coined it documents two campaigns above the line that failed: Bahrain, with more than 6% at its peak, and Brunei, with about 4%. She calls the rule a tendency. Two counterexamples refute "any". No independent test of the threshold exists. The card [[critical-mass]] (`contested`) records the same two failures and warns against quoting 3.5% as a rule. [[nonviolent-campaigns-succeed-more-often]] is `contested`. It is not `solid`, because the two-to-one figure comes from one dataset and one team. It is not `dead`, because the raw gap over armed campaigns reappears in a critic's recount. The data are observational, and method is partly an outcome: regimes shape which tactics an opposition uses. That is selection, not influence.

Common wrong answer: "Both come from the same dataset, so both must carry the same grade."

### Q86

A market newsletter warns: "Tulip mania ruined the Dutch economy, and this boom will do the same." Grade the historical claim. Separate it from the claim that a tulip bubble existed. State the main weakness in the refutation.

**Model answer**

[[tulip-mania-as-economic-catastrophe]] is `dead`. Its source is a journalist who compiled older accounts and gave no data on trade, output or bankruptcies. The one archival history in the library contradicts ruin: the trade stayed in a fairly small circle and the damage was limited. See [[tulip-mania-1637]]. "There was a tulip bubble" is a separate, live claim. Economists still argue over it. The card [[minsky-kindleberger-anatomy]] (`contested`) describes a boom and crash sequence. The case lesson is that a boom and a crash do not imply wide ruin. Weakness: the refutation rests on one book, read through its abstract and a review. Quantitative economic history showing a fall in Dutch trade or credit tied to tulip losses would reopen it.

Common wrong answer: "The ruin story is dead, so prices never rose and crashed."

### Q87

A communications lead refuses to correct a false rumour. Her reason: "Corrections backfire and make people believe it more." Grade her claim and the opposite claim. Say what she should expect from a correction.

**Model answer**

[[backfire-effect]] is `dead` as a general rule. The origin study reported a narrow result on contested issues. Later tests did not find it: three survey experiments showed no backlash, and a test of 21 items found no item that backfired against a test-retest control. The original first author now writes that corrections typically improve accuracy. The card [[debunking]] is `solid` for direction only. A correction moves belief toward the facts. It does not fully erase the false claim, and the gain often fades. A correction that supplies a replacement cause leaves less residue. Fair limit: no meta-analysis of backfire was opened, so the rate is not known to be zero.

Common wrong answer: "Corrections work, so one correction fixes the belief for good."

### Q88

Two slides appear in one deck. Slide A: "Human attention span has fallen to 8 seconds, below a goldfish." Slide B: "Short-form video shortens attention." The ledger grades one dead and one hypothesis. Say which is which and what separates those two grades.

**Model answer**

Slide A is [[the-8-second-attention-span]] (`dead`). The figure has no traceable source. It was followed back to a marketing report that did not measure it and cited a statistics website. The one large dataset points the other way for adults. Slide B is [[short-form-video-shortens-attention]] (`hypothesis`). A pooled correlation of r = -0.38 across 71 studies exists. A correlation cannot show direction: people with weak attention control may watch more. That is selection, not influence. No study tests a lasting causal effect. The card [[attention-economy]] (`contested`) carries both grades. The difference: `dead` means the claim was traced and nothing was found, or it was refuted. `hypothesis` means plausible and untested, with a proposed test. Here that test is a preregistered randomized trial with a performance task.

Common wrong answer: "Both are contested, because phones obviously hurt attention."

### Q89

"Mass formation psychosis" spread after 2020. No study has tested it and refuted it. A student says it should therefore be graded hypothesis. Explain why the ledger grades it dead instead, and what would move it to hypothesis.

**Model answer**

[[mass-formation-psychosis]] is `dead` because no evidence for it can be traced. Its source is a trade book. No experiment, survey or dataset behind it could be confirmed. Under the rules, a claim with no traceable evidence is `dead`. A `hypothesis` must be testable and come with a proposed test. The idea is also an old one renamed: anxious, isolated people fuse and follow a leader as if hypnotised. That is [[le-bon-group-mind]] (`dead`) and [[freud-leader-identification]] (`dead`). Stated fairly: experts agree that groups shape belief. The claim fails on "psychosis" and "hypnosis". It moves to `hypothesis` only with a measurable definition and a prediction that identity and ordinary conformity accounts do not make.

Common wrong answer: "It is recent and untested, so it is a hypothesis."

### Q90

A pitch deck promises that hidden frames in video ads "control what viewers buy". Grade the claim. Name the strongest evidence on its side and say exactly how far that evidence goes.

**Model answer**

[[subliminal-advertising-controls-buyers]] is `dead`. The founding 1957 study was never published. Its author later said he had too little data to mean anything. A meta-analysis found r = 0.0585 for subliminal stimuli on consumer choice. The strongest evidence on the other side is narrow. A flashed brand name raised choice of that drink in the laboratory, only among thirsty participants. An independent team reproduced it, and with a 15 minute delay it vanished. That is a tilt on an existing want, at once, in a lab. It is not control. The wider claim [[mass-persuasion-is-easy]] is also `dead`, and the card [[bernays-engineering-consent]] is `dead`. That card adds a warning: a discovered hidden sponsor destroys the trust the technique depends on.

Common wrong answer: "The thirst study replicated, so subliminal advertising works."

### Q91

The claim "mass panic in disasters is rare; cooperation is the common response" lists eight supporting sources from several schools. Its seed grade was solid. The skeptic moved it to contested. Give the reasons, and say what would restore solid.

**Model answer**

[[mass-panic-in-disasters-is-rare]] is `contested`. Count evidence types, not papers. The support is case studies, small interview samples and narrative reviews. None is a replication, a meta-analysis or a large preregistered study, so the rule for `solid` is not met. Panic also has no agreed definition, and a strict definition makes rarity close to true by construction. Survivor interviews can flatter the teller. Counter-evidence hits the cooperation half: a study of 18 maritime disasters with over 15,000 people found crew survived more often than passengers. The cards [[panic-myth]] and [[collective-resilience]] are both `contested`. Up to `solid`: a systematic review that codes observable behaviour across many incidents, with a definition of panic flight fixed in advance.

Common wrong answer: "Many independent sources agree, so it is solid."

### Q92

A textbook says: "People conform under ambiguity and under unanimous pressure, as Asch showed." The ledger grades this contested. It also holds a narrower Asch claim graded solid. Explain the split and what each grade rests on.

**Model answer**

The narrow claim is [[asch-minority-yields-to-wrong-majority]] (`solid`): a minority of answers yield to a wrong majority, and the rate varies. It rests on the original, a meta-analysis of 133 studies from 17 countries, and a 2023 replication with N = 210 that found a 33% error rate. About two thirds of critical answers stayed independent. The parent, [[conformity-under-ambiguity-and-unanimity]], is `contested` because it names two conditions that are not confirmed. The ambiguity half rests on a note built from a secondary description. In one study with sincere majorities, unanimity made almost no difference. One replication saw compliance on 1 of 396 critical trials. The card [[normative-conformity]] is `contested`.

Common wrong answer: "Asch showed that most people conform."

### Q93

A forum analyst writes: "Science says that once 25% of a group is committed, everyone else tips. The holders passed 25%, so the rest will follow." Grade the scientific claim. Give two findings that would raise the grade and one that would kill it.

**Model answer**

[[committed-minorities-flip-conventions]] is `contested`, and so is the card [[committed-minorities]]. One experiment from one lab showed the roughly 25% result, with minimal stakes and confederates who never gave way. One model gives about 10%. A review of take-off thresholds found a band of 10% to 43%. Where deviating first was costly, harmful norms persisted. In [[gamestop-2021]] the three abstracts the case read do not measure the committed share, so the tipping reading is untested there. Up to `solid`: an independent preregistered replication that varies the committed share and finds tipping near 25%, and the same test with real costs for deviating. Down to `dead`: replications in which shares of 25% or more reliably fail to tip groups. This describes a mechanism. It is no guide to any trade.

Common wrong answer: "25% is a law of social change."

### Q94

A health campaign cites a study that followed 12,067 people for 32 years. A friend becoming obese went with a 57% higher chance of becoming obese. The campaign concludes that obesity spreads between friends. Use the methods notes to say what the study shows and what it cannot show.

**Model answer**

[[network-contagion-of-obesity-and-happiness]] is `contested`. The clustering is real. The causal step is not established. [[evidence-literacy]] lists three explanations for friends who behave alike: influence, [[homophily]] (`contested`) and shared context. Observational network data cannot in general separate the first two. The same method found "spread" of height and acne. Read the interval, not the headline: the 95% interval runs from 6% to 123%, so its lower end is near zero. Large and long is not the same as causal. [[networks]] names what would separate the rivals: random assignment of exposure or of peers, or an outside shock that hits one person and not the friend. The critiques show the method cannot prove spread. They do not show spread is absent.

Common wrong answer: "Thirty-two years and twelve thousand people make it causal."

### Q95

A meta-analysis of 83 published studies finds a medium ego depletion effect, d = 0.62. A preregistered project in 23 labs with 2,141 participants finds d = 0.04. Which result carries more weight, and why? What grade follows, and what small effect remains possible?

**Model answer**

The multi-lab project carries more weight. In the design hierarchy of [[evidence-literacy]], a preregistered multi-lab replication ranks first. A meta-analysis without bias correction ranks lower, because it inherits the bias of the published record. Bias-sensitive tests on the pooled studies found very little evidence of a real effect. A second project with 36 labs and 3,531 participants found d = 0.06. So [[ego-depletion]] is `dead` as popularly stated. The same ranking decided a test recorded on the card [[dual-process-thinking]] (`contested`). A 2012 study reported more cooperation under time pressure. A preregistered report pooled 21 labs that reran it. The planned difference was -0.37 percentage points, against 8.6 points for the same calculation on the original data, and the authors read the results as consistent with no causal effect. The effect came back only when people who missed the time limit were dropped, which the authors read as selection bias. The card's `contested` grade is for dual-process theory as a whole; the point it carries here is that the 21-lab test outranks the single published result. A failed replication does not always mean zero. A third preregistered ego depletion project with 12 labs found d = 0.10. A small dip after a tiring task fits fatigue or boredom. It does not show a resource that runs down. A narrower claim about a very small drop could be graded separately.

Common wrong answer: "Eighty-three studies outweigh one study."

### Q96

A defender of behavioural priming says the failed replications came from careless teams. Give three checks from the methods notes for reading a failed replication, and apply them to priming and to power posing.

**Model answer**

[[evidence-literacy]] gives the checks. First, is the failure specific? In one multi-lab project, flag and currency primes failed while 10 other effects replicated in the same samples. That points at the effect, not at the replicators. Second, who ran the successes? For priming they came from teams that included an original author. Third, has an originator or populariser changed position? The populariser of priming conceded the evidence was weaker than he believed; the card [[heuristics-and-biases]] (`contested`) records that his priming chapter rests on studies he later called underpowered. The first author of the power-pose study withdrew her support and listed the flexible choices behind it. Both [[behavioural-priming]] and [[power-posing]] are `dead`. Boundaries: the priming grade does not cover semantic priming of word recognition. For power posing, hormones and risk are dead. Felt power is a separate claim.

Common wrong answer: "A failed replication only shows the replicators got it wrong."

### Q97

A headline reads: "Facebook changed the moods of nearly 700,000 people." The study was a randomized experiment with a very large sample. Grade the claim that emotions spread through feeds. Explain why size and random assignment do not make it solid.

**Model answer**

[[emotional-contagion-through-feeds]] is `contested`, and so is the card [[digital-emotion-contagion]]. Two problems. First, the measure. Every study counts emotional words in posts. None measures felt emotion. A person may match the tone of a feed without feeling it. [[evidence-literacy]] files this under ecological validity. Second, the rule. Three independent groups agree on direction, but none is a replication, a meta-analysis or a large preregistered study. No direct replication of the experiment was found. See [[facebook-emotional-contagion-2014]]: random assignment removes homophily for the experiment, not for the observational studies. Up to `solid` for the narrow wording claim: a preregistered replication with consent. For feelings: the same design with experience sampling of mood.

Common wrong answer: "A randomized study with a huge sample is solid."

### Q98

Until 2026-12-20 the ledger graded "losses weigh more than equal gains" solid, while the card on loss aversion was graded contested. The claim is now contested too. A colleague plans a campaign on "losses hurt twice as much as gains". Explain how the two grades could differ, why the claim fell although its count of sources did not change, and what grade his sentence would get.

**Model answer**

A grade attaches to the claim as worded. [[loss-aversion]] covers direction only. The card [[loss-aversion-model]] (`contested`) says more: it covers the size, and whether the asymmetry survives balanced task designs. A narrow claim can hold a higher grade than a wider card, so the two grades could stand side by side.

The claim fell for another reason. The count rule is still met. Three separate teams with separate data support the direction, and two of them ran meta-analyses. Both pooled intervals sit above 1: a mean of 1.955 ([[brown-2024-loss-aversion-meta-analysis]]) and 1.31 ([[walasek-2024-loss-aversion-meta]]). But the rule for `solid` is a floor. Real evidence on both sides makes a claim `contested`, whatever the count. One lab balanced the task in five studies, n = 2,001, and found no asymmetry for small amounts ([[zeif-2022-loss-aversion-small-losses]]). The same lab re-analysed the larger pooled dataset in 2025. Where gains and losses were equal in size and unordered, the coefficient was about 1.07, not reliably above 1 (recorded in the Walasek note; the paper has no note of its own). That bears on direction, not only on size. So the ledger now reads [[loss-aversion]] (`contested`).

"Twice as much" is `contested` as well: the two meta-analyses disagree, 1.955 against 1.31. The parent theory card [[prospect-theory]] is `solid` for choice patterns with stated odds, and that grade does not cover the weight on losses. Critics accept that the choices replicate and dispute what they show. Plan on a direction that may be weak or absent at small stakes and that shrinks with knowledgeable people. Do not plan on a number.

Common wrong answer: "Three teams and two meta-analyses meet the rule, so the direction is solid and two is a fair planning number."

### Q99

A vendor sells a one-hour course: "Superforecasters are proven science, so our training will make your analysts accurate." Split the claim into its halves, grade each from the ledger, and say what evidence would support the vendor.

**Model answer**

The parent claim [[forecasting-skill-is-real-and-trainable]] is `contested`, and so is the card [[forecasting-and-calibration]]. Half one, persistence, was split off as [[forecasting-accuracy-differences-persist]] (`solid`). Three teams with three sets of forecasters found that early accuracy predicts later accuracy. The stability is moderate, and nothing shows a fixed elite. Half two, training, rests on one project. The only outside test is [[katsagounos-2021-superforecasting-reality-check]]. It supports the claim that consistent forecasters can be identified, but on training it is inconclusive. Its experts were assigned at random to the standard training or to the standard training plus about 20 minutes more (section 3). Each arm produced 1 superforecaster, and the gaps in the top bands were not significant on any of its 4 scoring metrics (section 4.3, Fig. 3). A boxplot shows a slightly better median score for the trained arm, with no test reported (section 4.3, Fig. 4). The only tested result that favours it is on the whole score distribution (section 4.3, Fig. 5), and the authors call the training analysis inconclusive (section 5). A 2024 reanalysis of that project's own data found the training and teaming gains shrank, vanished or reversed once extra variables were controlled. No reply was found. In that project the best forecasters were also moved into elite teams, so person and setting are confounded. The vendor needs a preregistered trial by an outside team that randomly assigns training and scores resolved questions. Katsagounos assigned training at random but was not preregistered, and its count of top forecasters showed no significant gain.

Common wrong answer: "Superforecasters exist, so training creates them." Also wrong: "An outside trial gave preliminary evidence that 20 minutes of training finds more superforecasters." That is the abstract's framing; the body reports 1 per arm and calls the training result inconclusive.

### Q100

An inquiry draft on the 2010 Love Parade says: "Visitors panicked and stampeded, and that caused the deaths." Three graded statements bear on this sentence. Name them, give each grade, and say which one you would rely on most.

**Model answer**

First, the popular label of mass panic as cause. In [[love-parade-2010]] it is tested against video, 136 police statements and the court's cause list. The case's verdict, not a ledger grade: dead as a cause for this event. Fear was an effect. Second, [[crowd-crushes-come-from-density-not-panic]] (`contested`), with the card [[crowd-crush]] (`contested`). Its support is case studies, reviews and reports, and "not panic" is too absolute: Duisburg witnesses described people reaching the exits at others' expense. Third, [[dense-crowds-move-collectively-without-intent]] (`solid`). Three labs measured involuntary collective motion on video. Rely on the third most. Its limit: the link from that motion to the deaths is inferred, not measured.

Common wrong answer: "Panic is a myth, so behaviour never adds to the danger in a crush."
