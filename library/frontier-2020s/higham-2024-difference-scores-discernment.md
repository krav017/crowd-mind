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
o3_p8: {date: 2026-12-27, added: [sun-2025-prebunking-ipd-network-meta, den-elzen-2026-bad-news-youth], changed: "Replication: the preprint is linked to its note and restated from the full text (post-test base, inoculation arm size, ability and criterion with intervals; the multi-phase base and the reading of the 3 and 4 week rows); the registered Dutch trial that analysed AUC added as a third later work; the no-note line narrowed to the one work still without a note"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD, every changed sentence. Sun: Crossref record (preprint, 26 May 2025, relation empty), OpenAlex abstract, the Research Square main PDF and the supplement docx downloaded and read today: 14 papers, 25 experiments, 19,260 and 15 papers, 30 experiments, 30,530 (Results; Table S3, inoculation arm 729), Table S7 rows, Table S6 formula (treatment by phase), Table S9 phase rows and the inoculation by 4 week row; 29 of 44 papers without data; OpenAlex and Crossref title searches, no journal version. den Elzen: Crossref record (volume 24, December 2026, 70 references, no relation) and the publisher PDF from the Utrecht repository read today: 2,010 people, sections 2.2 to 3.5 (registration statement, AUC in place of the registered difference score, d = 0.18, AUC 0.75 against 0.76, p = .071, d = 0.22, d = -0.12), the Simchon passage of the Discussion. The reference list holds Higham 2019 and Modirrousta-Galian 2023 and not this paper, as the bullet says; the Sun reference list does hold it. Seabrooke 2025 abstract at OpenAlex; grep of library for its DOI: this note and roozenbeek-2022 only. OpenAlex: not retracted. Impact bullets for this file: cured, none over-corrected. Stale no-note, 30,530-base and late-gain wording: none left in the body. wording_check --offline --cross: 0 hits; own 7-word scan against both full texts, the supplement and three abstracts: identifiers and the method's name only.", verdict: pass}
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

Three later works bear on the dispute. The first two come from the OpenAlex citing list. The first still has no note of its own (grep of `library/` for its DOI, 2026-12-27: recorded here and in [[roozenbeek-2022-inoculation-videos]] only); its abstract was read at OpenAlex on 2026-12-27. The second and third have notes of their own, written from the full texts.
- Seabrooke, Modirrousta-Galian and Higham (Psychonomic Bulletin and Review 33, online December 2025, doi 10.3758/s13423-025-02827-x). These are the same three authors, so it is not an outside voice. It is a preregistered rerun of a 2023 study of the Bad News game with Indian headlines. The 150 participants held Indian nationality and came through Prolific. Unlike the 2023 study, it swapped which headlines came before and after the game. Over the whole sample, neither discrimination nor response bias changed. In the condition that kept the 2023 order, discrimination did not change either, but people leaned more toward calling items false.
- Sun and colleagues, [[sun-2025-prebunking-ipd-network-meta]] (Research Square preprint, version 1, posted 26 May 2025, doi 10.21203/rs.3.rs-6660774/v1, not peer reviewed; no journal version found on 2026-12-27). A team with no author on any held note on this question pooled individual participant data from other teams' experiments in a network meta-analysis and scored every answer with signal detection measures. The comparison straight after treatment covers 14 papers, 25 experiments and 19,260 people. Only 729 of them sat in inoculation arms. Against control, inoculation left discrimination ability where it was, 0.002 (95% credible interval -0.127 to 0.144), and made the criterion stricter, 0.104 (0.008 to 0.212). That interval only just clears zero. Media literacy training came close to a gain in ability, 0.078 (-0.002 to 0.161), with a stricter criterion, 0.106 (0.049 to 0.157). Financial incentives were the one arm with a clear gain in ability, 0.199 (0.089 to 0.314). The main comparison agrees with this paper and pulls against [[simchon-2026-inoculation-sdt-meta]]. The 30 experiments and 30,530 people named in the abstract are the base of a separate multi-phase analysis, not of this comparison. The abstract reads that analysis as a gain in ability that shows after three to four weeks. In the supplement the 3 and 4 week rows are shifts over time, set against the immediate post-test, and the control arm shares them. The one clear treatment-by-phase row for inoculation, at 4 weeks, is negative: -0.221 (-0.329 to -0.112) on ability (Tables S6 and S9; this reading is the note's and its reviewer's, not the authors'). So the preprint shows no late benefit of inoculation. Limits: 29 of 44 eligible papers gave no usable data, the pooled papers are not named, and overlap with the experiments in the two held re-analyses is likely and not confirmed.
- den Elzen and colleagues, [[den-elzen-2026-bad-news-youth]] (Computers in Human Behavior Reports 24, 2026). Not from the citing list: its Crossref reference list (70 items, opened 2026-12-27) does not include this paper. It cites [[modirrousta-galian-2023-gamified-inoculation]] and takes its AUC and bias measures from there. A Utrecht team with no author on any held note on this question ran a randomised trial of the Bad News game in Dutch with 2,010 people aged 16 to 25, registered by the paper's own statement (the registry page returned 403 and was not read). So an outside team applied the kind of measure this paper recommends to a fresh sample. Discernment did not improve: adjusted AUC 0.75 after Bad News against 0.76 after Tetris, p = .071. The registered discernment measure was a difference in mean ratings, the score this paper warns about. The authors analysed AUC instead and say the registered measure gives the same conclusion, in a supplement that was not opened. Ratings of manipulative posts fell a little (d = 0.18, 95% CI 0.09 to 0.27). In exploratory analyses true posts were rated lower too (d = 0.22) and response bias was slightly more conservative (d = -0.12). Limits: one game, one play, one language, one age group, two true posts per set, and a test on the day of play only.

## What it changes in the map
Any discernment result built from a difference of mean ratings should be read as provisional until a criterion-free measure confirms it. This applies directly to [[lu-2023-inoculation-meta]], whose discernment estimates are difference scores. When a card says an intervention "improves discernment", it should name the measure.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[inoculation-theory]]`, `[[prebunking]]`; claims: `[[prebunking-durability]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; other notes: `[[den-elzen-2026-bad-news-youth]]`, `[[lu-2023-inoculation-meta]]`, `[[modirrousta-galian-2023-gamified-inoculation]]`, `[[sun-2025-prebunking-ipd-network-meta]]`.
