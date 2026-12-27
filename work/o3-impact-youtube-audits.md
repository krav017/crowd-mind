# O3 impact: youtube-audits

Skeptic, read-only, 2026-12-27. Two new notes, both verified and signed `skeptic_o3` (verdict minor):

- `library/frontier-2020s/haroon-2023-youtube-audit.md`
- `library/frontier-2020s/horta-ribeiro-2020-youtube-radicalization.md`

## Notes

Sources opened by me today, to check the librarian's leads against the papers and not only against the notes:

- Haroon 2023: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10723127/fullTextXML` (HTTP 200, full text) and `https://api.openalex.org/works/doi:10.1073/pnas.2213020120` (abstract, six authors, not retracted).
- Horta Ribeiro 2020: `https://arxiv.org/pdf/1908.08313` (HTTP 200, version 4, text extracted; Sec. 3, 6, 7, 8, Tables 5 and 6 read) and `https://api.openalex.org/works/doi:10.1145/3351095.3372879` (abstract, five authors, not retracted).
- The 2022 review: `https://policyreview.info/pdf/policyreview-2022-1-1652.pdf` (HTTP 200; p. 9 lists Ribeiro and colleagues 2020 among the seven studies with mixed results).

What the notes hold, in the form owners must keep.

**Haroon 2023** (`[[haroon-2023-youtube-audit]]`, PNAS, primary study, open full text read; SI and data deposit not opened).

- Design. 100,000 automated accounts, not signed in. Each watched 100 videos of one of five slant classes, 30 seconds each. Then the homepage was saved and the account followed the up-next video to depth 20. No people. Not preregistered as far as the main text shows. The main text gives no collection dates (preprint posted March 2022).
- Supply matches the trained side. Slope of recommended slant on trained slant: 0.58 for the first homepage video, 0.36 for the first eight. First homepage video on the account's own side: 77% for very left accounts, 81.7% for very right ones.
- Supply is not sealed. First homepage video from the other side: 6.6% very right plus 9.6% right for very left accounts; 3.2% very left plus 5.1% left for very right accounts.
- Along the chain. Very right accounts were offered 37% more very right videos by depth 20. Very left accounts: a 5% rise at depth 1, no growth after.
- Extremity. Mean own-side slant went from 0.75 to 0.79 (very left) and 0.77 to 0.79 (very right), on a scale that ends at 1. Statistically significant, small. None for left, center and right accounts.
- Problem channels. Share of up-next recommendations: 1.2% at depth 1, peak 2.5% at depth 10, then lower but above the depth 1 level. The authors put the later fall down to a labeling gap. Accounts offered one or more such recommendations somewhere in the chain: 36.1% on average, 32% for left and for center accounts, 40% for very right ones. The abstract alone says "over 36.1%"; the Introduction and Discussion say over 32%.
- The problem lists hold 4,150 channels in ten categories. They include Socialist and ReligiousConservative beside QAnon and WhiteIdentitarian. A problem channel here is not always an extremist one. Three of the labels come from the Horta Ribeiro 2020 lists.
- Hedges. It measures what bots are offered when they always take the up-next video. No clicks, viewing by people, attitudes or behaviour. The preprint claimed growing radical supply; the article softened that. Three audits of this recommender report three tilts (right here; left in Ibrahim 2023; moderately conservative in Brown 2026; the last two have no note), so no file may state which way YouTube leans on this paper alone.
- Independence. A unit of its own (`k:haroon`). Three of its authors are among the 44 of stray-2026; stated in the note, not linked.

**Horta Ribeiro 2020** (`[[horta-ribeiro-2020-youtube-radicalization]]`, FAT* 2020, primary study; arXiv version 4 read, version of record not opened).

- Design. Observational. 349 channels: 84 Alt-right, 112 Alt-lite, 85 IDW, and 68 mainstream media channels as a comparison. 330,925 videos, 72,069,878 comments, 5,980,709 commenting users, collected 19 to 30 May 2019. Labels set by two of the authors.
- Migration. Of the 2017 group that commented only on IDW or Alt-lite videos (1,251,674 users), 619,501 commented again in 2018 and 74,534 of those had commented on an Alt-right video: about 12% of the tracked users. Media-only commenters: 7,809 of 214,600, 3.64%.
- Reverse flow. Of 29,987 Alt-right-only 2017 commenters tracked in 2018, 13,435 (44.8%) had commented on an Alt-lite video. A higher rate from a much smaller base.
- Recommendations. Crawled without login from May to July 2019, so with no personalization: 2,474,044 video recommendations and 14,283 channel recommendations. In 5-step walks, an Alt-right channel was met about 4% of the time from an Alt-lite channel and about 1.5% from an IDW channel, by channel recommendations. By video recommendations the figure from Alt-lite was about 0.05%. The authors say the shortcomings of this part do not allow strong claims about the algorithm.
- Hedges. The rates use users who commented again as the base. One comment on one Alt-right video counts as exposure. Nothing links any user's move to a recommendation. The 2022 review files the paper among its 7 mixed studies.
- Independence. `shares_authors_with: [horta-ribeiro-2023-parler-deplatforming]` (same first author). The validator's join is transitive, so the note is one unit with hosseinmardi-2021, allen-2020 and allen-2024 (computed today with `independence_units`: unit `k:allen-watts-misinformation`, five notes). It shares no author and no data with hosseinmardi-2021.

**Ruling on the link.** It stays. The author rule of 2026-12-27 joins notes with the same first author unless an exception is logged, and none is logged for Horta Ribeiro. On the YouTube question the cautious reading has a reason: Horta Ribeiro and West later wrote the 2024 bot study with Hosseinmardi and Watts. No grade rests on it (see Grade rulings). Consequence for every owner: no file may call the 2020 comment study a source independent of the Hosseinmardi panel while the link stands.

**Name.** The repo's running name "Ribeiro and colleagues 2020" becomes "Horta Ribeiro and colleagues 2020" wherever a link is added. The slug and the two held notes by the same person use Horta Ribeiro. Crossref files him under Ribeiro; the note says so.

**The third study still has no note.** Hosseinmardi and colleagues 2024 (doi 10.1073/pnas.2313377121) was not among the 14 approved papers. Every line that says "none of the three has a note" must now say that two have notes and the 2024 bot study does not.

The librarian's twelve leads, checked:

| lead | verdict |
|---|---|
| 1 to 6. "over 36.1%" in two claims, three frontier files and one card | Confirmed. Results, Fig. 6B: 36.1% is the average; 32% (left, center) to 40% (very right). The abstract's "over 36.1%" is the paper's own loose wording. |
| 7. hosseinmardi-2021 L107, "their share grew further along the trail" | Confirmed. 1.2% at depth 1, peak 2.5% at depth 10, then lower but above depth 1; footnote gives the labeling gap (37.9% of depth 1 channels on the lists, 21.6% at depth 20). The same half-true wording is in `algorithms-drive-polarization.md` L132 ("their share grew as viewing went on"), which the lead list missed. |
| 8. "at most 2.5% of recommendations"; lists not all extremist | Confirmed. 2.5% is the peak share of up-next recommendations. The Discussion says the share never passed 2.5% on average. The lists name Socialist and ReligiousConservative. |
| 9. "did not become meaningfully more extreme" | Right. Detail confirmed: 0.75 to 0.79 and 0.77 to 0.79, significant and small. |
| 10. claim L131, 349 channels | Right as far as it goes. Refinements confirmed in Sec. 3 and Tables 5 and 6: 68 media channels; base is users who commented again; reverse flows. |
| 11. hosseinmardi-2021 L106, "only through recommended channels" | Matches the abstract and Sec. 8. Sec. 7 gives about 0.05% by video recommendations, about 4% and 1.5% by channel recommendations, no login. Confirmed. |
| 12. PROGRESS.md L66 and the running name | Confirmed. PROGRESS.md is the orchestrator's file; not in the list below. |

Unit counts, run with `independent_groups` from `tools/validate.py` against all source notes (script in the scratchpad, not in the repo):

| file | list | units now | plus haroon | plus horta-ribeiro | plus both |
|---|---|---|---|---|---|
| claim algorithms-drive-polarization | supporting (7 notes) | 6 | 7 | 7 | 8 |
| claim algorithms-drive-polarization | opposing (17 notes) | 10 | 11 | 10 | 11 |
| claim identity-first-sorting-by-feeds | supporting (12 notes) | 8 | 9 | 9 | 10 |
| claim identity-first-sorting-by-feeds | opposing (5 notes) | 2 | 3 | 2 | 3 |
| claim echo-chambers-enclose-most-users | supporting (6 notes) | 5 | 6 | 6 | 7 |
| claim echo-chambers-enclose-most-users | opposing (10 notes) | 7 | 8 | 7 | 8 |
| card engagement-ranking | sources (24 notes) | 16 | 17 | 16 | 17 |
| card echo-chambers | sources (23 notes) | 19 | 20 | 20 | 21 |

Rule for placement in the three claims: both notes are linked in the body and go on **neither** list. Neither measures an attitude, and neither sets identity against information. Haroon cuts both ways by the claims' own words. Precedents: gonzalez-bailon-2023 in `algorithms-drive-polarization` (descriptive, counted on neither side) and bakshy-2015 in `identity-first-sorting-by-feeds` (cuts both ways, body only). So the list counts above do not change. On the two cards the notes join `sources`.

## Affected files

Line numbers are today's. Owners match by text.

### ledger/claims/algorithms-drive-polarization.md  (owner: skeptic; second key: librarian)

- L6, L7 lists: no change. Both notes are linked in the body, on neither list (rule above). Say so in the body in one sentence, with the reason.
- L129: now says "The other side of the YouTube question comes from audits. The hosseinmardi-2021 note records two, and a later bot study. None has a note of its own, so none carries weight here; the three abstracts were read again on 2026-12-27." False since today on two counts. Two have notes; and the audits are not simply the other side: Haroon's own result on extremity agrees with the panels. Must say: two audits now have notes, [[horta-ribeiro-2020-youtube-radicalization]] and [[haroon-2023-youtube-audit]]; they measure other things than the panels (commenter paths; what bots are offered); neither measures an attitude, so both are counted on neither side; the 2024 bot study still has no note and carries no weight.
- L131: now names "Ribeiro and colleagues 2020, doi ..." without a link. Must link [[horta-ribeiro-2020-youtube-radicalization]] and write Horta Ribeiro. The sentence "the same users moving over time from milder to more extreme channels" stays, with these facts from the note: 68 of the 349 channels are a media comparison group; the base is users who commented again in the later year; about 12% of the tracked 2017 cohort (74,534 of 619,501) went on to comment on an Alt-right video, against 3.64% of media-only commenters; flows ran the other way too, at a higher rate from a much smaller base (13,435 of 29,987, 44.8%). "It does not show that recommendations led them along it" stays. The recommendation sentence must add: crawled without login, so no personalization; by channel recommendations a 5-step walk met an Alt-right channel about 4% of the time from Alt-lite and about 1.5% from IDW; by video recommendations about 0.05%; the authors say this part does not support strong claims about the algorithm. Add one clause: under the author rule this note is one unit with the Hosseinmardi panel; it shares no author or data with it.
- L132: now says "Problematic channels made up at most 2.5% of recommendations, but over 36.1% of the accounts met them, and their share grew as viewing went on. The recommended videos did not become meaningfully more extreme." Must link [[haroon-2023-youtube-audit]] and say: the share is of up-next recommendations, 1.2% at depth 1 and a peak of 2.5% at depth 10, lower after that but above the start (the authors blame a labeling gap); 36.1% of accounts on average were offered one or more, 32% to 40% by group; the lists (4,150 channels) include categories that are not extremist, such as Socialist and ReligiousConservative. Extremity: significant and small, 0.75 to 0.79 for very left and 0.77 to 0.79 for very right accounts on a scale that ends at 1; none for the three middle groups. Add what the abstract-only version lacked: recommendations matched the trained side (slope 0.58 for the first homepage video; own side 77% and 81.7% of first videos for very left and very right accounts) and the other side still appeared; accounts were not signed in and always took the up-next video; no viewing by people and no attitudes. "Cuts both ways" stays.
- L133: stays. "shares two authors with the comment audit" is right (Horta Ribeiro and West). Add "no note" explicitly, since L129 will no longer say it for all three.
- L135 (the 2022 review): stays. May add from the horta-ribeiro note: the review files the comment study among its 7 mixed; its searches ran in late 2020, so it predates the Haroon audit.
- L149 ("Not solid ... Not dead"): stays. Neither audit tests an attitude or a ranking change.
- L154 to L159 (What would change the grade): stay. No trigger is met: an audit is not a ranking experiment with attitudes.
- `grade_history`: add `{date: 2026-12-27, grade: contested, reason: "re-checked after the haroon-2023 and horta-ribeiro-2020 notes were added: one measures what bots are offered, the other commenter paths; neither measures attitudes; both linked in the body and counted on neither side; grade unchanged"}`.
- `status`: the body changes, so the librarian signs again.

### ledger/claims/identity-first-sorting-by-feeds.md  (owner: skeptic; second key: librarian)

- L6, L7 lists: no change (rule above; precedent in this file is bakshy-2015, body only).
- L64 (first paragraph of Why this grade, "Feeds do select on identity signals"): thinner than the library. The Haroon audit is the only held study that shows sorting of supply with no human choice in the loop. May add one or two sentences with the link: bots trained on one side's videos were offered mostly that side's videos (slope 0.58 for the first homepage video); the bots carry a watch history, not an identity, so the study cannot tell sorting by identity from sorting by content.
- L68: now says "That note also records two audits and a bot study with no notes of their own, so they carry no weight here." False for two of the three. Must link both notes and keep "no note" for the 2024 bot study only.
- L68, Ribeiro sentence: "the same users drifted over time from milder to more extreme channels, which is a path users took and not proof of a push" stays; add the link, the name Horta Ribeiro, and the reverse flow (higher rate, smaller base), which fits a shared contrarian audience at least as well as a one-way path.
- L68, Haroon sentence: "problematic channels were at most 2.5% of recommendations yet reached over 36.1% of 100,000 automated accounts, while the videos on offer grew no more extreme to any meaningful degree". Must give 2.5% as the peak share of up-next recommendations (depth 10), 36.1% as the average with the range 32% to 40%, and the breadth of the lists. Must add the half that bears on this claim: supply is slanted and not sealed (other-side first homepage videos: 6.6% very right plus 9.6% right for very left accounts; 3.2% very left plus 5.1% left for very right accounts). Extremity detail as in the parent claim, or shorter.
- L68: "None of the three sets identity against information." Still true; stays.
- L73 (Proposed test): stays. The Haroon audit started from fresh accounts, but it has no time-ordered arm and compares no two kinds of clustering. One clause may say so beside the sentence on the X experiment.
- L77 ("One preregistered study of this kind would move the grade to contested"): not met. Not preregistered, no comparison arm, bots.
- `grade_history`: add a 2026-12-27 row, grade hypothesis, "re-checked after the two YouTube audit notes were added; neither sets identity against information; grade unchanged".
- `status`: the librarian signs again.

### ledger/claims/echo-chambers-enclose-most-users.md  (owner: skeptic; second key: librarian)

- Not named by either paper today; found through carry-back (score 4, by way of hosseinmardi-2021) and through the haroon note's own lead.
- L6, L7 lists: no change. The audit counts bots, not people, so it cannot say how many users are enclosed.
- L57 ("Measured inside platforms, there is real support"): thinner than the library. The paragraph covers Facebook and Twitter and ends on the Levy sentence "That narrows a feed and does not show that it is closed." The library now holds the same pattern for YouTube supply. Add one or two sentences with the link [[haroon-2023-youtube-audit]]: for bots trained on one side, 77% (very left) and 81.7% (very right) of first homepage videos came from their own side, and videos from the other side still appeared (16.2% and 8.3% by adding the two other-side classes; give the four parts if the sums are not wanted). It is what bots were offered, not what people watched.
- L55 (the two browsing panels): stays.
- L59 ("No verified source shows that for most users"): still true; stays.
- L63 to L72 (What would change the grade): no trigger met.
- Horta Ribeiro 2020: optional. If used, one clause in L57 or L59: commenters of three contrarian channel types overlapped more each year, with flows in both directions; that is clustering among active commenters, not enclosure of most users.
- `grade_history`: add a 2026-12-27 row, grade contested, unchanged, if the body changes. The librarian signs again.

### map/7-media-digital-crowds/attention-ranking/engagement-ranking.md  (owner: theorist; second key: skeptic)

- L7 `sources`: add `haroon-2023-youtube-audit` and `horta-ribeiro-2020-youtube-radicalization`. Units 16 to 17 (the second joins the hosseinmardi unit).
- L108, sentence "The note records three more studies that have no notes of their own, so they carry no weight here.": false for two of the three. Must say: two audits now have notes; the 2024 follow-up has none and carries no weight.
- L108, "One read comments on 349 channels and reports that users moved over time from milder to more extreme channels (2020).": add the link [[horta-ribeiro-2020-youtube-radicalization]]. Facts the owner may draw on: about 12% of tracked 2017 commenters against 3.64% for media-only commenters; base is users who commented again; reverse flows; recommendation crawl without login, about 4% (Alt-lite) and 1.5% (IDW) by channel recommendations and about 0.05% by video recommendations in 5 steps.
- L108, "The other ran 100,000 automated accounts: problem channels were at most 2.5% of recommendations but reached more than 36.1% of the accounts (2023).": add the link [[haroon-2023-youtube-audit]]. Must give 2.5% as the peak share of up-next recommendations (1.2% at depth 1, 2.5% at depth 10), 36.1% as the average with 32% to 40% by group, and say the lists include categories that are not extremist. Must add the two results the card needs: recommendations matched the trained side (slope 0.58; 77% and 81.7%) with some from the other side, and extremity along the chain barely moved (0.75 to 0.79; 0.77 to 0.79).
- L108, "The first follows commenters and the second shows what bots are offered, so neither shows that recommendations cause extremist viewing.": stays.
- L108 is one long bullet under Best counter-evidence. The Haroon result on matched supply is evidence for the card's exposure half, not counter-evidence. The owner decides where the sentence sits; if it moves to Evidence, it must carry "bots, not signed in, always taking the up-next video".
- L98 (Political mix): optional. If the Haroon right tilt is added (center accounts got a right first video 20.3% and a very right one 24.1% of the time; 37% more very right videos by depth 20 for very right accounts), the same sentence must say that two other audits without notes report other tilts, so the direction is not settled.
- L90 ("Ranking objectives are documented first-hand only for YouTube in 2016"): stays. An audit shows output, not the objective.
- L127 ("Assuming extremes are favoured"): stays true. Optional link: along the YouTube up-next chain extremity rose by a few hundredths on a scale that ends at 1.
- L13, L74 and the other records: leave as history; add a new record.
- Grade: stays contested. See rulings.

### map/7-media-digital-crowds/polarization/echo-chambers.md  (owner: theorist; second key: skeptic)

- Lower priority. No statement is false. One summary is thinner than the library.
- L77: now says "Step 3 has mild support on Facebook: ranking does trim news from the other side, by less than users' own choices do in the one direct comparison. No study cited here shows that it seals most users in." Step 3 is the filter-bubble step. The library now holds a direct audit of it on a second platform. May add: on YouTube, bots trained on one side were offered mostly that side (77% and 81.7% of first homepage videos for very left and very right accounts) and still some of the other side; bots, not people ([[haroon-2023-youtube-audit]]). "No study cited here shows that it seals most users in" stays true.
- L88 (Choice cuts more than ranking): the natural place for the same sentence if the owner prefers Evidence. Add once, not twice.
- L7 `sources`: add `haroon-2023-youtube-audit` if the link is added. Units 19 to 20.
- Grade: stays contested.

### frontier/frontier-feeds-and-polarization.md  (owner: theorist; second key: skeptic)

- L220, "The counter-evidence comes from audits, not from tracked users. The first note records two.": stale. The audits are now held, and they are not plain counter-evidence. Must say: two audits measure something else, one the paths of commenters and one the supply to bots, and link both notes.
- L220, "A comment-based audit of 349 channels reports that users move over time from milder to more extreme channels; that does not show recommendations moved them.": add the link and, from the note, the base (users who commented again), the reverse flow, and that its recommendation crawl had no personalization.
- L220, "An audit with 100,000 automated accounts cuts both ways: problematic channels were at most 2.5% of recommendations, yet reached over 36.1% of the accounts.": add the link. Must say peak 2.5% of up-next recommendations at depth 10; 36.1% on average, 32% to 40% by group; lists include non-extremist categories. Must add the half that agrees with this item: extremity along the chain barely moved (0.75 to 0.79; 0.77 to 0.79), and the authors conclude that an average user is unlikely to be steered to more extreme videos. And the half that does not: supply matched the trained side, and problem channels were offered more often deeper in the chain.
- L220, "Neither has a source note ([[hosseinmardi-2021-radical-content-youtube]], Replication and critique).": false since today. Remove; cite the two notes with sections (Haroon: Key findings; Horta Ribeiro: Key findings and Replication and critique).
- L220, the 2022 review sentences: stay. May add that the review files the comment study among its 7 mixed (horta-ribeiro note, Replication and critique) and predates the Haroon audit.
- L220, "It is a bot design, not independent, and has no note of its own." (the 2024 study): stays true.
- L220, "Grade by the rule: contested. Two independent panel studies, neither preregistered nor a replication, plus one set of short experiments.": stays. Add: and one audit of supply, also neither. The audit has no collection dates in its main text, so the item's years "2016 to 2020" keep describing the panels only.
- L243 (Short-video feeds): not affected. The Haroon audit is of YouTube's up-next chain and measures no attitude.
- L77 and other records: leave as history; add a new record.

### frontier/frontier-movements-and-mobilization.md  (owner: theorist; second key: skeptic)

- L192, "Two audits recorded in the first note bear on this from the other side, but neither shows that recommendations cause extremist viewing.": must link both notes. "From the other side" is only half right for Haroon, whose extremity result agrees with the panels. "Neither shows that recommendations cause extremist viewing" stays.
- L192, "In one, people who commented on 349 channels moved over time from milder to more extreme ones.": add the link. This file is about radicalization, so the reverse flow matters most here: 44.8% of tracked Alt-right-only commenters later commented on Alt-lite videos (13,435 of 29,987), against about 12% in the forward direction (74,534 of 619,501); higher rate, much smaller base. Commenting is the paper's stand-in for radicalization; one comment counts.
- L192, "In the other, problem channels made up at most 2.5% of the recommendations served to 100,000 automated accounts, yet reached more than 36.1% of those accounts.": add the link; fix as in the feeds file (peak share of up-next recommendations; 36.1% average, 32% to 40%; broad lists; extremity barely moved).
- L192, "Neither has a source note.": false since today. Remove.
- L192, "Grade by the rule: contested, as [[engagement-ranking]] is. Two independent panels, neither preregistered nor a replication.": stays.
- L192, "It is a bot design, not independent, and has no note of its own." (2024 study): stays.

### frontier/review.md  (owner: theorist; second key: skeptic)

- L674, "The counter-evidence comes from audits, not tracked users. The first note records two, neither with a note of its own.": false since today. Must link both notes and describe them as measuring other things (commenter paths; supply to bots).
- L674, "In one, people who commented on 349 channels moved over time to more extreme ones.": add the link; one clause on the reverse flow or on the base.
- L674, "In the other, problem channels were at most 2.5% of the recommendations served to 100,000 automated accounts, yet reached over 36.1% of the accounts.": add the link; peak share of up-next recommendations; 36.1% on average, 32% to 40% by group; extremity barely moved. The review is a summary, so shorter than the theme file, but both halves of the Haroon result must be there.
- L674, "Neither shows that recommendations cause extremist viewing ([[hosseinmardi-2021-radical-content-youtube]], Replication and critique).": the sentence stays; the citation changes to the two new notes.
- L674, label "(contested)" and "two independent panels, neither preregistered nor a replication": stay.
- L376 (record of an earlier change): history, leave.
- Must match the two theme files after their edits. Edit the theme files first.

### library/frontier-2020s/hosseinmardi-2021-radical-content-youtube.md  (owner: librarian; second key: skeptic)

- L105: now says "(both abstracts re-read at OpenAlex, 2026-12-27; no source note for either, so neither may be cited by a card)". False since today. Must say both have notes and link them.
- L106: add the link [[horta-ribeiro-2020-youtube-radicalization]]; write Horta Ribeiro. "Alt-right videos could be reached only through recommended channels, not recommended videos" matches the abstract; add the Sec. 7 detail (about 0.05% by video recommendations; about 4% and 1.5% by channel recommendations; no login). The bullet can shrink to two sentences and point to the note.
- L107: add the link [[haroon-2023-youtube-audit]]. "Problematic channels were at most 2.5% of recommendations, yet over 36.1% of the accounts met them; their share grew further along the trail, most of all for very right-leaning accounts" must become: 1.2% of up-next recommendations at depth 1, peak 2.5% at depth 10, lower after that but above the start; 36.1% of accounts on average, 32% to 40% by group; most for very right accounts by count (22,146). "More so further along the trail for right-leaning accounts" stays.
- L108 (What this means): stays. May add that the Haroon paper's Discussion cites the 2021 report of the Chen panel as consistent with its own result.
- L110 (2024 companion): "No note exists for it yet" stays true. May add that two of its authors, Horta Ribeiro and West, wrote the 2020 comment study.
- New line under Replication and critique, independence: [[horta-ribeiro-2020-youtube-radicalization]] now counts as one unit with this note, through its first author's link to [[horta-ribeiro-2023-parler-deplatforming]]. The two papers share no author and no data.
- L84, L85 and the other records: history, leave; add a new record. The skeptic signs again.

### library/frontier-2020s/horta-ribeiro-2023-parler-deplatforming.md  (owner: librarian; second key: skeptic)

- L58 (Independence): lists hosseinmardi-2021 and allen-2020 as the group. The unit has a new member that hangs on this note. Add one sentence: the same first author wrote [[horta-ribeiro-2020-youtube-radicalization]], which links here under the author rule; that paper is about YouTube commenters, on other data and with another team, West apart.
- No frontmatter change is needed: the validator reads `shares_authors_with` in both directions.
- `last_checked` 2026-12-14 moves to today if the line is added.

## Grade rulings

No grade moves. Each ruling in two sentences.

- **claim `algorithms-drive-polarization`: stays contested.** Neither audit measures an attitude or tests a ranking change, so neither meets any trigger in the claim's "What would change the grade". Both sit on neither list, so the unit counts (6 supporting, 10 opposing) do not change.
- **claim `identity-first-sorting-by-feeds`: stays hypothesis.** The claim's own trigger is a preregistered experiment that compares clustering by identity with clustering by information under a ranked and a time-ordered feed; the Haroon audit has fresh accounts but no comparison arm, no preregistration and no people. It adds nearby evidence on both sides (supply slanted, not sealed).
- **claim `echo-chambers-enclose-most-users`: stays contested.** An audit of bots cannot say what share of people are enclosed. Its result has the same shape as the claim's own conclusion: mostly like-minded supply, not closed.
- **card `engagement-ranking`: stays contested.** The card cannot out-grade `algorithms-drive-polarization`, which stays contested. The audit strengthens the exposure half for one more platform, with bots, and leaves the attitude half untouched.
- **card `echo-chambers`: stays contested.** Capped by its ledger claims, which do not move.
- **Frontier label, "In two US panels of real YouTube users ..." (feeds item 4, movements item 5, review L674): stays contested.** The item still rests on two panels that are neither preregistered nor replications; the audit is a primary study of supply and adds no source of the kind `solid` needs.
- **Independence of the 2020 comment study: one unit with the Hosseinmardi panel, link kept.** Without the link the only count that would differ is a list the note is not on, so no grade depends on the choice.

## New claims (splits)

None.

Considered and declined: a separate claim for the rabbit hole ("YouTube's recommender leads users to ever more extreme videos"). The brief asks for a split where the halves of a compound claim deserve different grades. Here they do not. For: commenter migration, problem channels offered more often deeper in the chain, 14 of 23 studies in the 2022 review. Against: two panels, the one-session experiment with a fixed extreme run, the near-flat extremity in the Haroon chain. That is evidence on both sides, so it would be contested, the same grade as the parent. The frontier already carries the statement as a contested item. No existing claim has "rabbit" in its `claim` line (grep of `ledger/claims`, 2026-12-27).

## R6 leads

- methods/computational-social-science.md:48 to 53: "Four designs appear in the library." The library holds a fifth way to study a platform: the bot audit, in which automated accounts with a set history record what the system offers (haroon-2023, and ibrahim-2026 on TikTok, held before today). It is not an experiment on people. One line may name it and its limit: it shows supply, not viewing or attitudes, and a bot that always takes the next item can reach material real users seldom choose.
- methods/computational-social-science.md:81: "Data reach researchers by four routes." Same point: automated accounts are a route that needs no company and no participants. Soft lead.
- synthesis/unified-model.md:30 and :100, mind/07-failure-modes.md:94, mind/02-diagnostic-questions.md:60, mind/03-mechanism-selector.md:115 and :131, mind/00-identity.md:99, mind/playbooks/explain-a-viral-event.md:65, exams/exam-explain-markets-and-digital.md:217, exams/exam-predict-and-forecast.md:232: read; no change. They state grades and the exposure-against-attitude split, and neither moves. None names YouTube or the audits.

## Checked and not affected

- cases/digital/qanon-2017-2021.md: 13 mentions of YouTube, all about creators, bans and the Pew channel count. No statement about recommendations. It cites horta-ribeiro-2023; the wider unit does not touch any count in the case.
- cases/digital/meta-election-studies-2020.md, ira-troll-farm-2016.md, kony-2012.md, tiktok-tics-2021.md, facebook-emotional-contagion-2014.md: no statement on the YouTube recommender.
- applications/marketing/crowd-patterns-in-marketing.md L91 (engagement-ranking row) and L134 (astroturf row; "sock puppets" there means fake supporters); applications/trading/crowd-patterns-in-markets.md L113 (echo-chambers row): no YouTube statement, and no grade label changes.
- map/7-media-digital-crowds/polarization/affective-polarization.md: cites liu-2025 for attitudes only; the audits have no attitude outcome.
- map: significance-quest, identity-fusion, need-to-belong, elaborated-social-identity-model, arendt-mass-atomization, hoffer-true-believer (grep for radicali): none speaks of recommenders or of online pathways.
- map/7-media-digital-crowds/misinformation/misinformation-spread.md L77 ("For TikTok, YouTube ... behavioural exposure is close to unmeasured"): holds; bots are not behavioural exposure.
- ledger/claims/fake-news-exposure-is-concentrated.md L55 and ledger/claims/untrustworthy-source-volume-is-concentrated.md L66 ("No note applies a source list to video viewing"): hold. The Haroon audit applies channel lists to what bots are offered, not to viewing by people.
- frontier/frontier-misinformation-and-correction.md L273 (user-level concentration on video platforms): holds, same reason.
- frontier/frontier-feeds-and-polarization.md L243 (short-video feeds) and L239, frontier/review.md L693 (supply side means publishers there): hold.
- frontier/hypothesis-network-level-feed-effects.md, hypothesis-hostile-content-dose.md: cite liu-2025 only; their absence lines concern feed experiments on people.
- library/frontier-2020s/chen-2023-youtube-subscriptions.md: nothing false or stale. Optional cross-link under the review bullet (L141 to L146): the review's 7 mixed include the comment study, now held.
- library/frontier-2020s/liu-2025-youtube-filter-bubble.md, library/bench/covington-2016-youtube-recommendations.md, library/frontier-2020s/ibrahim-2026-tiktok-partisan-skew.md: nothing false or stale. Optional cross-links to the Haroon audit (supply held fixed in Liu; an outside view of what the 2016 system's successor serves; the same bot design on another platform).
- library/frontier-2020s/allen-2020-fake-news-ecosystem.md, allen-2024-vaccine-skeptical-facebook.md: now in one unit with the 2020 comment study by the transitive join. Their independence text names the notes they share authors or data with, and that is still right.
- library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md, salvi-2025-conversational-persuasiveness-gpt4.md, lederrey-2018-when-sheep-shop.md: shared authors on other questions; stated in the new notes, no link, no change.
- Side note, not this topic: liu-2025-youtube-filter-bubble (Naijia Liu) and liu-2026-terra-luna-run (Jiageng Liu) are joined by the first-author surname rule. No card or claim lists both (grep of `map` and `ledger/claims`), so no count is off today.
