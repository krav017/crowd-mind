# Phase 8, step 2: library re-sign, notes g to k (skeptic, 2026-12-26)

## State: review done, signatures NOT written

All 103 draft notes in the range were reviewed against `git diff ebc3b01`. Verdicts: 99 pass, 4 minor, 0 fail.

The signing step did not run. The one script that would set `status: verified`, `reviewer_agent: skeptic`, `last_checked: 2026-12-26` and add `skeptic_resign_p8` to the 103 notes was blocked by the session's auto-mode permission check. I did not retry it another way. **All 103 notes are still `status: draft` with an empty `reviewer_agent`.** The owner or orchestrator decides whether to apply the signatures; the verdicts and what was compared are below.

Five body edits were made before the block and carry no `skeptic_resign_p8` record yet (see "Minor"). One of them is in a note that is `status: verified` (`gal-2018-loss-of-loss-aversion`).

## Fail

None.

## Minor, fixed in place (record owed in each note's frontmatter)

| note | fix | source of the check |
|---|---|---|
| `galton-1907-vox-populi` | "The largest test in the library is" became "A much larger test is". | `navajas-2018-debates` records N = 5,180, more people than the nearly 2,000 in Simoiu 2019. The Simoiu figures themselves match the OpenAlex abstract of doi 10.1609/hcomp.v7i1.5271. |
| `godinho-de-matos-2016-culling-the-herd` | "free ratings of beers there" became "ratings of beers on two rating sites there". | Neither the OpenAlex abstract of doi 10.1145/3178876.3186160 nor the `lederrey-2018-when-sheep-shop` note says the ratings were free. The other Lederrey figures match. |
| `griffin-2011-tech-bubble` | "both net of flows" became "net of flows". | The OpenAlex abstract of doi 10.1111/j.1540-6261.2011.01663.x puts the qualifier in brackets after mutual funds. It does not say it covers both groups, and the old wording did not either. |
| `gauthier-2026-x-feed-algorithm` | Cards line: the claim `time-ordered-feed-leaves-affective-polarization-unchanged` added; line date set to 2026-12-26. | The claim lists the note under `supporting` (grep today). The three files already named do cite it. |
| `gal-2018-loss-of-loss-aversion` (status `verified`, no phase 8 diff; checked on the handoff in `fix-librarian-B-handoffs.md`) | "rejects the view that it is a fallacy" became "says its results cast doubt on the view that it is a fallacy". | OpenAlex abstract of doi 10.1002/jcpy.1156: five samples, loss aversion at every knowledge level, and the authors "cast doubt" on the fallacy claim. No twin of the old sentence exists elsewhere in the repo (grep). |

After the edits: `wording_check.py --offline` and `--cross` on the five notes give 0 prose hits; `validate.py` gives 0 errors.

## Pass, substance checked (31 notes)

Opened today unless marked.

| note | what was compared |
|---|---|
| `gallup-2019-wellcome-global-monitor` | `independence_group`: Wellcome report page (200) is the 2018 wave; OpenAlex abstract of doi 10.31235/osf.io/sbgjq_v1 names Wellcome Global Monitor microdata for 2018 and 2025; `ireland-2026` carries the same group. The OSF API record returned 403 to me. |
| `hackenburg-2025-levers-political-persuasion` | `shares_authors_with`: OpenAlex author list of doi 10.1126/science.aea3884 has Tappin, Hewitt, Lin, Rand. Rand is on doi 10.1126/science.adq1814; Lin and Rand on doi 10.1038/s41586-025-09771-9 (Crossref); Hewitt and Tappin on arXiv 2505.09662. |
| `hackenburg-2026-ai-out-persuades-experts` | Hewitt and Tappin on arXiv 2606.16475 and 2505.09662. Caffier bullet against the arXiv abstract of 2604.03202 (N = 658, 642) and the Method of the Caffier note (16 graduate students; lay Prolific users). |
| `gonzalez-bailon-2021-bots-less-central` | Abstract (OpenAlex): more visible than unverified bots. Significance statement (Crossref): more visible and central, bots not named. Title. All three attributions right. |
| `gonzalez-bailon-2023-ideological-segregation`, `guess-2023-feed-algorithms`, `guess-2023-reshares` | Old DOIs equal the `doi_or_url` of the Freiling and Thorp notes. Bagchi sentence against the arXiv abstract of 2409.18393 (journal reference Science eLetter 26 Sep 2024). |
| `haidt-2024-anxious-generation` | Old DOI equals the Odgers note; the three points match Key findings 1, 2 and 5 of that note. |
| `hatfield-1994-emotional-contagion` | Wagenmakers 2016 (17 replications, 0.03, -0.11 to 0.16, 0.82) and Parkinson 2011 at OpenAlex; Dezecache 2015 at PubMed (PMID 25891260). Coles and Hess DOIs match their notes. |
| `helbing-2005-self-organized-pedestrian` | OpenAlex abstract: obstacles can help; nothing on placement. |
| `helbing-2007-crowd-disasters`, `helbing-2012-love-parade` | Ma 2013 abstract at OpenAlex: video just before the Love Parade disaster, turbulent features, crowd pressure as indicator. No author shared with the Helbing notes' author fields. |
| `henein-2008-crowds-made-of-people` | OpenAlex abstract names the Who concert at Riverfront Coliseum, no year. |
| `henrich-2001-evolution-of-prestige` | Durkee 2020 (515, 240, 2,751, 14) and Chellappoo 2020 at OpenAlex; the reply is in the Durkee note. Chellappoo is the only critique-type note on prestige in the library. |
| `holliday-2025-depolarization-hard` | PMC12501179 full text (75,746 bytes): out-party warmth up 5.4 points on 101; Figure 1 caption ATE 5.4, SE 0.4. |
| `howard-2018-ira-polarization-report` | OpenAlex abstract of doi 10.1145/3449164 and the Method of the Dutta note (six outcomes, p. 90:9): posting behaviour only. |
| `huang-2016-anonymity-conformity-meta` | PDF (473,730 bytes, 19 pages, printed 398-415): every added count, N, interval and page (404, 405, 407, 408, 412) found; no funnel, fail-safe, trim or Egger in the text. |
| `jahani-2023-long-ties-prosperity` | OpenAlex abstract: "tend to" restored; second bullet matches. |
| `jiang-2024-bank-fragility-2023` | Kelly and Rose abstract at OpenAlex and the `kelly-2025-rushing-to-judgment` note (fact 3, pp. 3-4; predictive power, p. 17). The case `silicon-valley-bank-run-2023` lists the note in `sources`. |
| `kahneman-1979-prospect-theory` | Old DOIs equal the Ruggeri, Brown and Gal notes. Walasek 2024 at OpenAlex (1.31; 1.10 to 1.53). Yechiam and Zeif 2025 at RePEc (84, 163, 149,218, about 1.07, not significantly above 1). |
| `kirilenko-2017-flash-crash` | Menkveld abstract at OpenAlex; old DOI equals the note. |
| `kramer-2014-facebook-emotional-contagion` | Kross 2019, Flick 2015 and Panger 2015 abstracts at OpenAlex; Verma and Panger DOIs equal their notes. |
| Link-only: `goldenberg-2020-digital-emotion-contagion`, `goldgar-2007-tulipmania`, `granovetter-1978-threshold`, `gronlund-2015-enclave-deliberation`, `hackenburg-2024-llm-microtargeting`, `haslam-2012-contesting-conformity`, `haslam-2020-leadership`, `hoffer-1951-true-believer`, `janis-1982-groupthink`, `kuran-1995-private-truths` | Each DOI in the old sentence equals the `doi_or_url` of the linked note (script, then read). No number dropped or added (script). |

## Pass, rewording only (67 notes)

Every changed sentence and record line read against the old one: same numbers, units, names, dates, direction, comparison group and hedges. A script also compared the set of numbers in old and new body lines: no difference in any of these notes.

garber-2000-famous-first-bubbles, gee-2017-paradox-weak-ties, gershon-2012-wtc-evacuation-study, gigerenzer-1996-narrow-norms, gigerenzer-2004-dread-risk, glenski-2017-rating-effects-reddit, glynn-1997-spiral-silence-meta, goel-2016-structural-virality, golec-de-zavala-2009-collective-narcissism, gonzalez-bailon-2011-protest-recruitment, granovetter-1973-weak-ties, greenhalgh-2004-diffusion-service-organizations, grimm-2013-european-disasters, gronau-2017-power-pose-felt-power, guess-2019-fake-news-facebook, hagger-2010-ego-depletion-meta-analysis, hampton-2014-social-media-spiral, han-2013-speculative-retail-trading, hollander-2017-normalizing-trust, home-office-2006-london-bombings-account, hopkins-2015-explaining-effervescence, house-of-commons-1980-bristol-disturbance, hrw-2012-world-report-egypt, hung-2001-cascades-replication, jachimowicz-2019-default-effects-meta-analysis, jegadeesh-2010-do-analysts-herd, johnen-2018-digital-outcry, jones-2017-hillsborough-families, jordan-2016-third-party-punishment-signal, kadivar-2018-unarmed-collective-violence, kaniasty-1993-support-deterioration, kassin-2017-killing-kitty-genovese, katz-2006-rediscovering-tarde, kelley-2013-how-wise-are-crowds, khan-2016-collective-participation-identity, knuckey-2012-suppressing-protest, kross-2019-counting-emotion-words, kumar-2006-retail-sentiment-comovement, kumkale-2004-sleeper-effect-meta, gallup-2026-confidence-institutions, go-2026-coordinated-llm-comments, greenwood-2022-predictable-financial-crises, gric-2023-sentiment-meta-analysis, grossmann-2023-societal-change-forecasts, gruning-2026-nextdoor-filtering, gu-2025-collective-oscillations, guess-2020-untrustworthy-websites, haidt-2026-social-media-harm, heath-2023-reusing-natural-experiments, hirshleifer-2026-ai-opinion-ecosystems, house-financial-services-2022-game-stopped, house-oversight-2021-astroworld-letter, howell-2020-initial-coin-offerings, ibrahim-2026-tiktok-partisan-skew, institute-for-government-2021-lockdown-timeline, ipsos-2020-npr-misinformation-poll, kakhbod-2023-finfluencers, kalla-2020-exclusionary-attitudes, karger-2025-forecastbench, katsagounos-2021-superforecasting-reality-check, kelly-2025-rushing-to-judgment, kennedy-2023-trust-scientists-decline, kennedy-2026-confidence-scientists-2025-wave, kim-2025-correlated-llm-errors, kirk-2025-relationship-seeking-ai, korea-2023-disaster-safety-act-crowd-duty, kyrychenko-2024-social-identity-ukraine.

## Tool runs

- `wording_check.py --offline` over the 103 notes: 0 prose hits, 0 quote-rule hits (77 with an abstract in the cache, 47 with full text, 16 with neither).
- `validate.py`: 0 errors.
- No note in the range is new today; all 103 have a version at `ebc3b01`.

## Advisories (not blocking)

- `holliday-2025-depolarization-hard`: the abstract gives 77 treatments; the Figure 1 caption of the full text gives n = 73 for the pooled estimate. The note cites 77 from the abstract and the 5.4 and SE from the figure. One clause could record the 73.
- `house-oversight-2021-astroworld-letter`: the reworded bullet puts "it" before "the concert". Same meaning; reads awkwardly.
- `gauthier-2026-x-feed-algorithm`: five frontier files also cite the note (three hypothesis files, `frontier-misinformation-and-correction`, `review`). They are not cards or claims and were left off the Cards line.
- Links to notes still draft in other ranges at the time of this check: `dutta-2021-ira-contact-behavior` (from howard-2018), `centola-2007-complex-contagions` (from granovetter-1978), `esser-1998-groupthink-review` (from janis-1982), `barreto-2017-prototypical-leaders` (from haslam-2020), `brown-2024-loss-aversion-meta-analysis` (from kahneman-1979). The sentences that use them were checked against opened abstracts or are link-only.

## Not checked

- Stored old wording replaced by a pointer (the brief exempts it).
- The OSF API record for Ireland 2026 (403 today); the OpenAlex abstract was used.
- The 16 wording-only notes with no cached source text were compared old sentence against new only.
