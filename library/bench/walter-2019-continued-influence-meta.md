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
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-19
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
---
## Thesis
A correction does not fully remove the effect of misinformation. The leftover effect is small on average and grows or shrinks with known features of the message, the source and the timing.

## Method
A meta-analysis of how much influence misinformation keeps after a correction. It pools 32 studies with 6,527 participants and tests moderators drawn from mental-model theories. Crossref shows online publication in June 2019 and the print issue, volume 47 issue 2, in March 2020.

What was read: the record and the abstract only, at OpenAlex and Crossref; the repository landing page carries the same abstract. The full text was not opened. The publisher page and the repository manuscript both answered HTTP 403 with a bot challenge on 2026-12-19. So this note cannot say what the corrected groups were compared with, how the studies were chosen, or when beliefs were measured. The abstract states none of these.

## Key findings
- Average continued influence after correction: r = -.05, p = .045.
- Corrections do better when they are coherent, fit the audience's worldview, and come from the original source of the false claim.
- Corrections do worse when the misinformation came from a credible source, was repeated several times before the correction, or was corrected after a delay.

## Replication and critique
Not retracted. The authors and method are independent of [[chan-2017-debunking-meta]], and both reach the same direction: corrections help, a residue remains. The sizes differ sharply. Here the residue is tiny and only just significant, which is the strongest counter-evidence to the claim that misinformation is "sticky" in any large sense. The worldview moderator is about reduced effectiveness, not reversal; it does not revive the backfire effect, which later work failed to find ([[wood-2019-elusive-backfire-effect]], [[swire-thompson-2020-backfire-review]]). The abstract does not say how long after a correction beliefs were measured, so this note records nothing on how long a correction lasts (searched: the abstract at OpenAlex, at Crossref and on the repository landing page, 2026-12-19, for minute, immediate, delay, later and follow-up; the one timing statement is the lag between misinformation and correction). An earlier version of this note said most pooled studies measure beliefs minutes after the correction. No opened source says that, and the sentence is withdrawn. Added by the skeptic: durability is the gap. A three-country panel study by Carey, Guess, Loewen, Merkley, Nyhan, Phillips and Reifler (2022, Nature Human Behaviour 6(2), 236-243, doi 10.1038/s41562-021-01278-3, record opened at https://api.openalex.org/works/doi:10.1038/s41562-021-01278-3) calls the effects of fact-checks on COVID-19 misperceptions ephemeral in its title. Only the record was opened, it carries no abstract, and no note exists yet. The pooled p value of .045 is also fragile: a small change in the study set could move it past .05.

## What it changes in the map
It sets the size of the continued influence effect: real, small, and conditional. It gives the debunking card its timing rule: correct early, before repetition.

## Cards that depend on it
Debunking and corrections. Misinformation. Rumour correction in a crisis.
