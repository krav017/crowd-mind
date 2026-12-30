# Red-team round 2 fix list, part MINDEX (owner: theorist)

Brief: `work/brief-redteam-fix-r2.md`. Edit only the files listed here.

## mind/06-intervention-design.md

- **FAIL (firm)**; audit part `work/redteam-r2-M1.md` (the block on this unit has the full evidence). Class: W54
- Finding: tools/wording_check.py --offline --cross reports 2 prose hits at line 10, frontmatter record skeptic_r6t_p8 > checked: unquoted runs of 11 and 13 words equal to the Overt row of Table 1 and to a supplement sentence of the Costello preprint (confirmed by eye in the cached text of https://arxiv.org/pdf/2611.05572). DECISIONS.md 2026-12-20 puts frontmatter change records under the copied-run rule; the body is clean and every body sentence, figure and grade label holds. Round 1 M1 called this location a judgement call.
- Auditor's correction: Reword the record only. Run A, the bracket after 'Table 1, p. 4 (Overt:': '(Overt: participants get advance notice that the AI aims to change their minds)'. Run B, the clause after 'the supplement line that': 'this is the only arm whose 95% interval still allows over half the effect to be lost'. Then re-run the wording check and correct the record's closing line, which says 0 hits.

## mind/playbooks/detect-a-late-stage-mania.md

- **FAIL (firm)**; audit part `work/redteam-r2-M1.md` (the block on this unit has the full evidence). Class: W44 (with W53, W55); second finding W48
- Finding: Line 87 says a second team 'with separate data' agrees hedge funds were the most aggressive buyers. The open full texts show both studies read hedge fund holdings from the Thomson Financial 13F filings database: 53 managers in Brunnermeier and Nagel (https://www.princeton.edu/~markus/research/papers/hedgefunds_bubble.pdf, section I.B) and 688 hedge fund firms in Griffin et al. (https://ndownloader.figshare.com/files/41888757, section I.B); only the March 2000 trading result uses separate Nasdaq clearing records. Second finding, JC: the absence line at line 63 omits the held bollen-2011-twitter-mood, which scored a happy mood dimension and tested the index.
- Auditor's correction: Line 87: 'A second team agrees that hedge funds were the most aggressive buyers, but not from separate data: both studies read hedge fund holdings from quarterly 13F filings in the Thomson Financial database, 53 managers in the first and 688 hedge fund firms in the second. From Nasdaq clearing records, which the first study did not use, the second team adds that the turn in March 2000 came with a broad sell-off by institutions, while individuals bought faster as prices fell (`griffin-2011-tech-bubble`). Two teams, one episode; the data sections of both full texts were opened on 2026-12-28, the rest is from the abstracts.' Line 63, add after the absence sentence: 'The nearest held tests point away from joy. One study scored public mood in Twitter posts on six dimensions, happy among them, and tested it against daily moves of the Dow Jones index; a later attempt could not reproduce it out of sample and reports that calm, not happiness, was the dimension that mattered (`bollen-2011-twitter-mood`). National stock indexes fell after soccer losses, and no matching rise after wins is reported (`edmans-2007-sports-sentiment`).'

## exams/exam-explain-physical-and-movements.md Q14

- **FAIL (JC)**; audit part `work/redteam-r2-A3.md` (the block on this unit has the full evidence). Class: W49
- Finding: Line 183 says the elaborated-social-identity-model card "describes escalation inside one event, not spread between cities". The card's Evidence (line 67, added 2026-12-27, r7_twins) now carries drury-2020-riot-diffusion, "step 7 carried from place to place", and Hong Kong 2019 spread; the one-event boundary is on the riot-escalation card (line 49), not on the card Q14 links.
- Auditor's correction: "But the card's mechanism is written for escalation inside one event. Its one extension to spread between places is a set of 68 interviews on the 2011 English riots by the model's own network, fitted after the event (`drury-2020-riot-diffusion`), so it does not show that identity carried Gezi from city to city."

## exams/exam-intervene-ethically.md Q76

- **FAIL (firm)**; audit part `work/redteam-r2-A3.md` (the block on this unit has the full evidence). Class: W49
- Finding: Line 191 says "per the same card: stating the aim weakens persuasion", citing one preprint. map/7-media-digital-crowds/ai/ai-persuasion.md line 250 (changed 2026-12-28) says it "may cost persuasion. Two held preprints tested it and they disagree": costello-2025-just-the-facts found no detectable loss (9.10 against 10.9 points, 132 US adults). mind/08-ethics-line.md line 111, mind/06-intervention-design.md line 54 and frontier/review.md line 771 already carry both.
- Auditor's correction: "Cost of the honest design, per the same card: stating the aim may weaken persuasion; the two held tests, both preprints from separate teams, disagree. In one (1,500 UK adults) showing people the chatbot's instructions about halved its effect on a policy view, 12.6 to 6.3 points (`rauchfleisch-2026-persuasive-intent-disclosure`). In the other, 132 US adults told beforehand that the AI would try to change their minds showed no detectable loss, 9.10 against 10.9 points (`costello-2025-just-the-facts`). Plan for a smaller effect, down to about half, and accept it."

## mind/playbooks/detect-synthetic-consensus.md

- **FAIL (firm)**; audit part `work/redteam-r2-M2.md` (the block on this unit has the full evidence). Class: W49, W53
- Finding: L42 says two held experiments varied the number of bots and that in the Twitter experiment 'coordinated bots set how many sources reached a user'. The PLOS ONE full text of Monsted 2017 (https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0184148, opened today) shows 39 bots throughout and a per-user source count that came from which users followed the bots back; the sibling frontier/hypothesis-synthetic-majority-perception.md already says it 'was not assigned'.
- Auditor's correction: Only the Ye experiment varied the number of bots by design (2, 3 or 4 of 12 seats). In the Twitter experiment 39 coordinated bots pushed the same hashtags; the number of distinct bots reaching a user was not assigned, it followed from which users had followed the bots back. The better fit of the count-of-sources model is a model fit on self-selected exposure, not a randomized dose; the outcome was retweets, not belief.

## exams/exam-explain-physical-and-movements.md Q13

- **MINOR, wrong fact only**; audit part `work/redteam-r2-A3.md` (the block on this unit has the full evidence). Class: scope wording
- Finding: Line 174 says "The three studies built on these applications share one dataset and one first author"; library/bench/mcadam-1986-high-risk-activism.md (Replication and critique) records a fourth study on the same applications with another first author, Fernandez and McAdam 1988, not held. All other lines match the case, cards and the abstracts re-opened at OpenAlex (10.1086/228463: 720 and 241 no-shows).
- Auditor's correction: "The three held studies built on these applications (1986, 1989, 1993) share one dataset and one first author, so they are one line of evidence."

## exams/exam-explain-physical-and-movements.md Q18

- **MINOR, wrong fact only**; audit part `work/redteam-r2-A3.md` (the block on this unit has the full evidence). Class: date
- Finding: Line 219 says the Twitter collection "failed for six days in early October". The case (rival 5) and the PLOS full text re-opened (journals.plos.org, 10.1371/journal.pone.0064679, Methods) give 29 September to 4 October 2011; six days is right, two are in September.
- Auditor's correction: "the study's collection also failed for six days, from 29 September to 4 October 2011"

## exams/exam-predict-and-forecast.md Q51

- **MINOR, wrong fact only**; audit part `work/redteam-r2-A3.md` (the block on this unit has the full evidence). Class: number
- Finding: Stem (line 151) sets the date at late November 2017 with a rise of ten months. The case and the San Francisco Fed letter re-opened (frbsf.org economic letter, May 2018) date the roughly ten-month rise from 22 February to the 17 December 2017 peak, so late November is about nine months. The model answer matches the claim, both Goetzmann abstracts (OpenAlex 10.3386/w21693, 10.3386/w34903) and the cards.
- Auditor's correction: "Bitcoin has risen for about nine months" (or set the scenario in early December 2017, before futures open on 10 December).

## exams/exam-explain-markets-and-digital.md Q32

- **MINOR, wrong fact only**; audit part `work/redteam-r2-A2.md` (the block on this unit has the full evidence). Class: W44
- Finding: Line 176 says 'a trained student network'. cases/digital/kony-2012.md and library/bench/gregory-2012-kony-video-advocacy.md say only a student base built through school screenings; a repo grep finds 'trained' for this topic nowhere else, and the Gregory text could not be re-opened. All other figures (66,000; over 9 million; 9.6 million followers; awareness traced to one account) confirmed on the Pew report page.
- Auditor's correction: an organization with a film and a student base built over about seven years of school screenings launched the push.


# Twins: other places that repeat a wrong fact corrected today

The corrected library note is the source for each (its report is named). Correct that statement only; same record and same signing as the rest of the part.

## exams/exam-intervene-ethically.md, line 155

- says the five Newcastle metro drills were unannounced. The 1991 paper does not say whether users were warned; the two staff in drill 2 knew (`proulx-1991-underground-evacuation-messages`).

## Also: exams/exam-explain-physical-and-movements.md

- Line 102: "Each toll comes from a party to a dispute": Salamati credits Associated Press and Reuters; the 2,431 has no named issuer (`work/redteam-fix-r2-CASES-report.md` has the evidence).

## Also: exams/exam-explain-markets-and-digital.md

- Line 159: "one primary study without replication": scope it to the library, which holds no replication (`work/redteam-fix-r2-CASES-report.md` has the evidence).

## Also: mind/playbooks/design-a-social-proof-message.md

- Line 29: a norm message "often no larger than a plain request": the card says the comparison is not settled (`work/redteam-fix-r2-CASES-report.md` has the evidence).
