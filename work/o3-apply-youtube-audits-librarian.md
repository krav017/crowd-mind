# O3 apply: youtube-audits, librarian (owner part)

Date: 2026-12-27. Worklist: `work/o3-impact-youtube-audits.md`. New notes: `library/frontier-2020s/haroon-2023-youtube-audit.md`, `library/frontier-2020s/horta-ribeiro-2020-youtube-radicalization.md`.

Sources opened today, beside the two notes, for every sentence that carries a number:

- Haroon 2023: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10723127/fullTextXML` (first call HTTP 500, second HTTP 200; Results, Discussion and footnotes read) and `https://api.openalex.org/works/doi:10.1073/pnas.2213020120` (abstract, six authors, not retracted).
- Horta Ribeiro 2020: `https://arxiv.org/pdf/1908.08313` (HTTP 200, version 4; Sec. 3, 7 and 8 and Table 2 read) and `https://api.openalex.org/works/doi:10.1145/3351095.3372879` (abstract, five authors, not retracted).
- Hosseinmardi 2024: `https://api.openalex.org/works/doi:10.1073/pnas.2313377121` (six authors, Horta Ribeiro and West among them; abstract; not retracted).

## Changed (2 files, both now `status: draft`, `reviewer_agent:` empty, `last_checked: 2026-12-27`, one `o3_p8` record each)

### library/frontier-2020s/hosseinmardi-2021-radical-content-youtube.md

All changes are in Replication and critique.

- Impact L105 (lead line of the two audits). The "no source note for either, so neither may be cited by a card" clause is gone. The line now says both have notes since today, links both, and names the two texts and sections read today.
- Impact L106 (comment study). Linked as [[horta-ribeiro-2020-youtube-radicalization]]; the name is Horta Ribeiro. Kept: 349 channels, more than 72 million comments, movement from milder to more extreme channels, over 2 million recommendations from May to July 2019. Added from the note:
  - Method, Migration: the rates count only users who commented again in the later year.
  - Key findings, "Movement also runs the other way" and the note's map section: reverse flow at a higher rate from a much smaller base (no figures here; the note holds them).
  - Method, Recommendations, and Sec. 3 of the paper: crawl without login, so no personalization.
  - Key findings, channel and video recommendations (Sec. 7): in 5-step walks about 4% from Alt-lite and about 1.5% from IDW channels by channel recommendations; about 0.05% from Alt-lite videos by video recommendations.
  - Thesis and Sec. 8: the authors say this part does not support strong claims about the algorithm.
  - The old "only through recommended channels, not recommended videos" now reads "through recommended channels and hardly at all through recommended videos", which is what the 0.05% says.
- Impact L107 (bot audit). Linked as [[haroon-2023-youtube-audit]]. "At most 2.5% of recommendations", "over 36.1%" and "their share grew further along the trail" are gone. Now, from the note's Key findings and the full text:
  - accounts not signed in, always taking the up-next video (Method);
  - 1.2% of up-next recommendations at depth 1, 2.5% at depth 10 as the peak, lower after that but above the depth 1 level, with the authors' labeling-gap reason (Fig. 6A, Results, footnote);
  - 36.1% of accounts on average, 32% for left and for center accounts, 40% for very right ones (Fig. 6B);
  - most by count for very right accounts, 22,146 (Results);
  - the lists include Socialist and ReligiousConservative channels (Results; the note's caution 2).
  - "More so further along the trail for right-leaning accounts" stays, with the note's figure beside it: 37% more very right videos by depth 20 for very right accounts. "Did not grow meaningfully more extreme" stays as it was.
- Impact L108 (What this means). Stays. One sentence added, the impact file's "may add": the Haroon paper's Discussion cites the 2021 report behind [[chen-2023-youtube-subscriptions]] as consistent with its finding that problem-channel recommendations go most to far-right accounts. Written from the Discussion text, which ties the citation to that one finding, not to the paper as a whole.
- Impact L110 (2024 companion). "No note exists for it yet" stays and now carries its check: grep of `library/` for the DOI finds it named in three notes (this one and the two new ones) and held in none. Added: two of its six authors, Horta Ribeiro and West, wrote the 2020 comment study (author list read at OpenAlex today).
- New Independence bullet (impact, last bullet for this file). It says: group `penn-css-nielsen-panel` with the Parler note and allen-2020; the 2020 comment study counts as one unit with this note through its first author's link to the Parler note; no shared author or data; while the link stands the 2020 study is not a source independent of this panel; the Haroon audit is a unit of its own. Unit recomputed today with `independence_units` from `tools/validate.py` (script in my scratchpad folder): unit `k:allen-watts-misinformation`, five notes (allen-2020, allen-2024, horta-ribeiro-2020, horta-ribeiro-2023, hosseinmardi-2021).
- Records at L84 and L85 and earlier: left as history. "Cards that depend on it": left for the orchestrator.

### library/frontier-2020s/horta-ribeiro-2023-parler-deplatforming.md

- Impact L58 (Independence). Two sentences added after the existing ones: the first author also wrote [[horta-ribeiro-2020-youtube-radicalization]], which links here under the author rule of 2026-12-27 and counts in the same unit; that paper studies YouTube commenters, on other data and with another team, West apart. Author fields of the two notes compared today.
- No frontmatter field changed apart from status, reviewer, date and the record.
- Absence line in the same section, "none has a source note yet" (Mekacher 2023, Horta Ribeiro 2025, Buntain 2025): tried by grep of `library/` for the three DOIs and the three first authors. Each DOI appears only in this note. The line holds.
- "Cards that depend on it" names topics, not files: left for the orchestrator.

## Unchanged

None. Both files in the task message changed.

## Declined

None. No bullet was wrong against the notes or the texts.

Two things I did not do, so the second key knows they were choices:

- The extremity figures (0.75 to 0.79, 0.77 to 0.79) are not repeated in the hosseinmardi note. The impact file does not ask for them there, the sentence "did not grow meaningfully more extreme" is right, and the linked note holds the detail.
- The figure "37% more very right videos by depth 20" follows the note and the paper's Discussion. The full text also prints 1.7x at depth 1 and 1.3x at depth 20 beside it (recorded in the haroon note's `skeptic_o3`). I did not use those two.

## Changelog rows owed

None. No claim file is mine and no grade moved.

## Checks

- `python3 tools/wording_check.py --offline --cross --paths <both files>`: 0 prose hits, 0 long quotes.
- Own check of the added text against the texts opened today (7-word runs against the Haroon full text, the arXiv text and the three OpenAlex abstracts): 0 shared runs.
- `python3 tools/validate.py | grep -E "^ERR|error\(s\)"`: 0 errors on both runs (184 warnings on the first, 330 on the last, as other agents' files went to draft). No file of another agent is failing. Warnings that name my two files are all of one kind: a verified file links a note whose status is now `draft`. They clear when the skeptic signs.

## Twins seen in other owners' files (not edited)

All were still unlinked when I finished (0 links to either new note in each file). Every one is already in the impact file; lines are today's.

- `ledger/claims/algorithms-drive-polarization.md:129`: "None has a note of its own" is false for two of the three; only the 2024 bot study has no note.
- `ledger/claims/algorithms-drive-polarization.md:131`: "Ribeiro and colleagues 2020" without a link; the walk figures (about 4% and 1.5% by channel, about 0.05% by video recommendations, no login) and the base (users who commented again) are missing.
- `ledger/claims/algorithms-drive-polarization.md:132`: "at most 2.5% of recommendations, but over 36.1% ... their share grew as viewing went on". It is 1.2% of up-next recommendations at depth 1, a peak of 2.5% at depth 10 and lower after; 36.1% is the average, 32% to 40% by group.
- `ledger/claims/identity-first-sorting-by-feeds.md:68`: says the two audits have no notes; same 2.5% and 36.1% wording.
- `map/7-media-digital-crowds/attention-ranking/engagement-ranking.md:108`: "three more studies that have no notes of their own"; two now have notes. Same 2.5% and 36.1% wording.
- `frontier/frontier-feeds-and-polarization.md:220`: "Neither has a source note" is false; same 2.5% and 36.1% wording.
- `frontier/frontier-movements-and-mobilization.md:192`: "Neither has a source note" is false; same wording.
- `frontier/review.md:674`: "neither with a note of its own" is false; same wording.
- `PROGRESS.md:66`: lists "Haroon 2023 and Ribeiro 2020" as the two YouTube audits still to be written; both notes exist, and the second is filed under Horta Ribeiro.

## Leads for the orchestrator (outside this topic, nothing edited)

- `library/frontier-2020s/horta-ribeiro-2023-parler-deplatforming.md`, Replication and critique: the "Within the library" bullet names mccabe-2024 only. The library also holds `thomas-2023-disrupting-hate-deplatforming` (Facebook, removal of hate organizations; it links back to the Parler note) and `mitts-2022-anti-vaccine-removal`. No line in the Parler note is false because of this. It is a missing cross-link, not in today's impact file, so I left it.
- "Cards that depend on it" in both of my files: the hosseinmardi list is by file and will gain nothing new from today's work until the siblings link the two audits; the Parler section still names topics, not files.
- Europe PMC `fullTextXML` returned HTTP 500 on the first call and HTTP 200 on the second, a few seconds apart. One retry is enough.
