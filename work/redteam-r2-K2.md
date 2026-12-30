# Red-team round 2, part K2 (skeptic, 2026-12-28)

Counts: units 6, pass 4, minor 1, fail 1 (firm 0, JC 1), fail rate 16.7% (1 of 6).

Every unit was re-audited from scratch: all `supporting`, `opposing` and body-linked notes opened with their "Replication and critique" sections; `tools/carryback.py --unit <slug> --min-score 3` run; sibling cards, claims and frontier files read; absence lines tried by grep over `library/`; `grade_history` compared with `ledger/changelog.md`; `tools/wording_check.py --offline --cross` run on each file (0 prose hits in all six bodies). No repo file was edited.

| unit | verdict | class | finding |
|---|---|---|---|
| `ledger/claims/identity-first-sorting-by-feeds.md` | minor | wording | Line 69 joins two separate Milli 2025 findings into one: it says the ranking pushed up out-group-hostile posts "that users did not prefer"; the abstract says users did not prefer the political tweets the algorithm chose. All figures, units, absence lines and the hypothesis grade hold. |
| `ledger/claims/identity-leadership.md` | pass | | Four abstracts re-opened and match; the four supporting notes are one unit as the body says; contested is right; absence lines hold. |
| `ledger/claims/lasting-isolation-residue.md` | fail (JC) | W50, W49 | Line 69 prints the Madigan 0.26 and 0.32 and omits the published letter that re-examines that paper's effect sizes (Daly 2023) and the authors' reply. The note (line 53) and the sibling frontier file (line 290) both carry it. |
| `ledger/claims/mass-panic-in-disasters-is-rare.md` | pass | | All 25 notes opened; nine abstracts re-opened and match; 18 supporting notes form 11 lines as stated; no supporting note is a replication, meta-analysis or large preregistered study, so contested is right; changelog row of 2026-12-13 matches. |
| `ledger/claims/network-contagion-of-obesity-and-happiness.md` | pass | | Every figure checked against the notes and against the full texts of van Woerden (PMC7685435), Eisenberg (PMC4381550) and the Fowler and Christakis reply (PMC2597062); units 3 for and 7 against are right; no stale "no note" line about the four new roommate notes. |
| `ledger/claims/nudges-reliably-change-behaviour.md` | pass | | Correction notice (PMC9171817), Maier letter (PMC9351501), Szaszi letter (PMC9351519) and the reply (PMC9351449) re-opened: 0.43, 0.31, 0.08, 0.36 (0.27 to 0.46), 0.04 (0.00 to 0.14), -0.01 to 0.08 all match; the absence line on a prediction method holds. |

## Minor: `ledger/claims/identity-first-sorting-by-feeds.md`

- Class: wording (a merged finding; no number, grade or direction changes).
- Evidence. Claim line 69: "a preregistered audit, found that Twitter's engagement ranking pushed up out-group-hostile posts that users did not prefer". The note `library/frontier-2020s/milli-2025-engagement-divisive-content.md` (Key findings) and the abstract opened today at `https://api.openalex.org/works/doi:10.1093/pnasnexus/pgaf062` give two findings: the ranking amplified emotionally charged, out-group-hostile content that users say makes them feel worse about the other side; and users did not prefer the political tweets the algorithm selected.
- Correction: "... found that Twitter's engagement ranking pushed up out-group-hostile posts, and that users did not prefer the political posts it chose."
- Checked and holding: Rathje 2,730,215 posts and 67%; Brady 2025 1.13 (1.06 to 1.20), 27 studies, five labs; Haroon 100,000 accounts, 2.5%, 36.1% (OpenAlex abstract re-opened); Gauthier 3.7 points (95% CI 0.5 to 7.0) and 0.12 s.d. (Europe PMC full text PMC13061628); Chen 1,181, 54.7%, 3.0%; Horta Ribeiro 44.8% against about 12%; Guess 2023 abstract. Absence lines hold: no held study compares identity with information sorting; the 2024 bot study (doi 10.1073/pnas.2313377121) has no note; the two Science errata are named and their text is still unread. Hypothesis grade with a checkable test; `grade_history` agrees with the changelog (no grade change).
- Advisories, not fails (held notes that bear on the topic and are not cited): `liu-2025-youtube-filter-bubble` (the Haroon note says it tests the next step), `bandy-2023-marginally-abusive-exposure`, `candia-2026-moral-saturation`, `rebasso-2026-moral-content-selection`. None contradicts a sentence in the claim.

## Fail (JC): `ledger/claims/lasting-isolation-residue.md`

- Class: W50 (later item the record holds, omitted), with W49 (the sibling file carries it). Firmness: JC.
- Evidence.
  - Claim line 69: "[[madigan-2023-youth-depression-anxiety-meta]] pooled 53 cohorts of under-19s from 12 countries and found depression up by a standardized 0.26, and by 0.32 in girls. Its search ended in May 2022, and a before-and-after cohort cannot separate the pandemic from the normal rise with age or an earlier upward trend." No word on the letter.
  - `library/frontier-2020s/madigan-2023-youth-depression-anxiety-meta.md` line 53 (Replication and critique): a published letter by Daly (JAMA Pediatrics 177(11), 1237-1238, doi 10.1001/jamapediatrics.2023.3046) and a reply by Neville and Madigan (doi 10.1001/jamapediatrics.2023.3043); the letter's title says it re-examines quality assessment and effect size reporting among the studies showing major changes in depressive symptoms; text not opened.
  - `frontier/frontier-pandemic-collective-behaviour.md` line 290 carries the same figures with the line "A published letter re-examines its quality ratings and effect sizes; neither the letter nor the reply has been read".
  - Both DOIs opened today at OpenAlex: the records exist and have no abstract.
  - The claim does give the parallel line for Sun 2023 (the BMJ correction, unread), so the omission is uneven inside the file.
- Why JC and not firm: the 0.26 and 0.32 are the figures as printed and the grade (hypothesis) does not rest on them. The omission misleads only a reader who takes the two figures as undisputed.
- Correction (add after the Madigan sentence): "A published letter re-examines the quality ratings and effect sizes of the studies behind the larger changes (Daly 2023, doi 10.1001/jamapediatrics.2023.3046), with a reply by Neville and Madigan (doi 10.1001/jamapediatrics.2023.3043). Neither was read, so the 0.26 and 0.32 are the figures as printed (note, Replication and critique)."
- Everything else holds: Ernst (19 studies, SMD 0.27); Prati (25 studies, g = 0.17); Salanti (41 studies, first two months); Sutin (7,109, about 0.1 s.d.); Rebechi (five countries, ten waves, Figure A4 p. 31, Table 2 p. 25); Sun 2023 (134 cohorts; women 0.20 to 0.22; abstract re-opened); Rudolph and Zacher 2023, Fuller-Rowell 2025 and Jarvis 2024 abstracts re-opened and match. Absence lines hold by grep: no held note has data after 2022 or measures social behaviour after restrictions ended. Hypothesis grade with a proposed test is right.
- Advisory: two runs in the frontmatter countersign record (lines 38 to 39: nine words from the Sun 2023 abstract, seven from Sutin 2022). Frontmatter records are outside the run rule as it stands (HANDOFF W56), so this is not counted.

## Passes, with advisories

Parallel omissions that were looked at and not failed, so the owner can rule on them with the fail above:

- `mass-panic-in-disasters-is-rare`: the `frey-2010-titanic-lusitania` note records a correspondence between the journal editor and Frey (doi 10.1257/jep.25.3.239), the `mawson-2005-mass-panic` note a commentary by Aguirre (doi 10.1521/psyc.2005.68.2.121), and the `sheppard-2006-panic-prone-public` note a commentary by Guillemin (doi 10.1057/palgrave.jphp.3200088). None was read by the library, none has a known stance on a figure the claim prints, and no sibling file carries them. The claim counts Frey once and already says the time-pressure reading is not confirmed. Held notes not cited that touch the cooperation half without answering an absence line: `bauer-2016-war-cooperation` (a meta-analysis, but of war exposure measured years later; the sibling card `collective-resilience` uses it with that caveat), `fischer-2011-bystander-meta-analysis` (staged emergencies, not disasters), `drury-2009-london-bombings`, `gershon-2012-wtc-evacuation-study`, `kuligowski-2011-wtc-pre-evacuation`. The line "No replication, meta-analysis or large preregistered study of behaviour in disasters was found" holds on a narrow reading; a pointer to the Bauer pool would make it safer.
- `network-contagion-of-obesity-and-happiness`: the `christakis-2007-spread-obesity` note records one more critique, Noel and Nyhan 2011 (doi 10.1016/j.socnet.2011.05.003, record only, no abstract). It points the same way as the five critiques the claim lists and no sibling carries it.
- `nudges-reliably-change-behaviour`: the Mertens note records a third critical letter, Bakdash and Marusich 2022 (doi 10.1073/pnas.2203616119, text unread). Its title points the same way as the two letters the claim cites. Two frontmatter records disagree on the count of opposing units (the librarian record lists four lines, the `r5_twins` record says five); the body says the two letters are one line of evidence, which gives four. The grade does not depend on the count.
- `identity-leadership`: none.

## Not re-opened

- Texts of the two Science errata named in `identity-first-sorting-by-feeds` (doi 10.1126/science.adu8261 and 10.1126/science.aeh2575): PubMed and Crossref records carry no text.
- Brady 2026 main text (paywalled); the Chen 2023 and Horta Ribeiro 2020 figures were checked against the notes only.
- The Daly letter and the Neville and Madigan reply (no abstract); the BMJ correction to Sun 2023 (doi 10.1136/bmj.r2427, record only); IZA DP 17223 pages (from the note).
- Yakusheva 2011 full text (abstract only, as the claim says); Frijters 2019 Table 3 (accepted manuscript, from the note); Trogdon 2008 beyond the abstract; Müller 2024 and the Cohen-Cole and Fletcher SSRN rejoinder (OpenAlex records without abstract; the Crossref fetch answered 429 and was not retried).
- Bergquist 2019 highlights (CORE record, from the note); the 2.0% of Allcott 2011 was confirmed at Semantic Scholar only.
- For `mass-panic-in-disasters-is-rare`: Proulx 1991, Averill 2005, Fahy 2012, Johnson 1987, Quarantelli 1954, Grimm 2013, da Costa, van der Wal 2021 and Bernardini figures were checked against the notes only.

## Outside finds (no note; never fails)

- Hosseinmardi 2024, doi 10.1073/pnas.2313377121 (counterfactual bots on YouTube).
- Ibrahim 2023, doi 10.1093/pnasnexus/pgad264; Brown 2026, doi 10.1080/10584609.2026.2671765; Fraxanet 2025, doi 10.1140/epjds/s13688-025-00585-3; González-Bailón and Lazer 2025 letter, doi 10.1073/pnas.2522011122.
- van Knippenberg and colleagues 2024, doi 10.1177/15480518241227660 (a repeat of the identity-leadership pool by four of the five Steffens authors).
- Daly 2023 letter and reply (DOIs above); Fuller-Rowell 2025, doi 10.1001/jamanetworkopen.2025.32008; Jarvis 2024, doi 10.1016/j.epidem.2024.100778; Rudolph and Zacher 2023 (named in the claim, no note).
- Guevara Beltran 2024, doi 10.1371/journal.pone.0307829 (named in the drury-2015 note).
- Noel and Nyhan 2011 (DOI above); Trogdon 2008, doi 10.1016/j.jhealeco.2008.05.003; Yakusheva 2014, doi 10.3368/jhr.49.1.234; Lim and Meer 2017, doi 10.3386/w23901; Luo and Pan 2020, doi 10.1080/00036846.2020.1791312; Quinn 2023, doi 10.1371/journal.pone.0286709; Datar and Nicosia 2018, doi 10.1001/jamapediatrics.2017.4882. All but Noel and Nyhan are already named in the claim as studies without notes.
- Bakdash and Marusich 2022 (DOI above). Milkman and colleagues 2021, "Megastudies improve the impact of applied behavioural science", doi 10.1038/s41586-021-04128-4 (record opened at OpenAlex, no abstract): the nudges claim names megastudies as a test that would count, and the library holds none.
