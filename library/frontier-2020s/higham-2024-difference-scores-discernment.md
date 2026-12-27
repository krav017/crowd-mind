---
id: higham-2024-difference-scores-discernment
type: source-note
title: "Mean rating difference scores are poor measures of discernment: The role of response criteria"
authors: ["Higham, Philip A.", "Modirrousta-Galian, Ariana", "Seabrooke, Tina"]
year: 2024
venue: "Current Opinion in Psychology"
doi_or_url: 10.1016/j.copsyc.2023.101785
verified: true
verified_via: https://api.crossref.org/works/10.1016/j.copsyc.2023.101785
verified_on: 2026-12-14
unverified_reason:
access: open
tier: frontier
evidence_type: critique
independence_group: southampton-higham-sdt
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD. Both abstracts and author lists at OpenAlex. 10.3758/s13423-025-02827-x (volume 33, 2025-12-15): same three authors, preregistered, N = 150, counterbalanced headlines, no change overall, a stricter bias in the 2023 order: match. 10.21203/rs.3.rs-6660774/v1 (2025-05-26): 30 experiments, N = 30,530, no gain in discrimination, incentives help, gain after three to four weeks with a stricter criterion: match. Title search shows the preprint and a dataset record, no journal version. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-14
  checks:
    - "Crossref re-opened (verified_via): three authors, volume 56, article 101785, issued April 2024, CC BY on the version of record from 13 December 2023, 50 references, one of them doi 10.2196/49255. OpenAlex W4389955603: year 2023, is_retracted false, cited_by_count 29; abstract read there. Europe PMC: PMID 38171059, year 2024. Year 2024 (issue) is a defensible choice and the note explains it."
    - "Every Key findings bullet checked against the OpenAlex abstract; no number is claimed. OSF node x8z9d re-opened: its title matches the paper and its two folders are a worked example and an example from the literature, as the note says."
    - "Both leads (doi 10.3758/s13423-025-02827-x and 10.21203/rs.3.rs-6660774/v1) appear in the OpenAlex citing list; no citing work is titled as a reply or rebuttal."
    - "evidence_type critique and independence_group southampton-higham-sdt are right; the group is now also set on modirrousta-galian-2023-gamified-inoculation, which shares two authors. No ledger claim graded solid cites either note, so no independence count changes."
    - "Wording: no 7-word run shared with the abstract or the Lu full text."
librarian_twin_r5: {date: 2026-12-27, changed: "the two leads opened as abstracts and summarised: the Bad News rerun is by the same three authors, the network meta-analysis by another team; deps line lists the citing files"}
---
## Thesis
A common way to score whether a misinformation intervention helps people tell true from false content is to subtract the mean rating of false items from the mean rating of true items. The authors argue this score is not a clean measure of discernment. It moves when people change where they set their threshold for saying "true", so it can show a gain that is not a real gain in telling the two apart. They recommend signal detection measures, such as the area under the ROC curve.

## Method
A short theoretical review in a Current Opinion issue. It sorts the outcome measures used to judge misinformation interventions and shows, with the logic of signal detection theory, how a mean-difference score depends on response criteria. No new data and no pooled estimate are reported. Worked examples and a literature example sit in an OSF project (osf.io/x8z9d; file listing opened through the OSF API, contents not read).

Records opened on 2026-12-14. Crossref (verified_via): three authors, journal article, volume 56, article 101785, issue dated April 2024; CC BY licence on the version of record from 13 December 2023. Its 50-item reference list includes Lu and colleagues 2023, doi 10.2196/49255. OpenAlex, https://api.openalex.org/works/doi:10.1016/j.copsyc.2023.101785 (W4389955603, is_retracted false, year given as 2023, the online year; abstract read there). Europe PMC lists PMID 38171059 with year 2024. The full text on ScienceDirect and the Southampton accepted manuscript did not load from this environment, so only the abstract was read.

## Key findings
From the abstract only.
- Measures that score only the target behaviour, such as spotting false items, cannot tell whether an intervention makes people reject true items too.
- Discernment measures are better in principle, but the usual version, a difference in mean ratings, is confounded by how response criteria are set.
- That confound can lead researchers to report improved discernment when the intervention did not improve it.
- The remedy proposed is a signal detection measure such as ROC area.
- No numbers are given in the abstract, so none are recorded.

## Replication and critique
No retraction found (OpenAlex, 2026-12-14). No published reply or rebuttal found among the works OpenAlex lists as citing it (29 by its count; titles read 2026-12-14).

The argument is methodological, and two of the authors also wrote [[modirrousta-galian-2023-gamified-inoculation]], which applied ROC analysis to five game studies and found no discrimination gain. The same lab therefore stands on one side of the dispute. On the other side, [[simchon-2026-inoculation-sdt-meta]] takes the signal detection route the paper recommends and still finds discrimination gains for inoculation games and videos, with no shift in response bias. That result accepts the measurement point but rejects the conclusion that inoculation gains are artefacts. The paper's claim is that difference scores can mislead, not that every reported gain is false.

Two later works from the OpenAlex citing list bear on the dispute. Neither has a note here. Both abstracts were read at OpenAlex on 2026-12-27.
- Seabrooke, Modirrousta-Galian and Higham (Psychonomic Bulletin and Review 33, online December 2025, doi 10.3758/s13423-025-02827-x). These are the same three authors, so it is not an outside voice. It is a preregistered rerun of a 2023 study of the Bad News game with Indian headlines. The 150 participants held Indian nationality and came through Prolific. Unlike the 2023 study, it swapped which headlines came before and after the game. Over the whole sample, neither discrimination nor response bias changed. In the condition that kept the 2023 order, discrimination did not change either, but people leaned more toward calling items false.
- Sun and colleagues (Research Square preprint, posted 26 May 2025, doi 10.21203/rs.3.rs-6660774/v1; no journal version in an OpenAlex title search on 2026-12-27). A different team pooled individual data from 30 experiments and 30,530 people in a network meta-analysis. Inoculation and media literacy training did not raise discrimination; they made people stricter, so that more items were judged false. Financial incentives did raise it. That agrees with this paper and pulls against [[simchon-2026-inoculation-sdt-meta]]. One extended analysis in the same abstract does report better discrimination after 3 to 4 weeks, together with a stricter criterion, so the null is not uniform.

## What it changes in the map
Any discernment result built from a difference of mean ratings should be read as provisional until a criterion-free measure confirms it. This applies directly to [[lu-2023-inoculation-meta]], whose discernment estimates are difference scores. When a card says an intervention "improves discernment", it should name the measure.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): cards [[inoculation-theory]], [[prebunking]]; claims [[prebunking-durability]]; frontier files [[frontier-misinformation-and-correction]], [[review]].
