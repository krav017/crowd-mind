---
id: tyson-2024-trust-scientists-policymaking
type: source-note
title: "Public Trust in Scientists and Views on Their Role in Policymaking"
authors: ["Tyson, Alec", "Kennedy, Brian"]
year: 2024
venue: "Pew Research Center"
doi_or_url: https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/
verified: true
verified_via: https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: report
independence_group: pew-atp-trust-in-scientists
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
critscan_fix:
  date: 2026-12-14
  found: "The later wave (Pew, 15 January 2026, October 2025 fieldwork) now has a library note, [[kennedy-2026-confidence-scientists-2025-wave]]; this note said it had none and that its 2025 figures were not read."
  changed: "Replication and critique now links the 2025-wave note and gives its headline figures as recorded there (77% overall, Democrats 90%, Republicans 65%, gap similar since 2021). The stale absence claim is removed. Findings unchanged. Status lowered to draft for skeptic re-check."
  resolved: "2026-12-14, skeptic, verdict minor. The 2026 overview and confidence chapter re-opened at pewresearch.org: 5,111 adults, 20 to 26 October 2025; overview says party differences are far wider than before the pandemic, Republicans less confident, Democrats largely unchanged; chapter gives 77% against 76% a year earlier, Democrats 90%, Republicans 65%, both largely unchanged, gap broadly similar since 2021. All match the note and the verified kennedy-2026 note. Fixed in place: three runs shared with the 2024 page (weighting list, real-world problems item, active-role item) reworded; question wording elsewhere kept."
librarian_fix_r7:
  date: '2026-12-20'
  agent: librarian
  trigger: 'Skeptic r7 recheck, out-of-unit finding: Thesis and What it changes implied a Democratic dip that the page does not report.'
  opened:
  - 'https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ (200, 476,624 bytes): section Differences in confidence by party re-read. It says the Democratic share whose confidence is a fair amount or more (88%) is similar to levels before the pandemic, and that their great-deal share (40%) is significantly below its peak in the first pandemic year (52% in April 2020, 55% in November 2020). The text gives no claim of a Democratic fall and recovery.'
  changed:
  - location: Thesis, last sentence
    old: 'Democrats are back near pre-pandemic levels; Republicans are well below theirs, though up slightly on 2023.'
    new: "Democrats' overall confidence is similar to its level before the pandemic; Republicans are well below theirs, though up slightly on 2023."
    why: '"Back near" implies a dip and a return; the page reports only that the 2024 level is similar to the pre-pandemic one.'
  - location: What it changes in the map, second bullet
    old: "Democrats' overall confidence returned to pre-pandemic levels, though their strong confidence fell back from its 2020 peak."
    new: "Democrats' overall confidence is similar to its level before the pandemic, though their strong confidence is well below its 2020 peak."
    why: '"Returned" implies a dip; "fell back" kept the same trajectory claim for strong confidence beyond what the page states, so it now states the level gap only (40% against 52% and 55%).'
  twin: 'frontier/hypothesis-science-trust-fall-is-partisan.md now says "similar to before the pandemic"; this note agrees.'
  run_check: 'Whole body (frontmatter excluded) against the page text re-fetched 2026-12-20, lowercase letter-and-digit tokens: the two changed sentences share no run of 6 or more words with the page. Runs of 7 or more elsewhere in the body are the survey question wording, section titles and the 2026 report URL, as accepted in earlier reviews.'
  status_note: 'Status lowered from verified to draft and reviewer_agent cleared: the body changed, so a skeptic recheck is needed.'
recheck_r7:
  date: '2026-12-20'
  agent: skeptic
  verdict: pass
  scope: librarian_fix_r7, Thesis last sentence and What it changes in the map second bullet.
  opened:
  - 'https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ (200, 476,624 bytes): Key findings, Trends in trust in scientists, Differences in confidence by party.'
  - 'https://www.pewresearch.org/wp-content/uploads/sites/20/2024/11/PS_2024.11.14_trust-in-science_00-04.png (200): the party chart in Differences in confidence by party.'
  checked:
  - 'Thesis: Democrats at least a fair amount 88%, which the page calls similar to levels before the pandemic (chart: 91% in January 2019); Republicans 66%, well below 82% in January 2019 and 85% in April 2020; up 5 points from 61% in October 2023. Holds.'
  - 'What it changes: Democrats great deal 40%, which the page calls significantly below the first-year peak (52% April 2020, 55% November 2020). "Well below its 2020 peak" holds; no dip-and-return claim remains.'
  - 'Copied-run check, whole body against the page text, lower-case letter-and-digit tokens: the changed sentences share no run of 7 words; the runs found elsewhere are the survey question wording, a section title and the 2026 report URL, as accepted before.'
  - 'Strict YAML loader: no duplicate keys.'
  request_to_librarian: 'Not a defect of this note, which makes no absence claim: the party chart gives great-deal shares by party at seven waves, January 2019 to October 2024 (Republicans 27, 27, 22, 13, 15, 11, 12; Democrats 43, 52, 55, 43, 41, 37, 40, in percent). hypothesis-science-trust-fall-is-partisan failed its recheck for saying the report has no Republican or pre-pandemic strong-trust figure. Adding this series to Key findings would let the theorist fix that file; the note then returns to draft for a skeptic recheck.'
librarian_fix_r7b:
  date: '2026-12-20'
  agent: librarian
  trigger: 'Skeptic final pass, gate 5 round 7: request to add the great-deal series by party from the party chart, so the theorist can fix hypothesis-science-trust-fall-is-partisan.'
  opened:
  - 'https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ (200, 476,624 bytes): sections Differences in confidence by party and Differences by education re-read.'
  - 'https://www.pewresearch.org/wp-content/uploads/sites/20/2024/11/PS_2024.11.14_trust-in-science_00-04.png (200, 371,660 bytes, 1280 x 920): the party chart, viewed as an image and read bar by bar.'
  read_from_chart: 'Great deal, January 2019 / April 2020 / November 2020 / December 2021 / September 2022 / October 2023 / October 2024. Rep/lean Rep: 27, 27, 22, 13, 15, 11, 12. Dem/lean Dem: 43, 52, 55, 43, 41, 37, 40. Also read: Republican net (great deal plus fair amount) 82 in January 2019. The skeptic figures (27 to 12, 43 to 40) all match; the two 2020 waves are April 2020 (27 and 52) and November 2020 (22 and 55).'
  read_from_text: 'Differences by education: among Republicans, strong confidence is at similar levels for holders of a four-year degree and for the rest, 15% and 11%; among Democrats 51% and 34%, a 17-point gap. Strong confidence here is the great-deal answer, October 2024 wave. Democratic great deal 40%, 52% and 55% are also in the party section text.'
  changed:
  - location: Thesis, end
    added: 'Two sentences: strong trust splits the same way as overall trust; Republicans 27% to 12% from January 2019 to October 2024, Democrats 40% against 43%; chart values marked as read from chart.'
  - location: Key findings, new bullet after the Republican bullet
    added: 'The full seven-wave great-deal series for both parties, marked read from chart, with the timing of the Republican drop (after April 2020) and a note that the page reports no significance test for either change since January 2019.'
  - location: Key findings, education bullet
    added: 'Democratic 51% against 34% and Republican 15% against 11% great-deal shares by four-year degree, from the page text.'
  - location: What it changes in the map, second bullet
    old: "The lasting loss is concentrated among Republicans. Democrats' overall confidence is similar to its level before the pandemic, though their strong confidence is well below its 2020 peak."
    new: 'States the Republican loss on both measures (overall 66% against 82%, great deal 12% against 27%, January 2019 values read from chart) and the Democratic great-deal share 3 points under January 2019, still well below the 2020 peak.'
  consistency: 'Thesis and What it changes now say the strong-trust fall is party-shaped, which the series shows: the Republican great-deal share more than halved since January 2019, the Democratic one is 3 points lower. Third bullet of What it changes (US evidence for a party-shaped fall) unchanged and consistent.'
  run_check: 'Body against the page text re-fetched 2026-12-20, lower-case letter-and-digit tokens: the new text shares no run of 7 words with the page. An 8-word run in a first draft of the What it changes bullet was reworded. Runs of 7 or more elsewhere are older: the survey question wording, a section title, the 2026 report URL, and the scale phrase in the 2025-wave sentence of Replication and critique.'
  status_note: 'Status lowered from verified to draft and reviewer_agent cleared: the body changed, so the skeptic rechecks it.'
recheck_r7b:
  date: '2026-12-20'
  agent: skeptic
  verdict: pass
  scope: 'librarian_fix_r7b: Thesis end, the new Key findings bullet (party great-deal series), the education bullet, What it changes second bullet.'
  opened:
  - 'https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ (200, 476,624 bytes): Differences in confidence by party; Differences in confidence by education; every use of "significant".'
  - 'https://www.pewresearch.org/wp-content/uploads/sites/20/2024/11/PS_2024.11.14_trust-in-science_00-04.png (200, 371,660 bytes, 1280 x 920): viewed as an image.'
  checked:
  - 'Chart, great deal, Jan 2019 to Oct 2024: Rep/lean Rep 27, 27, 22, 13, 15, 11, 12; Dem/lean Dem 43, 52, 55, 43, 41, 37, 40. All 14 values match. Republican net 82 (Jan 2019) and 85 (Apr 2020), Democratic net 91 (Jan 2019) also match.'
  - 'Derived statements hold: Republican 12 is 15 points under 27 and less than half of it; flat at 27 in April 2020, then 22 and 13; Democratic 40 is 3 points under 43 and 12 to 15 under 52 and 55.'
  - 'Significance: the only use of "significantly" on the page is the Democratic 40% against the first-year peak. The note says no test is given for either change since January 2019. Holds.'
  - 'Education, page text: Democrats 51% against 34% (17 points), Republicans 15% against 11%, called similar; overall 34% against 22%. Match. The page sentence for Democrats says college degree; the section defines the split as four-year graduates, so the note wording is fair.'
  - 'Thesis and What it changes agree with the series and with each other.'
  - 'Copied-run check, body against the page text, lower-case letter-and-digit tokens, 7 words: four runs, all old and accepted (question wording, a section title, the 2026 report title in its URL, the scale phrase in the 2025-wave sentence). No run in the r7b text.'
  - 'Strict YAML loader: no duplicate keys. Links: all 5 resolve; the one draft target is the frontier file that depends on this note, not a cited source.'
  observation: 'Section labels in brackets are short forms of the page headings: the page adds the words in confidence to both and names ethnicity alongside race. Unambiguous; not changed.'
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "skeptic check (work run 2026-12-14 UTC): report page opened at the address in verified_via (HTTP 200). Every figure matches: 9,593 adults, 21 to 27 October 2024, ATP wave 158, online or live telephone, weights including partisan affiliation; 76% (26% and 51%), 73% in October 2023, 87% and 39% in April 2020; Democrats 88%, 40% strong against 52% and 55%; Republicans 66% from 61%, first uptick, 85% in April 2020, 34% against 14% distrust; race gap closed through White Republicans; 34% against 22% by education; 45% good communicators, 9 points below 2019; Republicans 69% to 52%; 51% against 48%, 60% in 2019 and early 2020, 48% in September 2022. The 15 January 2026 report also opened; its confidence chapter has the October 2025 party figures (90% and 65%), which this note leaves out; flagged to the librarian. Shared phrases are the question wording and titles only. Independence group right; kennedy-2023 should carry the same value (librarian)."
librarian_wording_p8: {date: 2026-12-20, runs: 7, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. All percentages and dates in the reworded lines (88%, 40%, 52%, 55%, 15%, 11%, 76%, 77%, 60%, 48%) unchanged; three of the changes sit in stored review records.", verdict: pass}
---
## Thesis
Confidence in scientists in the United States stopped falling in 2024 and edged up. It stays below its April 2020 level. The gap between the parties remains wide. Democrats' overall confidence is similar to its level before the pandemic; Republicans are well below theirs, though up slightly on 2023. Strong trust splits the same way. The Republican share with a great deal of confidence fell from 27% in January 2019 to 12% in October 2024, while the Democratic share stood at 40% against 43% in January 2019 (the January 2019 values and the Republican series are read from chart).

## Method
- Report page opened on 2026-12-13. It returned HTTP 200 at the address above, dated 14 November 2024, by Alec Tyson and Brian Kennedy. The brief named only Pew Research Center; the page names the two authors, so they are listed here.
- Sample: 9,593 US adults surveyed from 21 to 27 October 2024 on Pew's American Trends Panel (wave 158). The panel is recruited by random sampling of home addresses.
- Interviews were online or by live telephone. Weights align the sample with the adult population on partisan affiliation, education, gender, race, ethnicity and other factors (page, "How we did this").
- Trend figures compare against earlier waves of the same panel.

## Key findings
As read on the report page (section names in brackets):
- 76% had confidence, a fair amount or a great deal of it, that scientists act for the public's best interests: 26% a great deal, 51% a fair amount. That is up from 73% in October 2023. In April 2020 the figure was 87%, with 39% a great deal [Key findings; Trends in trust in scientists].
- Democrats and Democratic leaners: 88% at least a fair amount, similar to before the pandemic. Their share with a great deal of confidence was 40%, against 52% in April 2020 and 55% in November 2020 [Differences in confidence by party].
- Republicans and Republican leaners: 66% at least a fair amount, up 5 points from 61% in October 2023. The page calls this the first rise among Republicans since the pandemic began. In April 2020 the figure was 85%. Now 34% express little or no confidence, against 14% in April 2020 [same section].
- Strong trust by party across seven waves, from the party chart in the same section (image PS_2024.11.14_trust-in-science_00-04.png). Share with a great deal of confidence, in the order January 2019, April 2020, November 2020, December 2021, September 2022, October 2023 and October 2024: Republicans and leaners 27, 27, 22, 13, 15, 11 and 12 percent (all read from chart); Democrats and leaners 43, 52, 55, 43, 41, 37 and 40 percent (read from chart; the page text also states 52, 55 and 40). The Republican share in October 2024 was 15 points under January 2019, less than half its level then. It held at 27% in April 2020 and dropped after that: 22% in November 2020, 13% by December 2021. The Democratic share was 3 points under January 2019 and 12 to 15 points under its 2020 peak. The page gives a significance statement only for the Democratic gap to the 2020 peak, not for either party's change since January 2019 [Differences in confidence by party, chart].
- White and Black adults no longer differ in confidence. The page says the gap closed mainly because trust fell among White Republicans, not because it rose among Black adults [Differences by race and ethnicity].
- Strong confidence was 34% among four-year college graduates and 22% among others. The page says Democrats drive most of that gap: 51% of Democrats with a four-year degree had a great deal of confidence, against 34% of Democrats without one. Among Republicans, the great-deal share was 15% for those with a four-year degree and 11% for those without, which the page calls similar. All six figures are in the page text and refer to the October 2024 wave only [Differences by education].
- 45% described research scientists as good communicators, 9 points lower than in 2019. Among Republicans, the share who think scientists focus on solving problems in the real world fell from 69% in 2019 to 52% [Public perceptions; Views of scientists' traits by party].
- 51% backed an active part for scientists in public debates over science policy; 48% said they should stick to establishing facts and stay out. In 2019 and early 2020 the active-role figure was 60%, and in September 2022 it was 48% [section on scientists' judgment and their policymaking role].

## Replication and critique
- A research-centre report, not peer reviewed. No retraction or correction notice on the page.
- Same panel, same question and the same two authors as [[kennedy-2023-trust-scientists-decline]]. The two are one series, not independent sources; both should carry independence group `pew-atp-trust-in-scientists`.
- The item asks only about scientists, not about science as an enterprise. [[ireland-2026-science-versus-scientists-trust]] shows across 95 countries that the two items can move in opposite directions.
- Mode: the panel mixes online and telephone answers. The page gives no mode breakdown for the trend.
- A later wave exists. Pew's report of 15 January 2026, by Brian Kennedy and Emma Kikuchi, surveyed 5,111 adults from 20 to 26 October 2025. Its overview says the party gap in trust in scientists is far wider than before the pandemic, with Republicans less confident and Democrats largely unchanged. Opened 2026-12-13 at https://www.pewresearch.org/science/2026/01/15/do-americans-think-the-country-is-losing-or-gaining-ground-in-science/. Its figures are recorded in [[kennedy-2026-confidence-scientists-2025-wave]]: 77% had a fair amount of confidence or more, against 76% here; Democrats 90% and Republicans 65%, both largely unchanged from this wave, with a party gap the report calls broadly similar in every survey since 2021. The 2024 uptick therefore held but did not grow. The 1-point Republican difference (66% here, 65% in 2025) is within sampling error, as that note says.

## What it changes in the map
- The US fall in trust in scientists did not keep deepening after 2023. It flattened and edged up in 2024 but stayed below April 2020.
- The lasting loss is concentrated among Republicans, on both measures. Their overall confidence (great deal plus fair amount) is 66% against 82% in January 2019, and their great-deal share is 12% against 27% (both January 2019 values read from chart). Democrats' overall confidence is similar to its level before the pandemic. Their great-deal share is 3 points under January 2019 (40% against 43%, the latter read from chart), though well below its 2020 peak.
- This is US evidence for a party-shaped fall. It cannot show whether the same holds in other countries.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): claims: `[[trust-migration-from-institutions-to-in-groups]]`; frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[hypothesis-science-trust-fall-is-partisan]]`, `[[review]]`; other notes: `[[ireland-2026-science-versus-scientists-trust]]`, `[[kennedy-2023-trust-scientists-decline]]`, `[[kennedy-2026-confidence-scientists-2025-wave]]`.

Institutional trust; source credibility; ingroup and outgroup. Frontier files: [[frontier-pandemic-collective-behaviour]] and [[hypothesis-science-trust-fall-is-partisan]].
