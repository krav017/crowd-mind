---
id: automatic-obedience
type: claim
claim: People obey authority automatically
grade: contested
supporting: [milgram-1974-obedience, burger-2009-replicating-milgram, dolinski-2017-electric-shock-2015, milgram-1963-behavioral-study]
opposing: [haslam-2012-contesting-conformity, haslam-2014-nothing-by-mere-authority, reicher-2012-working-toward-experimenter, packer-2008-systematic-disobedience, perry-2019-credibility-incredulity, haslam-2014-meta-milgram]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-30
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All 15 cited notes opened, with their Replication and critique sections. 26 of 40, 70 adults, 0% to nearly 100%, 150 volts, 91 recordings, 18 of 23, 21 of 23 conditions, N = 740 and 43.6% match; the three outside tests match the birney-2022 note. Units: 3 for (Milgram, Burger, Dolinski), against: the Haslam and Reicher group, and reanalyses of one archive (Packer; Perry with the 2014 synthesis). None tests automaticity; contested stands. Sibling cards obedience-to-authority and engaged-followership compared. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["two clauses the sibling cards carry and this file lacked, both from cited notes: the 2018 answer to the interview study, and the outside result against the responsibility reading"]}
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; three changed passages and one list entry. Hollander sentences against the hollander-2017 note (Method; Key findings): 91 archived recordings of interviews held right after the sessions, obedient participants mostly did not explain themselves by identification with science, many treated the situation as harmless and trusted the experimenter, accounts varied, abstract only: match. Synthesis paragraph against the haslam-2014-meta-milgram note (Method; Key findings; Replication and critique): 21 of 23 conditions, N = 740, 43.6% to the maximum, eight predictors with no direction or size in the abstract, first author Nick Haslam, shares Gina Perry with perry-2019, reuses one laboratory's records: match. Dead test: the second bullet is met by the note and the first is not; reading it as both needed is consistent with the body. Lists: 9 slugs exist, all verified true (haslam-2012 reads draft pending the g-k signatures). Units: supporting 3, opposing 5. Grade contested follows. Not carried, and not wrong: the note also records a 2018 reply by Haslam and Reicher to the Hollander paper; see work/countersign-ledger-fails.md, last section. wording_check offline cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "reworded two phrases that sat close to the Burger and Dolinski abstracts"
    - "made clear that the 2014 synthesis is by Nick Haslam, not S. Alexander Haslam, and added its moderator finding"
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'absence-triage-T1: X0044 (S-A)'
  - 'absence-triage-T1: X0194 (L-B downstream, Hollander)'
  opened:
  - 'library/bench/haslam-2014-meta-milgram.md, read in full (verified: true; independence_group milgram-yale-data).'
  - 'library/bench/hollander-2017-normalizing-trust.md, read in full (verified: true; status draft for a wording fix).'
  - 'https://api.openalex.org/works/doi:10.1371/journal.pone.0093927 (200): abstract rebuilt; 23 conditions, 21 kept, N = 740, 43.6%, eight factors match; is_retracted false.'
  - 'https://api.openalex.org/works/doi:10.1111/bjso.12206 (200): abstract rebuilt; 91 recordings, four accounts for continuing, identification with science not the usual account; is_retracted false.'
  changes:
  - 'Why this grade, last paragraph: the stale no-note line now cites haslam-2014-meta-milgram, with the limits the note records (one laboratory, shared author with perry-2019, no direction per factor).'
  - 'Evidence against automatic obedience: one passage added after the Reicher sentence, on the Hollander and Turowetz critique of the identification reading.'
  - 'What would change the grade, down to dead: the two bullets are marked as a joint test; the second is marked met and the first not met, with the reason the grade does not move.'
  lists: 'haslam-2014-meta-milgram added to opposing: a pooled rate under one half and eight predictors run against a reflex. hollander-2017-normalizing-trust is in neither list: it tests the rival reading, not the claim.'
  grade_effect: 'none; contested stands. Decision stated in the body: the dead test needs both bullets and the prod replication is still missing.'
  twins: 'python3 tools/twins.py --slug haslam-2014-meta-milgram and --slug hollander-2017-normalizing-trust: copies in map/2-social-influence/obedience/ (obedience-to-authority, engaged-followership) agree; no other ledger copy.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
carryback_p8: {date: 2026-12-27, added: [milgram-1963-behavioral-study, birney-2022-toxic-science, caspar-2016-coercion-agency, haslam-2014-happy-service], thin_lines_changed: 1}
redteam_fix_r2: {date: 2026-12-30, changed: "synthesis paragraph: the direction of each predictor added from the note's full-text reading, with the authors' caution on legitimacy; grade unchanged"}
librarian_redteam_r2: {date: 2026-12-30, checked: "Synthesis paragraph against the full text re-opened at PMC3976349: Table 5 has 14 features and eight significant ones, each direction matches its sign, and the authors suspect collinearity behind the legitimacy result and say it may be unreliable. N = 740, 43.6% match the note. Grade contested holds", verdict: pass}
---
## Why this grade

The behaviour is real. The word "automatically" has no support.

Support for the behaviour. In [[milgram-1963-behavioral-study]], the first published condition of the series that [[milgram-1974-obedience]] later told in full, 26 of 40 participants went to the highest switch. The two are one source. [[burger-2009-replicating-milgram]] ran 70 adults up to 150 volts in 2006 and found rates a little below Milgram's. [[dolinski-2017-electric-shock-2015]] used the same shortened procedure and found rates about as high as in the original studies. These are two independent partial replications. Both stop early, so behaviour at high voltage is inferred. Neither tests why people continue. [[blass-1999-milgram-paradigm]] is a review whose findings were not read, so it is history of the debate and not counted.

Evidence against automatic obedience. [[haslam-2012-contesting-conformity]] reports that rates across about 30 variants ran from 0% to nearly 100%, and that most participants in the whole series did not go to the end. A reflex would not vary like that. [[packer-2008-systematic-disobedience]] found that refusals in eight of Milgram's experiments peaked at 150 volts, where the learner first asks to leave. [[haslam-2014-nothing-by-mere-authority]] found that order-like prods lowered continuation and appeals to science raised it. [[reicher-2012-working-toward-experimenter]] reads the variation as identification with the experimenter or the learner. That reading has its own critic. [[hollander-2017-normalizing-trust]], by authors outside both camps, examined 91 archived recordings of the interviews held right after the sessions. Obedient participants mostly did not explain themselves by identification with science, which is what the identification reading predicts they would say. Many described the situation as harmless and trusted the experimenter (note, Key findings; abstract only). The accounts were several and varied, so this weakens the identification reading without restoring a reflex. Haslam and Reicher answered in 2018 that the interviews put people on the defensive and did not invite talk about science; the critics replied, and the text of that reply was not opened (note, Replication and critique). For that reason it is in neither list. [[perry-2019-credibility-incredulity]] used Milgram's archive. In 18 of 23 variations, full believers gave lower shocks than doubters.

Tests of the rival readings, in neither list because none tests automaticity. The identification team's own four studies gave a mixed result: in two, people did more of an unpleasant task when told it served neuroscience than when told it served social science, and a third did not reproduce that ([[birney-2022-toxic-science]]). The Birney note records three outside tests that have no notes of their own and carry no weight here. Two found no effect: identifying with the experimenter did not go with more obedience in a preregistered study of 70 people giving real, mild shocks (Le and Caspar 2026), and a science framing did no more than a marketing one (Grzyb and colleagues 2025). One, with a robot fish as victim, found more harm after a pro-science prompt (Bègue and Vezirian 2021). [[caspar-2016-coercion-agency]] supports a third reading, a shift of responsibility: people acting under orders showed a weaker sense of agency than people choosing freely. The note records a dispute over that measure and an outside study, on another task, in which people who complied reported more responsibility, not less. The 2016 paper did not test whether the shift makes people go on.

Limits of the opposition. The three Haslam and Reicher papers are one group, together with the Birney paper and [[haslam-2014-happy-service]], an archive study of how participants said they felt afterwards. Their experiment used an analogue task with adjectives, not shocks. Packer and Perry reuse Milgram's own records. Perry's belief measure may reflect answers given after the fact.

Not solid: nothing tests automaticity and finds it. Not dead: the rival accounts are not independently replicated either, outside tests of the leading one are split, and high compliance in the baseline condition holds.

A synthesis from a team outside the Haslam and Reicher group, [[haslam-2014-meta-milgram]], pooled the 21 of Milgram's 23 conditions (N = 740) in which obedience meant going to the maximum voltage. The overall rate was 43.6%. Eight of 14 coded features of the set-up predicted who went on to 450 volts (note, Key findings; full text, Table 5). Fewer did so when the experimenter was not directive, when experimenters were inconsistent, when a group pressed the teacher to disobey, when the experimenter left, and when the learner was physically closer or a friend or relative. More did so when someone else gave the shock. One result ran against expectation: more obeyed when a peer held the authority role. The authors suspect overlap among the predictors and say this one may be unreliable. Its first author is Nick Haslam, not S. Alexander Haslam. It reuses Milgram's own records and shares the author Gina Perry with [[perry-2019-credibility-incredulity]], so it is a second look at one laboratory's data, not new data (note, Replication and critique).

## What would change the grade

Down to dead, both needed:
- An independent, preregistered replication of the prod experiment in a shock-style procedure showing again that direct orders reduce compliance. Not met: the outside tests above vary the framing or measure identification, not the prods.
- A source note for the 21-condition synthesis, confirming that fewer than half of participants went to the maximum across conditions. Met on 2026-12-20: [[haslam-2014-meta-milgram]] records 43.6%.

The second point alone does not move the grade. The 43.6% was read from the abstract when the grade was set, and it leaves both reasons under "not dead" standing: the rival accounts still lack an independent replication, and one of them now has a published critic.

Up toward solid, for a narrower claim only (most people continue in the baseline procedure when a scientist asks):
- A third independent replication with a belief check that excludes doubters and still finds high rates.

Up for the claim as stated: studies showing that compliance stays high when the authority gives a bare order with no stated purpose, across several settings.
