---
id: goetzmann-2026-bubbles-booms-crashes
type: source-note
title: "Bubbles, Booms and Crashes in the US Stock Market 1792-2024"
authors: ["Goetzmann, William N.", "Manninen, Otto", "Tyler, James"]
year: 2026
venue: "NBER Working Paper 34903"
doi_or_url: 10.3386/w34903
verified: true
verified_via: https://api.openalex.org/works/doi:10.3386/w34903
verified_on: 2026-12-27
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group: 
shares_authors_with: [goetzmann-2015-bubble-investing]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_o3: {date: 2026-12-27, checked: "Every sentence of Thesis, Method and Key findings against the abstract, opened today at api.openalex.org/works/doi:10.3386/w34903, api.crossref.org/works/10.2139/ssrn.6326691, econpapers.repec.org/paper/nbrnberwo/34903.htm and ideas.repec.org/p/nbr/nberwo/34903.html (one text on all four). Record at api.crossref.org/works/10.3386/w34903: report, NBER, issued 2026-02, three authors, relation empty, no update. Full text not opened: nber.org/papers/w34903 and the SSRN page each returned 403 to one plain request and were not retried, so the abstract-only line holds. Later items repeated: OpenAlex cites filter 0 works, is_retracted false, title search at Crossref and OpenAlex gives only the NBER report and the SSRN copy, IDEAS lists the one Nepal credit paper. Author lists: Crossref 10.1016/j.jfineco.2018.09.002 (Greenwood, Shleifer, You) and the held 2022 note share no author; first author shared with goetzmann-2015. Held notes goetzmann-2015, greenwood-2019, greenwood-2022 and fama-2014 read: the lines about them match. Absence lines by grep: Manninen and James Tyler in no other note; three library notes name the paper. primary-study kept: the abstract does not say which findings were repeated. One quote of two words. wording_check --notes and --offline --cross: 0 hits. Fixed in place, wording only: every boom is now the booms; second part and third part no longer imply the structure of the paper; same text on SSRN is now same title, authors and abstract; not all four cards say the paper has no note; 07-failure-modes added to the files that name the study.", verdict: minor}
o3_p8: {date: 2026-12-27, added: [], changed: "Replication and critique: the line on held notes now names the four notes that link this one (library grep today) in place of the count of notes that named it as an outside find; What it changes in the map: the cards line no longer says the cards lack a link or a note. No statement about the paper changed. The Cards that depend on it section is left for the orchestrator's generated list"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read: two changed lines and no statement about the paper. Replication and critique: library grep for the slug today finds exactly the four notes named (greenwood-2019, goetzmann-2015, greenwood-2022, fama-2014), each read and none disputes the paper; grep for the authors and the DOI finds no other note. What it changes in the map: each of the four cards, read as it stands, sets the paper beside the 2019 study. The claim lead agrees with the ruling in work/o3-impact-bubbles.md and with the claim today (contested; the note under opposing, same unit as the 2015 count). Abstract opened again at api.openalex.org/works/doi:10.3386/w34903 and the body read against it: no change needed; Crossref record: report, relation empty; 0 citing works. wording_check --offline --cross: 0 hits. Impact L67 and L73 cured, L72 kept. Not checked and stale now: the Cards that depend on it section (None yet, and the list of files without a link); the cards, the claim, both cases, the manual and four notes link the note today. That section is navigation and is rewritten by work/deps_o3.py; reported to the orchestrator.", verdict: pass}
---
## Thesis
Count the booms in more than two centuries of American share prices, and a boom that ends by handing back its gains turns out to be very rare. A boom is a poor warning of a crash. It is a better warning of a wider spread of outcomes, up as well as down.

## Method
Written from the abstract; the full text was not opened (the NBER page and the SSRN page each returned 403 on 2026-12-27, and EconPapers states that the PDF is limited to subscribers of the series).

What the abstract gives:

- A count of how often booms, crashes and bubbles occurred in American shares, 1792 to 2024.
- Two levels of data: the market as a whole, and portfolios of industries.
- A definition. A bubble is a large boom that is followed by a crash, and the crash must take back what the boom added.
- An extension that takes the industry analysis of [[greenwood-2019-bubbles-for-fama]] forward to 2024.
- A test of that study's findings on older industry data, 1871 to 1938, which the authors credit to the Cowles Commission. They call this an out-of-sample replication.

What the abstract does not give: the size of rise that counts as a boom, the size of fall that counts as a crash, the windows, the number of booms, or any test statistic.

Record. This is a working paper, not peer reviewed. Crossref lists it as a report of the National Bureau of Economic Research, issued February 2026. A copy is recorded on SSRN under DOI 10.2139/ssrn.6326691, with the same title, authors and abstract; the SSRN paper itself was not opened. Pages opened on 2026-12-27: the OpenAlex record with the abstract (see `verified_via`), `https://api.crossref.org/works/10.3386/w34903`, `https://api.crossref.org/works/10.2139/ssrn.6326691` (abstract), `https://econpapers.repec.org/paper/nbrnberwo/34903.htm` (abstract, date, series number) and `https://ideas.repec.org/p/nbr/nberwo/34903.html`. The NBER Crossref record prints the first author without a middle initial; the SSRN record and IDEAS give the initial N.

Type. Filed as `primary-study` because the main object is a new historical count. One part is a replication of a named study by a team with no author in common with it. The note does not take the label `replication`, because the abstract does not say which findings were repeated and the text behind that sentence was not read.

Independence. Same first author as [[goetzmann-2015-bubble-investing]] on the same question, so the two notes are one unit. No author is shared with [[greenwood-2019-bubbles-for-fama]] or [[greenwood-2022-predictable-financial-crises]] (author lists compared on the Crossref record and the two held notes). Manninen and Tyler are authors of no other held note (library grep, 2026-12-27). On data: by the abstract's wording, the extension to 2024 adds years to the window the 2019 paper already covered (1926 to 2014 in the held note), so that part is not a fresh sample. The 1871 to 1938 part is the one the authors present as new data. The abstract does not say whether its years after 1926 overlap the 2019 paper's sample in content.

## Key findings
All from the abstract (OpenAlex, Crossref SSRN record and EconPapers carry the same text).

- Bubbles, as defined above, are "extremely rare" over 1792 to 2024.
- The authors say they repeated the findings of the 2019 industry study on the 1871 to 1938 data. The abstract does not list which findings.
- A boom is not a dependable predictor of a crash.
- A boom does predict higher volatility afterwards. Big rises and big falls both become more likely.
- The abstract does not say whether the last two findings come from the whole-market data, the industry data, or both.
- No count, threshold, probability or effect size was read on an opened page. Not verified.

One tension is left open by the abstract. The 2019 study reported a substantially higher chance of a crash after a sharp industry run-up. This paper says it repeated that study's findings and also that booms do not reliably predict crashes. The two can fit together, for example if crash risk rises but most booms still do not crash, or if the two statements are about different data. The abstract does not say, so this note does not choose.

## Replication and critique
Checked on 2026-12-27.

- Not retracted (OpenAlex record, `is_retracted` false). No correction, comment or update in the Crossref records of either DOI; both `relation` fields are empty.
- No published journal version. A title search at Crossref and at OpenAlex returned only the NBER report and the SSRN copy.
- No replication or critique of this paper was found. OpenAlex lists no citing work. IDEAS lists one citing working paper, on a credit boom in Nepal (Budha, 2026, Nepal Rastra Bank); it was not opened, and its title points to a different question.
- It follows [[goetzmann-2015-bubble-investing]], which counted booms across national stock markets and found a crash only a little more likely after one. This paper keeps that reading for one country over a longer span. It is the same first author, so it is not an independent confirmation.
- It tests [[greenwood-2019-bubbles-for-fama]] on later years and on older data, from outside that paper's team. Read in abstract only, it counts neither as a confirmation of that paper's crash-probability finding nor as a refutation.
- It bears on [[fama-2014-two-pillars]], which held that large price falls had not been shown to be predictable.
- No held note answers or criticises this paper. Four held notes link it and describe it without disputing it: [[greenwood-2019-bubbles-for-fama]], [[goetzmann-2015-bubble-investing]], [[greenwood-2022-predictable-financial-crises]] and [[fama-2014-two-pillars]] (library grep for the slug, the authors and the DOI, 2026-12-27).

## What it changes in the map
Leads for the owners, not grade rulings.

- Claim [[bubbles-are-identifiable-in-advance]]: the paper can now be linked, but it adds no new independent unit. It sits in the unit of the 2015 paper, which the claim already lists as opposing. Its replication sentence cannot be counted for the supporting side until the full text shows which findings were repeated. No regrade follows from this note.
- Cards [[minsky-kindleberger-anatomy]], [[market-reflexivity]], [[collective-euphoria]] and [[crypto-cycles]]: each sets the paper beside the 2019 study. They can link this note and add two things the abstract supplies. First, the definition: a bubble needs both the boom and a crash that takes the gains back. Second, the volatility reading: after a boom the range of outcomes widens in both directions.
- Cases [[dot-com-bubble-2000]] and [[wall-street-crash-1929]], and row t01-r01 of [[crowd-patterns-in-markets]] (prices and credit rising together), carry the same two-part summary and can link the note.
- For forecasting: after a boom a large fall and a further large rise both become more likely, and the boom alone does not say which. This is a statement about probabilities. It is no instruction to buy or sell.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[collective-euphoria]]`, `[[crypto-cycles]]`, `[[market-reflexivity]]`, `[[minsky-kindleberger-anatomy]]`; claims: `[[bubbles-are-identifiable-in-advance]]`; cases: `[[dot-com-bubble-2000]]`, `[[wall-street-crash-1929]]`; mind: `[[07-failure-modes]]`, `[[detect-a-late-stage-mania]]`; applications: `[[crowd-patterns-in-markets]]`; synthesis: `[[unified-model]]`; other notes: `[[fama-2014-two-pillars]]`, `[[goetzmann-2015-bubble-investing]]`, `[[greenwood-2019-bubbles-for-fama]]`, `[[greenwood-2022-predictable-financial-crises]]`.
