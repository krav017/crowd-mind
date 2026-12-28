---
id: roozenbeek-2022-inoculation-videos
type: source-note
title: "Psychological inoculation improves resilience against misinformation on social media"
authors: ["Roozenbeek, Jon", "van der Linden, Sander", "Goldberg, Beth", "Rathje, Steve", "Lewandowsky, Stephan"]
year: 2022
venue: "Science Advances"
doi_or_url: 10.1126/sciadv.abo6254
verified: true
verified_via: https://api.openalex.org/works/doi:10.1126/sciadv.abo6254
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: large-preregistered
independence_group: cambridge-inoculation
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_twin_r3: {date: 2026-12-27, checked: "git diff 0345544 read against the full text (PMC9401631): Jigsaw funding and partnership, the author employed there, the competing-interests statement, the follow-up within 24 hours with a median of 18.4 hours, h = .09 against the smallest effect of interest .10, .13 and .05 for the two videos run on YouTube. All match. wording_check --notes: 0 prose hits.", verdict: pass}
critscan_fix:
  date: 2026-12-14
  found: "Same-group field follow-up: Roozenbeek, Lasser, Marks and colleagues 2025, 'Misinformation interventions and online sharing behaviour: lessons learned from two pre-registered field studies', Royal Society Open Science 12(11), 251377, doi 10.1098/rsos.251377 (abstract at OpenAlex; full text read at Europe PMC, PMC12646748). It ran this paper's emotional-manipulation video (its reference 20) as Twitter/X ads to 967,640 targeted users and found no meaningful change in posting or retweeting; only about 7.5% of targeted users were actually exposed, and results flipped with analysis window. Also checked: Seabrooke, Modirrousta-Galian and Higham 2025 (doi 10.3758/s13423-025-02827-x) and Neylan and colleagues 2023 (doi 10.1038/s41598-023-43885-2); both concern games, not these videos."
  changed: "Key findings now say the sharing result is a stated choice in study tasks, not observed sharing. Replication and critique records the 2025 field follow-up and the two game papers. What it changes in the map says behaviour on platforms is untested. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. RSOS 2025 abstract re-opened at OpenAlex (12(11), 251377, nine authors) and full text re-read through the Europe PMC full-text service (PMC12646748). Confirmed: reference 20 is this paper and is named as the source of the validated emotional-manipulation video; two preregistered campaigns; 967,640 accounts; control video on children's learning; no meaningful change in posting or retweeting; about 7.5% exposed (about 30% matched times about 25% shown); 1, 6 and 24 hour windows give different and opposite results; 68 valid survey responses; the YouTube study could not observe behaviour. Seabrooke and colleagues (N = 150, counterbalanced, no discrimination gain) and Neylan and colleagues 2023 (Cat Park game) abstracts re-opened: both concern games. Fixed in place: the sample was followers of accounts with a Birdwatch-flagged tweet, not the flagged users themselves, so that sentence is narrowed; the follow-up's funding by Google Jigsaw added from its Funding section; one technique-list run shared with the 2022 abstract reordered; retraction line given a searched list."
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
    - "added to Replication and critique: Pennycook and colleagues 2024 (abstract opened at Europe PMC), technique recognition without better truth discernment"
librarian_twin_r2: {date: 2026-12-27, changed: "Replication and critique: the 2024 Pennycook paper is described as an overlapping team, since Goldberg and Lewandowsky are authors of both papers (Crossref author lists opened today); its headlines described as in the abstract; deps line lists citing files. Second pass: funding, Goldberg's affiliation, test timing and the YouTube effect size are now stated from the open full text (PMC9401631) and the Crossref author list"}
---
## Thesis
Short videos that explain a manipulation technique before people meet it make them better at spotting that technique. The method can be delivered at scale as advertising on a video platform.

## Method
Seven preregistered studies. Six were randomised controlled studies with 6,464 participants in total. One was a field study on YouTube with 22,632 participants. Five videos each covered one technique: incoherence, scapegoating, false dichotomies, ad hominem attacks and emotionally manipulative language. Record and abstract were read via OpenAlex. The open full text (PMC9401631) was opened on 2026-12-27 for funding, author ties, timing and the YouTube result.

## Key findings
- Viewers recognised the techniques better and were more confident in doing so.
- They were better at telling trustworthy from untrustworthy content.
- The quality of their sharing decisions improved. These were choices made inside the study tasks. The YouTube field study did not observe what people later watched or shared, as the same group's 2025 follow-up points out (see below).
- Effects held across the political spectrum.
- The abstract gives no effect sizes. One was read in the full text, for YouTube (Results, study 7). Only two of the five videos ran there. The ads raised correct answers by a small amount, h = 0.09 across six test items. The authors had registered h = 0.10 as the smallest effect they cared about, and say they just missed it. The false dichotomies video passed that mark (h = 0.13); the emotional language video did not (h = 0.05).

## Replication and critique
No retraction (searched: OpenAlex `is_retracted` field and Crossref update relations for the DOI, 2026-12-14). The abstract does not say how long after the video people were tested. In the YouTube study the single test question came within 24 hours, at a median of 18.4 hours, and the authors say they could not study how long the effect lasts (full text, Results and Discussion). Durability is the open point. Later work from the same group found that such effects fade and can vanish within days unless reinforced, see [[capewell-2024-decay-without-posttest]] and [[maertens-2025-booster-shots]]. The outcome is technique recognition, not belief in or sharing of real false stories in daily use. Industry ties are on record. Google Jigsaw funded the study and was a partner in designing the videos. One author, Goldberg, is listed at Jigsaw (Google LLC). The field study ran as advertising on YouTube. The authors declare no competing interests (full text, PMC9401631: Materials and Methods, Funding, Competing interests; Crossref author list; both opened on 2026-12-27). Pennycook and colleagues (2024, Nature Human Behaviour, doi 10.1038/s41562-024-02023-2, abstract opened via Europe PMC) ran five studies with 7,286 participants using headlines based on real true and false content. The team overlaps with this one: Goldberg and Lewandowsky are authors of both papers, and the other six authors are not on this one (Crossref author lists of both, opened on 2026-12-27). So it is not a fully outside test. An emotional-manipulation inoculation helped people spot the technique but did not improve their ability to tell true from false. It did so only when paired with an accuracy prompt. No source note exists for that paper yet. The response-bias critique in [[modirrousta-galian-2023-gamified-inoculation]] targets the games, not these videos. A 2025 preregistered retest of the Bad News game with 150 Indian participants found no gain in discrimination once headline sets were counterbalanced (Seabrooke, Modirrousta-Galian and Higham, Psychonomic Bulletin & Review, doi 10.3758/s13423-025-02827-x, abstract read at OpenAlex). It also concerns a game, not these videos.

Field test of behaviour. The same group later ran this paper's emotional-manipulation video as Twitter/X ads in two preregistered field studies (Roozenbeek, Lasser, Marks and colleagues 2025, Royal Society Open Science 12(11), 251377, doi 10.1098/rsos.251377; abstract read at OpenAlex, full text at Europe PMC, PMC12646748, which cites this paper as the source of the video). The campaigns targeted 967,640 accounts. Per the methods section, these were recent followers of 3,829 users who had at least one tweet flagged as misinformation in Twitter's Birdwatch data; the paper's summary loosely calls them users who had shared misinformation. Controls saw a video on an unrelated topic. The study was funded by Google Jigsaw (its Funding section). The authors found no meaningful change in posting or retweeting of negative-emotional or low-quality content. They attribute the null mainly to the platform's matching of ad audiences: only about 7.5% of targeted users were actually exposed. They also report that different analyses and time windows (1, 6 or 24 hours) gave different and even opposite significant results. A follow-up survey drew only 68 valid responses. So the step from better technique recognition to better sharing on a live platform has not been shown, and the one attempt was too noisy to test it (searched: OpenAlex citing-work titles; OpenAlex search "Roozenbeek inoculation videos" with comment, reply, critique or reanalysis, 2026-12-14).

## What it changes in the map
Best evidence that prebunking works within a day of exposure and can be delivered to tens of thousands, by a study that Google Jigsaw paid for. It is silent on how long protection lasts. Whether it changes what people share on a live platform is untested: the only field attempt failed to deliver the treatment to most of its targets.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[inoculation-theory]]`, `[[prebunking]]`; claims: `[[prebunking-durability]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; other notes: `[[capewell-2024-decay-without-posttest]]`, `[[den-elzen-2026-bad-news-youth]]`, `[[higham-2024-difference-scores-discernment]]`, `[[modirrousta-galian-2023-gamified-inoculation]]`, `[[simchon-2026-inoculation-sdt-meta]]`, `[[stray-2026-prosocial-ranking-challenge]]`, `[[tay-2026-short-format-claims]]`.
