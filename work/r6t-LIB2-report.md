# R6t part LIB2: owner report (librarian)

Brief: `work/brief-r6t.md`. Part file: `work/r6t-LIB2.md`. Ten files, eleven leads.

Result: 8 files changed, 2 left as they were, 1 lead declined with evidence.
`python3 tools/validate.py | grep -E "^ERR|error\(s\)|labelled"` prints `validate: 0 error(s), 217 warning(s)`.
`python3 tools/wording_check.py --offline --cross --paths <file>`: 0 prose hits on each of the 8 changed files. A separate 7-word scan of every added sentence against the page it was written from: 0 shared runs.

Date note. The brief fixes the date at 2026-12-27 and the frontmatter records carry it. The pass ran across midnight UTC. Opened before midnight: the OpenAlex abstracts, EconPapers, the PLOS full text, the arXiv HTML of Velez and the Crossref records. Opened in the first half hour of 2026-12-28 UTC: SSRN (403), the handle page, PubMed Central (Ugander), ScienceDirect (403), DOAJ. Body sentences that rest on the second set carry no calendar date.

## Per file

### library/bench/barreto-2017-prototypical-leaders.md: unchanged

- Lead (exams/ and mind/ describing the two leader-prototypicality meta-analyses as ratings of leaders only): **nothing to apply in this file, no twin found**.
- Opened: `https://api.openalex.org/works/doi:10.1080/15534510.2017.1316771` (35 studies, N = 6,678, outcome is leader evaluation, trust r = .63, effectiveness r = .43) and `https://api.openalex.org/works/doi:10.1177/2041386620962569` (k = 128, N = 32,834, effect holds across evaluative and behavioural outcomes).
- The note says ratings of leaders for its own pool only. That fits the abstract. It says nothing about the outcomes of steffens-2021.
- Searched: `exams/` and `mind/` for "ratings of leaders", "leader ratings", "rated", "prototyp", "meta-analy" near "leader", and for both slugs. Neither folder cites either note or describes the pools. `synthesis/unified-model.md:229` and the card `identity-leadership-model` line 48 already give evaluations and behavioural outcomes for steffens-2021.

### library/bench/greenwood-2019-bubbles-for-fama.md: unchanged

- Lead ("and not of a further boom" is not in the working-paper abstract): **declined**.
- Opened: `https://econpapers.repec.org/article/eeejfinec/v_3a131_3ay_3a2019_3ai_3a1_3ap_3a20-43.htm`, the note's own `verified_via`. It carries the published abstract. Finding 2 there says sharp price increases predict a much higher chance of a crash but not of a further price boom. The clause is in the journal version, and the note is the note of the journal version.
- Also opened: `https://api.openalex.org/works/doi:10.3386/w23191` (working paper, 2017). The lead is right that the clause is absent there. The two abstracts differ in finding 4 as well: the working paper says some traits help investors time the bubble, and the published abstract says the traits also help forecast returns. The note already assigns the timing remark to the working paper.

### library/bench/roider-2016-reputational-herding-lab.md: changed

- Lead (Yan 2025: "higher reputation going with less herding" states a measured direction): **applied**.
- Opened: `https://api.openalex.org/works/doi:10.1287/stsc.2023.0116`. The abstract gives less herding at high reputation as what the model shows, and for the data says the overall results are consistent with the reputational mechanism. No measured direction, no effect size.
- Not opened: the SSRN copy (`papers.ssrn.com`, abstract 5944838) returned 403. The handle `hdl.handle.net/11250/5334983` resolves to a repository page that serves no text to a script; its file was not requested again. Crossref for 10.2139/ssrn.5944838 opened: posted-content, one author, no abstract.
- The line now gives the prediction as the model's and the data as fitting the mechanism overall, and says the measured direction is not stated.

### library/bench/ugander-2012-structural-diversity.md: changed

- Lead ("large" applied to this study while the note gives no sample size): **cured at the root**.
- Opened: `https://api.openalex.org/works/doi:10.1073/pnas.1116502109` (no sample size in the abstract) and the full text at `https://pmc.ncbi.nlm.nih.gov/articles/PMC3341012/` (Results). The joining analysis used 54 million invitation e-mails; contact neighbourhoods were usually five or fewer users; the engagement analysis covered about 10 million users who registered in 2010. `pnas.org` returned 403 and the Europe PMC full-text XML returned 500; neither was retried.
- Method now carries those figures. Key findings unchanged; both match the full text (component count tracks joining; with it held fixed, size is mostly a negative sign).
- Searched `mind/`, `methods/`, `exams/` for the slug with "large": no hit. `mind/03-mechanism-selector.md:79`, `mind/playbooks/explain-a-viral-event.md:65` and the synthesis say "two outside studies".

### library/core-50/guess-2023-reshares.md: changed

- Lead (line 61, "one collaboration, one platform and one election"): **applied**.
- Opened: `https://api.openalex.org/works/doi:10.1126/science.abp9364`. The feed-algorithm paper studied Facebook and Instagram. So the four papers share a company, not a platform.

### library/frontier-2020s/benjamin-2023-hybrid-forecasting.md: changed

- Lead (the note does not say one of its authors wrote for the first forecasting project): **applied**, one line in Replication and critique.
- Opened: `https://api.crossref.org/works/10.1002/aaai.12085` (29 authors) and `https://api.crossref.org/works/10.1177/0956797614524255` (13 authors). One name in common, Atanasov. He is senior author of neither. By the DECISIONS rule of 2026-12-27 the tie is stated and the notes are not linked. `independence_group` unchanged.

### library/frontier-2020s/fox-2021-academic-literature-market.md: changed

- Lead (does the cumulative-advantage card count one or two outside replications of the Music Lab; it does not cite this note): **checked; the count is made explicit in this note; the card goes to its owner**.
- Read: the card `map/4-collective-dynamics/diffusion/cumulative-advantage.md` lines 60 and 65, the claim `social-influence-makes-hits-unpredictable` line 64, `synthesis/unified-model.md:125`, and the notes epstein-2021-local-trends and macy-2019-opinion-cascades (both `verified: true`).
- The card names two outside labs, epstein-2021 and macy-2019, and omits this preprint. The synthesis names epstein-2021 and this preprint as the two small tests, and macy-2019 apart. Both counts are defensible; they count different things.
- The note now says so: two small outside tests among products (epstein-2021 and this preprint), three outside reuses of the design with macy-2019. Figures from the held notes: 549 users in 16 worlds; 4,581 participants in two experiments.

### library/frontier-2020s/kim-2026-itaewon-early-warning-index.md: changed

- Leads (two, the same point: the 9.48 figure is not marked as the record's or the model's): **applied**.
- Opened: `https://api.openalex.org/works/doi:10.1016/j.dibe.2026.101052` and the DOAJ record (`https://doaj.org/api/articles/34b20b8b969d415f90f809cc7bbc1d63`), same abstract. It says the simulation reproduces the recorded peak density and prints the figure in brackets. It does not say whose figure it is.
- Not opened: the publisher's PDF returned 403. The Elsevier text-mining address returned 400. Neither was retried.
- Twin inside the same sentence, fixed: the two times, 22:17 against 22:15, are also unlabelled in the abstract. The note now says the model-then-record reading is its own.

### library/frontier-2020s/rauchfleisch-2020-bot-detection-false-positives.md: changed

- Lead ("the common cut-off" for 0.76): **applied**.
- Opened: `https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0241045`. Introduction: one study chose 0.43, Keller and Klinger chose 0.76, a third used 0.25 on the second Botometer score. Results: the authors speak of a high threshold, "as many studies do", with Keller and Klinger as the example, then compute precision and recall at 0.76. Every occurrence of 0.76 in the text was read; none calls it common or usual.
- The 41%, 80%, 76%, 90%, 27.2% and 7.4% figures were re-read in the same passages and stand.

### library/frontier-2020s/velez-2026-stealth-ai-persuasion.md: changed

- Lead (cost-to-the-platform bullet lacks the p-value, the trust estimate and a fourth item): **applied**.
- Opened: `https://arxiv.org/html/2611.36730v1`, the section on how the stealth persuasion was perceived, the Fig. A4 caption, Table A6, Table A8 and deviation 5.
- Added: standard errors (0.046, 0.044, 0.041, 0.042); the fourth item, 0.113 SD less inclined to keep using the platform; p = 0.049, two-sided, Holm-adjusted, for all four items at N = 2,052; the family of nine items; that the registered update asked for unadjusted values; trust 0.026 SD (95% CI -0.035 to 0.087, N = 2,565, against both other arms per Table A6); messages -4.0 per person (95% CI -14.5 to 6.5, N = 3,160).
- Not added: Table A8 gives a composite of -0.080 SD (p = 0.052, unadjusted, marked post hoc in the Fig. A4 caption). The lead did not ask for it.

## Twins for other owners

- `library/core-50/gonzalez-bailon-2023-ideological-segregation.md` and `library/core-50/nyhan-2023-like-minded-sources.md` carried the same "one platform" phrase at the start of this pass. Their owner corrected both to "one company" in this batch (seen at lines 67 and 63 at the end of the pass). Nothing left to hand on.
- `ledger/claims/identity-first-sorting-by-feeds.md:71`: "one collaboration, one platform and one election" for the feed-algorithm, reshares and like-minded-sources papers. Corrected fact: one company; the feed-algorithm paper covers Facebook and Instagram (abstract of 10.1126/science.abp9364).
- `map/6-markets/herding/analyst-herding.md:59` and `map/4-collective-dynamics/cascades-herding/reputational-herding.md:45`: Yan 2025 told as "higher reputation went with less herding". Corrected fact: that is the model's prediction; the abstract says only that the overall results fit the reputational mechanism. `mind/playbooks/tell-herding-from-common-information.md:81` already has it right.
- `frontier/frontier-crowd-safety-and-dynamics.md:204`: 9.48 plus or minus 0.59 agents per square metre called a simulated peak and a model output. Corrected fact: the abstract gives the figure beside "recorded peak density" and does not say whether it is the record's or the model's; full text not opened.
- `frontier/review.md:796`, `frontier/frontier-generative-ai-and-synthetic-crowds.md:360` (not in the lead), `ledger/claims/troll-farms-shift-opinion.md:154`, `mind/playbooks/detect-synthetic-consensus.md:83`, `methods/computational-social-science.md:100`: "a common cut-off" or "the common 0.76 cut-off". Corrected fact: 0.76 is the choice of one cited study (Keller and Klinger); the paper names 0.43 and 0.25 in two others and says many studies use a high threshold. `mind/07-failure-modes.md:98` already has it right.
- `map/4-collective-dynamics/diffusion/cumulative-advantage.md:60`: the list of repeats of the Music Lab omits fox-2021-academic-literature-market, a held outside reuse of the design (215 users, 4 worlds, unreviewed preprint, typed primary-study). Line 65 ("two held notes are typed as replications") stays right.
- `map/4-collective-dynamics/thresholds-tipping/threshold-models.md:46`, `map/4-collective-dynamics/diffusion/diffusion-of-innovations.md:64`, `map/4-collective-dynamics/networks/small-world-networks.md:99`: "two large studies". No change needed: the Ugander full text gives 54 million invitation e-mails, and the note now carries it.

## Outside finds

None new. Yan 2025 (doi 10.1287/stsc.2023.0116) stays without a note and without weight.

## Unsettled

- Barreto and Hogg 2017: the note's caution that ratings came "mostly from the same respondents who rated prototypicality" is not in the abstract, and the full text was not opened in this pass. The same wording is in `ledger/claims/identity-leadership.md:25`. No lead asked about it, so it was not touched.
- Yan 2025: the measured direction of the award effect is unknown until the full text opens.
- Kim 2026: whose figure 9.48 is stays unknown until the full text opens.
- guess-2023-reshares speaks of "the four Meta 2020 papers". The group `meta-2020-election` now holds six notes (also allcott-2024 and bergeron-boutin-2026). The sentence is true of the four 2023 papers and was left.
- Greenwood 2019: the note could say that "not of a further boom" is in the published abstract only. Not done, since the lead was declined and the file keeps its signature.

## Grade changes

None. No grade doubt arises from these edits.

## Second key

Skeptic, second key for the eight changed files. Record date 2026-12-27, as the brief fixes it; the pages were opened on 2026-12-28 UTC. `git diff HEAD` read for each file. Result: 6 pass, 2 minor (fixed in place), 0 fail. All eight are `status: verified`, `reviewer_agent: skeptic`, with one `skeptic_r6t_p8` record each. `python3 tools/validate.py | grep -E "^ERR|error\(s\)"` prints `validate: 0 error(s), 158 warning(s)`. `wording_check --offline --cross`: 0 prose hits on each file. A separate 7-word check of each changed body against the page it rests on: 0 prose runs.

### Per file

- `library/bench/roider-2016-reputational-herding-lab.md`: **pass**. OpenAlex abstract of 10.1287/stsc.2023.0116 re-opened. Less herding at high reputation is what the model shows. For the data the abstract says only that the overall results are consistent with the mechanism. Design, sample and volume data match. Crossref record of the SSRN copy opened (posted content, one author). The handle resolves to a page that needs JavaScript; no text read there. Lead cured, not over-corrected.
- `library/bench/ugander-2012-structural-diversity.md`: **pass**. Full text at PubMed Central opened: 54 million invitation e-mails; contact neighbourhood defined by imported e-mail addresses, about five or fewer nodes; about 10 million users registered in 2010; engagement measured 3 months after registration. All match. Lead cured at the root.
- `library/core-50/guess-2023-reshares.md`: **pass**. Abstract of 10.1126/science.abp9364 covers the feed algorithms of Facebook and Instagram, so "one company" is exact. Advisory, not changed: the group `meta-2020-election` holds six notes now; the sentence speaks of the four 2023 papers.
- `library/frontier-2020s/benjamin-2023-hybrid-forecasting.md`: **pass**. Crossref author lists re-opened: 29 and 13 names, one shared surname (Atanasov), neither first nor last. The DECISIONS rule of 2026-12-27 says such a tie is stated and not linked. Lead cured.
- `library/frontier-2020s/fox-2021-academic-literature-market.md`: **minor**. The added figures match the held notes epstein-2021 and macy-2019. Fixed in place: the count of outside reuses was wider than its search. A grep of `library/` for the design terms finds `abeliuk-2017-taming-unpredictability`, an outside lab's randomized market of science stories on the same question. Its abstract (OpenAlex, 10.1145/3038912.3052680, re-opened) names neither separate worlds nor a sample size; the ACM PDF returned 403 and was not retried. The count now covers only notes that state the design, lists the search, and names that note as not counted. "The second small test" became "a second".
- `library/frontier-2020s/kim-2026-itaewon-early-warning-index.md`: **pass**. Abstract re-opened at OpenAlex. It gives the density figure in brackets after "recorded peak density" and the two times without labels. The note now says so and marks its reading of the times as its own. Both leads cured. The other four findings still match.
- `library/frontier-2020s/rauchfleisch-2020-bot-detection-false-positives.md`: **pass**. PLOS full text re-opened; every occurrence of 0.76, 0.43 and 0.25 read. 0.76 is Keller and Klinger's choice; the paper says many studies use a high threshold and never calls 0.76 common. The 41%, 80%, 27.2% and 7.4% figures match.
- `library/frontier-2020s/velez-2026-stealth-ai-persuasion.md`: **minor**. arXiv HTML v1 re-opened. All four estimates, their standard errors, p = 0.049 (Holm, two-sided, family of nine), N = 2,052, the trust row (Table A6) and the message row match. Fixed in place: a missing hedge. The paper says the two rating batteries were added in an update of 22 September 2026, before the endline opened, and are analysed as exploratory. The bullet now says so.

### Twins for other owners (seen by the second key)

Confirmed still present today, all listed by the owner above: `ledger/claims/identity-first-sorting-by-feeds.md:71` (one platform); `map/6-markets/herding/analyst-herding.md:59` and `map/4-collective-dynamics/cascades-herding/reputational-herding.md:45` (Yan 2025 direction told as measured); `frontier/frontier-crowd-safety-and-dynamics.md:204` (9.48 called a simulated peak); `frontier/review.md:796`, `ledger/claims/troll-farms-shift-opinion.md:154`, `mind/playbooks/detect-synthetic-consensus.md:83`, `methods/computational-social-science.md:100` ("a common cut-off"); `map/4-collective-dynamics/diffusion/cumulative-advantage.md:60` (omits fox-2021).

New:

- `mind/08-ethics-line.md:105`: says the p value "is not in the note". Stale: the velez-2026 note now carries p = 0.049. The same sentence gives the platform-rating shifts under "preregistered field experiment" without the paper's label for them. Corrected fact: the rating batteries were added in an update of 22 September 2026 and the authors analyse them as exploratory (arXiv HTML v1, section on registration and deviations; Fig. A4 caption). The sentence also omits the fourth item (0.113 SD less inclined to keep using the platform).
- `ledger/claims/social-influence-makes-hits-unpredictable.md:64` and `synthesis/unified-model.md:125`: both count small outside tests of the Music Lab pattern and do not say whether `abeliuk-2017-taming-unpredictability` is one. Advisory: that note is abstract-only and does not state the design; the count should be limited to notes that state it, or the full text opened.
- `library/bench/abeliuk-2017-taming-unpredictability.md` (librarian, advisory): Method does not say whether the experiment ran separate worlds or how many people took part. The abstract has neither; the ACM PDF returned 403 today.
