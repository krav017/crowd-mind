# Red-team round 2 fix list, part CARD1 (owner: theorist)

Brief: `work/brief-redteam-fix-r2.md`. Edit only the files listed here.

## map/1-foundations-history/modern-turn/elaborated-social-identity-model.md

- **FAIL (firm)**; audit part `work/redteam-r2-C1.md` (the block on this unit has the full evidence). Class: W49
- Finding: Line 80 says the source note states that the Euro 2004 evaluators helped design the policing. library/bench/stott-2008-tackling-hooliganism.md was changed on 2026-12-28 (frontmatter r6t_p8; body line 45) and now says the role is not confirmed; the card (last_checked 2026-12-27) is behind the note. OpenAlex abstract for 10.1037/a0013419 re-opened: silent on design.
- Auditor's correction: Replace line 80 with: Whether the Euro 2004 evaluators helped design the policing is not confirmed: the abstract is silent and the full text was not opened. The note does record that Stott and Adang co-wrote both guideline papers of the approach, that the 2007 one uses Euro 2004 as an example, and that the UK Home Office co-funded the study. So the evaluation is by advocates of the model (`stott-2008-tackling-hooliganism`, Replication and critique).

## map/2-social-influence/minority-influence/committed-minorities.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-C1.md` (the block on this unit has the full evidence). Class: W44
- Finding: Line 112 gives '3 bots in groups of 12' and 'a 25% committed share' for both arms. The mlakar-2026 note (Method) and the full text (Europe PMC PMC13032008, Minority consistency manipulation) give 3 bots in the consistent arm and 4 in the inconsistent arm (2 always, 2 random), with average support held at 25%. Counts 37/56, 28/56, 30/56, 22/56 and 0.17 are right; no conclusion changes.
- Auditor's correction: It held average minority support at 25% in groups of 12: 3 bots that always chose the alternative in the consistent arm; 4 bots in the inconsistent arm, 2 always choosing the alternative and 2 switching at random. Two invented product names, up to 24 rounds, 56 groups per arm (Method).

## map/2-social-influence/norms/dynamic-norms.md

- **FAIL (JC)**; audit part `work/redteam-r2-C1.md` (the block on this unit has the full evidence). Class: W50
- Finding: Line 48 states the focus-theory salience rule with no caveat. The cited note cialdini-1990-focus-theory (Replication and critique) records a preregistered replication, doi 10.1016/j.jenvp.2021.101573, total n = 1,798, that reversed the single-piece-of-litter result (abstract re-opened at OpenAlex); the sibling card descriptive-and-injunctive-norms line 63 carries it and this card does not. Lead (W53): line 61 says the bias check of the meta-analysis was not verified, but its open full text (pure.rug.nl copy, section 4.2.1) reports the tests.
- Auditor's correction: Add after the theory-base sentence: A preregistered replication (total n = 1,798, recorded in the note, no note of its own) confirmed less littering in clean settings but reversed the single-piece-of-litter result, so the salience manipulation did not hold. For line 61, once the note is extended: The meta-analysis tested for it (funnel plot, Egger t(74) = .51, p = .607, trim-and-fill added no studies) and reports no strong sign of publication bias in its pool (section 4.2.1).

## map/3-emotion-identity/identity/collective-narcissism.md

- **FAIL (firm)**; audit part `work/redteam-r2-C2.md` (the block on this unit has the full evidence). Class: W53
- Finding: Real example, line 65, says the 56-country survey data showed more readiness to share conspiracy theories. The open full text of Sternisko 2021 (https://pmc.ncbi.nlm.nih.gov/articles/PMC9684064/, Study 3 Measures) states that the 56-country dataset did not measure intentions to disseminate them; sharing was measured only in Studies 1 and 2.
- Auditor's correction: Line 65: the 56-country data (N = 50,757) show the link between national narcissism and belief only. Readiness to share was measured only in the two national surveys, United States and United Kingdom (combined N = 950), where it also rose with national narcissism.

## map/4-collective-dynamics/diffusion/cumulative-advantage.md

- **MINOR, wrong fact only**; audit part `work/redteam-r2-C2.md` (the block on this unit has the full evidence). Class: W49, W44
- Finding: Lines 46 and 80 say near-losers 'stop competing' and 'quit'; the Bol 2018 abstract and note say they applied less often, as the card's own Evidence line says. Line 77 cites diprete-2006 for 'a widening gap is not proof', which that note (line 43) marks as the library's own inference, not in the abstract.
- Auditor's correction: Line 46: 'Near-losers apply less often. The field thins.' Line 80: 'Narrow losers apply less often.' Line 77: mark the widening-gap point as the library's inference from the review's caution that the term has several meanings.

## map/4-collective-dynamics/simulation/agent-based-models.md

- **FAIL (JC)**; audit part `work/redteam-r2-C2.md` (the block on this unit has the full evidence). Class: W48
- Finding: Boundary line 42 says the micro rule for opinions 'is unobserved'. Held notes chacoma-2015-opinion-experiments and jayles-2017-social-information measured it and calibrated agent-based models on it (abstracts opened today, doi 10.1371/journal.pone.0140406 and 10.1073/pnas.1703695114); the card's own source note flache-2017 and the sibling card bounded-confidence-models (lines 53, 54) name both. JC because both experiments use estimates, not political views.
- Auditor's correction: Line 42: 'It is weakest for opinions, where the rule is seldom measured. Where it was measured, on estimation questions, the rule that bounded-confidence models assume did not hold (`chacoma-2015-opinion-experiments`, `jayles-2017-social-information`). Neither experiment used political opinions.' Add both slugs to sources.
