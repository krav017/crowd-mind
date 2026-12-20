# Phase 8, step 2: analyst sweep fixes, handoffs

Written by the analyst, 2026-12-20. Record key in the changed files: `analyst_fix_p8`. A work file, not a repo note.

## Files changed (all now `status: draft`, `reviewer_agent` empty)

- `cases/digital/ira-troll-farm-2016.md`
- `cases/digital/tiktok-tics-2021.md`
- `cases/markets/silicon-valley-bank-run-2023.md`
- `cases/digital/meta-election-studies-2020.md`
- `applications/sales/crowd-patterns-in-sales.md`

## Not changed, with the reason

- `cases/digital/facebook-emotional-contagion-2014.md`, line 50, locator `para 11` for d = 0.02. The Kramer full text could not be opened through an official API today, so the locator stays and the file keeps its status. Tried: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4066473/fullTextXML`, nine calls over about 15 minutes, each 503 or 500 (the same endpoint returned 200 for PMC6955293 and PMC8237683 in the same period; the Europe PMC search record for PMC4066473 reads `isOpenAccess: N`). `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4066473&retmode=xml` returned 200 with front matter only and a comment that the publisher does not allow the full text in XML. No other route was tried. The paragraph question (para 10 or para 11) is still open.
- `cases/movements/tea-party-2009.md`, lines 70 and 86. The locators already read p. 22 (coverage cut of about one article per newspaper, 20% to 25% of the mean) and p. 26 (2.7 to 5.5 million votes), as TW3 reports. No edit. The manuscript was not re-opened by the analyst.

## For the skeptic (recheck of the five files)

- IRA case, rival 2. Every Dutta sentence carries a page label from the arXiv v2 text, which the analyst read from the first page to the Conclusions. The baseline is called "8,023 users", not "uncontacted": the paper asserts no contact (p. 90:9) and describes no check. The baseline sentence reads: all four groups differ on every measure over 2009 to 2016, and over 2014 to 2016 on every measure except one group's Trump-tag sentiment (p. 90:17). This agrees with the ledger paragraph in `ledger/claims/troll-farms-shift-opinion.md` as proposed in `work/dutta-twins.md`; the case does not print the follower split or the 15,929 figure.
- IRA case, searched lists. The note was added to eight absence claims as `pp. 90:1 to 90:22, full text read`. The references were not read. Lists scoped to "the passages read" of the two official reports were left alone.
- TikTok case, rival "Selection, not influence". The triage wording was not pasted. The Hull abstract puts exposure before onset; the Martino abstract gives no order. The new text says so by source and ends in a searched list.
- SVB case. In the review PDF, "roughly 85 percent" is on printed p. 4 only (PDF page 18). "Over 100 billion more" is on pp. 4 and 24. The other W35 item (SEC 8-K not opened; 21 against 24 billion dollars) is still open.
- Meta case, counter-account. The Bosnian figures (7 to 14 July 2019, 353 endline surveys, 0.24 SD on the outgroup-regard index) were read in the Europe PMC full text, sections Research Design and Results. The Cyprus sentence fits its Crossref abstract only.
- Sales table. The `[[loss-aversion]]` label now reads contested, as the ledger does since 2026-12-20. No row text changed.

## For the librarian (no new notes asked for)

- `library/bench/federal-reserve-2023-svb-review.md`, Key findings, line 83: "Together that was roughly 85% of the deposit base (pp. 4, 24)". The figure is on p. 4 only. Suggested: move the locator so that `(pp. 4, 24)` follows the two outflow sentences and `(p. 4)` follows the 85% sentence.
- `library/frontier-2020s/dutta-2021-ira-contact-behavior.md`, "Cards that depend on it": `cases/digital/ira-troll-farm-2016.md` now cites it (rival 2, propaganda, agenda-setting, counter-account, eight searched lists).
- `asimovic-2021-facebook-deactivation-bosnia` and `asimovic-2023-deactivation-replication-cyprus`, "Cards that depend on it": `cases/digital/meta-election-studies-2020.md` now cites both.
- `kramer-2014-facebook-emotional-contagion`: the note gap from TW3 (10% to 90% omission chance; d = 0.02; d = 0.001) stays open, and so does the paragraph number for d = 0.02. Both wait on a readable copy of the full text.
- `madestam-2013-tea-party-protests`: the two note gaps from TW1 and TW3 (p. 22 and p. 26 figures) stay with the librarian.

## For the theorist

- No change asked for. The case's Dutta wording matches `frontier/frontier-generative-ai-and-synthetic-crowds.md` and `frontier/review.md` as proposed in `work/dutta-twins.md`. The Asimovic sentences match `frontier/frontier-feeds-and-polarization.md` (Suspected, leaving the platform).

## For the orchestrator

- `applications/sales/crowd-patterns-in-sales.md` and `applications/trading/crowd-patterns-in-markets.md` are verified and cite cases that are now draft (`ira-troll-farm-2016`, `silicon-valley-bank-run-2023`). `applications/marketing/crowd-patterns-in-marketing.md` cites `meta-election-studies-2020`. The validator warns; this clears when the skeptic re-signs the cases.
- Validator after the fixes: 0 errors.
