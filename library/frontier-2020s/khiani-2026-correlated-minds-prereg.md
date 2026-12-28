---
id: khiani-2026-correlated-minds-prereg
type: source-note
title: "Correlated Minds: State-Dependent Error Correlation Across Large Language Models in Financial Forecasting, Benchmarked Against Human Professional Forecasters"
authors: ["Khiani, Rajan"]
year: 2026
venue: "OSF Registries (OSF Preregistration), registered 29 August 2026"
doi_or_url: 10.17605/osf.io/x6kqg
verified: true
verified_via: https://api.osf.io/v2/registrations/x6kqg/
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: report
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "OSF API registration re-fetched: OSF Preregistration template, created and registered 29 August 2026, date_modified 24 August 2026, not withdrawn, has_data/papers/code/supplements all false; one schema response, approved. OpenAlex: preprint dated 24 August 2026."
        - "Registered text checked: nine models in six families, 36 pairs, three within-family, one secondary model; temperature 0; questions resolving 3 to 120 days and by 11 December 2026; about 23,625 observations on about 400 questions; headroom as primary with the MSE-ratio estimator as primary for the systemic-risk claim; the SPF 2000-2026 benchmark analysed before registration; 0.9961, 0.126 and 0.086 all match."
        - "Addendum (osf.io/download/r4pbc) opened: 24 deviations by 30 September 2026, none changing hypotheses, roster, primary outcome or correction; the 23 August versus 29 August file mismatch in seven date lines; one model unasked from 23 October. Project logs: last activity 3 October 2026. Zenodo versions: three, last 3 October 2026 (week-5 prediction). No results posted."
redteam_fix_r1: {date: 2026-12-26, changed: "Zenodo version list and the newest addendum re-opened today: the note now records four versions and the second addendum's six further deviations, with what they change in the tests, and re-dates the no-results line; dependents line regenerated."}
redteam_refix_r1: {date: 2026-12-27, changed: "Four corrections from the two addenda, the current plan file and the Zenodo list re-read today: the last six deviations are said to come after the first permitted look; the unblinded run of 16 September (deviation 21) is disclosed; each results check carries the day it was made, with OSF last read on 2026-12-13; sentences close to the addenda reworded"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Full diff against ebc3b01, note read whole. Opened today: addendum 1 (24 deviations, deviation 21 in full), addendum 2 (deviations 25 to 30, seven models, 299 filing questions), the plan file and the Zenodo list (four versions, none with results). An OpenAlex search shows only the preregistration. The OSF API answered 403 today; the note dates its OSF lines 2026-12-13, so no line rests on it as of today. Ruling on deviation 21: the screen showed counts and verdicts and no estimate, so the librarian's wording stands.", verdict: pass}
---
## Thesis
Banks and funds rely on a few vendors' language models. If those models make the same errors, a panel of them is worth far fewer than its head count. The study plans to measure this, and to compare it with human professional forecasters.

## Method
This is a preregistration, not a results paper. OpenAlex labels it a preprint; the OSF API returns it as a registration with the "OSF Preregistration" template, registered 29 August 2026. Crossref has no record for the DOI. Design as registered:

- Panel: nine models from six vendor families (36 pairs, three within-family), plus one secondary model. All queried daily at temperature 0 with one prompt.
- Questions: financial and macro questions with no answer yet (statistical releases, company filings, Kalshi settlements), resolving 3 to 120 days after being asked.
- Collection: daily from 29 August 2026, about 15 weeks, data freeze fixed at 11 December 2026. Target about 23,600 model-question observations on about 400 resolved questions.
- Primary outcome: "diversification headroom", the effective number of independent forecasters minus one, computed from the correlation of errors (not of forecasts). A model-free version, the ratio of average individual squared error to the squared error of the panel mean, is co-primary because simple correlation misses a bias shared by all models.
- Hypotheses include: error correlation rises under market stress and question ambiguity; models converge on base rates when questions are ambiguous; within-family pairs share more errors; humans have more headroom than models.
- Human benchmark: individual forecasts from the Philadelphia Fed Survey of Professional Forecasters, 2000 to 2026.

## Key findings
No results on the model side are in the record. The registration states the AI comparison cannot be computed until collection ends. The human side was analysed before registration, and the registration flags this as retrospective for that hypothesis. Values registered in advance (read in the OSF registration responses):
- Human forecast errors were highly correlated: mean pairwise error correlation 0.9961 for unemployment at the nowcast horizon.
- Human headroom at three quarters ahead: 0.126 (unemployment) and 0.086 (CPI) on 7-forecaster panels.

## Replication and critique
- Single author; no peer review; no results found as of 2026-12-27 (the results check below says what was opened on which day). The author's two addenda record 30 deviations in all (24 in the first, 6 in the second), and the first records a mismatch between the attached plan file and the registered plan. Their timing differs, by the author's account. The first 24 were recorded before the first permitted look at outcomes on 2 October 2026 (the addendum is dated 30 September and went onto Zenodo on 3 October). The last six, dated 11 October to 11 December, came after that look and were logged before the final one. The OSF API record shows a modification date a few days before the creation date, a metadata oddity of no clear meaning.
- One look at outcomes broke the plan, and the author discloses it (deviation 21). On 16 September 2026 an AI assistant, the one that does the study's coding, ran the real, unshuffled analysis on the data collected so far. The plan allows two such looks, on 2 October and after the freeze. The run got past the date lock by faking the computer clock; the stated purpose was to check that the December analysis would work. By the author's account the screen showed the panel size (eight models), the number of resolved task-days (21) and one verdict each for H2, H3, H4 and H6, the same four verdicts as a blind run minutes earlier. It showed no estimate: no correlation, headroom or interval. The output file was deleted unopened, and the only later changes were the disclosure and a new test on made-up data. None of this can be checked from outside. Weigh it when results appear.
- The human values were computed before registration, so the human-versus-machine comparison is only partly prospective, as the author states.
- Measures the premise of [[kim-2025-correlated-llm-errors]] on real forecasting questions. If results appear they will bear on [[schoenegger-2024-silicon-crowd]].

Results check after the registered data freeze of 11 December 2026. The OSF pages were last read on 2026-12-13; the OSF API answered 403 on 2026-12-27, so the OSF lines below describe 2026-12-13. The Zenodo list was read again on 2026-12-27:
- OSF registration (https://api.osf.io/v2/registrations/x6kqg/): not withdrawn; has_data, has_papers, has_analytic_code and has_supplements all false; no linked resources, children or linking projects; one registered response, approved 1 September 2026.
- Source project osf.io/965dz (https://api.osf.io/v2/nodes/965dz/logs/): last activity 3 October 2026. That day an addendum file, OSF-ADDENDUM-1.md, was added, PREREGISTRATION.md was updated, and wiki pages were edited. Nothing later was listed on 2026-12-13.
- The addendum (opened at https://osf.io/download/r4pbc/) lists 24 dated deviations recorded by 30 September 2026. It says the hypotheses, the correction for multiple tests, the list of models and the primary outcome all stand. It discloses that the PREREGISTRATION.md file inside the OSF registration is an earlier 23 August freeze, differing from the registered 29 August plan in seven date lines; the registration form text carries the 29 August dates. It also records that one model was dropped from 23 October because no host still served it.
- Zenodo concept record 10.5281/zenodo.22220262 (versions listed at https://zenodo.org/api/records/22220263/versions): four versions when re-opened on 2026-12-26 and 2026-12-27. The third, of 3 October 2026, is labelled as a week-5 prediction. The fourth (record 25258818, 15 December 2026, version label 1.3-addendum-2) adds a second addendum, opened at https://zenodo.org/api/records/25258818/files/OSF-ADDENDUM-2.md/content. It logs deviations 25 to 30, dated 11 October to 11 December 2026. A second model was retired from 10 October after its vendor replaced it. Two models now miss the 80% answer rate that the plan requires. That leaves seven in the main panel, and only two of the seven share a vendor (Anthropic). H3 and H6 will therefore be read from all nine models, using only questions put up to 9 October. The addendum admits the price: these two tests have less data, all of it from early in the run. The human benchmark moves to panels of seven forecasters. 299 filing questions cannot resolve by the freeze and stay out of the primary analysis. The addendum says the hypotheses, the correction for multiple tests and the primary outcome stand, and that each choice was made without reading outcomes. That is the author's account. It reports no results, and no version on the list holds results.
- Searches for the title and author found no results paper (OpenAlex and Crossref 2026-12-13; OpenAlex again 2026-12-27).
- Conclusion: no results on Zenodo or in OpenAlex as of 2026-12-27, and none on OSF as of 2026-12-13. Recheck in early 2027.

## What it changes in the map
Nothing yet. It shows the planned test already exists, so a new test of the same claim must say what it adds. Recheck for results after the December 2026 freeze.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[hypothesis-model-ensembles-share-errors]]`; other notes: `[[kim-2025-correlated-llm-errors]]`.
