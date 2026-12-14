---
id: trust-migration-from-institutions-to-in-groups
type: claim
claim: "Trust is migrating from institutions to in-groups and peers"
grade: hypothesis
supporting: [brady-2022-declining-confidence-institutions, gallup-2026-confidence-institutions, pew-2025-public-trust-government, kennedy-2023-trust-scientists-decline]
opposing: [valgardsson-2025-crisis-political-trust, cologna-2025-trust-scientists-68-countries]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-14
review:
  note: "Text changed by the skeptic on 2026-12-14 to match the corrected cologna-2025 note. Returned to draft for a non-skeptic countersign."
  skeptic_fix:
  - date: 2026-12-14
    checked: "Yang and Ma abstract re-opened at OpenAlex (W7125588728, preprint, 2026-01-24, not retracted): scalar invariance not established, ranks change for 62 of 68, populism and SDO links near zero or non-robust, attitudes toward science still related. The cologna-2025 note records the original article's own configural-only statement. Independence: brady-2022, gallup-2026 and pew-2025 share us-confidence-surveys; kennedy-2023 is pew-atp-trust-in-scientists; valgardsson-2025 and cologna-2025 carry no group and have distinct teams."
    grade: "hypothesis kept. The claim uses cologna-2025 only for the majority-trust level, which the reanalysis leaves alone; the migration half still has no source."
  - date: 2026-12-14
    checked: "kennedy-2023 note (later-waves bullet and its critscan resolved line), tyson-2024 note (Key findings: 76% in October 2024, up from 73%) and kennedy-2026 note (Key findings: 77% in October 2025, close to the December 2021 level). All three are verified: true and signed, and all sit in pew-atp-trust-in-scientists, one panel series."
    changed: "Decline paragraph: 'a fall in trust in scientists after 2020, to 73%' now adds that the fall levelled off, with 76% in 2024 and 77% in 2025, linking the two later-wave notes. They are context from the same panel, not new independent support, so the supporting list is unchanged."
    grade: "hypothesis kept. The levelling-off weakens the decline half for science a little further; the migration half still has no source."
    status: "Lowered from verified to draft, reviewer_agent cleared, for a librarian countersign (two-key rule)."
  countersign_2:
    date: 2026-12-14
    agent: librarian
    verdict: signed; status verified
    opened:
      - "https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ (HTTP 200): Key findings give 76%, up slightly from 73% in October 2023, a halt to the pandemic decline."
      - "https://www.pewresearch.org/science/2026/01/15/americans-confidence-in-scientists/ (HTTP 200): Key takeaways give 77% (28% and 49%), 76% the year before, similar to December 2021."
      - "tyson-2024, kennedy-2026 and kennedy-2023 notes re-read: all verified: true, status verified, group pew-atp-trust-in-scientists."
    confirmed:
      - "The added clause matches both notes and both pages: 73% in 2023, 76% in 2024, 77% in 2025 (October fieldwork each year). 'Levelled off' fits the pages' own wording (a halt to the decline; about the same as last year)."
      - "The two new links are treated as same-panel context, not as independent support, and the lists are unchanged. Right, given the shared independence group."
      - "Hypothesis justified; the migration half still has no source and the test is stated. Grade not touched."
  countersign:
    date: 2026-12-14
    agent: librarian
    verdict: signed; status verified
    opened:
      - "Yang and Ma abstract at https://api.openalex.org/works/doi:10.31234/osf.io/xc6t7_v2 (W7125588728, posted 2026-01-24, two authors, is_retracted false): configural and metric invariance supported, scalar not; ranks change for 62 of 68; populism and social dominance links near zero or non-robust; attitudes toward science still strongly related."
      - "Pew page https://www.pewresearch.org/2025/05/08/americans-trust-in-one-another/ re-opened: 46% in 1972 to 34% in 2018 (General Social Survey), as the text says."
      - "All six cited notes re-read: brady-2022, gallup-2026, pew-2025, kennedy-2023, valgardsson-2025, cologna-2025."
    confirmed:
      - "Every figure matches its note: Congress 42% to 9%, newspapers 39% to 17%, military 58% to 61% (Gallup); 73% in 1958 to 17% in September 2025 (Pew); 73% for scientists (Pew 2023); 3,377 surveys in 143 countries to 2019; 71,922 respondents, preregistered. The cologna-2025 limits match its note and the opened abstract."
      - "Lists and groups right: brady-2022, gallup-2026 and pew-2025 share us-confidence-surveys and the text treats them as one family; kennedy-2023 is pew-atp-trust-in-scientists; valgardsson-2025 and cologna-2025 have no group and distinct teams. Hypothesis is justified and carries a proposed test. Grade not touched."
    advisory: "Not blocking. The kennedy-2023 note now records two later waves of the same Pew panel: 76% in 2024 and 77% in 2025, so the post-2020 fall stopped after 2023. The claim's sentence ('a fall ... after 2020, to 73%') stays true, but the skeptic may want to add the levelling-off at the next edit."
  red_team_2026_12_13:
    verdict: minor
    date: 2026-12-13
    fixes:
      - "red-team pass: Gallup and Pew figures re-read on the opened pages; no number changed. The statement that all three United States sources share survey sources was narrowed to the two whose notes show it. A pointer to an unnoted series on trust in other people was added as counter-evidence to the migration half; it is not counted in opposing."
grade_history:
  - {date: 2026-12-13, grade: hypothesis, reason: "seed grade from the build brief"}
  - {date: 2026-12-14, grade: hypothesis, reason: "cologna-2025 limits added after the critique scan (configural-only invariance; Yang and Ma 2026 preprint on ranks and populism links). The majority-trust level used here is undisputed. Grade unchanged."}
---
## Why this grade
The claim has two halves: trust in institutions is falling, and that trust is moving to peers and in-groups. The first half has partial support. The second half has no source at all.

The decline half, United States. [[gallup-2026-confidence-institutions]] shows confidence in Congress at 42% in 1973 and 9% in 2026, and newspapers at 39% and 17%. [[pew-2025-public-trust-government]] shows trust in the federal government at 73% in 1958 and 17% in September 2025. [[brady-2022-declining-confidence-institutions]] reviews the same kind of series; its abstract names no data set. The Pew compilation includes Gallup polls. The three are treated as one evidence family, not three confirmations. [[kennedy-2023-trust-scientists-decline]] adds a fall in trust in scientists after 2020, to 73% in 2023, which then levelled off: later waves of the same Pew panel give 76% in 2024 and 77% in 2025 ([[tyson-2024-trust-scientists-policymaking]], [[kennedy-2026-confidence-scientists-2025-wave]]).

The limits are large.

- Most of the fall in trust in government happened between 1964 and 1980. It is old, and it predates social media.
- It is not universal. The military stood at 58% in 1975 and 61% in 2026.
- [[valgardsson-2025-crisis-political-trust]] pooled 3,377 surveys from 143 countries up to 2019. Trust in representative institutions fell. Trust in implementing institutions was stable or rising.
- [[cologna-2025-trust-scientists-68-countries]], a preregistered survey of 71,922 people, found majority trust in scientists in most countries. It is one cross-section and shows no trend. Only that level is used here, and it is not in dispute. The country comparisons are weaker. The article itself reports only configural invariance across countries. A 2026 reanalysis of the shared data by Yang and Ma, an unreviewed preprint, found that scalar invariance fails, that 62 of the 68 country ranks change once this is handled, and that the links from trust to science-related populism and to social dominance orientation become near zero or fragile. So the study cannot rank countries or tie trust to populism across countries.

The migration half. None of these sources measures trust in friends, family, peers or in-groups. A fall in one place does not show a rise in another. [[brady-2022-declining-confidence-institutions]] offers a rival reading: trust was re-sorted by party, and each side kept the institutions it sees as its own. The Edelman Trust Barometer is the usual source for the peer half. It could not be opened, so it is not cited.

Counter-evidence without a source note. A Pew Research Center page, opened on 2026-12-13 at https://www.pewresearch.org/2025/05/08/americans-trust-in-one-another/, reports from the General Social Survey that the share of United States adults saying most people can be trusted fell from 46% in 1972 to 34% in 2018. That measures trust in people in general, not in friends or in-groups. It points toward the refuting outcome in the test below: both kinds of trust falling together. It has no source note, so it is not listed under opposing.

The claim stays a `hypothesis`. Only its weaker half has evidence, and only for some institutions.

## What would change the grade
Proposed test. Use a panel that asks the same people, over at least three waves and five years, about trust in named institutions and about trust in peers, neighbours and their own political or social group. A sample of 2,000 or more per country in several countries is needed.

- Supports the claim: within the same person, falling institutional trust goes with rising peer or in-group trust.
- Refutes the claim: both kinds of trust fall together, or peer trust is flat while institutional trust falls. General distrust is then the better description.
- An opened and verified peer-trust series, from Edelman or elsewhere, that rises while institutional trust falls would move the grade to `contested`. Two independent panels, one of them preregistered and large, would be needed for `solid`.
