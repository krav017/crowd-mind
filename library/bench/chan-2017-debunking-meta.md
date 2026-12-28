---
id: chan-2017-debunking-meta
type: source-note
title: "Debunking: A Meta-Analysis of the Psychological Efficacy of Messages Countering Misinformation"
authors: ["Chan, Man-pui Sally", "Jones, Christopher R.", "Jamieson, Kathleen Hall", "Albarracín, Dolores"]
year: 2017
venue: "Psychological Science, 28(11), 1531-1546"
doi_or_url: 10.1177/0956797617714579
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/0956797617714579
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-19
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  trigger: "Replication and critique said most pooled studies are laboratory tasks with fictional reports. A skeptic who opened the full text found the word fictional nowhere in it. The Cards line named cards that do not cite this note."
  opened:
    - "Open full text, https://pmc.ncbi.nlm.nih.gov/articles/PMC5673564/ (HTTP 200, the article page). NCBI efetch returns front matter only for this article, with a notice that the publisher does not allow the full text as XML. Read on the page: the abstract; Method up to the end of The selection of studies; Results, Descriptions of reports and studies; Table 1 with its note, parsed row by row; the opening line of References. The whole page text was searched for the terms listed in the body. The other sections, Tables 2 to 6 and the supplement were not read."
    - "Crossref and OpenAlex records for 10.1177/0956797617714579 (both HTTP 200): same abstract; is_retracted false at OpenAlex."
    - "map/ searched for this note's slug."
  found:
    - "Results, Descriptions of reports and studies: 69.2% of samples from laboratory settings, 30.8% from third-party online platforms; mean age 20 years; 52 experimental and 26 control conditions; reports published 1994 to 2015."
    - "Method, The selection of studies: eight research reports, 20 experiments, 52 statistically independent samples, N = 6,878, as of 15 February 2015."
    - "Method, eligibility paragraph: many topics involved real-world matters, with message positions that were new to participants."
    - "Table 1: eleven headed topic groups from the eight reports; 52 data rows; 34 coded L, 16 coded O, 2 with the cell empty on the PMC page."
    - "Fictional, fictitious, hypothetical, invented, made-up, made up, imaginary, field and backfire: no occurrence in the page text."
  changes:
    - "Replication and critique, second and third sentences: rewritten from the full text with locators. The claim that the effects are large because of the kind of study is withdrawn; the paper states no such cause on the pages read."
    - "Replication and critique, comparison with the Walter paper: 'so the size of the persistence effect depends heavily on how it is computed' replaced. No opened page says why the two sizes differ; the note now says the two figures use different metrics and were not converted."
    - "Replication and critique, last sentence: now says the full text was searched for backfire as well."
    - "Method: the pool restated from the full text (eight reports, 20 experiments, 52 independent samples); '52 effect sets' was this note's own label. What was read is now stated."
    - "Cards that depend on it: 'Misinformation' and 'Prebunking, as the comparison case' removed. Only the debunking card cites this note."
  not_changed: "Thesis and Key findings. They match the abstract as before."
  status_change: "verified to draft; reviewer_agent cleared for a skeptic re-check."
review_2026_12_19h:
  date: 2026-12-19
  auditor: skeptic
  verdict: pass
  result: "Signed. Every sentence the librarian changed holds against the open full text. One phrase in Method is narrowed in place (wording only)."
  opened:
    - "Open full text, https://pmc.ncbi.nlm.nih.gov/articles/PMC5673564/. The first request returned a bot-challenge page (HTTP 200, 21,451 bytes); it was not answered. A plain second request a few seconds later returned the article page (HTTP 200, 255,666 bytes). Read: Method to the end of The selection of studies; Results, Descriptions of reports and studies; Table 1, parsed from the page row by row, with its note; the first line of References and the eight asterisked entries. The whole page text was searched with line breaks and soft hyphens removed."
    - "Crossref and OpenAlex records for 10.1177/0956797617714579 (both HTTP 200): abstract; volume 28, issue 11, pages 1531-1546; is_retracted false at OpenAlex; no update field at Crossref."
    - "NCBI efetch for the same article (HTTP 200): front matter only, as the librarian recorded."
  checked_and_held:
    - "Method, The selection of studies: eight research reports, 20 experiments, 52 statistically independent samples, N = 6,878, dated 15 February 2015. All on the page."
    - "Results, Descriptions of reports and studies: reports published 1994 to 2015; 52 experimental and 26 control conditions; 69.2% of samples from laboratory settings and 30.8% from third-party online platforms; mean age 20 years. All on the page."
    - "Table 1: eleven headed topic groups and 52 data rows; 34 rows coded L, 16 coded O, 2 with the cell empty. The eleven headings match the note's topic list: the 2010 health law; two groups on candidates' policy positions; a minibus accident; a plane crash; a warehouse fire, twice, from two reports; a liquor-store robbery and a bank robbery; a theft at a home; a candidate's donor. Eight distinct reports are cited in the headings."
    - "Johnson and Seifert: the reference entry begins with an asterisk, the first line under References says what the asterisk marks, and the paper has seven rows in Table 1 (five and two)."
    - "Real-world matters: the Method paragraph on eligibility criteria says it, and says the message positions were unfamiliar to participants. The note's paraphrase says no more."
    - "Absence searches repeated on the page text: fictional, fictitious, hypothetical, invented, made-up, made up, imaginary, field and backfire each have no occurrence. Fabricated and fake occur once each, neither about the pooled reports."
    - "Key findings and Thesis against the abstract: d 2.41 to 3.08, 1.14 to 1.33, 0.75 to 1.06; the result on self-generated reasons; the two results on detailed messages. Match."
    - "Walter comparison: r = -.05 matches that abstract (Crossref, opened today). The note no longer gives a cause for the difference in size."
    - "Cards line: map/ searched for the slug; debunking is the one card that carries it."
    - "Copying: no run of 7 words in the body is shared with the page text or with the two abstracts."
  fix_in_place:
    - "Method: 'the search closed on 15 February 2015' now reads 'these are the counts as of 15 February 2015'. The page gives the date as the day by which the meta-analysis included these reports. It does not say the search closed then."
  not_fixed_reported:
    - "'A much smaller residue' compares d with r while the note says the two were not converted. The direction is safe (the Walter note calls its residue tiny), so the phrase stands. A converted figure would be new content for the librarian."
    - "The Results text files the Ecker, Lewandowsky and Apai (2011) report under traffic accidents; Table 1 heads it as a plane crash. The note follows the table and says so."
---
## Thesis
Debunking messages shift beliefs a long way back toward the truth, but the misinformation still leaves a measurable trace. How the audience and the correction behave decides how much trace remains.

## Method
A meta-analysis of experiments that first presented misinformation and then a correction. The pool is eight research reports. They hold 20 experiments, and 52 of their samples are statistically independent, with 6,878 participants in total; these are the counts as of 15 February 2015 (Method, The selection of studies). The reports date from 1994 to 2015 and give 52 experimental and 26 control conditions (Results, Descriptions of reports and studies). Three effects were estimated: the impact of the misinformation, the impact of the debunking, and the persistence of the misinformation after debunking.

What was read. Record and abstract via OpenAlex on 2026-12-13. On 2026-12-19, the open full text at https://pmc.ncbi.nlm.nih.gov/articles/PMC5673564/: Method up to the end of The selection of studies, the first part of Results, Table 1 with its note, and the opening of the reference list; the whole page was searched for the terms named below. The other sections, Tables 2 to 6 and the supplement were not read.

## Key findings
- Presenting misinformation: d between 2.41 and 3.08.
- Debunking: d between 1.14 and 1.33.
- Persistence after debunking: d between 0.75 and 1.06.
- When people had produced their own reasons for the false claim, persistence was stronger and debunking weaker.
- A more detailed debunking message went with a larger debunking effect and also with larger persistence.

## Replication and critique
Not retracted. The pool is narrow. Most samples, 69.2%, were collected in laboratory settings and the other 30.8% on third-party online platforms; participants' mean age was 20 years (Results, Descriptions of reports and studies). Table 1 groups the eight reports under eleven topics: accounts of a warehouse fire (two reports), a theft at a home, two robberies, a minibus accident and a plane crash, and political items on the 2010 health law, on candidates' policy positions and on a candidate's donor. [[johnson-1994-continued-influence]] is one of the eight: its reference carries the asterisk the paper uses for pooled reports, and it has seven rows in Table 1. The paper never calls the reports fictional (searched: the full page text for fictional, fictitious, hypothetical, invented, made-up and imaginary, 2026-12-19; no hit). It says many topics involved real-world matters, with message positions that were new to participants (Method, paragraph on eligibility criteria). No sample is described as a field study (searched: field; no hit), so the sizes should not be carried over to field settings; that caution is this note's, not the paper's. An earlier version of this line said the effects are large because the pool is laboratory tasks with fictional reports. The paper gives no such cause on the pages read, and the word fictional is not in it. A second meta-analysis by other authors, [[walter-2019-continued-influence-meta]], also finds incomplete correction but a much smaller residue (r = -.05). The two figures use different metrics, d here and r there, and were not converted for this note. No opened page says why the sizes differ. The moderator results are correlational across studies. The finding on detailed messages cuts both ways and should not be read as "more detail is always better". Added by the skeptic: an OpenAlex search on 2026-12-13 for comments or reanalyses citing this paper found none; that is absence of a found critique, not proof of none. The abstract reports no backfire effect, and the word does not occur in the full page text (searched 2026-12-19); compare [[wood-2019-elusive-backfire-effect]].

## What it changes in the map
It supplies the pooled evidence that corrections work and that they do not fully erase. It also warns against asking an audience to argue for a rumour before correcting it.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[debunking]]`; claims: `[[backfire-effect]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; exams: `[[exam-evidence-and-dead-claims]]`; other notes: `[[johnson-1994-continued-influence]]`, `[[walter-2019-continued-influence-meta]]`.

- [[debunking]] (Debunking and corrections). No other card cites this note (searched: map/ for the slug, 2026-12-19).
