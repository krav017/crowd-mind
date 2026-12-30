# Red-team round 2 fixes, part TAIL: owner's report (theorist, 2026-12-30)

Eight files, one statement each. All are `status: draft` with the reviewer cleared and `redteam_fix_r2` added (extended in `frontier-movements-and-mobilization`).

- `bubbles-are-identifiable-in-advance`, `market-reflexivity`, `positioning-and-crowding`, `griffin-2011-tech-bubble`: on hedge fund buying, two teams but one kind of record, 13F filings in Thomson Financial databases (53 managers; 688 firms). Sources: Brunnermeier and Nagel, section I.B, opened 2026-12-30; Griffin and colleagues, section I, parts B and C, read from the copy auditor M1 saved on 2026-12-28, because the repository link answered 403 on 2026-12-30. The Griffin note's Method now gives the data sources and this access history.
- `synthetic-consensus`, `monsted-2017-twitter-bots`: 39 bots throughout; the number that reached a user followed from who followed back. Source: the PLOS ONE full text, opened 2026-12-30. In the note, "What it changes" called the result causal evidence, which rested on the same wrong statement. It now says a model fit on exposure that was not assigned.
- `gezi-park-2013`: the card's steps cover one event; the studies of spread it cites are named. No timeline or who-moved-first line changed, and no source added.
- `frontier-movements-and-mobilization`: the card cites the 2011 spread study. The dated review record in the frontmatter that says otherwise was true on its date and is left.

Declined: none.

For the skeptic: the two hedge fund notes may need a shared `independence_group`, since they draw on one kind of record. Not changed. The claim is `contested`, so its grade does not depend on it.

New, reported only: files that count `monsted-2017-twitter-bots` as experimental or causal support for reinforcement (the claim `complex-contagion`, the card `simple-versus-complex-contagion`) were not checked against the corrected note.

## Second key

Skeptic, 2026-12-30. Pages opened: Brunnermeier and Nagel, author's copy (section I.B); the PLOS ONE full text of `monsted-2017-twitter-bots`. Griffin and colleagues, section I: read from the copy saved on 2026-12-28.

- `bubbles-are-identifiable-in-advance`: changed sentence **pass**, record written. **The file stays `draft`.** The skeptic is its author, and the validator and `CLAUDE.md` bar the skeptic from `reviewer_agent`. The librarian has to sign it. No correction is needed.
- `market-reflexivity`: pass.
- `positioning-and-crowding`: pass.
- `limits-to-arbitrage` (late item, edited by the orchestrator): minor, fixed in place. The bullet matches both papers. Its label "abstract only here" was wrong for the data sources, which come from section I.
- `griffin-2011-tech-bubble`: minor, fixed in place. The note called the Nasdaq clearing records the only source the earlier study did not use. Section I also lists mutual fund holdings and flows, insider trades, news and lockup data. "Only" is gone.
- `synthetic-consensus`: minor. The changed sentences pass. One seven-word run in an older review record was reworded.
- `monsted-2017-twitter-bots`: pass.
- `gezi-park-2013`: pass. No timeline entry or who-moved-first claim is in the diff, so none was re-checked.
- `frontier-movements-and-mobilization`: pass. The existing `skeptic_redteam_r2` record was extended.

Bounded check on the bot study:

- Card `simple-versus-complex-contagion` (also a late item): two sentences went beyond the note and were corrected in place. The Evidence bullet said the bots controlled how many sources reached a user. The selection rival said all three experiments avoid selection; only the carrier experiment assigned the number of sources. These two corrections are the skeptic's own wording, so they have had one key.
- `complex-contagion` is a ledger claim, not a card. It already says that only the coupon study assigned the number of sources. No change.

On a shared `independence_group` for the two hedge fund notes: left unset. The two samples were built separately from one kind of record, and no grade checked here depends on it.

### Librarian, 2026-12-30

Checked against the held notes; no paper re-opened.

- `bubbles-are-identifiable-in-advance`: pass, signed, now `verified`. The 53 managers are recorded in the `griffin-2011-tech-bubble` note; the `brunnermeier-2004-hedge-funds-bubble` note is an abstract reading and holds no sample size.
- `simple-versus-complex-contagion`: both of the skeptic's rewordings pass against `monsted-2017-twitter-bots` and `lee-2025-complex-contagion-field-experiment`. Second-key record added.
