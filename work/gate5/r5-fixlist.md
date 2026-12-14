# Round 5 fix list (for theorist pass after triage)

## Round 5 part A fails
1. frontier/review.md
   - s6 Unknown (machine-written inputs): answered by benjamin-2023-hybrid-forecasting (Brier 0.3065 vs 0.3398, d = 0.126; cited in s10). Narrow and point to s10.
   - s2 Unknown "outside the US beyond one German recommender experiment": add Asimovic 2021 (Bosnia) and 2023 (Cyprus, preregistered null). Use the new librarian slugs.
   - s6 live-platform detection Unknown: twin of the gen-AI theme fix (Wang 2026 HICSS).
2. frontier/frontier-generative-ai-and-synthetic-crowds.md
   - Overt persuasion over weeks Unknown: answered by Talk2AI (convictions did not move over 4 weekly waves).
   - Detection-on-platform Unknown: Wang 2026 HICSS.
3. frontier/frontier-feeds-and-polarization.md: outside-US Unknown, add Asimovic 2021 and 2023.

## Twins from part A
- map/3-emotion-identity/needs/need-to-belong.md line 47: says baseline-age dependence is from ernst-2022; Ernst found the results robust to baseline timing. Fix.

## Twins from part B
- ledger/claims/lasting-isolation-residue.md line 20: "through 2022" for the youngest being loneliest. The rebechi note says the abstract does not show whether the age gap held each year. Narrow it, then get the librarian countersign.
- frontier/frontier-generative-ai-and-synthetic-crowds.md line about 104 ("The edge fades with repeated contact"): add the scope "within one sitting, across 10 quiz questions" (liu-2025).
- ledger/claims/llms-persuade-as-well-as-humans.md line 28: same one-sitting scope. Then the librarian countersigns.
- frontier/review.md line about 228: the Bluesky feed sentence. Separate whether users engaged (no significant change) from engagement share (supplementary models: lower for negative and toxic posts), per the brady note.

## Librarian minor (non-blocking)
- bradley-2024: add the working-paper sample counts with printed pages.
- rebechi-2024: IZA DP 17223 facts (5 countries, 10 waves Apr 2020 to Nov 2022, 52,987 observations on 11,059 respondents).
- freiling-2025: has-preprint link.
- evidence_type convention for large preregistered primary studies (white-2026, white-2025, lin-2025 vs goldstein, velez, hobolt).

## Librarian report (new draft notes: asimovic-2021-facebook-deactivation-bosnia, asimovic-2023-deactivation-replication-cyprus, carrillo-2026-talk2ai-dataset, carrillo-2026-talk2ai-llm-persuasion, wang-2026-tiktok-ai-label-deepfakes; allcott-2020 back to draft)
- Talk2AI is NOT a directed persuasion test. The models were prompted to critique fallacies in the user's argument (data paper p. 4). Each person kept the same topic all four weeks; there was no control group and no fixed pre/post attitude item. Opinion change was self-rated perceived influence (companion s4 p. 15). 770 of 2,644 registered.
  - So the gen-AI theme Unknown on "overt persuasion repeated over weeks" is at most PARTLY answered. Narrow it: repeated weekly exposure to a critiquing model left self-rated conviction about flat (Talk2AI), but no test of directed persuasion over weeks exists. Do not say "answered".
  - hypothesis-ai-persuasion-edge-fades: update its What is already tested bullet (notes now exist); state that Talk2AI is not directed, kept the same topic (the hypothesis uses a new issue each week) and has weak outcomes; fix the "inertia/anchored" wording.
  - gen-AI theme review-block bullet calling Talk2AI "persuasive conversations": reword.
- Wang 2026 HICSS: abstract only. The label is said to have a "positive moderating role", direction unclear; who applied the label is not stated. Do not say "platform's AI-label disclosure" or give a direction.
- Asimovic 2021: correction of 11 May 2026 (competing interests; no estimates changed). Outgroup regard -0.24 SD, n 353 at endline. The diversity subgroup was not preregistered. Asimovic 2023 Cyprus: main effect null; the interaction holds only in the 2021 subsample; full text unread.
- Files to link the new slugs: frontier-feeds-and-polarization, review.md s2, ledger algorithms-drive-polarization (Asimovic); hypothesis-ai-persuasion-edge-fades, gen-AI theme (Talk2AI); gen-AI theme, review.md s6 (Wang).

## Skeptic review of the round-5 notes (all 6 verified)
- ledger/claims/algorithms-drive-polarization.md:57 says the Asimovic trials are "outside the library" and that Cyprus found "no effect". Both now have verified notes, and Cyprus could not reject zero (the offline-diversity interaction appeared in its 2021 subsample). Add both to opposing/supporting as fits, and fix the wording. Librarian countersign.
- feeds:107 and review.md:241: narrow to "the only non-US FEED experiment is the German one", and add that two non-US DEACTIVATION trials exist (Bosnia: leaving worsened outgroup regard, -0.24 SD; Cyprus: main effect null).
- feeds:93 and review.md:227: "Leaving the platform lowers polarization" omits that leaving worsened outgroup regard in Bosnia. Add it.
- hypothesis-ai-persuasion-edge-fades:76 and :130: "has no note" is now outdated (carrillo-2026-talk2ai-dataset, carrillo-2026-talk2ai-llm-persuasion). The models were told to point out fallacies in the user's argument on the first turn (dataset p. 4), not to argue a side.
- Asimovic 2021 note: the main effect was "not repeated by the same lab" (Cyprus). allcott-2020: payment to deactivate is not verified.
