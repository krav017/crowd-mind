---
id: galton-1907-vox-populi
type: source-note
title: "Vox Populi"
authors: ["Galton, Francis"]
year: 1907
venue: "Nature, 75(1949), 450-451"
doi_or_url: 10.1038/075450a0
verified: true
verified_via: https://galton.org/essays/1900-1911/galton-1907-vox-populi.pdf
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: every number and the 14-word quote re-read in the galton.org page scans; Crossref and OpenAlex records match. Missing caveat added: Wallis 2014 corrected errors in the 1907 figures."
    - "red-team 2026-12-13 (second pass): page scans re-read; all numbers and the quote confirmed. The note said guesses were made separately and independently. Galton says only that judgments were free of passion and oratory, and that some entrants used picked-up information. Three phrases corrected."
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0151 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1609/hcomp.v7i1.5271 (200): Simoiu and colleagues, abstract read; 1,000 questions, 50 domains, more than 500,000 responses, nearly 2,000 participants.'
  changed:
  - 'Replication and critique: sentences added for Simoiu 2019, the largest crowd-accuracy experiment held in the library.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; fixed in place: \"The largest test in the library is\" became \"A much larger test is\". Source of the check: navajas-2018-debates records N = 5,180, more people than the nearly 2,000 in Simoiu 2019. The Simoiu figures themselves match the OpenAlex abstract of doi 10.1609/hcomp.v7i1.5271.", verdict: minor, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
---
## Thesis
The middle guess of a large crowd of ordinary people can land very close to the truth. Galton offered this as evidence on how far popular judgment can be trusted.

## Method
Analysis of entries to a weight-judging contest at the West of England Fat Stock and Poultry Exhibition in Plymouth. Entrants paid sixpence to guess what an ox would weigh after slaughter and dressing; the best guesses won prizes. About 800 tickets were issued. Galton removed 13 defective or illegible cards and analysed the remaining 787. He took the middlemost estimate, the median, as the voice of the crowd. Record confirmed in Crossref; the full text was read in the scan of the original pages hosted at galton.org.

## Key findings
- Median estimate: 1,207 lb. Actual dressed weight: 1,198 lb.
- The median was 9 lb too high, 0.8% of the weight.
- Half of all guesses lay inside a band of 45 lb on one side of the median and 29 lb on the other, 3.7% and 2.4%. The closing summary gives these as 3.7% below and 2.4% above; an earlier passage states the sides the other way round.
- The spread was therefore not symmetric.
- Galton stressed that judgments were not swayed by passion or oratory, that the fee discouraged joking and that the prize rewarded effort. He does not say that entrants judged alone: he notes that non-experts probably relied on whatever information they could pick up.

## Replication and critique
Not retracted (OpenAlex). Wallis (2014, Statistical Science 29(3), 420-424, doi 10.1214/14-sts468; abstract opened at https://api.crossref.org/works/10.1214/14-sts468) re-examined the contest data, corrected some errors in the published figures, and reports that the mean guess matched the outcome exactly. The abstract does not list the corrected values, so the figures above are Galton's as printed and should be cited as such. The Wallis paper has no source note yet. It is one contest with one ox, so it is an illustration, not a test. Galton's own conditions name the limits later studied: entrants were not swayed by speeches, had a stake in being right, and some were butchers and farmers with real expertise. The modern question is what happens when guesses are not independent. [[lorenz-2011-social-influence-wisdom]] reports that seeing others' estimates narrows diversity without improving the group; [[becker-2017-network-dynamics-wisdom]] and [[jayles-2017-social-information]] report conditions where social information improves it. A much larger test is [[simoiu-2019-wisdom-at-scale]]: 1,000 questions in 50 domains and more than 500,000 answers from nearly 2,000 people. Averaged over questions the crowd beat the average individual, with wide variation between questions, and social influence led to herding and lower crowd performance in some instances. The popular retelling is in [[surowiecki-2004-wisdom-of-crowds]].

## What it changes in the map
The origin case for the wisdom of crowds, with its conditions stated by the author: motivated, partly expert judges free of oratory and a median as the aggregate. One quote, from the scan: "more creditable to the trustworthiness of a democratic judgment than might have been expected".

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[wisdom-of-crowds]]`; claims: `[[crowd-wisdom-needs-independence]]`; other notes: `[[simoiu-2019-wisdom-at-scale]]`.

Wisdom of crowds. Independence of errors. Median versus mean aggregation. Prediction contests.
