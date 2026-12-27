# O3 apply: youtube-audits, skeptic (owner part)

Date: 2026-12-27. Impact file: `work/o3-impact-youtube-audits.md`. Three files, all changed. All three are now `status: draft` with `reviewer_agent:` empty; the librarian signs.

## Sources opened today

Written from the two notes, not from the impact file:

- `library/frontier-2020s/haroon-2023-youtube-audit.md` (Method, Key findings, Replication and critique).
- `library/frontier-2020s/horta-ribeiro-2020-youtube-radicalization.md` (Thesis, Method, Key findings, Replication and critique).

Every number carried into the claims was also read in the paper:

- Haroon 2023 full text, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10723127/fullTextXML` (HTTP 200): slopes 0.58 and 0.36; 77% and 81.7%; 6.6%, 9.6%, 3.2%, 5.1%; 0.75 to 0.79 and 0.77 to 0.79 on a scale from -1 to +1; none for left, center and right; 1.2% at depth 1, 2.5% at depth 10, lower after but above depth 1, with the footnote on the labeling gap (37.9% to 21.6%); 36.1% on average, 40% very right, 32% left and center; 4,150 channels and the ten category names; 100 videos, 30 seconds; not signed in (footnote); no data on real users' clicks. The abstract says "over 36.1%", the Discussion "over 32%"; the body gives 36.1% as the average.
- Horta Ribeiro 2020, `https://arxiv.org/pdf/1908.08313` (HTTP 200, version 4): 349 channels, 68 media; Table 5 rows 74,534 of 619,501 and 7,809 of 214,600 (3.64%); Table 6 row 13,435 of 29,987 (44.8%); 2,474,044 video and 14,283 channel recommendations; no login; about 4% and 1.5% by channel recommendations; about 0.05% (Alt-lite to Alt-right) and about 7% (IDW to Alt-lite) by video recommendations; more than 75% of video links outside the data; the authors' sentence on not making bold claims. 74,534 / 619,501 = 12.03% by my division.
- OpenAlex records for both DOIs and for the 2024 bot study (10.1073/pnas.2313377121): none retracted. The 2024 author list has Horta Ribeiro and West, so "shares two authors with the comment study" holds.

## ledger/claims/algorithms-drive-polarization.md (changed)

| place | change | note section |
|---|---|---|
| paragraph before the list | The "other side ... none has a note" line is gone. It now says what each audit measures (commenter paths; what bots are offered), links both notes, says neither measures an attitude or tests a ranking change, and that both sit on neither list, as gonzalez-bailon-2023 does. The 2024 bot study is the one without a note. | both notes, Thesis |
| comment-study bullet | Link and the name Horta Ribeiro. 84, 112, 85 channels and the 68 media channels as a comparison group; base is users who commented again; about 12% (74,534 of 619,501) against 3.64% (7,809 of 214,600); one comment counts; reverse flow 44.8% (13,435 of 29,987), higher rate from a much smaller base. Recommendation crawl: May to July 2019, no login, about 4% and 1.5% by channel recommendations, about 0.05% and about 7% by video recommendations, over 75% of video links outside the data, the authors' own limit. One unit with the Hosseinmardi panel under the author rule; no shared author or data. Read in arXiv version 4. | Method; Key findings; Replication and critique (Independence) |
| bot-audit bullet | Link. Design: not signed in, 100 videos of one of five classes, homepage saved, up-next chain to depth 20, no people, no attitudes. Three sub-bullets: supply leaned toward the trained side (slope 0.58; 77% and 81.7%; the four other-side shares); extremity (0.75 to 0.79, 0.77 to 0.79, significant and small, none for the three middle groups); problem channels (1.2% at depth 1, peak 2.5% at depth 10, lower after but above the start, labeling gap; 36.1% on average, 32% to 40%; 4,150 channels in ten categories, some not extremist). "Cuts both ways" kept. | Method; Key findings |
| 2024 bullet | Names the two shared authors; "abstract only, no note". | horta-ribeiro note, Replication and critique |
| 2022 review | Adds that it files the comment study among its 7 mixed, and that its searches ran in November and December 2020, before the bot audit. | horta-ribeiro note, Replication and critique; chen-2023 note, Replication and critique |
| `grade_history` | Row dated 2026-12-27, contested, unchanged. | impact file, Grade rulings |
| frontmatter | `status: draft`, `reviewer_agent:` cleared, `o3_p8` record. Lists untouched. | brief |

Not changed, as ruled: `supporting`, `opposing`, the "Not solid ... Not dead" paragraph, "What would change the grade".

## ledger/claims/identity-first-sorting-by-feeds.md (changed)

| place | change | note section |
|---|---|---|
| "Feeds do select on identity signals" paragraph | Three sentences after the Bakshy sentence: 100,000 automated accounts, supply sorted with no person choosing; slope 0.58 for the first homepage video; 77% and 81.7% own side for the two outermost groups; a watch history is not an identity, so the audit cannot tell the two kinds of sorting apart; cuts both ways, on neither list. | haroon note, Method; Key findings |
| counter-evidence paragraph | The "no notes of their own" line now says two audits have notes and the bot study has none. Comment study: link, the name Horta Ribeiro, reverse flow (44.8%, 13,435 of 29,987, against about 12%, 74,534 of 619,501), reading as a shared audience, and its unit with the second panel. Bot audit: link, design clause, the four other-side shares, 2.5% as the peak of up-next recommendations at depth 10, 36.1% on average with 32% to 40%, breadth of the lists, extremity 0.75 to 0.79 and 0.77 to 0.79. 2024 study: "abstract only, no note". "None of the three sets identity against information" kept. | both notes, Key findings; horta-ribeiro note, Replication and critique |
| Proposed test | One sentence: two held bot audits used new accounts with a set viewing history (YouTube; TikTok, preregistered); neither has a time-ordered arm or compares the two kinds of clustering, and bots are not people. | haroon note, Method; ibrahim-2026 note, Method |
| `grade_history` | Row dated 2026-12-27, hypothesis, unchanged. | impact file, Grade rulings |
| frontmatter | `status: draft`, `reviewer_agent:` cleared, `o3_p8` record. Lists untouched. | brief |

## ledger/claims/echo-chambers-enclose-most-users.md (changed)

| place | change | note section |
|---|---|---|
| "Measured inside platforms" paragraph, after the Levy sentence | YouTube supply has the same shape: 77% and 81.7% of first homepage videos from the account's own side for very left and very right bots; the four other-side shares given as parts, not sums; accounts not signed in; what was offered, not what people watched; a count of bots cannot say how many users are enclosed; on neither list. Then one sentence on the comment study: commenter audiences of three channel types overlapped more each year, with movement in both directions; clustering among active commenters on 281 chosen channels (84 + 112 + 85, my addition), not enclosure of most users; on neither list. | haroon note, Key findings; horta-ribeiro note, Method and Key findings |
| `grade_history` | Row dated 2026-12-27, contested, unchanged. | impact file, Grade rulings |
| frontmatter | `status: draft`, `reviewer_agent:` cleared, `o3_p8` record. Lists untouched. | brief |

Not changed, as ruled: the news-diet paragraph, "No verified source shows that for most users", "What would change the grade".

## Bullets declined or applied differently

- **identity-first, impact L92, "the only held study that shows sorting of supply with no human choice in the loop": not written.** The library held a second bot audit before today, `ibrahim-2026-tiktok-partisan-skew` (TikTok, new accounts seeded with one party's videos, preregistered; the impact file names it itself under R6 leads). The claim says the Haroon audit shows such sorting and does not call it the only one.
- **identity-first, impact L97, the clause beside the X experiment: widened by one held note.** The sentence now names both bot audits with new accounts, Haroon and ibrahim-2026, since the same reason (no time-ordered arm, no comparison of the two kinds of clustering, bots) answers both. ibrahim-2026 is linked in the body only, on neither list, and appears in `o3_p8.added`. The librarian should check that sentence against the ibrahim note (Method).
- **algorithms-drive-polarization, impact L81, "recommendations matched the trained side": worded as "leaned toward".** A slope of 0.58 is a partial match, and center accounts got a center first video only 30.1% of the time (note, Key findings). The 77% and 81.7% are given for the two outermost groups only.
- **algorithms-drive-polarization, old sentence "Alt-lite material was easy to reach from Intellectual Dark Web channels": replaced by the figure.** That wording came from the abstract. The note holds the number behind it for video recommendations, about 7% in 5 steps, which the paper itself reads as hard to reach, not easy. The claim now gives the 7% and the 0.05% without the adjective.
- **echo-chambers, impact L106, sums 16.2% and 8.3%: not used.** The four parts are given, as the note has them.
- **Tilt of the recommender (37% more very right videos by depth 20; the right lean of center accounts): left out of all three claims.** The impact file allows no statement on which way YouTube leans on this paper alone, and the two audits that report other tilts have no notes.

No bullet was wrong against the notes on a number.

## Checks run

- Units, with `independent_groups` from `tools/validate.py` over the whole library, lists unchanged: algorithms-drive-polarization 6 for, 10 against; identity-first 8 for, 2 against; echo-chambers 5 for, 7 against. They equal the impact file's "units now" column. Every listed slug is `verified: true`.
- Grade rule. No list changed, so no grade can move by count. contested, hypothesis and contested stand for the reasons in the impact file's rulings; each file has its 2026-12-27 `grade_history` row.
- Absence and thinness lines in the touched paragraphs, by grep over `library/`: "the 2024 bot study has no note" (the DOI appears only inside three notes; `ls library/*/` has no hosseinmardi-2024 file): holds. "Neither measures an attitude": both notes say so (Haroon, Replication and critique, limits; Horta Ribeiro, Method). No "no note / carries no weight / outside find" line about either of the two papers is left in the three bodies; the only remaining "no note" lines concern the 2024 bot study.
- `python3 tools/wording_check.py --offline --cross --paths <file>` on each file: 0 prose hits. The offline cache does not hold these two papers, so I also tested every added line for a run of 7 words shared with the Haroon full text, the Horta Ribeiro arXiv text and the three OpenAlex abstracts: 0 hits in all three files.
- Frontmatter of all three parsed with the validator's duplicate-key check: none.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: `validate: 0 error(s)` on both runs (394 warnings at the first run, 419 at the last, as other agents' files went to draft). No other agent's file is failing. The three claims being `draft` raise warnings in verified files that link them; they clear when the librarian signs.

## Sibling check

Read as they stood when I wrote; the theorist had not yet changed them.

- `map/7-media-digital-crowds/attention-ranking/engagement-ranking.md:108` still says the three studies "have no notes of their own" and carries "at most 2.5% ... more than 36.1%". It is on the impact worklist. Once the card links both notes and gives the peak and the average, card and claim agree on what evidence exists.
- `map/7-media-digital-crowds/polarization/echo-chambers.md:77`: nothing false. The claim now carries the Haroon homepage shares; the card may add them (impact file, optional).

## Twins for other owners

All but the last three are already on the impact worklist; listed so the orchestrator can tick them off.

- `map/7-media-digital-crowds/attention-ranking/engagement-ranking.md:108`: two of the three studies now have notes; 2.5% is the peak share of up-next recommendations (depth 10, from 1.2% at depth 1); 36.1% is the average of accounts offered one or more, 32% to 40% by group.
- `frontier/frontier-feeds-and-polarization.md:220`: same three facts; "Neither has a source note" is false since today.
- `frontier/frontier-movements-and-mobilization.md:192`: same; reverse flow 44.8% (13,435 of 29,987) against about 12% (74,534 of 619,501).
- `frontier/review.md:674`: same; "neither with a note of its own" is false since today.
- `library/frontier-2020s/haroon-2023-youtube-audit.md:83` and `:85`: "None yet" and "files that name the study without a link" are stale for the three claims. `algorithms-drive-polarization`, `identity-first-sorting-by-feeds` and `echo-chambers-enclose-most-users` now link the note in the body (on neither list).
- `library/frontier-2020s/horta-ribeiro-2020-youtube-radicalization.md:79` and `:81`: same; the three claims now link the note in the body.
- `library/frontier-2020s/ibrahim-2026-tiktok-partisan-skew.md:69`: "Cited ... by" lists two frontier files; `identity-first-sorting-by-feeds` now links it too (What would change the grade).
- `PROGRESS.md:66`: "Ribeiro 2020" is Horta Ribeiro in the slug and the notes (orchestrator's file).

## Changelog rows owed

None. No grade changed.

## Leads, not applied

- `ibrahim-2026-tiktok-partisan-skew` is cited by no card and by no claim except the one sentence added today. It is a preregistered bot audit of a recommendation-only feed and bears on the exposure half of `algorithms-drive-polarization` and on the card `engagement-ranking`. `tools/carryback.py --unit identity-first-sorting-by-feeds --min-score 3` does not surface it, because no cited note links it. A later pass should rule on it; it measures exposure only, so no grade would move.

## Not verified

- The ACM version of record of the 2020 paper (the note and I read arXiv version 4; the claim says so).
- The SI Appendix and data deposit of the 2023 audit.
- The 2024 bot study beyond its abstract; it has no note and carries no weight in any of the three files.
