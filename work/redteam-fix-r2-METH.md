# Red-team round 2 fix list, part METH (owner: modeler)

Brief: `work/brief-redteam-fix-r2.md`. Edit only the files listed here.

## methods/computational-social-science.md

- **FAIL (firm)**; audit part `work/redteam-r2-M2.md` (the block on this unit has the full evidence). Class: W54; W48, W49
- Finding: (a) Firm, W54: L101 shares the 7-word run 'significantly more visible than unverified bots in' with the abstract of its own cited source (https://api.openalex.org/works/doi:10.1073/pnas.2013443118); wording_check --offline --cross reports it as a prose hit; it sits exactly on the threshold. (b) JC, W48/W49: L82 'The library holds three kinds of test' and L88 'in one line of evidence' are behind the library; liu-2025-youtube-filter-bubble, ludwig-2023-news-recommender-polarization, rathje-2025-unfollowing-hyperpartisan-influencers, jaidka-2026-elite-effect and levy-2021 are held and carried by ledger/claims/algorithms-drive-polarization.md (lines 143 and 149) but not by the guide.
- Auditor's correction: (a) Reword L101: 'studied two contentious political events. Accounts with the verified mark were seen far more than bots without it, and the gap was statistically significant.' (b) L82: three kinds of field test of a ranker, and two further kinds beside them: one-sitting recommender tests (Liu 2025: affective polarization near zero in four experiments, nearly 9,000 people; Ludwig 2023: no main effect, 750 readers) and trials that change what reaches the feed without reranking (Rathje 2025: out-party feeling warmer, beta = 0.14, preprint; Jaidka 2026: no change, preprint). L88: 'in one line of field evidence', with those results named.

## methods/forecasting.md

- **FAIL (firm)**; audit part `work/redteam-r2-M2.md` (the block on this unit has the full evidence). Class: W53, W52
- Finding: L189 says 'Two records come near it. Both are by the first tournament's own team' and L194 'No test by an outside team is held'. The guide's own search term (recalibrat) hits library/frontier-2020s/benjamin-2023-hybrid-forecasting.md (Method, Aggregation), a note the guide cites twice; its open full text (https://arxiv.org/pdf/2412.10981v1, section 3.5 p. 7 and section 5.1 pp. 10-11, opened today) reports pooled forecasts pushed toward 0% or 100% and a backcast in which the best model 'extremized aggregate forecasts less'.
- Auditor's correction: Three records come near extremizing. The third is held: in the 2019 Hybrid Forecasting Competition another team (one author shared with the first project) pulled single forecasts in and pushed the pooled forecast out toward 0% or 100% (benjamin-2023, arXiv v1, section 3.5, p. 7); its best entry de-extremized early in the season, extremized lightly by the end, and the authors judge in retrospect that extremizing less set it apart (section 5.1, pp. 10-11); a backcast with no test printed. L194 should read: no controlled test of an extremized against a plain mean by an outside team is held. The benjamin-2023 note needs the two passages added first.


# Twins: other places that repeat a wrong fact corrected today

The corrected library note is the source for each (its report is named). Correct that statement only; same record and same signing as the rest of the part.

## methods/fieldwork.md

- Line 127: says the five Newcastle metro drills were unannounced. The 1991 paper does not say whether users were warned; the two staff in drill 2 knew (`proulx-1991-underground-evacuation-messages`).

## library/frontier-2020s/benjamin-2023-hybrid-forecasting.md

- Line 49, edited by the orchestrator from the METH report (recalibration, arXiv v1 section 3.5, p. 7). Needs the second key.
