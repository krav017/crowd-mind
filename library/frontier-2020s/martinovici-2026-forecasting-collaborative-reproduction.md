---
id: martinovici-2026-forecasting-collaborative-reproduction
type: source-note
title: "Reproducibility Report for: The Forecasting Collaborative. Insights into the accuracy of social scientists' forecasts of societal change"
authors: ["Martinovici, Ana", "Pronizius, Ekaterina", "Buchanan, Erin M."]
year: 2026
venue: "Zenodo (Institute for Replication report); same report and author response on OSF, doi 10.17605/osf.io/mepbv"
doi_or_url: 10.5281/zenodo.24893774
verified: true
verified_via: https://zenodo.org/api/records/24893774
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: pass
  date: 2026-12-13
  signoff:
    - verdict: pass
      date: 2026-12-13
      scope: "library sign-off, phase 5"
      checks:
        - "Zenodo API re-fetched: concept DOI 24893774 resolves to record 24893775, three creators, CC BY 4.0, report, response and zip. OSF file list re-fetched: the report MD5 (981117b4...) is identical on Zenodo and OSF; a separate first-version PDF exists. OpenAlex lists the OSF DOI under Brodeur and Fiala."
        - "Report PDF read: 12-hour plan, about 20 hours spent, commit 32cfd57, incomplete README, duplicate files, two dat_long.csv files (26,960 versus 27,032 rows), several weeks estimate, broad match with preregistration and the recruitment question, 101 of 726 sets with zero variance (13.91%), Robustness 1 and 2 not completed, and the personal-data warning all confirmed."
        - "Response PDF read: dated 6 December 2025; clean-machine reproduction, the rstanarm 2.32 change, cosmetic plot differences, the added setup script and the heuristic-forecast defence all confirmed."
---
## Thesis
A team working with the Institute for Replication could not reproduce the results of [[grossmann-2023-societal-change-forecasts]] from the authors' public code and data. The original authors reply that the results do reproduce when the instructions are followed.

## Method
A planned, partly preregistered re-analysis of the section of the paper on how accurate the scientists were. Three parts: (1) computational reproduction from the authors' GitHub repository (commit 32cfd57); (2) a check of the paper against its preregistration; (3) robustness tests, including a judgment-of-learning analysis of bias and sensitivity. The Zenodo API record (DOI 24893774 resolves to record version 24893775) holds the report, the authors' response and extra files under CC BY 4.0. The OSF project (https://api.osf.io/v2/guids/mepbv/; files listed at https://api.osf.io/v2/nodes/mepbv/files/osfstorage/) holds the same report (identical MD5 checksum to the Zenodo PDF), the response, and a first version compiled 2024-12-11; its OpenAlex record names the I4R editors Brodeur and Fiala. Both PDFs were downloaded and read.

## Key findings
From the report.
- Results were not computationally reproducible within the plan: about 20 hours were spent against a 12-hour budget.
- Stated reasons: an incomplete README; duplicate files; two files named dat_long.csv with different contents (26,960 versus 27,032 rows); analysis files that failed to run from start to end. The reproducers judged full reproduction unlikely without weeks of work.
- The paper broadly followed its preregistration and reported its deviations. The reproducers asked why recruitment grew well beyond the planned sample.
- The judgment-of-learning robustness test stopped early: 101 of 726 team-domain-phase sets (13.9%) had zero variance in forecasts, so the regression could not be fitted. Two further planned robustness tests were not run.
- The reproducers flagged that the shared data appeared to contain participants' email addresses, IP addresses and locations.

From the authors' response (dated 6 December 2025).
- They report that every analysis reproduced on a clean machine when the README was followed and code chunks were run in order.
- They attribute one code error to a 2024 change in the rstanarm package, say plot differences were cosmetic, and have added a setup script.
- They say constant or alternating forecasts were deliberate forecasting rules chosen by teams, documented in the data, not data errors.

## Replication and critique
- This is a reproduction of code, not a new forecasting tournament. It neither confirms nor refutes the paper's substantive finding.
- One report archived in two places. Count it once.
- Disputed outcome: the reproducers could not run the pipeline; the authors say it runs. No third-party check was found.

## What it changes in the map
Lowers confidence in [[grossmann-2023-societal-change-forecasts]] from "large preregistered and checked" to "large preregistered, computational reproduction disputed". The central finding stands untested by others.

## Cards that depend on it
Forecasting and calibration. Expert judgment. Any ledger claim that uses grossmann-2023 as strong evidence.
