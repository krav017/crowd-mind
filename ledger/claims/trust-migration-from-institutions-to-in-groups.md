---
id: trust-migration-from-institutions-to-in-groups
type: claim
claim: "Trust is migrating from institutions to in-groups and peers"
grade: hypothesis
supporting: [brady-2022-declining-confidence-institutions, gallup-2026-confidence-institutions, pew-2025-public-trust-government, kennedy-2023-trust-scientists-decline]
opposing: [valgardsson-2025-crisis-political-trust, cologna-2025-trust-scientists-68-countries, ireland-2026-science-versus-scientists-trust]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-30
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
      - "https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ (HTTP 200): Key findings give 76% in October 2024 against 73% a year earlier, so the fall seen in the pandemic had stopped."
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
skeptic_fix:
  - date: 2026-12-14
    trigger: "The verified ireland-2026-science-versus-scientists-trust note records trust in neighbours and in national government across 95 countries, 2018 to 2025. The claim said none of its sources measured trust in peers or in-groups and that the migration half had no source at all."
    changes:
      - "ireland-2026 added to opposing. Migration paragraph: strong trust in people in one's neighbourhood fell 1.7 points (95% CI -3.0 to -0.4) while strong trust in national government rose 3.6 (1.4 to 5.7), 2018 to 2025, average of the 95 same-mode countries; government item asked in 88 of them (printed p. 14; Figure 1 note; Supplementary Table S16, supplement p. 10). Limits stated: repeated cross-sections (printed p. 13), one item, neighbours are not friends or one's own group, unreviewed preprint."
      - "Absence statement narrowed from 'none of these sources' to the eight institutional-trust notes, with a (searched: ...) list, plus a library-wide search for other trust-in-people measures."
      - "'The second half has no source at all' replaced: no supporting source; the nearest measure points the other way."
      - "Limits list: the same data show national-government trust rising outside the United States, a further limit on the decline half."
      - "What would change the grade: a bullet on what a second neighbour or peer series would do."
    grade_effect: "none. One preprint of repeated cross-sections, on one item for a group that is not the in-group the claim names, is the reverse of migration but not a direct test of it. It fits neither the supporting nor the refuting outcome of the proposed test, since the institution rose. hypothesis stands; a second independent series showing peer trust falling would point toward dead for the migration half."
    checked: "ireland-2026 note re-read. Preprint PDF re-opened at https://osf.io/download/yfc2k/ on 2026-12-14: printed p. 6 (item wording 'people in their neighbourhood'), p. 13 (repeated cross-sections), pp. 13 to 14 and Figure 1 note (88 and 94 countries), Supplementary Table S16 (neighbours -1.7 [-3.0, -0.4]; national government 3.6 [1.4, 5.7]). All match. Library searched for neighbour, interpersonal, generalised and social trust, trust in other people, peers, Edelman and 'most people can be trusted'."
    status_change: "verified to draft; reviewer_agent cleared for librarian countersign"
grade_history:
  - {date: 2026-12-13, grade: hypothesis, reason: "seed grade from the build brief"}
  - {date: 2026-12-14, grade: hypothesis, reason: "cologna-2025 limits added after the critique scan (configural-only invariance; Yang and Ma 2026 preprint on ranks and populism links). The majority-trust level used here is undisputed. Grade unchanged."}
countersign_3:
  by: librarian
  date: 2026-12-19
  result: verified
  scope: "Countersign of the top-level skeptic_fix of 2026-12-14: ireland-2026 added to opposing, the rewritten migration paragraphs, the new limit on the decline half, and the new searched lists. The rest of the file was re-read against its notes as well."
  opened:
    - "All 14 notes linked in the file read in library/ (7 in the two lists, 7 more in the body): each is verified true with status verified and reviewer skeptic."
    - "Ireland preprint PDF re-opened at https://osf.io/download/yfc2k/ (48 pages). Printed p. 6: the battery asks about people in the respondent's neighbourhood, the national government, scientists, journalists, and doctors and nurses. Printed p. 13: repeated cross-sections, not people moving between answers. Printed p. 14 and the Figure 1 note: national government up 3.6 (1.4 to 5.7), neighbours down 1.7 (0.4 to 3.0); government and journalists asked in 88 and 94 countries. Supplementary Table S16, supplement p. 10: national government 3.6 [1.4, 5.7], neighbours -1.7 [-3.0, -0.4], 95 countries."
  confirmed:
    - "Lists: every slug in supporting (4) and opposing (3) exists in library/ and is verified true with status verified."
    - "Every sentence that cites ireland-2026 matches the note (Method, trust items and design; Key findings) and the PDF: number, interval, page, the 95 same-mode countries, the 88 asked the government item, repeated cross-sections, unreviewed preprint, shared data family with gallup-2019-wellcome-global-monitor (both notes say so)."
    - "Figures from the other notes re-read and unchanged: Congress 42% and 9%, newspapers 39% and 17%, military 58% and 61% (gallup-2026); 73% in 1958 and 17% in September 2025, most of the fall between 1964 and 1980 (pew-2025); 73%, 76% and 77% (kennedy-2023, tyson-2024, kennedy-2026); 3,377 surveys, 143 countries, to 2019 (valgardsson-2025); 71,922, configural invariance only, 62 of 68 ranks (cologna-2025)."
    - "Absence statements each carry a searched list. Re-run on 2026-12-19: none of the eight institutional-trust notes reports trust in friends, family, peers or in-groups; a library-wide search of note bodies for interpersonal, generalised and social trust, trust in other people, trust between strangers, neighbours, peers and Edelman returns only ireland-2026, petherick-2021, fazio-2023 and stray-2026, plus klein-2024 on general trust, and none of them tracks trust in people over time beside institutional trust; no Edelman note; the Pew page on trust in other people is linked from no library note."
    - "Use of the four side notes is fair: petherick-2021 takes interpersonal trust from the World Values Survey as a country moderator; fazio-2023 and stray-2026 report trust in other people as an outcome; klein-2024 relates general trust to fusion."
    - "Grade: hypothesis fits the rule. The migration half has no direct test, the one nearby measure is a single preprint of repeated cross-sections on neighbours, and the file states a proposed test with supporting and refuting outcomes."
    - "Frontmatter parsed with a loader that rejects duplicate keys: none. The earlier countersign and countersign_2 sit under review; this key is new at both levels."
  advisory:
    - "Not blocking. fazio-2023 studies exposure to a viral campaign in survey data, not an assigned treatment, so 'an outcome of an intervention' is loose for that note."
carryback_p8: {date: 2026-12-27, added: [], thin_lines_changed: 0, note: "no slug added; the valgardsson-2025 bullet now separates the full data set from the pooled democracies and gives the sizes"}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. valgardsson, fazio and brady-2022 notes opened, abstracts of the first two re-opened: 3,377 and 2,799 surveys, 143 countries and 89 democracies, 8.4, 7.3, 12.5 and 5.2 points match. Absence line tried by library grep (interpersonal, social and generalised trust, neighbours): holds. No source shows the migration half, so hypothesis stands. Fixed in place: one line of my own record of 2026-12-14 in this file sat too close to the Pew page and is reworded. wording_check --offline --cross: 0 prose hits.", verdict: minor}
redteam_fix_r2: {date: 2026-12-30, changed: "migration paragraph: the rise in trust in government is tied to the countries where the item was asked"}
librarian_redteam_r2: {date: 2026-12-30, checked: "Sentence against the ireland-2026 note (Key findings): neighbours down 1.7 points in 95 countries, national government up 3.6 points, asked in 88 of them; agrees with line 98 of the file. Grade hypothesis holds", verdict: pass}
---
## Why this grade
The claim has two halves: trust in institutions is falling, and that trust is moving to peers and in-groups. The first half has partial support. The second half has no supporting source, and the nearest measure points the other way.

The decline half, United States. [[gallup-2026-confidence-institutions]] shows confidence in Congress at 42% in 1973 and 9% in 2026, and newspapers at 39% and 17%. [[pew-2025-public-trust-government]] shows trust in the federal government at 73% in 1958 and 17% in September 2025. [[brady-2022-declining-confidence-institutions]] reviews the same kind of series; its abstract names no data set. The Pew compilation includes Gallup polls. The three are treated as one evidence family, not three confirmations. [[kennedy-2023-trust-scientists-decline]] adds a fall in trust in scientists after 2020, to 73% in 2023, which then levelled off: later waves of the same Pew panel give 76% in 2024 and 77% in 2025 ([[tyson-2024-trust-scientists-policymaking]], [[kennedy-2026-confidence-scientists-2025-wave]]).

The limits are large.

- Most of the fall in trust in government happened between 1964 and 1980. It is old, and it predates social media.
- It is not universal. The military stood at 58% in 1975 and 61% in 2026.
- Outside the United States it is not general either. In [[ireland-2026-science-versus-scientists-trust]], strong trust in the national government rose 3.6 points (95% CI 1.4 to 5.7) from 2018 to 2025, averaged over the countries asked (88 of 95; printed p. 14, Figure 1 note; Supplementary Table S16).
- [[valgardsson-2025-crisis-political-trust]] pooled 3,377 surveys from 143 countries up to 2019. Its global trend rests on a part of them: 2,799 surveys in 89 countries that were democracies for most of the period. Trust in representative institutions fell there, by about 8.4 points for parliament and 7.3 for government from 1990 to 2019. Trust in implementing institutions was stable or rising: about 12.5 points up for the police and 5.2 for the civil service.
- [[cologna-2025-trust-scientists-68-countries]], a preregistered survey of 71,922 people, found majority trust in scientists in most countries. It is one cross-section and shows no trend. Only that level is used here, and it is not in dispute. The country comparisons are weaker. The article itself reports only configural invariance across countries. A 2026 reanalysis of the shared data by Yang and Ma, an unreviewed preprint, found that scalar invariance fails, that 62 of the 68 country ranks change once this is handled, and that the links from trust to science-related populism and to social dominance orientation become near zero or fragile. So the study cannot rank countries or tie trust to populism across countries.

The migration half. None of the institutional sources above measures trust in friends, family, peers or in-groups (searched: brady-2022, gallup-2026, pew-2025, kennedy-2023, tyson-2024, kennedy-2026, valgardsson-2025 and cologna-2025 notes, Method and Key findings). A fall in one place does not show a rise in another.

The nearest evidence is [[ireland-2026-science-versus-scientists-trust]], an unreviewed preprint on Wellcome Global Monitor data. Its trust battery asks about people in one's neighbourhood as well as about national government. Across the 95 countries where both waves, 2018 and 2025, used one interview mode, the share with strong trust in neighbours fell 1.7 points (95% CI -3.0 to -0.4), while strong trust in the national government rose 3.6 points across the 88 of them where that item was asked (printed p. 14 and Figure 1 note; Supplementary Table S16, supplement p. 10). That is the reverse of migration: the familiar local group lost trust and the national institution gained. It is listed under opposing. The limits are real. Each wave is a new sample, so these are repeated cross-sections and show no person moving trust from one place to another (printed p. 13). Neighbours are not friends, family or one's own political or social group. It is one item, an average over countries, in one preprint, from the same data family as [[gallup-2019-wellcome-global-monitor]].

Other notes measure trust in people, but none tracks it over time beside institutional trust: [[petherick-2021-pandemic-fatigue-adherence]] uses trust between strangers as a country-level moderator, [[fazio-2023-ice-bucket-prosocial]] relates it to having met a viral campaign, in UK longitudinal data, [[stray-2026-prosocial-ranking-challenge]] reports it as an outcome of an intervention, and [[klein-2024-fusion-outgroup-trust]] relates it to identity fusion (searched: library/ for neighbour, interpersonal trust, generalised or social trust, trust in other people, friends, family, peers, Edelman and 'most people can be trusted', 2026-12-14). [[brady-2022-declining-confidence-institutions]] offers a rival reading: trust was re-sorted by party, and each side kept the institutions it sees as its own. The Edelman Trust Barometer is the usual source for the peer half. It could not be opened, so it is not cited (searched: library/ for 'Edelman', no note).

Counter-evidence without a source note. A Pew Research Center page, opened on 2026-12-13 at https://www.pewresearch.org/2025/05/08/americans-trust-in-one-another/, reports from the General Social Survey that the share of United States adults saying most people can be trusted fell from 46% in 1972 to 34% in 2018. That measures trust in people in general, not in friends or in-groups. It points toward the refuting outcome in the test below: both kinds of trust falling together. It has no source note, so it is not listed under opposing (searched: library/ for the page URL and 'most people can be trusted', 2026-12-14).

The claim stays a `hypothesis`. Only its weaker half has evidence, and only for some institutions. The one measure of a nearby group runs against migration, but it is cross-sectional and indirect, so it does not test the claim as the proposed test would.

## What would change the grade
Proposed test. Use a panel that asks the same people, over at least three waves and five years, about trust in named institutions and about trust in peers, neighbours and their own political or social group. A sample of 2,000 or more per country in several countries is needed.

- Supports the claim: within the same person, falling institutional trust goes with rising peer or in-group trust.
- Refutes the claim: both kinds of trust fall together, or peer trust is flat while institutional trust falls. General distrust is then the better description.
- An opened and verified peer-trust series, from Edelman or elsewhere, that rises while institutional trust falls would move the grade to `contested`.
- A second independent series, ideally a panel, showing trust in neighbours, peers or one's own group falling while institutional trust falls or holds, added to [[ireland-2026-science-versus-scientists-trust]], would support moving the migration half toward `dead`. Two independent panels, one of them preregistered and large, would be needed for `solid`.
