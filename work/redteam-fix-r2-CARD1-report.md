# Red-team round 2, fix part CARD1: owner's report (theorist, 2026-12-30)

All 6 listed cards changed, all under `map/`. 4 fails and 2 minors repaired. No grade touched. Each card is `draft`, `reviewer_agent` empty, with one `redteam_fix_r2` record.

## Per unit

| card | what changed | source it was written from |
|---|---|---|
| `elaborated-social-identity-model` (fail) | Best counter-evidence, Euro 2004 bullet: the evaluators' part in designing the policing is given as not confirmed, with what the note does record (Stott and Adang on both guideline papers, Euro 2004 as an example in the 2007 one, the Home Office as one of two listed funders) | `stott-2008-tackling-hooliganism`, Replication and critique; OpenAlex abstract 10.1037/a0013419 re-opened, silent on design |
| `committed-minorities` (minor) | Evidence, Mlakar bullet: bot counts per arm (3 fixed; or 4, of which 2 fixed and 2 random), average support 25% in both. Nothing else in the entry | `mlakar-2026-consistent-minorities-tipping`, Method; full text PMC13032008 by NCBI efetch, section on the consistency manipulation |
| `dynamic-norms` (fail) | Evidence, theory base: the preregistered replication (total n = 1,798), its confirmed part, its reversed part and its follow-up on salience. Rival explanations, publication bias: the meta-analysis's own tests, and that it pooled published studies only | `cialdini-1990-focus-theory`, Replication and critique; OpenAlex abstract 10.1016/j.jenvp.2021.101573; open PDF at pure.rug.nl, sections 4.2.1 and 5.7, opened today |
| `collective-narcissism` (fail) | Real example: the 56-country data carry belief only; readiness to share comes from the two national surveys. The Evidence bullet implied the same wrong reading and was scoped too | Full text of Sternisko 2021 (Hypotheses; Study 3 Measures; General Discussion). See "Access" below |
| `cumulative-advantage` (minor) | Mechanism step 6 and the participation rival: near-losers apply less often. The glossary entry for the participation effect held the same wrong fact and was corrected. Selection bullet: the widening-gap point marked as the library's inference | OpenAlex abstracts 10.1073/pnas.1719557115 and 10.1146/annurev.soc.32.061604.123127; `diprete-2006-cumulative-advantage-review`, Replication and critique |
| `agent-based-models` (fail) | Boundary conditions: the opinion rule is seldom measured; the two held experiments that measured it are named, each with its result on distance and the limit to estimation questions. Both slugs added to `sources` | OpenAlex abstracts 10.1371/journal.pone.0140406 and 10.1073/pnas.1703695114; `flache-2017-models-social-influence`, Replication and critique |

## Access

`https://pmc.ncbi.nlm.nih.gov/articles/PMC9684064/` answered with a captcha page today and NCBI efetch gives front matter only for this article. I stopped there. The Study 3 statement was read in the copy the round 2 auditor had saved from that page on 2026-12-28 (`rt2-C2/dl/sternisko.txt` in the scratchpad, read before the captcha was met). It says that the authors of the 56-country dataset did not measure intentions to disseminate, and the general discussion ties the sharing result to Studies 1 and 2. The OpenAlex abstract, opened today, gives N = 950, 56 countries and N = 50,757.

## Corrections narrowed

- `dynamic-norms`: the auditor's closing clause, that the salience manipulation did not hold, was not used. The replication's abstract says a follow-up experiment found that the anti-littering norm was more salient with a single piece of litter than in a clean setting. What failed is the effect on littering. The card says that and marks the inference as ours.
- `dynamic-norms`: the publication-bias sentence was not left waiting for the library note, because the full text opened today. The limit that only published studies were pooled (section 5.7) was added, since the auditor's wording alone would overstate the reassurance.

## Twins of a wrong fact in other files

- `map/8-movements-physical-crowds/ritual-crowds/sport-crowds.md`:61 says the Stott 2008 note states a design role. The note now says it is not confirmed (abstract silent, full text not opened).
- `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md`:21: same.
- `ledger/claims/committed-minorities-flip-conventions.md`:175 gives 3 bots of 12 for the Mlakar study as a whole. True of the consistent arm only; the inconsistent arm had 4 bots, 2 fixed and 2 random, for the same 25% average support.
- `library/bench/cialdini-1990-focus-theory.md`:34 says the salience manipulation did not hold. The replication's abstract reports raised salience in the follow-up; the effect on littering reversed.

Not wrong, only thin (for HANDOFF, no action needed now): `library/frontier-2020s/reintgen-kamphuisen-2026-dynamic-norms-meta.md` lacks the bias tests and the published-only limit; `library/frontier-2020s/sternisko-2021-national-narcissism.md` does not say that Study 3 measured belief only, nor that the analyses of Studies 2 and 3 were preregistered.

## Outside finds

None beyond those the auditors listed.

## Grade doubts

None. All six stay contested: no added item is a new supporting unit.

## Checks

`tools/validate.py`: 0 errors. `tools/wording_check.py --offline --cross`: two hits, both inside older skeptic records in the frontmatter, none in a changed line. Own 7-word run test of the changed lines against the opened texts: names and numbers only.

## Second key

Skeptic, 2026-12-30. All 6 cards signed: 5 pass, 1 minor, 0 fail. Every finding is cured from its source. No grade changed.

| card | verdict | compared with |
|---|---|---|
| `elaborated-social-identity-model` | pass | `stott-2008-tackling-hooliganism`; OpenAlex abstract and Crossref funder list of 10.1037/a0013419 |
| `committed-minorities` | pass | `mlakar-2026-consistent-minorities-tipping`; full text PMC13032008 by NCBI efetch |
| `dynamic-norms` | minor | OpenAlex abstract of 10.1016/j.jenvp.2021.101573; open PDF at pure.rug.nl, sections 4.2.1 and 5.7 |
| `collective-narcissism` | pass | OpenAlex abstract; the auditor's saved copy of the full text from 2026-12-28 (Hypotheses, Study 3 Measures, General Discussion). PMC was not re-opened (captcha) |
| `cumulative-advantage` | pass | OpenAlex abstracts of Bol 2018 and DiPrete 2006; the DiPrete note |
| `agent-based-models` | pass | OpenAlex abstracts of Chacoma 2015 and Jayles 2017; `flache-2017-models-social-influence` |

- Minor, fixed in place (`dynamic-norms`, theory-base bullet): the card gave its own reading of the reversed litter result but not the authors' pointer in the same abstract, that the injunctive norm seems to weaken as litter accumulates. One sentence added.
- Both narrowings by the owner are right. The replication's abstract reports higher salience in the follow-up, so the auditor's clause on salience would have been wrong. The published-only limit belongs beside the bias tests.
- Twins: the four in the owner's list are confirmed. No further twin was found (grep of the repo for each corrected fact).
- Outside find, not a twin: `library/frontier-2020s/fatfouta-2021-collective-narcissism-replication.md`:42 cites `sternisko-2021-national-narcissism` as support for the link to outgroup hostility. That study measured conspiracy belief, sharing intentions and health attitudes, not hostility.
- `tools/wording_check.py --offline --cross`: two hits, both in older frontmatter records, none in prose.
