# Red-team round 2 fixes, part MINDEX: owner's report (theorist, 2026-12-30)

Eight files changed. All are `status: draft`, `reviewer_agent` cleared, with one `redteam_fix_r2` record each. `validate.py`: 0 errors. `wording_check.py --offline --cross` on the eight files: one hit left, `exams/exam-explain-markets-and-digital.md:213` (Q36, 8 tokens, a pair of percentages from Eady 2023). It was there before and is not on the list, so it was left.

## Per unit

- `mind/06-intervention-design.md`. Record `skeptic_r6t_p8` only. The two runs are reworded, and its closing line no longer claims a clean record. Source: the arXiv PDF 2611.05572 opened today (Table 1; the supplement sentence after Table S6). No body line changed.
- `mind/playbooks/detect-a-late-stage-mania.md`, steps 8 and 10 of the worked example. Source for the first study: Brunnermeier and Nagel, author's copy, section I.B, opened today (Thomson Financial's CDA/Spectrum database, 13F filings, 53 managers). Source for the second: Griffin and colleagues, section I, parts B and C (Thomson Financial 13f database, 688 hedge fund firms; Nasdaq clearing records), and section III.A on the peak. The repository link answered 403 to me today. I did not try another route. I read the copy that auditor M1 saved from that link on 2026-12-28 (scratchpad folder `rt2-M1/dl/griffin`).
- Same file, step 11. The absence line is scoped to members of a crowd. `bollen-2011-twitter-mood` and `edmans-2007-sports-sentiment` are added from their notes.
- `mind/playbooks/detect-synthetic-consensus.md`, When to use. Source: the PLOS ONE full text opened today (Methods: 39 bots, follow-back list, 15 November to 2 December 2014; Models: attempted exposures only). The Ye sentence is unchanged.
- `mind/playbooks/design-a-social-proof-message.md`, line 29. Source: the `social-proof` card, Claim. Step 10 of the file already named the three studies.
- `exams/exam-explain-physical-and-movements.md`:
  - Q5: from the Mina case, rival 4, as corrected today. The 700 is still from a party (the ministry); the 2,431 has no named issuer; the letter takes its figure from two news agencies.
  - Q6 (late entry): from the Johnson abstract re-opened at OpenAlex today, and the case. Four places in the answer: what the stampede account predicts, the interview finding, the reply to Fruin, and the best separator. All now speak of motive.
  - Q13: from the 1986 note.
  - Q14: from the card's Evidence and the notes `drury-2020-riot-diffusion` and `stott-2020-patterns-disorder-hong-kong`.
  - Q18: from the PLOS ONE full text of Conover and colleagues, opened today, and the case.
- `exams/exam-intervene-ethically.md`: Q72 from the Proulx note, Method; Q76 from the two notes and the `ai-persuasion` card.
- `exams/exam-predict-and-forecast.md`, Q51 stem. Source: the San Francisco Fed letter opened today (22 February to 17 December 2017).
- `exams/exam-explain-markets-and-digital.md`: Q30 scoped to the library after a grep of the library notes for ICO, initial coin and token sale (only the Howell and Benedetti notes). Q32 from the Gregory note and the Kony case.

## Corrections not applied as written

- Q14: the list says the 2011 riot interviews are the card's "one extension" to spread. The card's Evidence also cites `stott-2020-patterns-disorder-hong-kong`, where protest spread after dispersal tactics. Both are named, with the official study's opposite reading.
- Synthetic consensus: the list says "only the Ye experiment" varied the number. I wrote "the first varied the number by design", which needs no claim about all held studies.
- Mania, step 11: the list adds two sentences after an unchanged absence line. The Bollen study scores a happy mood and then tests an index, so the line itself is narrowed as well.

## Twins in other files

- `ledger/claims/bubbles-are-identifiable-in-advance.md:30`, `map/6-markets/mania-anatomy/market-reflexivity.md:59`, `map/6-markets/microstructure/positioning-and-crowding.md:50`, `library/bench/griffin-2011-tech-bubble.md:47`: "separate data" on hedge fund holdings. Both studies use 13F filings from Thomson Financial databases (53 managers; 688 firms). Only the clearing records around the March 2000 peak are separate. In no other fix list today.
- `map/7-media-digital-crowds/ai/synthetic-consensus.md:134`: says both bot experiments varied the number of planted accounts or sources. Ye did by design. In Monsted the 39 bots were fixed and the number reaching a user was not assigned.
- `library/bench/monsted-2017-twitter-bots.md`, Method: says the bots let the authors control how many sources reached a user. Same corrected fact.
- `cases/movements/gezi-park-2013.md:106`: says the escalation card describes one event, not spread between cities. The card now cites two studies of spread.
- `frontier/frontier-movements-and-mobilization.md:229`: says `elaborated-social-identity-model` does not cite the 2011 spread study. It does.
- Already routed, not repeated here: `johnson-1987-who-concert` (part LIB5) and the "unannounced" drills in `methods/fieldwork.md`.

## Unsettled

- The two hedge fund studies count as two teams on one kind of record. Whether that weakens the independence count in `bubbles-are-identifiable-in-advance` is for the skeptic. The claim is `contested`, so no grade here depends on it.
- The Gregory essay text was not opened; Q32 rests on the note and the case.

No outside finds.

## Second key (skeptic, 2026-12-30)

All eight files read as `git show 1230f89` and signed. Five pass, three minor, none fail. `wording_check.py --offline --cross` on the eight: 0 hits. `validate.py`: 0 errors. Every grade word in a changed answer matches its card or claim today.

- `mind/06-intervention-design.md`: pass. Both phrases compared with the arXiv PDF; no copied run left.
- `mind/playbooks/detect-a-late-stage-mania.md`: pass. 53 managers and 688 firms, both from Thomson Financial 13F data; clearing records only in the second study. The Griffin text was read from the copy saved on 2026-12-28.
- `mind/playbooks/detect-synthetic-consensus.md`: pass, from the PLOS ONE full text.
- `mind/playbooks/design-a-social-proof-message.md`: pass, from the `social-proof` card.
- `exams/exam-predict-and-forecast.md`: pass, from the San Francisco Fed letter.
- `exams/exam-explain-physical-and-movements.md`: minor. Q5 said both Iranian papers give 2,431 "as official". Only the Mehrvarz abstract does; the editorial gives the number with no label (Mina case, rival 4; OpenAlex abstract of 10.5812/traumamon.43253). Fixed.
- `exams/exam-intervene-ethically.md`: minor. Q76, power clause: "drop" could be read as the fall in belief; now a loss of the effect. Fixed.
- `exams/exam-explain-markets-and-digital.md`: minor. Q36, the 8-token run on the 1% and 70% figures is reworded from the `eady-2023-ira-exposure-2016` note. Fixed.

Corrections the owner did not apply as written (Q14, synthetic consensus, mania step 11): the owner is right on all three.

Twins not in the owner's report or in part TAIL:

- `map/6-markets/sentiment/limits-to-arbitrage.md:65`: "with other data" and "Two data sets, one episode". On hedge fund buying both studies read Thomson Financial 13F filings (53 managers; 688 firms). Only the Nasdaq clearing records around the March 2000 peak are separate.
- `map/4-collective-dynamics/networks/simple-versus-complex-contagion.md:74`: "Coordinated bots controlled how many sources reached a user". 39 bots pushed the same items; the number that reached a user was not assigned and followed from which bots the user had followed. The TAIL report names this card as unchecked, not as wrong.
