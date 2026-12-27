# O3 apply: youtube-audits, theorist (owner)

Date: 2026-12-27. Brief: `work/brief-o3-apply.md`, Owner part. Impact file: `work/o3-impact-youtube-audits.md`. Written from the two new notes (`haroon-2023-youtube-audit`, `horta-ribeiro-2020-youtube-radicalization`), both `verified: true`, read whole. Sibling claims read as they stand after the skeptic's edit: `algorithms-drive-polarization`, `identity-first-sorting-by-feeds`, `echo-chambers-enclose-most-users`.

Both files: `status: draft`, `reviewer_agent:` cleared, `last_checked: 2026-12-27`, one `o3_p8` record. No grade moved. Second key: skeptic.

## map/7-media-digital-crowds/attention-ranking/engagement-ranking.md (changed)

- `sources`: added `haroon-2023-youtube-audit`, `horta-ribeiro-2020-youtube-radicalization`, `ibrahim-2026-tiktok-partisan-skew`. 27 notes, 18 independent units (computed with `independent_groups` from `tools/validate.py` over all source notes). The impact table gives 17 for the two new notes; the eighteenth is the TikTok note (see "Beyond the impact file").
- Evidence, new bullet "Supply sorted by viewing history" (haroon note, Method and Key findings). The matched-supply result is evidence for the card's exposure half, so it sits under Evidence, as the impact file allows. It carries: 100,000 automated accounts, not signed in, 100 videos of one of five slant classes; slope 0.58 for the first homepage video and 0.36 for the first eight; own side 77% and 81.7%; other side 6.6% plus 9.6% and 3.2% plus 5.1%; bots, not clicks, viewing or belief; no unranked arm; output, not objective; shared authors stated (note, Independence).
- Evidence, Political mix (optional bullet L98, taken). Haroon tilt from Key findings: center accounts got a center first video 30.1%, a right one 20.3%, a very right one 24.1%; 37% more very right videos by depth 20 for very right accounts. The same passage says the direction is not settled: the note records two other audits of this recommender, neither held, with a left tilt and a moderately conservative one (note, Replication and critique). The held TikTok bot audit is added beside it with its seed caveat.
- Best counter-evidence, YouTube bullet (L108). Split into four points; unchanged sentences kept word for word except pointers the split needs.
  1. The panel and its limits (unchanged). The false line "three more studies that have no notes of their own" is replaced: two audits now have notes, the 2024 follow-up has none and carries no weight.
  2. Comment study, linked, named Horta Ribeiro and colleagues 2020 (note, Method and Key findings; arXiv version 4): 349 channels with the 68 media channels as comparison; about 12% of tracked 2017 commenters (74,534 of 619,501) against 3.64%; base is users who commented again, one comment counts; reverse flow 44.8% (13,435 of 29,987), higher rate from a much smaller base; crawl without login, about 4% and 1.5% by channel recommendations and about 0.05% by video recommendations in 5 steps; the authors' own limit on claims about the algorithm; one unit with the Hosseinmardi panel under the author rule, no shared author or data.
  3. Bot audit along the up-next chain, linked (note, Key findings and Replication and critique): 0.75 to 0.79 and 0.77 to 0.79 on a scale that ends at 1, significant and small, none for the three middle groups; 1.2% at depth 1, peak 2.5% at depth 10, lower after but above the start, with the labeling gap; 36.1% on average, 32% to 40% by group, as accounts offered one or more, not a share of viewing; 4,150 channels, lists include Socialist and ReligiousConservative; bots always took the up-next video; the authors' reading. "Neither shows that recommendations cause extremist viewing" stays. The 2024 follow-up stays as recorded, now marked as the one without a note, with its two shared authors (horta-ribeiro note) and the difference in baseline (haroon note). One sentence names the 2023 simulation paper the note records (no note, no weight).
  4. Second panel and the 2022 review (unchanged), plus: the review files the comment study among its 7 mixed (horta-ribeiro note, Replication and critique) and its searches ran in November and December 2020, before the bot audit (chen-2023 note, Replication and critique).
- How it fails, "Assuming extremes are favoured" (optional L127, taken): one sentence with the link.
- L90 (objectives documented only for YouTube in 2016): stays; the new Evidence bullet says the audit shows output, not the objective.
- Grade: contested, untouched. Capped by `algorithms-drive-polarization`.

## map/7-media-digital-crowds/polarization/echo-chambers.md (changed)

- `sources`: added `haroon-2023-youtube-audit` and `horta-ribeiro-2020-youtube-radicalization`. 25 notes, 21 units (matches the impact table, "plus both").
- Evidence, "Choice cuts more than ranking" (L88): the Haroon sentence added once, with numbers (77%, 81.7%; 6.6% plus 9.6%; 3.2% plus 5.1%), accounts not signed in, "what bots were offered, not what people watched, so it cannot say how many users are enclosed" (note, Method and Key findings).
- Mechanism summary (L77): one clause without numbers that points to Evidence, so the step 3 summary is no thinner than the Evidence below it. "No study cited here shows that it seals most users in" stays.
- Evidence, "Support inside platforms" (L86): the comment study added (note, Key findings): audiences of three channel types overlapped more each year, roughly every second Alt-right commenter in 2018 had also commented on Alt-lite channels, movement in both directions; 281 chosen and labelled channels; a cluster of active commenters, not what most users see.
- Grade: contested, untouched.

## Beyond the impact file (for the second key)

1. `ibrahim-2026-tiktok-partisan-skew` added to `engagement-ranking` (Political mix). Reason: the passage now states a tilt in one bot audit, and the library holds a second, preregistered bot audit of partisan skew on a recommendation-only feed. Leaving it out would be a missing held item on the card's own statement. Its note lists this card as a candidate. Written from the note (Method, Key findings, Replication and critique): about 11.5% more same-side videos for Republican-seeded accounts; new accounts in their first week; seed accounts differed in kind between the parties. Abstract re-read at OpenAlex today: figure matches.
2. `horta-ribeiro-2020-youtube-radicalization` added to `echo-chambers`. The impact file names only the Haroon note for this card. The sibling claim `echo-chambers-enclose-most-users` now carries the comment study in its body, so the card carries it too (brief, point 6).
3. Impact bullet "add once, not twice" (echo-chambers L77 and L88): the numbers and the link appear once, in Evidence. The summary gets a pointer clause only.

## Bullets declined

None. No bullet was wrong against the notes.

## Checks

- Absence lines in the touched paragraphs, tried by grep over `library/` today: no note for Hosseinmardi 2024 (doi 10.1073/pnas.2313377121), Ibrahim 2023 (10.1093/pnasnexus/pgad264), Brown 2026 (10.1080/10584609.2026.2671765), Horta Ribeiro, Veselovsky and West 2023 (10.1609/icwsm.v17i1.22223), Haim and colleagues (Google News). Each is named only inside other notes. All hold.
- `python3 tools/wording_check.py --offline --cross --paths <both files>`: 0 prose hits, 0 long quotes.
- 7-word run test of every added line against the OpenAlex abstracts of the three papers (fetched today, HTTP 200): no shared run.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s), 535 warning(s)`. The warnings on my two files are "verified file links a draft card", expected until the skeptic signs.

## Twins in other owners' files

- library/frontier-2020s/haroon-2023-youtube-audit.md:83 and :85: "None yet" and "Files that name the study without a link" are stale. Cards `engagement-ranking` and `echo-chambers` now cite the note.
- library/frontier-2020s/horta-ribeiro-2020-youtube-radicalization.md:79 and :81: same.
- library/frontier-2020s/ibrahim-2026-tiktok-partisan-skew.md:69: "Cited ... by" list lacks card `engagement-ranking` and claim `identity-first-sorting-by-feeds`.
- frontier/frontier-feeds-and-polarization.md:220, frontier/frontier-movements-and-mobilization.md:192, frontier/review.md:674: at the time of my check they still say "at most 2.5% of recommendations", "over 36.1%" and "Neither has a source note". Listed in the impact file; not in my task.
- ledger/claims/algorithms-drive-polarization.md:131: advisory. The card now names the held TikTok bot audit on political mix; the claim does not. It measures no attitude, so body only, on neither list, if the skeptic wants it.
- methods/computational-social-science.md:48 and :81: the bot audit is a fifth design and a fifth data route; two held examples (haroon-2023, ibrahim-2026).

## Changelog rows owed

None. Cards only; no grade changed.

## Requests to the librarian (not cited as support anywhere)

Source notes for the four unheld studies named above. With Ibrahim 2023 and Brown 2026 held, the card could state the YouTube tilt question from three notes and not from one note's record of two abstracts.
