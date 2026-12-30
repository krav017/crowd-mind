---
id: walter-2019-continued-influence-meta
type: source-note
title: "A Meta-Analytic Examination of the Continued Influence of Misinformation in the Face of Correction: How Powerful Is It, Why Does It Happen, and How to Stop It?"
authors: ["Walter, Nathan", "Tukachinsky, Riva"]
year: 2019
venue: "Communication Research, 47(2), 155-177"
doi_or_url: 10.1177/0093650219854600
verified: true
verified_via: https://api.openalex.org/works/doi:10.1177/0093650219854600
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
librarian_fix_2026_12_19:
  date: 2026-12-19
  agent: librarian
  trigger: "Replication and critique said most pooled studies measure beliefs minutes after the correction. The Method says only the record and abstract were read, and a skeptic who re-opened both abstracts found no statement of when belief was measured."
  opened:
    - "OpenAlex record, https://api.openalex.org/works/doi:10.1177/0093650219854600 (HTTP 200): title, authors, abstract, and one open-access location, a manuscript at Chapman University Digital Commons."
    - "Crossref record, https://api.crossref.org/works/10.1177/0093650219854600 (HTTP 200): same abstract; online 22 June 2019; print March 2020, volume 47, issue 2, pages 155-177; no update or retraction relation."
    - "Repository landing page, https://digitalcommons.chapman.edu/comm_articles/61 (HTTP 200): same abstract, and a statement that the file is an accepted manuscript."
    - "Semantic Scholar record for the DOI (HTTP 200): points to the same repository file. Europe PMC: no record. CORE title search: no record of this paper in the first five results."
  not_opened:
    - "The repository manuscript PDF, both of its URLs: HTTP 403 with a bot-challenge page. Not attempted further."
    - "The publisher page at journals.sagepub.com: HTTP 403 with a bot-challenge page."
    - "A web-archive copy of the manuscript exists, but the request for it was refused by this session's permission system, so it was not read."
  found: "No source that could be opened says when the pooled studies measured belief. The abstract's only timing statement is about the lag between misinformation and correction."
  changes:
    - "Replication and critique: the sentence on beliefs measured minutes after the correction is cut. In its place the note says the abstract gives no outcome timing, with a searched list."
    - "Method and Thesis: a second statement had the same fault. The note said the meta-analysis compares corrected groups with groups never exposed to the misinformation. The abstract does not say what the comparison group was. That claim is cut from Method, and the Thesis now keeps to the abstract's wording of the result."
    - "Method: now says which pages were opened and which were refused."
  also_checked: "Every other statement in Key findings against the abstract: 32 studies, N = 6,527, r = -.05, p = .045, the three features that help and the three that hurt. All match. The Carey record was re-opened at OpenAlex: title, seven authors, volume 6, issue 2, pages 236-243, no abstract. The library still has no note for it."
  follow_up_for_others: "The debunking card (Evidence, second pool) repeats the never-exposed comparison and cites this note for it. That clause now has no support here."
review_2026_12_19f:
  date: 2026-12-19
  auditor: skeptic
  verdict: fail
  result: "Two body statements were not on any opened page. Both are narrowed in place from opened pages. The note is NOT signed: status stays draft and reviewer_agent stays empty until the librarian confirms the two new passages against the pages named below (second key)."
  opened:
    - "OpenAlex record, https://api.openalex.org/works/doi:10.1177/0093650219854600 (HTTP 200): title, two authors, Communication Research 47(2), 155-177, publication date 2019-06-22, type article, is_retracted false, open_access is_oa true with oa_status green; the one open location is the Chapman repository copy; abstract."
    - "Crossref record, https://api.crossref.org/works/10.1177/0093650219854600 (HTTP 200): same journal, volume, issue and pages; online 2019-06-22; print 2020-03; journal-article; no update or relation field; the same abstract; a reference list of 56 entries, 48 with a DOI."
    - "Repository landing page, https://digitalcommons.chapman.edu/comm_articles/61 (HTTP 200): the same abstract, both authors with affiliations, publication date 6-22-2019, and a comment that the file is an accepted manuscript."
    - "Crossref record of the Chan paper, https://api.crossref.org/works/10.1177/0956797617714579 (HTTP 200): four authors, Psychological Science 28(11), 1531-1546; a reference list of 48 entries, 35 with a DOI."
    - "OpenAlex record of the Carey paper, https://api.openalex.org/works/doi:10.1038/s41562-021-01278-3 (HTTP 200): title, seven authors, volume 6, issue 2, pages 236-243, 2022, no abstract."
  not_opened:
    - "The publisher page at journals.sagepub.com: HTTP 403, not pursued. The repository manuscript PDF: HTTP 403 earlier today, not requested again. No web-archive copy was requested."
    - "Semantic Scholar, Europe PMC and CORE, which the librarian's block lists, were not re-opened in this check. No body statement rests on them."
  failed:
    - "Method: 'tests moderators drawn from mental-model theories'. The abstract does not use the word moderator and does not say the tested features were derived from those theories. It says the paper examines theoretical explanations and that the findings are consistent with predictions from mental-model theories. Reworded to that."
    - "Replication and critique: 'The authors and method are independent of chan-2017-debunking-meta'. The author half holds: the two Crossref author lists share no name. The method half is not on any opened page: the list of pooled studies was not read, so shared primary studies cannot be ruled out. Against it, the Crossref reference list of this paper contains the DOI of the Chan paper (10.1177/0956797617714579), and six DOIs are in both reference lists: 10.1037/0278-7393.20.6.1420 (the Johnson and Seifert paper), 10.1177/1529100612451018, 10.3758/mc.38.8.1087, 10.3758/s13421-013-0358-x, 10.3758/s13423-011-0065-1 and 10.1016/s0065-2601(06)39003-x. Shared references are not shared pooled studies; the note now says only that the overlap of the pools is not known."
  checked_and_held:
    - "Frontmatter: title, authors, year, venue, DOI, evidence_type match OpenAlex and Crossref. access open matches OpenAlex (green open access through the repository copy; the publisher version is not open, and the repository file answered HTTP 403 to this session)."
    - "Thesis and Key findings against the abstract: 32 studies, N = 6,527, r = -.05, p = .045, three features that help, three that hurt. All match."
    - "Method: Crossref dates (online June 2019, print March 2020, volume 47 issue 2) match. The list of what was and was not opened matches what this check met."
    - "Replication and critique: not retracted (OpenAlex is_retracted false; Crossref has no update field). The worldview sentence matches the abstract, which speaks of more or less success, not reversal. The absence statement on outcome timing holds: the abstract was searched again at all three places for minute, immediate, delay, later and follow-up; the only timing statement is the lag before the correction. The Carey sentence matches the record. wood-2019-elusive-backfire-effect and swire-thompson-2020-backfire-review are verified notes and their theses say what the sentence says."
    - "Copying: no run of 7 words is shared with the abstract (the longest shared runs are 4 words). One quoted word, 'sticky', is a scare quote and is not taken from the abstract."
  not_fixed_reported:
    - "Cards that depend on it lists Misinformation and Rumour correction in a crisis. Only the debunking card cites this note, and no card of the second name exists. The same line stands in johnson-1994-continued-influence. Left for the librarian."
  for_the_librarian: "Second key needed on two passages: (1) the reworded Method sentence against the abstract; (2) the new Replication and critique sentences against the two Crossref author lists and the two Crossref reference lists (the Chan DOI in this paper's list; the six shared DOIs)."
librarian_second_key_2026_12_19:
  date: 2026-12-19
  agent: librarian
  scope: "Second key on the two passages the skeptic narrowed in review_2026_12_19f, and a correction of the Cards line. Status stays draft and reviewer_agent stays empty; the skeptic signs after this block."
  opened:
    - "Crossref record, https://api.crossref.org/works/10.1177/0093650219854600 (HTTP 200, fetched again for this check): two authors; abstract; 56 references, 48 with a DOI, all 48 distinct."
    - "Crossref record of the Chan paper, https://api.crossref.org/works/10.1177/0956797617714579 (HTTP 200): four authors; Psychological Science 28(11), 1531-1546; 48 references, 35 with a DOI, all 35 distinct."
    - "map/ searched for the slugs of this note and of johnson-1994-continued-influence."
  not_opened: "The full text, by any route. No web-archive copy was requested."
  passage_1_method: "Holds. The abstract gives three features that go with a more successful correction and three that go with a less effective one, and says the findings are consistent with predictions from theories of mental models. It does not use the word moderator. The reworded sentence says no more than that."
  passage_2_independence:
    - "No shared author: holds. Walter and Tukachinsky; Chan, Jones, Hall Jamieson and Albarracin. No surname is on both lists."
    - "This paper's reference list includes the Chan paper: holds. One entry carries DOI 10.1177/0956797617714579. The Chan list does not hold this paper, which is later."
    - "Six DOIs in both lists: holds, exactly six, compared in lower case. They are the six the review block names, and one is 10.1037/0278-7393.20.6.1420, the DOI of johnson-1994-continued-influence."
    - "'At least six' is the right wording: 8 entries here and 13 in the Chan list have no DOI and cannot be matched this way. Read by eye, none of those 21 is the same work in both lists."
    - "'Not known whether the pools share primary studies': holds. Neither list of pooled studies was opened. A reference list is not a list of pooled studies."
  changes_to_body:
    - "Cards that depend on it: 'Misinformation' and 'Rumour correction in a crisis' removed. Only the debunking card cites this note, and no card of the second name exists (searched: map/ for the slug and for a card title with rumour or rumor). The line now links [[debunking]]."
    - "Replication and critique: 'The worldview moderator' now reads 'The worldview result', to match the Method fix. The abstract does not use the word moderator. No other word changed."
  also_seen_not_used: "Three of the Chan paper's reference entries at Crossref begin with an asterisk, the usual mark for a pooled study. Only its entries without a DOI carry text there, so the mark cannot be read for the six shared works. This paper's entries carry no such mark at Crossref."
review_2026_12_19g:
  date: 2026-12-19
  auditor: skeptic
  verdict: pass
  result: "Signed. The two passages narrowed in review_2026_12_19f now carry the librarian's second key (librarian_second_key_2026_12_19), and the librarian's two own edits hold."
  opened:
    - "Crossref record, https://api.crossref.org/works/10.1177/0093650219854600 (HTTP 200, fetched again): abstract; 56 references, 48 with a DOI."
    - "Crossref record of the Chan paper, https://api.crossref.org/works/10.1177/0956797617714579 (HTTP 200, fetched again): abstract; 48 references, 35 with a DOI."
    - "The note itself, whole body, re-read from disk after the librarian's edits."
  librarian_edits_checked:
    - "'The worldview result' in Replication and critique: holds. The abstract does not use the word moderator, and it speaks of corrections being more successful when they fit the audience's worldview, not of reversal."
    - "Cards that depend on it now links the debunking card only: holds. map/ searched for this note's slug; debunking is the one file that carries it."
  body_recheck: "No other body line changed since review_2026_12_19f. No run of 7 words is shared with the abstract."
  note_for_readers: "One fact found while checking a sibling note bears on the pool sentence. The Chan paper's open full text (https://pmc.ncbi.nlm.nih.gov/articles/PMC5673564/) shows that its own pool includes the Johnson and Seifert paper. Whether this paper pooled it is still not known, so the sentence that the overlap of the two pools is not known stands as written."
redteam_fix_r2: {date: 2026-12-30, changed: "Cards that depend on it: the sentence that only one card cites this note is cut; source-credibility cites it too"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "the cut sentence was false: source-credibility cites this note; nothing else changed", verdict: pass}
---
## Thesis
A correction does not fully remove the effect of misinformation. The leftover effect is small on average and grows or shrinks with known features of the message, the source and the timing.

## Method
A meta-analysis of how much influence misinformation keeps after a correction. It pools 32 studies with 6,527 participants and reports which features of the correction and of the misinformation go with a stronger or weaker correction. The abstract says these results fit what theories of mental models predict. Crossref shows online publication in June 2019 and the print issue, volume 47 issue 2, in March 2020.

What was read: the record and the abstract only, at OpenAlex and Crossref; the repository landing page carries the same abstract. The full text was not opened. The publisher page and the repository manuscript both answered HTTP 403 with a bot challenge on 2026-12-19. So this note cannot say what the corrected groups were compared with, how the studies were chosen, or when beliefs were measured. The abstract states none of these.

## Key findings
- Average continued influence after correction: r = -.05, p = .045.
- Corrections do better when they are coherent, fit the audience's worldview, and come from the original source of the false claim.
- Corrections do worse when the misinformation came from a credible source, was repeated several times before the correction, or was corrected after a delay.

## Replication and critique
Not retracted. The two papers share no author: this one has Walter and Tukachinsky, and [[chan-2017-debunking-meta]] has Chan, Jones, Jamieson and Albarracín (both author lists at Crossref, 2026-12-19). Whether the two pools share primary studies is not known, because this paper's list of pooled studies was not opened. The two are not blind to each other: this paper's reference list at Crossref includes the Chan paper, and at least six works carry the same DOI in both reference lists, [[johnson-1994-continued-influence]] among them. Both reach the same direction: corrections help, a residue remains. The sizes differ sharply. Here the residue is tiny and only just significant, which is the strongest counter-evidence to the claim that misinformation is "sticky" in any large sense. The worldview result is about reduced effectiveness, not reversal; it does not revive the backfire effect, which later work failed to find ([[wood-2019-elusive-backfire-effect]], [[swire-thompson-2020-backfire-review]]). The abstract does not say how long after a correction beliefs were measured, so this note records nothing on how long a correction lasts (searched: the abstract at OpenAlex, at Crossref and on the repository landing page, 2026-12-19, for minute, immediate, delay, later and follow-up; the one timing statement is the lag between misinformation and correction). An earlier version of this note said most pooled studies measure beliefs minutes after the correction. No opened source says that, and the sentence is withdrawn. Added by the skeptic: durability is the gap. A three-country panel study by Carey, Guess, Loewen, Merkley, Nyhan, Phillips and Reifler (2022, Nature Human Behaviour 6(2), 236-243, doi 10.1038/s41562-021-01278-3, record opened at https://api.openalex.org/works/doi:10.1038/s41562-021-01278-3) calls the effects of fact-checks on COVID-19 misperceptions ephemeral in its title. Only the record was opened, it carries no abstract, and no note exists yet. The pooled p value of .045 is also fragile: a small change in the study set could move it past .05.

## What it changes in the map
It sets the size of the continued influence effect: real, small, and conditional. It gives the debunking card its timing rule: correct early, before repetition.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[debunking]]`, `[[source-credibility]]`; claims: `[[backfire-effect]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; exams: `[[exam-evidence-and-dead-claims]]`; other notes: `[[chan-2017-debunking-meta]]`, `[[johnson-1994-continued-influence]]`.

- [[debunking]] (Debunking and corrections).
