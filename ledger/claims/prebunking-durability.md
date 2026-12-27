---
id: prebunking-durability
type: claim
claim: Prebunking protects crowds from misinformation durably
grade: contested
supporting: [roozenbeek-2022-inoculation-videos, banas-2010-inoculation-meta, lu-2023-inoculation-meta, simchon-2026-inoculation-sdt-meta, maertens-2025-booster-shots]
opposing: [maertens-2021-long-term-inoculation, capewell-2024-decay-without-posttest, modirrousta-galian-2023-gamified-inoculation, tay-2026-short-format-claims]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
  - {date: 2026-12-14, grade: contested, reason: "re-checked after gate 5 red-team round 3. lu-2023 kept under supporting but restated: its discernment figure is a disputed difference score, a published letter questions five of its six pooled outcomes, and its only timing evidence is three studies at two weeks or more. Grade unchanged."}
  - {date: 2026-12-14, grade: contested, reason: "librarian countersign withheld. Lu timing split now reported in full (-0.43 at one week, timing test not significant, Lu reads the null as durability) and called inconclusive; d -0.36 restated as pooled across delays, -0.37 immediate. Grade unchanged: fading still rests on banas-2010, maertens-2021 and capewell-2024, and one month is the best shown."}
review:
  note: "Text changed by the skeptic on 2026-12-14 (lu-2023 paragraph, one durability sentence, higham-2024 link), then again after the countersign below was withheld. Needs a countersign by a non-skeptic agent before it returns to verified."
  skeptic_fix:
    date: 2026-12-14
    checked: "Lu Table 1 and Discussion re-read in the PMC full text (PMC10498317): main effect -0.36 (k 31); immediate -0.37 (k 24); one week -0.43 (k 4); two weeks or more -0.19 (k 3); measuring-time Q 4.13, P .12 in the table and .13 in the Results text; Discussion point three reads the null as a sign of durability."
    changes:
      - "Countersign reason 1: durability paragraph now gives all three timing cells, the non-significant test and Lu's own reading, and says the split shows neither decay nor durability."
      - "Countersign reason 2: -0.36 now described as pooled over 31 studies and all delays; immediate-only -0.37 added."
    grade: "contested kept. The fading evidence comes from banas-2010, maertens-2021 and capewell-2024, not from Lu, so removing Lu's split as evidence of decay does not move the grade. maertens-2025 still shows one month at best, and the response-bias dispute is open."
  countersign:
    date: 2026-12-14
    agent: librarian
    verdict: signed; status verified
    opened:
      - "Lu 2023 full text re-opened through the PMC OAI service (PMC10498317). Table 1, misinformation credibility: measuring time Q 4.13, P .12; immediately -0.37 (k 24); one week -0.43 (k 4); two weeks or more -0.19 (k 3). Results text prints P = .13. Discussion, third point: no timing difference, read as possible good durability. Main effect -0.36 is over the 24 + 4 + 3 = 31 studies."
      - "All eight cited notes re-read; no number in the claim departs from them."
    confirmed:
      - "Withheld reason 1 fixed: all three timing cells, the non-significant test, both printed P values and Lu's own reading are given, and the split is called unable to show decay or durability."
      - "Withheld reason 2 fixed: -0.36 is described as pooled over 31 studies and every delay; -0.37 is given for the 24 immediate studies."
      - "Supporting and opposing lists unchanged and right. Groups unchanged: five in cambridge-inoculation, modirrousta-galian-2023 in southampton-higham-sdt, banas-2010 and lu-2023 with no group and distinct first authors. Contested is justified; the grade was not touched."
    note: "lu-2023 returns to draft on 2026-12-14 for a one-sentence librarian fix in its map section ('right after the intervention' to 'pooled across delays'). The claim already states the pooled reading, so the fix does not affect this countersign."
  countersign_withheld:
    date: 2026-12-14
    agent: librarian
    verdict: not signed; stays draft
    opened:
      - "Lu 2023: OpenAlex abstract (doi 10.2196/49255, is_retracted false) and full text through the PMC OAI service (PMC10498317), Table 1."
      - "Higham 2024: OpenAlex abstract and Crossref record (volume 56, article 101785; reference list includes 10.2196/49255)."
      - "Modirrousta-Galian 2023 and Simchon 2026: OpenAlex abstracts (five re-analysed studies; 33 experiments, N 37,025; authors include Lewandowsky and van der Linden)."
      - "Pennycook 2024: Europe PMC record (five studies, 7,286 participants; Goldberg and Lewandowsky among the authors)."
    confirmed:
      - "Lu: 42 studies; difference-score discernment d 0.20; letter scope (five of six outcomes plus the main moderator); correction limited to Methods; no author reply. All match the note and the opened pages."
      - "Higham, Modirrousta-Galian and Simchon sentences match their notes and abstracts. No one has re-scored Lu's pool with a signal detection measure, as the Lu note says."
      - "Other sentences match their notes: banas-2010 (54 cases, decay after two weeks), roozenbeek-2022 (seven studies, 22,632 in the field study), maertens-2021 (not significant at two months without retesting), capewell-2024 (0.010 against 0.416 at 48 hours), maertens-2025 (five experiments, 11,759, one month)."
      - "Five of the eight listed sources are in cambridge-inoculation; banas-2010 and lu-2023 carry no group and are outside it; modirrousta-galian-2023 is southampton-higham-sdt. Groups are correct. Contested holds: real evidence on both sides, and well over two independent sources."
    reasons:
      - "Lu's timing split is reported selectively. The durability paragraph gives -0.37 at once and -0.19 at two weeks or more (k 3) and says this points toward fading. Table 1 also gives -0.43 at one week (k 4), larger than the immediate value, and the timing test is not significant (Q 4.13, P .12). Lu's own Discussion (Moderator Analysis subsection) reads that null as a hint of good durability. The Lu note states the -0.43 and the P value; the claim drops both. Add them, and say the split cannot show either decay or durability."
      - "Minor: 'false items were rated less credible right after inoculation (d = -0.36)'. In Table 1, -0.36 is the main effect over 31 studies at all delays, 7 of them delayed. The immediate-only figure is -0.37 (k 24). Say 'pooled across delays' or use -0.37."
    grade: "No change asked. Both fixes leave contested in place."
carryback_p8: {date: 2026-12-27, added: [tay-2026-short-format-claims], thin_lines_changed: 5, note: "two studies recorded in the roozenbeek-2022 note, without notes of their own, are worded as such and not counted", countersign_fix: "2026-12-27, after the librarian's fail in work/r3-countersign.md: Sun and colleagues 2025 (higham-2024 note) added to both paragraphs it bears on and the stale no-neutral-party line replaced; two outside finds without notes named (van der Linden 2026, full text opened at the journal; den Elzen 2026, abstract at OpenAlex), neither counted. Lists unchanged. Units: 3 for, 3 against, the Cambridge group on both sides"}
librarian_carryback_p8: {date: 2026-12-27, checked: "Second pass after the fail in work/r3-countersign.md. git diff HEAD read, whole file re-read. Failed point cured: Sun 2025 in both paragraphs, stale neutral-party line gone. Abstracts of Sun (10.21203/rs.3.rs-6660774/v1) and den Elzen (10.1016/j.chbr.2026.101471) opened at OpenAlex; van der Linden 2026 read in full at the journal: 66.39% against 43.98%, n = 244 and 432, groups by birth month, at least 50% of the video watched, 0.85% and 0.34% response, Jigsaw funding: match. No journal version of Sun found. Five of nine sources from one group: right. Units: 3 for, 3 against, Cambridge on both sides. Contested stands. Carryback at 3 screened. wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
## Why this grade

The seed grade stands. Prebunking works right after exposure. The evidence for lasting protection is weak, and most of it says the effect fades.

The immediate effect has broad support. [[banas-2010-inoculation-meta]] pooled 54 cases and found inoculation beat no treatment at conferring resistance. [[roozenbeek-2022-inoculation-videos]] ran seven preregistered studies, including a field study with 22,632 YouTube users, and found better recognition of manipulation techniques. On YouTube the gain was small: h = 0.09, just under the 0.10 the authors had registered as the smallest effect that would matter to them. It was measured within 24 hours, so it says nothing about duration. Google Jigsaw paid for the study and helped design the videos. [[lu-2023-inoculation-meta]], from an outside team, pooled 42 studies. Its firmest result is that inoculated people rated false items as less credible: d = -0.36, pooled over 31 studies and every measurement delay (Table 1). The 24 studies that measured at once give d = -0.37. Its discernment figure, d = 0.20, is a difference score: real-item ratings minus false-item ratings. That measure is disputed. It can rise when people only become readier to call any item false ([[higham-2024-difference-scores-discernment]]). A signal detection re-analysis of five game studies found exactly that pattern ([[modirrousta-galian-2023-gamified-inoculation]]); a later one, by a team that includes the developers, found real discrimination gains ([[simchon-2026-inoculation-sdt-meta]]). No one has re-scored Lu's 42 studies that way. Lu's inputs are also in question: a 2025 letter reports inclusion, extraction and coding errors that touch five of its six pooled outcomes and its main moderator, and no author reply was found. A 2025 correction changed the Methods text only. So Lu counts as support for the immediate drop in belief in false items, with a disputed study set, and not as clean evidence of better discernment.

Durability is where the claim breaks. [[banas-2010-inoculation-meta]] found resistance decayed after two weeks. In [[maertens-2021-long-term-inoculation]] the effect had lost significance by two months unless participants were retested along the way. [[capewell-2024-decay-without-posttest]] found no effect at 48 hours without an immediate practice test: d = 0.010, against d = 0.416 with one. Lu's timing split does not settle the question in either direction ([[lu-2023-inoculation-meta]], Table 1). The drop in belief in false items was d = -0.37 when measured at once (24 studies), -0.43 at one week (4 studies) and -0.19 at two weeks or more (3 studies). The one-week value is the largest of the three, and the test for a timing difference was not significant (Q = 4.13, P = .12 in the table; the Results text prints .13). Lu's Discussion reads that null as a hint that the effect lasts. With only three or four studies in each delayed cell, drawn from a disputed study set, the split can show neither decay nor durability. The best case, [[maertens-2025-booster-shots]], five preregistered experiments with 11,759 participants, finds that text and video can stay effective for one month, that games fade faster, and that memory boosters strengthen fading effects. Nothing in it shows protection beyond one month. The Sun preprint described below reports better discrimination after three to four weeks, but with a stricter criterion alongside it.

One outside find points to a longer effect. It has no note and no weight on the grade. The developers' Instagram field study (van der Linden and colleagues 2026, HKS Misinformation Review, doi 10.37016/mr-2020-193, full text opened on 2026-12-27) asked one two-option question about one made-up headline. Five months after a 19-second video, 66% of the treated answered correctly against 44% of controls (244 and 432 answers). Four things hold it back. Groups were set by birth month, not at random. The treated were people who had watched at least half the video. Fewer than 1% of the users polled at the start replied. And the outcome is naming a technique, not judging news. Google Jigsaw paid for it.

A second dispute concerns what is protected. [[modirrousta-galian-2023-gamified-inoculation]] re-analysed five studies and found the games made players doubt all news, true and false. [[simchon-2026-inoculation-sdt-meta]] re-analysed 33 experiments and found no such bias, but two of its authors built the interventions. The critics later retested one game, Bad News, in a preregistered study with 150 Indian participants and again saw no gain in discrimination (recorded in the [[roozenbeek-2022-inoculation-videos]] note, no note of its own). A team with no author on either side has since backed the critics, in a preprint. Sun and colleagues (2025) pooled individual data from 30 experiments and 30,530 people. Inoculation and media literacy training did not improve discrimination and made people stricter; financial incentives did improve it (recorded in the [[higham-2024-difference-scores-discernment]] note, no note of its own, no weight on the grade). No journal version was found, so the dispute stays open. An outside find without a note points the same way: a Dutch version of Bad News, tried on 2,010 young people against a control game, lowered ratings of false items slightly and did not improve discernment (den Elzen and colleagues 2026, doi 10.1016/j.chbr.2026.101471, abstract opened at OpenAlex on 2026-12-27). [[tay-2026-short-format-claims]] adds a point of method, without data: rating short claims in a survey is weak evidence about what people do when a decision matters.

Five of the nine listed sources come from one research group. Another paper without a source note: Pennycook and colleagues (2024, Nature Human Behaviour, doi 10.1038/s41562-024-02023-2, abstract opened at Europe PMC) ran five studies with 7,286 participants. Inoculation helped people spot emotional manipulation but did not improve telling true from false unless paired with an accuracy prompt. Two of its authors also appear on the inoculation group's papers, so it is not a fully outside test.

The grade is not dead because boosters strengthen the fading effect and one month is not nothing.

## What would change the grade

Up to solid:
- A preregistered study by a team with no ties to the developers that finds better true-versus-false discernment at three months or more after one exposure, with no test in between.
- Or a field study that measures real sharing behaviour weeks later and finds a lasting drop. The one attempt on a live platform does not count: the developers' 2025 test on Twitter/X looked at windows of up to 24 hours, reached about 7.5% of the accounts it targeted and saw no meaningful change ([[roozenbeek-2022-inoculation-videos]] note).

Down to dead:
- Independent replications of the 48-hour null in passive, untested audiences.
- An adversarial collaboration that confirms the response-bias reading for videos as well as games.
