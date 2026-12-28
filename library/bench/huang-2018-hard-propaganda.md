---
id: huang-2018-hard-propaganda
type: source-note
title: "The Pathology of Hard Propaganda"
authors: ["Huang, Haifeng"]
year: 2018
venue: "The Journal of Politics, 80(3), 1034-1038"
doi_or_url: 10.1086/696863
verified: true
verified_via: https://api.openalex.org/works/doi:10.1086/696863
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Re-fetched https://api.openalex.org/works/doi:10.1086/696863 on 2026-12-13: title, authors, year, venue, volume and pages match; not retracted. Backfire on regime opinion, lower protest willingness and the short-run and long-run reading are in the abstract. No sample or effect size is given, and the note gives none."
    - "Searched OpenAlex for replications and critiques: found the Lutscher and Donnay extensions (Venezuela 2024, United States 2025); no failed replication or retraction."
  fixes:
    - "red-team 2026-12-13: reworded one clause that tracked the Huang 2015 abstract"
    - "Replaced \"no independent replication was found\" with the Venezuelan extension by a different team (abstract opened)."
    - "Huang 2015 line: abstract opened; description added."
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: the held study shen-2025 (gain under forced reading) and the outside team's United States extension (abstract opened today) added; deps line lists citing files"}
redteam_refix_r1: {date: 2026-12-27, changed: "Method, Key findings and map line: sample, date, recruitment, conditions and pooled effects added from the print copy opened today; the gala message is noted as not significant for opinion; the mechanism is signalling of state power, and the claim that it includes fear of standing alone is removed; the 2026 Turkey surveys added"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Full diff against ebc3b01, note read whole. Print copy opened today: 598 people, April 2016, three messages and a control; Table 1 pooled effects -0.188 and -0.069; the gala message not significant for opinion and only at the 10% level for protest; the signalling mechanism on p. 1035. Lutscher abstracts for Venezuela, the United States and Turkey opened on OpenAlex; shen-2025 compared with its note. No run of 7 words.", verdict: pass}
---
## Thesis
Crude, heavy-handed state propaganda does not win belief. It can lower opinion of the regime while still discouraging protest, because it signals that the state is strong.

## Method
An original survey experiment, run in April 2016. The print copy was opened on 2026-12-27 (https://static1.squarespace.com/static/594dd86d1e5b6c229741fc7e/t/5b35066088251b4834d4b8e7/1530201696982/Pathology+of+Hard+Propaganda+%28JoP+Print+Version%29.pdf). The 598 participants came from a Chinese crowdsourcing site, so they are volunteers and not a national sample. Each was assigned at random to one of three real propaganda messages or to a control group (pp. 1035-1036). The survey then measured views of the regime and willingness to protest.

## Key findings
- Hard propaganda can backfire. It worsened citizens' opinions of the regime.
- It also signalled state power and reduced willingness to protest.
- Pooled over the three messages, against control (Table 1, p. 1037): the index of attitudes to the regime, a sum of five items, was lower by 0.188 (SE 0.077), and willingness to protest was lower by 0.069 on a scale from 0 to 1 (SE 0.028). Both are significant at the 5% level.
- The message about the television gala, the blandest of the three, did not significantly change opinions of the regime, and its effect on protest reached only the 10% level.
- In the short run it can deter dissent and help stability.
- In the long run it can erode legitimacy, most of all when real state capacity falls behind the message.

## Replication and critique
- No retraction; OpenAlex marks the record as not retracted.
- This is one survey experiment in one country, with stated intentions as the outcome.
- A different team has extended the test. Lutscher and Donnay (2024, Journal of Peace Research, DOI 10.1177/00223433231220269, abstract read on OpenAlex, no library note yet) ran a preregistered choice experiment in Venezuela. Respondents rated hard propaganda images as stronger and reported lower willingness to join protests, but also more motivation to challenge the regime. The authors read this as support outside China. It is a conceptual extension with a different design, not a direct replication.
- A third setting agrees in part. Lutscher, Draege and Knutsen (2026, European Journal of Political Research, DOI 10.1017/s1475676526100942, abstract opened on OpenAlex on 2026-12-27, no library note) showed government propaganda videos to people in Turkey in two preregistered surveys (6,286 respondents in all). Opponents of the government became angrier and more anxious and seemed to be put off protest, but that last effect was weaker during the 2023 election campaign. Lutscher also led the two studies with Donnay in this list, so all three come from overlapping teams.
- The same outside team ran a second extension in a democracy. Lutscher and Donnay (2025, Perspectives on Politics 23(4), 1426-1443, DOI 10.1017/s153759272400272x, abstract opened on OpenAlex on 2026-12-26, no library note) fielded a preregistered online survey in the United States from 12 to 16 June 2020 with real propaganda images used by the administration. Compared with standard political messaging, the images signalled more strength to supporters and opponents alike, and they raised opposition among the president's opponents.
- A later study in China points the other way under one condition. [[shen-2025-forced-selective-propaganda]] ran six survey experiments with 5,165 respondents. Reading a state propaganda article raised pro-regime attitudes when people were made to read it (pooled 0.171 points on its attitude score); the gain came from people who would not have chosen the article, and those who chose it were not moved. The articles were ordinary state-media pieces, the outcome was measured in the same session, and it is not a replication of the hard-propaganda design. So it bounds the backfire result; it does not overturn it.
- A companion paper by the same author, Propaganda as Signaling (2015, Comparative Politics, DOI 10.5129/001041515816103220), is in Crossref and OpenAlex. Its abstract, read on OpenAlex, reports that college students in China who had received more ideological and political education were not more satisfied with the government but were more likely to see the regime as strong and were less willing to dissent. Same author, so not independent.
- The backfire here concerns regime approval. It is separate from the dead claim that factual corrections backfire; see [[nyhan-2021-backfire-durability]].

## What it changes in the map
It is the strongest counter-evidence to the belief-control reading of [[ellul-1965-propaganda]]. It also rescues part of Ellul: propaganda may aim at conformity of action, not belief. The mechanism is signalling (p. 1035): a state that can put out so crude a message shows its strength, so protest looks likely to fail and to be punished. That is fear of the state. It is not the fear of social isolation in [[noelle-neumann-1984-spiral-of-silence]], which is a different mechanism.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[ellul-total-propaganda]]`, `[[propaganda]]`; claims: `[[backfire-effect]]`, `[[mass-persuasion-is-easy]]`; other notes: `[[cantoni-2017-curriculum-ideology]]`, `[[shen-2025-forced-selective-propaganda]]`.
