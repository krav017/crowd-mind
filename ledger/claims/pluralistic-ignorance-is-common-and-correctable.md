---
id: pluralistic-ignorance-is-common-and-correctable
type: claim
claim: People often misjudge what their peers privately think, and correcting the misperception changes behaviour
grade: contested
supporting: [prentice-1993-pluralistic-ignorance, sparkman-2022-false-social-reality, andre-2024-climate-action-support, bursztyn-2022-misperceptions-about-others, bursztyn-2020-misperceived-norms, schroeder-1998-exposing-pluralistic-ignorance, rhodes-2020-changing-norms]
opposing: [foxcroft-2015-social-norms-alcohol, bursztyn-2022-misperceptions-about-others]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one reworded sentence. The old wording is in git history at ebc3b01 and is not repeated here, since it carried the copied run. New: a follow-up some months on found their wives had more often applied for, and been interviewed for, work outside the home. Same timing, same two outcomes and same direction as the old sentence, and it matches the bursztyn-2020 note (Method; Key findings: months later, wives more likely to have applied for work outside the home and to have interviewed for it). No number, list or grade changed. Lists: 7 distinct slugs exist, all verified true (bursztyn-2022 sits on both lists). Units: supporting 4, opposing 2. Grade contested unchanged since 2026-12-13; no history row owed. wording_check offline cross: 0 prose hits.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13, minor: the Geiger 2025 sentence said all 3,653 adults were given consensus information; reworded to match the abstract and added its one small positive effect"
    - "red-team 2026-12-13, minor: the body listed the unnoted null correction test but not the unnoted positive one from the Andre team; the positive test is now stated, with its lack of independence (abstract re-fetched on OpenAlex)"
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_p8:
  date: 2026-12-26
  agent: skeptic
  triage:
  - 'work/cross-triage-rest.md, item R5: line 27, class reword'
  opened:
  - 'library/frontier-2020s/bursztyn-2020-misperceived-norms.md, Method and Key findings read as they stood on 2026-12-26 (verified: true).'
  changes:
  - 'Why this grade, Bursztyn sentence, last clause: a 13-token run shared with the source abstract reworded from the note. Same outcome and same delay of months. No effect size is given, as before.'
  grade_effect: 'none; contested stands. No changelog row.'
  status_change: 'verified to draft; reviewer_agent cleared; needs the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [rhodes-2020-changing-norms, ogorman-1986-discovery-pluralistic-ignorance], thin_lines_changed: 1, note: "ogorman-1986 in the body only, for the history of the idea"}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All cited notes opened with their critique sections; abstracts of Rhodes, Geiger, Andre and Schroeder re-opened at OpenAlex. Units by hand: 5 for (Prentice and Schroeder; Sparkman; Andre; Bursztyn; Rhodes), 2 against. Contested stands. Carryback at 3: the one candidate left, maier-2022, is about nudges in general. Card pluralistic-ignorance agrees. wording_check --offline --cross: 0 prose hits.", verdict: minor, fixes: ["the pooled-evidence sentence no longer says 'outside drinking': the Rhodes pool covers drinking campaigns too"]}
---
## Why this grade

The claim has two halves. The first is well supported. The second is not.

Misperception is common. [[prentice-1993-pluralistic-ignorance]] found it in four campus surveys. [[sparkman-2022-false-social-reality]] found it in a representative United States sample of 6,119 adults: true support for climate policies was 66 to 80%, and the average guess was 37 to 43%. [[andre-2024-climate-action-support]], a different team, found the same direction in 125 countries with nearly 130,000 respondents. [[bursztyn-2022-misperceptions-about-others]] pooled 434 elicited perceptions and calls misperception widespread. On its own, this half would grade solid. One caution applies: guesses about percentages drift toward the middle, so part of each gap may be a response artefact.

Correction changing behaviour is the weak half. The best case is [[bursztyn-2020-misperceived-norms]]: Saudi men told the true level of peer support were more willing to sign their wives up for job search, and a follow-up some months on found their wives had more often applied for, and been interviewed for, work outside the home. It is one study with no independent replication in a new sample. [[schroeder-1998-exposing-pluralistic-ignorance]] is one early positive trial from the lab that revived the idea; Allport, Katz and Schanck had proposed it decades before ([[ogorman-1986-discovery-pluralistic-ignorance]]). It compared two discussion sessions, and its abstract describes no untreated group. The other pooled evidence is less direct. [[rhodes-2020-changing-norms]] covers 110 articles on norm appeals of many kinds and finds effects that are mostly small and uneven. It tests norm messages in general, not the repair of a measured misperception.

The strongest counter-evidence is [[foxcroft-2015-social-norms-alcohol]], a Cochrane review of 70 randomised trials with 44,958 participants. At four months or more, norm feedback moved drinking by standardised mean differences of -0.06 to -0.21. The authors judge that too small to matter. [[bursztyn-2022-misperceptions-about-others]] adds that corrections shift beliefs reliably, but behaviour often shifts only right after treatment.

One recent test has no note of its own; the [[andre-2024-climate-action-support]] and [[sparkman-2022-false-social-reality]] notes record it. Geiger and colleagues (2025, Psychological Science, abstract opened at https://api.openalex.org/works/doi:10.1177/09567976251335585) tested true consensus information in a sample of 3,653 adults in 11 countries. It was largely ineffective for climate action, apart from a slight rise in willingness to voice a pro-climate opinion.

One positive test also has no note yet, so it adds no weight to the grade. Andre and colleagues (Review of Economics and Statistics, abstract opened at https://api.openalex.org/works/doi:10.1162/rest_a_01468) report that correcting norm misperceptions in a United States experiment raised willingness to act and support for climate policies. It comes from the same team as [[andre-2024-climate-action-support]], and the abstract gives no follow-up period.

## What would change the grade

Up to solid:
- Split the claim. "People often misjudge what their peers privately think" would grade solid today on Sparkman, Andre and the Bursztyn and Yang review.
- For the full claim: an independent replication of the Saudi result in a new sample, plus a meta-analysis or large preregistered trial showing behaviour change that lasts at least three months after a norm correction, outside student drinking.

Down to dead for the correction half: verified notes on two or more large preregistered correction trials with null behavioural effects in different domains. The Geiger 2025 study, once it has a note, is the first candidate.
