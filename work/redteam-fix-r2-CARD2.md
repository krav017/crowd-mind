# Red-team round 2 fix list, part CARD2 (owner: theorist)

Brief: `work/brief-redteam-fix-r2.md`. Edit only the files listed here.

## map/5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-C3.md` (the block on this unit has the full evidence). Class: access wording
- Finding: Card L63 says the Kahneman book was "not opened in full"; library/core-50/kahneman-2011-thinking-fast-slow.md L28 says "The book itself was not opened" (catalogue record and a Wikipedia summary only). No fact, number or grade depends on it; all other lines match re-fetched abstracts.
- Auditor's correction: L63: "A book. The book itself was not opened; the note rests on the catalogue record and a secondary summary."

## map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md

- **FAIL (JC)**; audit part `work/redteam-r2-C3.md` (the block on this unit has the full evidence). Class: W48/W49
- Finding: L47 says "One research group" claims a price signature of bubbles (Sornette). library/bench/phillips-2011-explosive-behavior.md holds a second group's recursive explosive-price test (abstract re-opened on OpenAlex) with a held critique (Harvey et al. 2016); the sibling claim bubbles-are-identifiable-in-advance (L6, L27) and the dot-com case cite it, the card does not. Also L72 "Prices did rise and crash" omits held thompson-2007-tulipmania-artifact.
- Auditor's correction: L47: "Two research groups, outside this tradition, claim that bubbles leave a signature in prices": add that the recursive explosive-price test dated the Nasdaq start to mid-1995 after the event, gives no false-alarm rate in its abstract, and can signal a bubble that is not there when volatility shifts (phillips-2011-explosive-behavior, Replication and critique); add the slug to sources. L72: add that Thompson reads the peak prices as option exercise prices (thompson-2007-tulipmania-artifact).

## map/6-markets/mania-anatomy/narrative-economics.md

- **FAIL (JC)**; audit part `work/redteam-r2-C3.md` (the block on this unit has the full evidence). Class: W50
- Finding: L77 cites cookson-2026-social-media-bank-run as "talk before trading" evidence with only "correlational". The held qualifications are absent (grep 0): cipriani-2024-tracing-bank-runs, named in the Cookson note's own critique section (large institutional depositors drove the runs), and kelly-2025-rushing-to-judgment (Chicago Fed PDF re-opened, pp. 28-30: effects minor against the crisis, warnings ran on private channels before Twitter). Siblings carry both.
- Auditor's correction: After "Both are correlational." add: payments data show large institutional depositors drove the March 2023 runs and that study has no social-media data (cipriani-2024-tracing-bank-runs); a later critique calls the Twitter effects real but small and, from press reports and no lead-lag test, reads Twitter as trailing the run (kelly-2025-rushing-to-judgment, pp. 28-30). Add both slugs to sources.

## map/7-media-digital-crowds/online-collectives/pile-ons.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-C4.md` (the block on this unit has the full evidence). Class: scope
- Finding: Line 48 says the quantitative evidence comes from one petition platform and mock-post experiments, but the card's own Evidence (line 56) reports a content analysis of real user comments (johnen-2018-digital-outcry). All other sentences match the 10 notes and re-fetched abstracts.
- Auditor's correction: Line 48: "The quantitative evidence on pile-ons comes from one petition platform, one content analysis of user comments, and experiments with mock posts."

## map/7-media-digital-crowds/propaganda-agenda-framing/propaganda.md

- **FAIL (firm)**; audit part `work/redteam-r2-C4.md` (the block on this unit has the full evidence). Class: W49
- Finding: Line 55 says both long exposures "were years of schooling, not broadcasts" (also lines 44 and 59), but the Voigtlander abstract (https://api.openalex.org/works/doi:10.1073/pnas.1414822112) lists schools, the Hitler Youth and radio, print and film; the twin in ledger/claims/mass-persuasion-is-easy.md line 29 is already right. JC part: the troll bullet (line 57) gives two nulls and omits the held notes ruck-2019-ira-twitter-polls and dutta-2021-ira-contact-behavior, which its own cited notes and the sibling files carry.
- Auditor's correction: Line 55: "The Chinese exposure was years of schooling. The German one mixed school, the Hitler Youth and state media (radio, print and film), and those cohorts also differ in war and loss. Neither isolates broadcasts." Line 44: "Years of state schooling in China, and of school, youth organisation and state media in Nazi Germany, shifted attitudes." Line 59: "one of the two long-exposure cohort studies". Line 57: add that weekly retweets of troll accounts came before moves in one candidate's polls (ruck-2019, aggregate data), and that heavily contacted users posted more and tagged the 2016 candidates more after first contact, with no attitude or vote measure and no control for the election calendar (dutta-2021); end "All four are observational"; add both slugs to sources.

## map/8-movements-physical-crowds/mobilization/networked-protest.md

- **FAIL (JC)**; audit part `work/redteam-r2-C4.md` (the block on this unit has the full evidence). Class: W49
- Finding: Line 108 says "The identified channel was cheaper coordination"; the Enikolopov abstract (https://api.openalex.org/works/doi:10.3982/ecta14281) says "Additional results suggest" and the note calls it "not a separately identified estimate". Line 80 gives the complex-contagion reading of the Spanish study without the held critique st-onge-2023-nonlinear-bias (carryback top score 6), which the sibling claim social-media-lowers-protest-coordination-costs (line 63) sets against that same study.
- Auditor's correction: Line 108: "The authors' further results suggest the channel was cheaper coordination, not exposure to criticism of the government; this is not a separately identified estimate." Line 80: add "The reading is open to a second confound beside homophily: in a model, simple spread looks like reinforcement when settings differ in how easily things pass on (`st-onge-2023-nonlinear-bias`; no protest data)" and add the slug to sources.

## Also in map/6-markets/mania-anatomy/minsky-kindleberger-anatomy.md (twin of a wrong fact corrected in a library note today)

- Line 22 (glossary) and any other line: the Saqib 2001 abstract lists five stages: displacement, boom, overtrading, revulsion, tranquility. Revulsion is the fourth, not the last. See the corrected note `aliber-2023-manias-panics-crashes`.

## Also in map/5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md (twin of a wrong fact corrected in a library note today)

- Line 70: neither detail given from the critique (separate dimensions; unintentional yet controllable) is in its abstract; there is a 2018 comment by Pennycook and colleagues and an authors' rejoinder, bodies not opened (do not say which side they take). See the corrected note `melnikoff-2018-mythical-number-two`.
