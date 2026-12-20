# Wording check: token runs a source note shares with its source

- Date: 2026-12-20
- Command: `python3 tools/wording_check.py --report work/wording-report --count-also 6`
- Minimum run: 7 tokens
- Notes scanned: 1188
- Notes with an abstract: 965
- Notes with a full text: 404 (title not confirmed in the text: 7)
- Notes with neither abstract nor full text: 158 (a short open page was compared for 42 of them)
- Notes with prose hits: 406
- Prose hits: 609 (body 488, frontmatter 121; shared with an abstract 439, with a full text or page only 170)
- Frontmatter hits by field: `before` 90, `checked` 8, `fixes` 7, `checks` 5, `resolved` 3, `reasons` 2, `new` 1, `why` 1, `sentence` 1, `opened` 1, `read_from_text` 1, `observation` 1
- Exempt runs: names 43, numbers 112, reference 5, title 6
- Quote-rule hits (notes): 6 (1 of them from body quotes alone; the rest need the quotes in frontmatter change records to break the rule)
- Notes whose PDF has unread pages (no text layer): 37
- Notes whose OpenAlex title differs from the note title: 0
- At 6 tokens: 638 notes with prose hits, 1334 prose hits
- Hosts dropped after a refusal: 20

## How to read this
A hit is a maximal run of consecutive tokens (lower-case letters and digits) that the note shares with its source's abstract or open full text. Quoted spans, URLs and wikilinks are taken out of the note first. A frontmatter section is the key path of the value, for example `frontmatter: review > checks`; the quote marks YAML puts around a whole value are syntax, not a quotation. `found by: compact` means the run shows only when spaces and hyphens are ignored (a line break or a hyphen splits it in the source). Runs are cut to 14 tokens. No source text is stored here.
Only `prose` runs are hits. `title`, `numbers`, `names` and `reference` runs are listed as exempt further down. A note with no text is unchecked, not clean.

## Prose hits

### library/bench/abrams-1990-knowing-what-to-think.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 7 | as their membership of a different category | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.2044-8309.1990.tb00892.x |

### library/bench/adelino-2016-middle-class-mortgage-crisis.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 7 | for borrowers across all income levels and | tokens | abstract: https://api.openalex.org/works/doi:10.1093/rfs/hhw018 |
| 38 | body: Key findings | 9 | middle income high income and prime borrowers all sharply | tokens | abstract: https://api.openalex.org/works/doi:10.1093/rfs/hhw018 |
| 38 | body: Key findings | 7 | their share of delinquencies in the crisis | tokens | abstract: https://api.openalex.org/works/doi:10.1093/rfs/hhw018 |

### library/bench/adena-2015-radio-nazis.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | anti semitic acts and denunciations of jews | tokens | abstract: https://api.openalex.org/works/doi:10.1093/qje/qjv030 |
| 35 | body: Key findings | 7 | the campaign for the last competitive election | tokens | abstract: https://api.openalex.org/works/doi:10.1093/qje/qjv030 |

### library/frontier-2020s/aldoh-2021-dynamic-norms-replication.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 15 | three conditions dynamic norm n 276 static norm n 284 and no norm n ... [+1 tokens] | tokens | abstract: https://api.openalex.org/works/doi:10.3390/su13158315; full text: https://mdpi-res.com/d_attachment/sustainability/sustainability-13-08315/article_deploy/sustainability-13-08315-v3.pdf?version=1628126715 |

### library/bench/alevy-2007-cascades-market-professionals.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 8 | market professionals from the chicago board of trade | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2007.01204.x |

### library/frontier-2020s/alexander-2022-seeding-urban-india.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | 2 491 women in 50 residential buildings | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2120742119; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9335263&retmode=xml |

### library/frontier-2020s/allen-2024-vaccine-skeptical-facebook.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 48 | body: Key findings | 8 | persuasive effects of covid 19 vaccine mis information | tokens | full text: https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/d1a61eb3e24436bd173e63ec50934b86819e44cf7da10b0a7c0dff9c2782b85d?response-content-disposition=attachment%3B+filename%3D%22allen_vaccine_psyarxiv_w_appendix_20240520.pdf%22%3B+filename%2A%3DUTF-8%27%27allen_vaccine_psyarxiv_w_appendix_20240520.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195248Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=11077d7c30ba7150292925e0ca0ffc62b3bd69cfed1c6352b519cf973f85c6ec |
| 48 | body: Key findings | 7 | by 1 5 percentage points on average | tokens | full text: https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/d1a61eb3e24436bd173e63ec50934b86819e44cf7da10b0a7c0dff9c2782b85d?response-content-disposition=attachment%3B+filename%3D%22allen_vaccine_psyarxiv_w_appendix_20240520.pdf%22%3B+filename%2A%3DUTF-8%27%27allen_vaccine_psyarxiv_w_appendix_20240520.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195248Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=11077d7c30ba7150292925e0ca0ffc62b3bd69cfed1c6352b519cf973f85c6ec |
| 50 | body: Key findings | 9 | exposure to covid 19 vaccine mis information on facebook | tokens | full text: https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/d1a61eb3e24436bd173e63ec50934b86819e44cf7da10b0a7c0dff9c2782b85d?response-content-disposition=attachment%3B+filename%3D%22allen_vaccine_psyarxiv_w_appendix_20240520.pdf%22%3B+filename%2A%3DUTF-8%27%27allen_vaccine_psyarxiv_w_appendix_20240520.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195248Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=11077d7c30ba7150292925e0ca0ffc62b3bd69cfed1c6352b519cf973f85c6ec |
| 51 | body: Key findings | 7 | intentions by 2 3 percentage points per | tokens | full text: https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/d1a61eb3e24436bd173e63ec50934b86819e44cf7da10b0a7c0dff9c2782b85d?response-content-disposition=attachment%3B+filename%3D%22allen_vaccine_psyarxiv_w_appendix_20240520.pdf%22%3B+filename%2A%3DUTF-8%27%27allen_vaccine_psyarxiv_w_appendix_20240520.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195248Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=11077d7c30ba7150292925e0ca0ffc62b3bd69cfed1c6352b519cf973f85c6ec |

### library/bench/alnabulsi-2014-hajj-density-safety.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | 1 194 pilgrims at the holy mosque | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.1404953111 |

### library/frontier-2020s/alsharawy-2025-tiktok-influencers.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | frontmatter: review > checks | 8 | field experiment at a large american public university | tokens | abstract: https://api.openalex.org/works/doi:10.1177/14789299251323741 |

### library/bench/andersen-2014-vpin-dispute.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | tick data for s p 500 futures | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.finmar.2013.08.002; full text: https://pure.au.dk/ws/files/83819068/rp13_42.pdf |

### library/bench/anderson-2015-desire-for-status.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Key findings | 9 | well being self esteem and mental and physical health | tokens | abstract: https://api.openalex.org/works/doi:10.1037/a0038781 |

### library/frontier-2020s/andre-2024-climate-action-support.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | contribute 1 of their personal income 86 | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41558-024-01925-3; full text: https://www.nature.com/articles/s41558-024-01925-3.pdf?error=cookies_not_supported&code=172f2b78-d193-41a5-bd1f-f3f3bb69515a |

### library/frontier-2020s/andre-2026-narratives-macroeconomy.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 8 | narratives shape how households form inflation expectations and | tokens | abstract: https://api.openalex.org/works/doi:10.1093/restud/rdag014 |

### library/bench/andrews-1997-movements-political-process.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Method | 7 | the early 1960s through the early 1980s | tokens | abstract: https://api.openalex.org/works/doi:10.2307/2657361 |
| 34 | body: Method | 8 | in the late 1960s and early 1970s and | tokens | abstract: https://api.openalex.org/works/doi:10.2307/2657361 |

### library/frontier-2020s/antonakis-2021-charismatic-speech.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 7 | public good contributions by up to 19 | tokens | abstract: https://api.openalex.org/works/doi:10.1287/mnsc.2021.4219 |
| 38 | body: Key findings | 7 | the social context in which the speech | tokens | abstract: https://api.openalex.org/works/doi:10.1287/mnsc.2021.4219 |

### library/bench/aral-2009-influence-homophily.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Method | 10 | a global instant messaging network of 27 4 million users | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.0908800106 |
| 29 | body: Method | 10 | the day by day adoption of a mobile service application | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.0908800106 |

### library/bench/aral-2012-influential-susceptible.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | a representative sample of 1 3 million | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.1215842 |

### library/frontier-2020s/ashery-2025-llm-conventions.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 102 | body: Method | 19 | models llama 2 70b chat llama 3 70b instruct llama 3 1 70b instruct ... [+5 tokens] | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12077490&retmode=xml |
| 110 | body: Key findings | 7 | in llama 3 1 70b instruct populations | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12077490&retmode=xml |

### library/bench/averill-2005-wtc-occupant-behavior.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 41 | body: Key findings | 10 | from the ground floor to floor 76 and 5 minutes | tokens | full text: https://nvlpubs.nist.gov/nistpubs/Legacy/NCSTAR/ncstar1-7.pdf |

### library/bench/backstrom-2011-four-degrees.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 8 | are almost two orders of magnitude larger than | tokens | abstract: https://api.openalex.org/works/doi:10.48550/arxiv.1111.4570; abstract: https://export.arxiv.org/api/query?id_list=1111.4570; full text: https://arxiv.org/pdf/1111.4570 |

### library/frontier-2020s/bai-2025-llm-messages-policy.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 8 | an assault weapons ban a carbon tax and | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41467-025-61345-5; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12215518&retmode=xml |
| 43 | body: Method | 8 | three preregistered experiments total n 4 829 participants | compact | abstract: https://api.openalex.org/works/doi:10.1038/s41467-025-61345-5; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12215518&retmode=xml |
| 43 | body: Method | 8 | a persuasive message written by a lay human | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12215518&retmode=xml |

### library/frontier-2020s/bail-2020-ira-twitter-attitudes.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 8 | no evidence that interaction with ira accounts substantially | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.1906420116; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6955293&retmode=xml |
| 43 | frontmatter: librarian_wording_r6b > changed > before | 8 | of 1 239 republican and democratic twitter users | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.1906420116; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6955293&retmode=xml |

### library/frontier-2020s/bailey-2022-weight-of-advice-meta.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | 346 effect sizes from 129 independent datasets | tokens | abstract: https://api.openalex.org/works/doi:10.1007/s12144-022-03573-2; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11661855&retmode=xml |

### library/core-50/bak-coleman-2021-stewardship.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 42 | body: Cards that depend on it | 7 | collective behavior as a complex adaptive system | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8271675&retmode=xml |

### library/bench/baker-2007-investor-sentiment-stock-market.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 7 | effects on individual firms and on the | tokens | abstract: https://api.openalex.org/works/doi:10.1257/jep.21.2.129 |

### library/bench/bakshy-2011-everyones-influencer.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 7 | predictions of which particular user or url | tokens | abstract: https://api.openalex.org/works/doi:10.1145/1935826.1935845 |

### library/bench/bakshy-2012-social-networks-diffusion.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | role of strong and weak ties in | tokens | abstract: https://api.openalex.org/works/doi:10.1145/2187836.2187907 |

### library/frontier-2020s/bandy-2023-marginally-abusive-exposure.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 51 | body: Method | 8 | over 200 million accounts and 188 billion impressions | tokens | full text: https://ojs.aaai.org/index.php/ICWSM/article/download/22123/21902 |

### library/bench/banerjee-2013-diffusion-microfinance.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Key findings | 12 | seven times as likely to inform another household as a non participant | compact | abstract: https://api.openalex.org/works/doi:10.1126/science.1236498 |

### library/bench/barber-2008-all-that-glitters.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Key findings | 8 | volume and stocks with extreme one day returns | tokens | abstract: https://api.openalex.org/works/doi:10.1093/rfs/hhm079 |

### library/bench/barber-2009-retail-trades-move-markets.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Key findings | 8 | stocks heavily sold by 4 4 percentage points | tokens | abstract: https://api.openalex.org/works/doi:10.1093/rfs/hhn035 |

### library/frontier-2020s/barber-2024-resolving-paradox.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: librarian_wording_r6 > changed > before | 7 | on extreme quintiles of retail order imbalance | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0022109023000601; full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6AAA9078F50C2597F44D73FA6A8E3F0D/S0022109023000601a.pdf/div-class-title-resolving-a-paradox-retail-trades-positively-predict-returns-but-are-not-profitable-div.pdf |
| 43 | body: Key findings | 7 | more concentrated in attention grabbing stocks and | compact | full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6AAA9078F50C2597F44D73FA6A8E3F0D/S0022109023000601a.pdf/div-class-title-resolving-a-paradox-retail-trades-positively-predict-returns-but-are-not-profitable-div.pdf |

### library/frontier-2020s/baribi-bartov-2024-supersharers.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | frontmatter: librarian_wording_r6 > changed > before | 7 | for 80 of the fake news shared | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.adl4435 |
| 34 | frontmatter: librarian_wording_r6 > changed > before | 8 | 5 2 of registered voters on the platform | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.adl4435 |

### library/bench/baron-1996-task-importance.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | were high studies 1 and 2 the | tokens | abstract: https://api.openalex.org/works/doi:10.1037/0022-3514.71.5.915 |

### library/bench/barreto-2017-prototypical-leaders.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Method | 7 | a meta analysis of 35 independent studies | tokens | abstract: https://api.openalex.org/works/doi:10.1080/15534510.2017.1316771 |
| 33 | body: Key findings | 9 | prototypicality accounted for 24 of variance in leader evaluation | tokens | abstract: https://api.openalex.org/works/doi:10.1080/15534510.2017.1316771 |

### library/frontier-2020s/barton-2022-scarcity-meta.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 10 | a meta analysis of 416 effect sizes from 131 studies | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.jretai.2022.06.003 |

### library/bench/batson-2007-anger-at-unfairness.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 23 | body: Thesis | 7 | from personal anger at being harmed and | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.434 |
| 26 | body: Method | 7 | a preliminary experiment and a main experiment | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.434 |

### library/bench/baudains-2013-target-choice-london-riots.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Key findings | 7 | they were less likely to cross the | tokens | abstract: https://api.openalex.org/works/doi:10.1111/1745-9125.12004 |

### library/bench/bauer-2016-war-cooperation.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 40 | body: Key findings | 8 | cooperation at the local level including community participation | tokens | abstract: https://api.openalex.org/works/doi:10.1257/jep.30.3.249; open page: https://econpapers.repec.org/paper/izaizadps/dp9997.htm |

### library/bench/baumeister-1998-ego-depletion.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 8 | on unsolvable puzzles than people who had not | tokens | abstract: https://api.openalex.org/works/doi:10.1037/0022-3514.74.5.1252 |
| 35 | body: Key findings | 7 | experiment 2 making a meaningful personal choice | tokens | abstract: https://api.openalex.org/works/doi:10.1037/0022-3514.74.5.1252 |

### library/frontier-2020s/beaman-2021-network-targeting.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | field experiment in 200 villages in malawi | tokens | abstract: https://api.openalex.org/works/doi:10.1257/aer.20200295 |

### library/bench/bennett-2012-connective-action.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | three ideal types of large scale action | tokens | abstract: https://api.openalex.org/works/doi:10.1080/1369118x.2012.670661 |

### library/bench/berger-2012-viral-content.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 10 | new york times articles published over a three month period | tokens | abstract: https://api.openalex.org/works/doi:10.1509/jmr.10.0353 |

### library/frontier-2020s/bergeron-boutin-2026-untrustworthy-sources-meta.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 69 | body: Key findings | 18 | larger 0 64 s d on the facebook feed and 0 82 s d ... [+4 tokens] | compact | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13418747&retmode=xml |

### library/frontier-2020s/bikhchandani-2024-cascades-social-learning.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 9 | the theory of information cascades and social learning and | tokens | abstract: https://api.openalex.org/works/doi:10.1257/jel.20241472; full text: https://arxiv.org/pdf/2105.11044 |

### library/frontier-2020s/birney-2022-toxic-science.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 8 | in the neuroscience condition completed more trials than | tokens | abstract: https://api.openalex.org/works/doi:10.1111/bjso.12603; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10946829&retmode=xml |

### library/frontier-2020s/blair-2020-sensitivity-bias.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 9 | sensitivity biases are typically smaller than 10 percentage points | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0003055420000374; full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/3B922CC54881BA694E4D4B07FD286060/S0003055420000374a.pdf/div-class-title-when-to-worry-about-sensitivity-bias-a-social-reference-theory-and-evidence-from-30-years-of-list-experiments-div.pdf |

### library/frontier-2020s/boehmer-2021-tracking-retail.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | recent publicly available us equity transactions data | compact | abstract: https://api.openalex.org/works/doi:10.1111/jofi.13033 |
| 34 | body: Key findings | 8 | over the following week less than half of | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.13033 |

### library/bench/bohner-2014-towel-reuse-revisited.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 7 | were not more effective than the standard | tokens | abstract: https://api.openalex.org/works/doi:10.1371/journal.pone.0104086; full text: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4118982/fullTextXML |

### library/bench/bol-2018-matthew-effect-funding.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 7 | by recent phds in a 2 billion | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.1719557115 |

### library/bench/bollen-2011-twitter-mood.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 8 | dimensions calm alert sure vital kind and happy | tokens | abstract: https://export.arxiv.org/api/query?id_list=1010.3003; full text: https://arxiv.org/pdf/1010.3003 |
| 26 | body: Method | 8 | calm alert sure vital kind and happy the | tokens | full text: https://arxiv.org/pdf/1010.3003 |
| 26 | body: Method | 7 | and a self organizing fuzzy neural network | tokens | abstract: https://export.arxiv.org/api/query?id_list=1010.3003; full text: https://arxiv.org/pdf/1010.3003 |

### library/core-50/bond-1996-culture-conformity.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Key findings | 8 | significantly related to conformity collectivist countries tended to | tokens | abstract: https://api.openalex.org/works/doi:10.1037/0033-2909.119.1.111 |

### library/bench/bond-2005-group-size-conformity.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 9 | a meta analysis of 125 asch type conformity studies | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1368430205056464; full text: https://hal.science/hal-00571611v1/file/PEER_stage2_10.1177%252F1368430205056464.pdf |

### library/bench/bonnasse-gahot-2018-french-riots-contagion.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 8 | and between cities through geographic proximity or media | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41598-017-18093-4; full text: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5758762/fullTextXML |

### library/bench/boulianne-2015-social-media-participation.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 10 | social media use and participation in civic and political life | tokens | abstract: https://api.openalex.org/works/doi:10.1080/1369118x.2015.1008542 |
| 36 | body: Key findings | 12 | only half of the coefficients were statistically significant studies using panel data | tokens | abstract: https://api.openalex.org/works/doi:10.1080/1369118x.2015.1008542 |
| 38 | body: Key findings | 7 | minimal impact on participation in election campaigns | tokens | abstract: https://api.openalex.org/works/doi:10.1080/1369118x.2015.1008542 |
| 39 | body: Key findings | 7 | whether the relationship is causal and transformative | tokens | abstract: https://api.openalex.org/works/doi:10.1080/1369118x.2015.1008542 |

### library/frontier-2020s/boulianne-2020-twenty-years-digital-media.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 8 | survey data from more than 300 000 respondents | tokens | abstract: https://api.openalex.org/works/doi:10.1177/0093650218808186 |

### library/bench/bouwmeester-2017-rrr-time-pressure-cooperation.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Thesis | 7 | causal effect of time pressure on cooperation | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1745691617693624; full text: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5453400/fullTextXML |

### library/bench/boxell-2017-internet-use-polarization.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 8 | overall index and all but one of the | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.1706588114 |

### library/frontier-2020s/brackley-2025-panic-buying-newspapers.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 45 | body: Key findings | 11 | access 79 food policy 74 individual behaviour 72 socio economic impacts | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11819479&retmode=xml |

### library/frontier-2020s/brady-2022-declining-confidence-institutions.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 9 | police religion and the military much more than democrats | tokens | abstract: https://api.openalex.org/works/doi:10.1162/daed_a_01943 |
| 36 | body: Key findings | 12 | the press science higher education and public schools much more than republicans | tokens | abstract: https://api.openalex.org/works/doi:10.1162/daed_a_01943 |

### library/frontier-2020s/brady-2023-algorithm-mediated-social-learning.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Thesis | 7 | prestigious in group moral and emotional information | compact | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fj.tics.2023.06.008%22&resultType=core&format=json; full text: https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/87fe5e889a0ca5b1f0c5ad2d1c21a1d8b271b6d7341b7f8b892e2e1dff4a4440?response-content-disposition=attachment%3B+filename%3D%22BradyLindstromCrockett_AlgorithmMediatedSocialLearning_preprint.pdf%22%3B+filename%2A%3DUTF-8%27%27BradyLindstromCrockett_AlgorithmMediatedSocialLearning_preprint.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195307Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=fab547f8bbc90e4caf1b5f6734c9af3a8ef3bd131f2bc9867d70a3105f056a25 |

### library/frontier-2020s/brady-2023-overperception-outrage.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 9 | more time on social media to learn about politics | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-023-01582-0%22&resultType=core&format=json; full text: https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/89f55b04f67bb55a21d238ca0fc98b84b8427e13a3d6dfe20ec8413fce65194f?response-content-disposition=attachment%3B+filename%3D%22MainText_Bradyetal_OutrageOverperception_preprint.pdf%22%3B+filename%2A%3DUTF-8%27%27MainText_Bradyetal_OutrageOverperception_preprint.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195309Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=c02af20f85d72628ea6d85d588b5795117c7c2a04f1bcf2dff3a8da11f8678bc |

### library/frontier-2020s/brady-2026-redesigning-algorithms-norms.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Method | 8 | was accepted in principle on 17 september 2024 | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41586-026-10536-1%22&resultType=core&format=json |

### library/frontier-2020s/braghieri-2022-social-media-mental-health.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 28 | frontmatter: librarian_wording_r6 > changed > before | 10 | the rollout of facebook at a college had a negative | tokens | abstract: https://api.openalex.org/works/doi:10.1257/aer.20211218 |

### library/frontier-2020s/brand-2020-prestige-online.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | could copy each other in real time | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41598-020-68982-4; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7374563&retmode=xml |

### library/bench/brewer-1999-ingroup-love.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 8 | that in group love and out group hate | compact | abstract: https://api.openalex.org/works/doi:10.1111/0022-4537.00126 |

### library/frontier-2020s/brohmer-2021-goal-contagion-meta.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 10 | 48 effects from published studies unpublished studies and registered reports | tokens | abstract: https://api.openalex.org/works/doi:10.5334/irsp.428 |

### library/frontier-2020s/brown-2024-loss-aversion-meta-analysis.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 8 | from 150 articles in economics psychology neuroscience and | tokens | abstract: https://api.openalex.org/works/doi:10.1257/jel.20221698; full text: https://backoffice.biblio.ugent.be/download/8756103/8756105 |
| 36 | body: Key findings | 8 | substantially correlated with differences in the mean estimates | tokens | abstract: https://api.openalex.org/works/doi:10.1257/jel.20221698 |

### library/bench/budak-2015-spirit-of-gezi.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | opposition parties before during and after the | tokens | abstract: https://api.openalex.org/works/doi:10.15195/v2.a18 |

### library/frontier-2020s/budak-2024-misinformation-harms.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 8 | review of behavioural science research on online misinformation | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41586-024-07417-w%22&resultType=core&format=json |
| 35 | body: Key findings | 11 | misperceptions that average exposure to problematic content is high that algorithms | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41586-024-07417-w%22&resultType=core&format=json |
| 35 | body: Key findings | 9 | and that social media is a primary cause of | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41586-024-07417-w%22&resultType=core&format=json |
| 36 | body: Key findings | 7 | low exposure to false and inflammatory content | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41586-024-07417-w%22&resultType=core&format=json |

### library/frontier-2020s/buecker-2021-loneliness-covid-review.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | studies on loneliness and social isolation in | tokens | abstract: https://api.openalex.org/works/doi:10.1027/1016-9040/a000453 |
| 34 | body: Key findings | 7 | were cross sectional the few longitudinal studies | tokens | abstract: https://api.openalex.org/works/doi:10.1027/1016-9040/a000453 |

### library/frontier-2020s/bursztyn-2020-misperceived-norms.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 13 | more likely to have applied and interviewed for a job outside the home | tokens | abstract: https://api.openalex.org/works/doi:10.1257/aer.20180975 |

### library/frontier-2020s/burton-2021-reconsidering-moral-contagion.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | body: Key findings | 7 | purely correlational evidence from large observational datasets | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-021-01133-5%22&resultType=core&format=json; full text: https://eprints.bbk.ac.uk/id/eprint/46928/5/46928.pdf |

### library/bench/cai-2019-bond-herding.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 8 | herding in corporate bonds is substantially higher than | tokens | full text: https://www.federalreserve.gov/econresdata/feds/2016/files/2016091pap.pdf |

### library/frontier-2020s/candia-2026-moral-saturation.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 10 | 1 621 147 observations across 13 socio political topics on | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-026-02560-y%22&resultType=core&format=json |
| 26 | body: Method | 9 | a post s overall moral relevance and moral density | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-026-02560-y%22&resultType=core&format=json |
| 29 | body: Key findings | 7 | moral loading was positively associated with engagement | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-026-02560-y%22&resultType=core&format=json |
| 30 | body: Key findings | 7 | moral density was negatively associated with engagement | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-026-02560-y%22&resultType=core&format=json |

### library/bench/cantoni-2017-curriculum-ideology.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 8 | students who studied under the old and new | tokens | full text: https://researchonline.lse.ac.uk/id/eprint/91515/1/Yuchtman_Curriculum-and-ideology.pdf |
| 36 | body: Key findings | 7 | more positive views of china s governance | tokens | abstract: https://api.openalex.org/works/doi:10.1086/690951; full text: https://researchonline.lse.ac.uk/id/eprint/91515/1/Yuchtman_Curriculum-and-ideology.pdf |

### library/core-50/capraro-2025-consensus-statement.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | body: Key findings | 10 | that adolescent mental health has declined in several western countries | tokens | abstract: https://api.openalex.org/works/doi:10.31234/osf.io/b94dy_v3 |
| 31 | body: Key findings | 10 | heavy smartphone and social media use can cause sleep problems | tokens | abstract: https://api.openalex.org/works/doi:10.31234/osf.io/b94dy_v3 |
| 32 | body: Key findings | 7 | such use correlates with attention problems and | tokens | abstract: https://api.openalex.org/works/doi:10.31234/osf.io/b94dy_v3 |
| 33 | body: Key findings | 11 | with body dissatisfaction perfectionism exposure to mental disorders harassment and predation | tokens | abstract: https://api.openalex.org/works/doi:10.31234/osf.io/b94dy_v3 |

### library/bench/card-2011-family-violence-football.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 7 | police reports of violent incidents on sundays | tokens | abstract: https://api.openalex.org/works/doi:10.1093/qje/qjr001 |
| 39 | body: Key findings | 8 | window near the end of the game and | tokens | abstract: https://api.openalex.org/works/doi:10.1093/qje/qjr001 |

### library/bench/carnahan-2007-self-selection.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | aggressiveness authoritarianism machiavellianism narcissism and social dominance | tokens | abstract: https://api.openalex.org/works/doi:10.1177/0146167206292689 |

### library/bench/centola-2007-complex-contagions.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Key findings | 10 | high risk social movements avant garde fashions and unproven technologies | tokens | abstract: https://api.openalex.org/works/doi:10.1086/521848 |

### library/frontier-2020s/cftc-2021-tether-bitfinex-order.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 41 | body: Key findings | 7 | included unsecured receivables and non fiat assets | tokens | open page: https://www.cftc.gov/PressRoom/PressReleases/8450-21 |

### library/bench/chacoma-2015-opinion-experiments.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Key findings | 7 | consensus and the effect of opinion leaders | tokens | abstract: https://api.openalex.org/works/doi:10.1371/journal.pone.0140406; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4627778&retmode=xml |

### library/frontier-2020s/chapkovski-2025-gamified-risk-taking.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 12 | 605 participants from four countries traded a virtual asset on an experimental | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.jbef.2025.101049 |
| 32 | frontmatter: librarian_wording_r6 > changed > before | 8 | digital nudges such as achievement badges and motivational | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.jbef.2025.101049 |
| 34 | frontmatter: librarian_wording_r6 > changed > before | 7 | among inexperienced traders with lower financial literacy | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.jbef.2025.101049 |

### library/bench/chen-2006-analysts-weighting.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | regression method and a probability based method | tokens | abstract: https://api.openalex.org/works/doi:10.1093/rfs/hhj007 |

### library/frontier-2020s/chen-2023-youtube-subscriptions.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: redteam_r6 > reasons > sentence | 7 | gender and racial resentment these viewers often | tokens | abstract: https://api.openalex.org/works/doi:10.1126/sciadv.add8080; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10468121&retmode=xml |

### library/bench/cheng-2014-cascades-predicted.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 9 | a large sample of photo reshare cascades on facebook | tokens | abstract: https://api.openalex.org/works/doi:10.1145/2566486.2567997; full text: https://arxiv.org/pdf/1403.4608 |

### library/bench/cheng-2014-wall-street-housing-bubble.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 40 | body: Key findings | 7 | the incentives based view of the crisis | tokens | abstract: https://api.openalex.org/works/doi:10.1257/aer.104.9.2797 |

### library/bench/chenoweth-2019-physics-dissent.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 8 | the number of protest events in a week | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-019-0665-8%22&resultType=core&format=json; full text: https://kar.kent.ac.uk/76627/1/Nature_HB_conditionalaccept.pdf |

### library/bench/chevalier-1999-career-concerns-fund-managers.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | mutual fund managers using data from 1992 | tokens | abstract: https://api.openalex.org/works/doi:10.1162/003355399556034 |

### library/frontier-2020s/choi-2025-itaewon-bystander-cpr.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | frontmatter: review > fixes | 7 | crush can lead to respiratory arrest and | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fj.resuscitation.2024.110476%22&resultType=core&format=json |

### library/bench/chong-2007-framing-competitive-democracies.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 10 | urban growth and the right of an extremist group to | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0003055407070554 |

### library/frontier-2020s/chowhan-2026-stampede-prevention-review.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 55 | body: Key findings | 7 | five descriptive case studies or field evaluations | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13370754&retmode=xml |

### library/frontier-2020s/chu-2020-causal-limits-arbitrage.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 10 | relaxed short sale constraints for a quasi random set of | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.12947 |
| 38 | body: Key findings | 17 | adjustment with standard factor models the effect comes only from the short legs of ... [+3 tokens] | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.12947 |

### library/frontier-2020s/cinelli-2021-echo-chamber-effect.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 9 | analysis of more than 100 million pieces of content | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2023301118; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7936330&retmode=xml |

### library/bench/cipriani-2009-herding-professionals.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | that herding should never occur and one | tokens | abstract: https://api.openalex.org/works/doi:10.1162/jeea.2009.7.1.206 |

### library/frontier-2020s/cipriani-2024-tracing-bank-runs.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: critscan_fix > resolved | 8 | to the largest banks and out of the | tokens | full text: https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1104.pdf |
| 140 | body: Key findings | 7 | bloomberg at 11 39 a m and | compact | full text: https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1104.pdf |

### library/bench/clingingsmith-2009-impact-hajj.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 11 | belief in equality and harmony among ethnic groups and islamic sects | tokens | abstract: https://api.openalex.org/works/doi:10.1162/qjec.2009.124.3.1133 |

### library/frontier-2020s/cologna-2025-trust-scientists-68-countries.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: critscan_fix > resolved | 7 | results trust in scientists across the world | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7617525&retmode=xml |

### library/bench/conover-2013-digital-evolution-occupy.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Key findings | 9 | appear to have lost interest in occupy related communication | tokens | abstract: https://api.openalex.org/works/doi:10.1371/journal.pone.0064679; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3667169&retmode=xml |

### library/frontier-2020s/cookson-2023-echo-chambers.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 80 | frontmatter: review_r6sign > checked | 7 | symbols with at least 2 000 messages | tokens | full text: https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/0fe516cbba57e2c826083093bc5fd4ef3002f7ccb387b22022d0327091a67f61?response-content-disposition=attachment%3B+filename%3D%22Echo_public_Feb2022.pdf%22%3B+filename%2A%3DUTF-8%27%27Echo_public_Feb2022.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195320Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=0959fcf3549fac564d936378aef8a3358fc2fede427fe177f45c8e8e1be3b58e |

### library/frontier-2020s/coppock-2020-political-advertising.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | average effects of persuasive messages are small | tokens | abstract: https://api.openalex.org/works/doi:10.1126/sciadv.abc4046; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7467695&retmode=xml |
| 32 | frontmatter: librarian_wording_r6 > changed > before | 8 | partisanship content attack or promotional and context battleground | tokens | abstract: https://api.openalex.org/works/doi:10.1126/sciadv.abc4046; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7467695&retmode=xml |

### library/frontier-2020s/corcoran-2020-goal-contagion-null.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 13 | story about a student who either wants to earn money target goal or | tokens | abstract: https://api.openalex.org/works/doi:10.1080/23743603.2020.1767502; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7909217&retmode=xml |

### library/frontier-2020s/costello-2025-just-the-facts.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 11 | two experiments with us adults recruited online total n 2 193 | compact | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.31234%2Fosf.io%2Fh7n8u_v4%22&resultType=core&format=json; full text: https://arxiv.org/pdf/2611.05572 |

### library/bench/coviello-2014-detecting-emotional-contagion.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Key findings | 7 | the status messages of friends in other | tokens | abstract: https://api.openalex.org/works/doi:10.1371/journal.pone.0090315; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3951248&retmode=xml |

### library/bench/cracco-2018-automatic-imitation.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | body: Key findings | 8 | than for non human agents and for goalless | compact | abstract: https://api.openalex.org/works/doi:10.1037/bul0000143 |

### library/bench/da-2011-in-search-of-attention.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 8 | of russell 3000 stocks from 2004 to 2008 | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2011.01679.x |

### library/frontier-2020s/da-costa-2023-collective-behavior-review.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 7 | 16 meta analyses and systematic reviews were | tokens | abstract: https://api.openalex.org/works/doi:10.3389/fpsyg.2023.1096877; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10162496&retmode=xml |

### library/frontier-2020s/dahlke-2026-ai-untrustworthy-websites-2024.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 51 | body: Method | 10 | from newsguard s database of unreliable ai generated news sites | tokens | full text: https://www.nature.com/articles/s41467-026-80223-2_reference.pdf?error=cookies_not_supported&code=5490585c-ccdf-4846-b7c5-36f4f524033b |
| 51 | body: Method | 7 | such as chatbot error messages left in | tokens | full text: https://www.nature.com/articles/s41467-026-80223-2_reference.pdf?error=cookies_not_supported&code=5490585c-ccdf-4846-b7c5-36f4f524033b |
| 63 | body: Key findings | 7 | 5 of americans visited at least one | tokens | full text: https://www.nature.com/articles/s41467-026-80223-2_reference.pdf?error=cookies_not_supported&code=5490585c-ccdf-4846-b7c5-36f4f524033b |

### library/frontier-2020s/dang-2021-ego-depletion-multilab.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 28 | body: Thesis | 7 | stroop task as the depleting task and | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1948550619887702 |

### library/frontier-2020s/deffner-2020-dynamic-social-learning.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Method | 8 | preregistered laboratory experiment with 237 mostly german participants | tokens | abstract: https://api.openalex.org/works/doi:10.1098/rsos.200734; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7813247&retmode=xml |
| 37 | body: Key findings | 7 | relied more on conformist social learning after | tokens | abstract: https://api.openalex.org/works/doi:10.1098/rsos.200734; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7813247&retmode=xml |

### library/bench/degroot-2000-charismatic-leadership-meta.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 8 | charisma and leader effectiveness is much weaker than | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1936-4490.2000.tb00234.x |
| 35 | body: Key findings | 7 | effectiveness is measured at the individual level | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1936-4490.2000.tb00234.x |
| 36 | body: Key findings | 8 | measured at the individual level r 0 31 | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1936-4490.2000.tb00234.x |
| 37 | body: Key findings | 8 | measured at the group level r 0 49 | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1936-4490.2000.tb00234.x |

### library/bench/dejong-2009-dual-listed-arbitrage.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 40 | body: Key findings | 7 | abnormal returns of up to almost 10 | tokens | abstract: https://api.openalex.org/works/doi:10.1093/rof/rfn031 |

### library/bench/dellavigna-2007-fox-news.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | towns where fox news entered the cable | tokens | abstract: https://api.openalex.org/works/doi:10.1162/qjec.122.3.1187 |
| 44 | frontmatter: librarian_wording_r6b > changed > before | 10 | republicans gained 0 4 to 0 7 percentage points in | tokens | abstract: https://api.openalex.org/works/doi:10.1162/qjec.122.3.1187 |

### library/frontier-2020s/dellavigna-2022-rcts-to-scale.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 7 | by low statistical power explains about 70 | tokens | abstract: https://api.openalex.org/works/doi:10.3982/ecta18709 |

### library/frontier-2020s/desiderio-2025-gamestop-collective-action.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 7 | abruptly a few weeks before the event | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s44260-025-00029-z; full text: https://www.nature.com/articles/s44260-025-00029-z.pdf?error=cookies_not_supported&code=55d698be-ef05-44f4-8b99-9a338e322255 |

### library/frontier-2020s/deverna-2024-superspreaders-low-credibility.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | a 10 sample of all public tweets | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11111090&retmode=xml |

### library/bench/dibble-2016-parasocial-measures.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | or long term liking or something else | tokens | abstract: https://api.openalex.org/works/doi:10.1111/hcre.12063 |

### library/frontier-2020s/dim-2025-social-media-analysts-skill.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 86 | frontmatter: review_r6sign_l5 > checked | 7 | characteristics computed over the entire sample period | tokens | full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/61FB718EADDC61A3D58B2694C30DFE08/S0022109024000930a.pdf/div-class-title-social-media-analysts-skill-evidence-from-text-implied-beliefs-div.pdf |

### library/bench/diprete-2006-cumulative-advantage-review.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Thesis | 10 | relative position becomes a resource that produces further relative gains | tokens | abstract: https://api.openalex.org/works/doi:10.1146/annurev.soc.32.061604.123127 |
| 32 | body: Method | 7 | education careers and related life course processes | tokens | abstract: https://api.openalex.org/works/doi:10.1146/annurev.soc.32.061604.123127 |

### library/frontier-2020s/doj-oig-2024-fbi-sources-january-6.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 10 | undercover employees in the protest crowds or at the capitol | tokens | full text: https://oig.justice.gov/sites/default/files/reports/25-011.pdf |

### library/bench/dorn-2008-correlated-trading.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 28 | body: Thesis | 11 | on the same side of the market in a given stock | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2008.01334.x |
| 36 | body: Key findings | 8 | speculative price pressure correlated limit orders also predict | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2008.01334.x |

### library/bench/drehmann-2005-herding-contrarian-internet.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | 267 consultants from an international consulting firm | tokens | abstract: https://api.openalex.org/works/doi:10.1257/000282805775014317 |

### library/frontier-2020s/drolsbach-2023-community-fact-checked.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | fact checks from twitter s birdwatch pilot | tokens | abstract: https://api.openalex.org/works/doi:10.1145/3610058 |
| 32 | frontmatter: librarian_wording_r6 > changed > before | 10 | estimated to receive 36 62 fewer retweets than not misleading | tokens | abstract: https://api.openalex.org/works/doi:10.1145/3610058 |

### library/bench/drumbl-2012-child-soldiers-clicktivism.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | of child soldiers worldwide are in africa | tokens | abstract: https://api.openalex.org/works/doi:10.1093/jhuman/hus023 |

### library/bench/drury-2009-everyone-for-themselves.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 8 | interviews with 21 survivors of 11 emergencies the | tokens | abstract: https://api.openalex.org/works/doi:10.1348/014466608x357893 |

### library/bench/drury-2013-disaster-myths.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 10 | police officers civilian safety professionals sports event stewards and comparison | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jasp.12176 |
| 33 | frontmatter: librarian_wording_r6 > changed > before | 7 | myths mass panic civil disorder and helplessness | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jasp.12176 |

### library/bench/drury-2015-averting-disaster-music-event.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | identification with the crowd predicted feeling safe | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.2108 |

### library/bench/drury-2015-chile-earthquake.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 10 | survey of 1240 adults affected by the 2010 chile earthquake | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.2146 |

### library/bench/drury-2016-chile-earthquake.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 10 | survey of 1240 adults affected by the 2010 chile earthquake | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.2146 |

### library/frontier-2020s/drury-2020-riot-diffusion.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 10 | rioting in three locations during the august 2011 disorders in | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.2650 |
| 33 | frontmatter: librarian_wording_r6 > changed > before | 8 | rioting was highly self relevant and shared identity | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.2650 |

### library/frontier-2020s/drury-2026-psychology-crowd-behavior.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 8 | collective action public order policing and social influence | tokens | abstract: https://api.openalex.org/works/doi:10.1146/annurev-psych-012125-121447 |

### library/bench/du-2018-cip-deviations.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 11 | imply large persistent and systematic arbitrage opportunities in one of the | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.12620 |
| 37 | body: Key findings | 11 | correlated with other fixed income spreads and with nominal interest rates | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.12620 |

### library/bench/dubois-2018-echo-chamber-overstated.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | adult internet users in the united kingdom | tokens | abstract: https://api.openalex.org/works/doi:10.1080/1369118x.2018.1428656 |
| 36 | body: Key findings | 7 | only a small segment of the population | tokens | abstract: https://api.openalex.org/works/doi:10.1080/1369118x.2018.1428656 |

### library/bench/eady-2019-political-bubbles.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 8 | the ideological distributions of accounts followed by users | tokens | abstract: https://api.openalex.org/works/doi:10.1177/2158244019832705 |

### library/frontier-2020s/eady-2023-ira-exposure-2016.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 8 | longitudinal survey data from us respondents linked to | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41467-022-35576-9; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9829855&retmode=xml |
| 32 | frontmatter: librarian_wording_r6 > changed > before | 7 | content from domestic news media and politicians | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41467-022-35576-9; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9829855&retmode=xml |
| 34 | frontmatter: librarian_wording_r6 > changed > before | 8 | no evidence of a meaningful relationship between exposure | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41467-022-35576-9; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9829855&retmode=xml |
| 48 | frontmatter: librarian_wording_r6b > changed > before | 8 | 1 of users accounted for 70 of exposures | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41467-022-35576-9; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9829855&retmode=xml |

### library/frontier-2020s/eckles-2024-long-ties.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | a small probability of adoption below threshold | tokens | full text: https://arxiv.org/pdf/1810.03579 |
| 29 | body: Key findings | 7 | a small probability of below threshold adoption | tokens | full text: https://arxiv.org/pdf/1810.03579 |

### library/bench/edmans-2007-sports-sentiment.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | body: Key findings | 8 | a loss in the world cup elimination stage | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2007.01262.x; full text: https://repository.upenn.edu/server/api/core/bitstreams/b2d47dbe-78ce-40dc-a22f-f7800865de82/content |
| 32 | body: Key findings | 7 | after international cricket rugby and basketball games | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2007.01262.x; full text: https://repository.upenn.edu/server/api/core/bitstreams/b2d47dbe-78ce-40dc-a22f-f7800865de82/content |

### library/bench/engelhardt-2014-challenging-humanitarian-communication.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 7 | criticism from bloggers journalists academics and the | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1748048514533861 |

### library/frontier-2020s/epstein-2021-local-trends.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Key findings | 7 | to an unpredictable winner take all market | tokens | abstract: https://api.openalex.org/works/doi:10.1145/3479553 |

### library/frontier-2020s/ernst-2022-loneliness-meta-analysis.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: redteam_round5 > checked | 9 | records 34 studies 23 longitudinal 9 pseudo longitudinal 2 | compact | abstract: https://api.openalex.org/works/doi:10.1037/amp0001005 |

### library/bench/esser-1998-groupthink-review.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | analyses of historical cases of poor group | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1006%2Fobhd.1998.2758%22&resultType=core&format=json |

### library/frontier-2020s/everall-2025-pareto-tipping.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | body: Method | 7 | nine modelling datasets and five experimental datasets | tokens | full text: https://esd.copernicus.org/articles/16/189/2025/esd-16-189-2025.pdf |

### library/bench/eyster-2010-naive-herding.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Key findings | 8 | rich information settings where rational players never do | tokens | abstract: https://api.openalex.org/works/doi:10.1257/mic.2.4.221 |
| 32 | body: Key findings | 7 | they become fully confident even when wrong | tokens | abstract: https://api.openalex.org/works/doi:10.1257/mic.2.4.221 |

### library/frontier-2020s/fazio-2023-ice-bucket-prosocial.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 8 | the probability of volunteering and the level of | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.joep.2023.102624 |

### library/bench/fcic-2011-financial-crisis-inquiry-report.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Method | 18 | reviewed millions of pages of documents interviewed more than 700 witnesses and held 19 ... [+4 tokens] | tokens | open page: https://www.govinfo.gov/wssearch/getContentDetail?packageId=GPO-FCIC |

### library/bench/ferrara-2015-measuring-emotional-contagion.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | tweets each user was exposed to before | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4636231&retmode=xml |
| 29 | body: Key findings | 9 | exposure to 4 34 more negative content than baseline | tokens | abstract: https://api.openalex.org/works/doi:10.1371/journal.pone.0142390; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4636231&retmode=xml |

### library/bench/ferrara-2016-rise-social-bots.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | their presence can endanger online ecosystems and | tokens | full text: https://arxiv.org/pdf/1407.5225 |

### library/bench/fischer-2011-bystander-meta-analysis.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Method | 8 | the bystander literature from the 1960s to 2010 | tokens | abstract: https://api.openalex.org/works/doi:10.1037/a0023304 |
| 29 | body: Method | 8 | 7 700 participants and 105 independent effect sizes | tokens | abstract: https://api.openalex.org/works/doi:10.1037/a0023304 |

### library/frontier-2020s/fishkin-2021-america-one-room.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Method | 8 | a stratified random sample of 526 registered voters | tokens | full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5DEFB6F8D944ECDE77A5E80C3346D4DE/S0003055421000642a.pdf/div-class-title-is-deliberation-an-antidote-to-extreme-partisan-polarization-reflections-on-america-in-one-room-div.pdf |
| 34 | body: Method | 7 | randomly assigned to moderated small groups and | tokens | full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5DEFB6F8D944ECDE77A5E80C3346D4DE/S0003055421000642a.pdf/div-class-title-is-deliberation-an-antidote-to-extreme-partisan-polarization-reflections-on-america-in-one-room-div.pdf |

### library/bench/flaxman-2016-filter-bubbles.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | the vast majority of online news consumption | tokens | abstract: https://api.openalex.org/works/doi:10.1093/poq/nfw006 |

### library/bench/fowler-2008-spread-happiness.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | within a mile 14 1 to 28 | tokens | abstract: https://api.openalex.org/works/doi:10.1136/bmj.a2338; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2600606&retmode=xml |
| 35 | body: Key findings | 7 | next door neighbours 34 7 to 70 | tokens | abstract: https://api.openalex.org/works/doi:10.1136/bmj.a2338; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2600606&retmode=xml |

### library/bench/foxcroft-2015-social-norms-alcohol.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 7 | week from a baseline of 13 7 | tokens | abstract: https://api.openalex.org/works/doi:10.1002/14651858.cd006748.pub4 |

### library/frontier-2020s/franzen-2023-asch-replication.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | intelligence self esteem need for social approval | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10686423&retmode=xml |
| 26 | body: Method | 8 | need for social approval and the big five | tokens | abstract: https://api.openalex.org/works/doi:10.1371/journal.pone.0294325; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10686423&retmode=xml |

### library/bench/friend-1990-asch-misinterpretation.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | in social psychology textbooks published between 1953 | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.2420200104 |

### library/frontier-2020s/fsoc-2022-digital-asset-risks.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 8 | may 2022 terrausd was the third largest stablecoin | tokens | full text: https://home.treasury.gov/system/files/261/FSOC-Digital-Assets-Report-2022.pdf |

### library/frontier-2020s/gallup-2026-confidence-institutions.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 10 | a great deal quite a lot some or very little | tokens | open page: https://news.gallup.com/poll/1597/confidence-institutions.aspx |

### library/bench/garber-2000-famous-first-bubbles.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 9 | 1634 1637 the mississippi bubble 1719 1720 and the | tokens | abstract: https://api.openalex.org/works/doi:10.7551/mitpress/2958.001.0001 |

### library/frontier-2020s/gauthier-2026-x-feed-algorithm.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | frontmatter: review > fixes | 8 | switching the algorithm on and switching it off | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13061628&retmode=xml |

### library/bench/gee-2017-paradox-weak-ties.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 8 | almost 17 million social ties in 55 countries | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.jebo.2016.12.004 |
| 36 | body: Key findings | 7 | the added value of a strong tie | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.jebo.2016.12.004 |

### library/bench/gershon-2012-wtc-evacuation-study.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | body: Key findings | 8 | and following a group or an emergent leader | tokens | abstract: https://api.openalex.org/works/doi:10.1002/fam.1080 |

### library/bench/gigerenzer-1996-narrow-norms.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 12 | predict when frequency judgments are valid and when they are not the | tokens | abstract: https://api.openalex.org/works/doi:10.1037/0033-295x.103.3.592 |

### library/bench/gigerenzer-2004-dread-risk.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | body: Key findings | 7 | number of passengers killed on the four | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.0956-7976.2004.00668.x |

### library/bench/glenski-2017-rating-effects-reddit.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 8 | the final rating by 11 02 on average | tokens | abstract: https://api.openalex.org/works/doi:10.1145/2963104; full text: https://arxiv.org/pdf/1606.06140 |

### library/frontier-2020s/go-2026-coordinated-llm-comments.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Method | 7 | outlets rated left or right by allsides | tokens | full text: https://aclanthology.org/2026.emnlp-main.1862.pdf |
| 40 | body: Method | 8 | to promote or suppress the article s claim | tokens | full text: https://aclanthology.org/2026.emnlp-main.1862.pdf |
| 42 | body: Method | 7 | change on a 7 point agreement scale | tokens | full text: https://aclanthology.org/2026.emnlp-main.1862.pdf |
| 54 | body: Key findings | 7 | older adults republicans and readers with extreme | tokens | full text: https://aclanthology.org/2026.emnlp-main.1862.pdf |

### library/bench/goel-2016-structural-virality.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 7 | by the size of the largest broadcast | tokens | abstract: https://api.openalex.org/works/doi:10.1287/mnsc.2015.2158 |

### library/bench/golec-de-zavala-2009-collective-narcissism.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 9 | social dominance orientation right wing authoritarianism and blind patriotism | tokens | abstract: https://api.openalex.org/works/doi:10.1037/a0016904; full text: https://research.gold.ac.uk/id/eprint/9605/1/Microsoft%20Word%20-%20agolecdezavala_collectivenarcissism.pdf |
| 37 | body: Key findings | 11 | low public collective self esteem and low implicit group esteem it | tokens | abstract: https://api.openalex.org/works/doi:10.1037/a0016904; full text: https://research.gold.ac.uk/id/eprint/9605/1/Microsoft%20Word%20-%20agolecdezavala_collectivenarcissism.pdf |

### library/bench/gonzalez-bailon-2011-protest-recruitment.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Key findings | 7 | evidence of social influence and complex contagion | tokens | abstract: https://api.openalex.org/works/doi:10.1038/srep00197; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3240992&retmode=xml |

### library/frontier-2020s/gonzalez-bailon-2021-bots-less-central.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 46 | body: Key findings | 7 | accounts were significantly more visible and central | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7980437&retmode=xml |

### library/core-50/gonzalez-bailon-2023-ideological-segregation.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: librarian_wording_r6 > changed > before | 7 | from potential exposure to actual exposure to | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.ade7138 |
| 27 | frontmatter: librarian_wording_r6 > changed > before | 8 | by meta s third party fact checking program | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.ade7138 |
| 29 | frontmatter: librarian_wording_r6 > changed > before | 7 | by conservative audiences were more prevalent on | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.ade7138 |

### library/bench/greenhalgh-2004-diffusion-service-organizations.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | innovations in health service delivery and organization | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.0887-378x.2004.00325.x |

### library/frontier-2020s/greenwood-2022-predictable-financial-crises.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 9 | and asset price growth over the prior three years | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.13105 |

### library/frontier-2020s/gric-2023-sentiment-meta-analysis.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | 1311 point estimates from 30 primary studies | tokens | full text: https://www.cnb.cz/export/sites/cnb/en/economic-research/.galleries/research_publications/cnb_wp/cnbwp_2021_10.pdf |

### library/bench/griffin-2011-tech-bubble.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | technology stocks rose more than five fold | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2011.01663.x |
| 37 | body: Key findings | 9 | independent investment advisors and mutual funds net of flows | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2011.01663.x |

### library/bench/grimm-2013-european-disasters.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Key findings | 8 | post traumatic stress time since the event had | tokens | abstract: https://api.openalex.org/works/doi:10.1111/disa.12034 |

### library/bench/grinberg-2019-fake-news-twitter.md (5)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | nearly 80 of fake news sources shared | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.aau2706 |
| 32 | frontmatter: librarian_wording_r6 > changed > before | 7 | news sources were conservative leaning older and | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.aau2706 |
| 34 | frontmatter: librarian_wording_r6 > changed > before | 7 | a cluster of fake news sources shared | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.aau2706 |
| 36 | frontmatter: librarian_wording_r6 > changed > before | 11 | across the political spectrum most political news exposure still came from | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.aau2706 |
| 50 | frontmatter: librarian_wording_r6b > changed > before | 7 | 1 of individuals accounted for 80 of | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.aau2706 |

### library/bench/gronau-2017-power-pose-felt-power.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 9 | a bayesian meta analysis of six preregistered studies from | tokens | abstract: https://api.openalex.org/works/doi:10.1080/23743603.2017.1326760 |
| 34 | body: Key findings | 7 | very strong evidence for an effect of | tokens | abstract: https://api.openalex.org/works/doi:10.1080/23743603.2017.1326760 |
| 35 | body: Key findings | 7 | to participants unfamiliar with the effect the | tokens | abstract: https://api.openalex.org/works/doi:10.1080/23743603.2017.1326760 |

### library/bench/gronlund-2015-enclave-deliberation.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | frontmatter: librarian_wording_r6 > changed > before | 8 | a population based experiment with a pre test | tokens | abstract: https://api.openalex.org/works/doi:10.1007/s11109-015-9304-x; full text: https://link.springer.com/article/10.1007/s11109-015-9304-x?error=cookies_not_supported&code=ea94f130-424c-4830-8293-8fcf4b8043de |
| 50 | body: Key findings | 7 | in like minded and mixed groups the | tokens | full text: https://link.springer.com/article/10.1007/s11109-015-9304-x?error=cookies_not_supported&code=ea94f130-424c-4830-8293-8fcf4b8043de |

### library/frontier-2020s/grossmann-2023-societal-change-forecasts.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 44 | body: Key findings | 7 | domain were interdisciplinary used simpler models and | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-022-01517-1%22&resultType=core&format=json; full text: https://www.nature.com/articles/s41562-022-01517-1?error=cookies_not_supported&code=0c53ae2f-4597-493a-9770-40f76837e3ec |

### library/frontier-2020s/gruning-2026-nextdoor-filtering.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 61 | frontmatter: review_r6sign > fixes | 9 | in under 1 of the instances it was shown | tokens | full text: https://arxiv.org/pdf/2607.21853 |

### library/frontier-2020s/gu-2025-collective-oscillations.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 47 | body: Key findings | 8 | at the onset of the love parade disaster | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11798876&retmode=xml |

### library/bench/guess-2019-fake-news-facebook.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 9 | users over 65 shared nearly seven times as many | tokens | abstract: https://api.openalex.org/works/doi:10.1126/sciadv.aau4586; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6326755&retmode=xml |
| 46 | body: Key findings | 8 | sharing articles from fake news domains was a | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6326755&retmode=xml |

### library/frontier-2020s/guess-2020-untrustworthy-websites.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | body: Key findings | 7 | with strong preferences for pro attitudinal information | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-020-0833-x%22&resultType=core&format=json; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7239673&retmode=xml |

### library/frontier-2020s/guess-2021-online-media-diets.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 45 | frontmatter: librarian_wording_r6b > changed > before | 7 | in 2015 and roughly 50 in 2016 | tokens | abstract: https://api.openalex.org/works/doi:10.1111/ajps.12589 |

### library/core-50/guess-2023-reshares.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: librarian_wording_r6 > changed > before | 7 | on facebook during the 2020 us election | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.add8424 |

### library/frontier-2020s/hackenburg-2025-scaling-diminishing-returns.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 9 | 720 persuasive messages on 10 us political issues from | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2413443122; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11912392&retmode=xml |

### library/bench/hagger-2010-ego-depletion-meta-analysis.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 7 | depletion on self control task performance significant | tokens | abstract: https://api.openalex.org/works/doi:10.1037/a0019486 |

### library/frontier-2020s/haghani-2023-swiss-cheese-crowd-safety.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | frontmatter: librarian_wording_r6 > changed > before | 7 | deaths and severe injuries in crowded spaces | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.ssci.2023.106292 |

### library/frontier-2020s/haidt-2026-social-media-harm.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Key findings | 7 | direct harms such as sextortion and cyberbullying | tokens | full text: https://www.worldhappiness.report/ed/2026/social-media-is-harming-adolescents-at-a-scale-large-enough-to-cause-changes-at-the-population-level/ |
| 30 | body: Key findings | 7 | indirect harms such as depression and anxiety | tokens | full text: https://www.worldhappiness.report/ed/2026/social-media-is-harming-adolescents-at-a-scale-large-enough-to-cause-changes-at-the-population-level/ |

### library/bench/hampton-2014-social-media-spiral.md (6)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Method | 7 | in person and online settings and their | tokens | full text: https://www.pewresearch.org/internet/2014/08/26/social-media-and-the-spiral-of-silence/ |
| 32 | body: Key findings | 12 | 42 of facebook and twitter users were willing to post about it | tokens | full text: https://www.pewresearch.org/internet/2014/08/26/social-media-and-the-spiral-of-silence/ |
| 33 | body: Key findings | 8 | 0 3 were willing to post about it | tokens | full text: https://www.pewresearch.org/internet/2014/08/26/social-media-and-the-spiral-of-silence/ |
| 34 | body: Key findings | 12 | were about three times more likely to say they would join a | tokens | full text: https://www.pewresearch.org/internet/2014/08/26/social-media-and-the-spiral-of-silence/ |
| 34 | body: Key findings | 10 | times more likely to say they would join a conversation | tokens | full text: https://www.pewresearch.org/internet/2014/08/26/social-media-and-the-spiral-of-silence/ |
| 35 | body: Key findings | 9 | were about twice as likely to join a discussion | tokens | full text: https://www.pewresearch.org/internet/2014/08/26/social-media-and-the-spiral-of-silence/ |

### library/bench/han-2013-speculative-retail-trading.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 8 | earn significantly negative alpha the average monthly return | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0022109013000100 |

### library/bench/hatfield-1994-emotional-contagion.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 12 | social and developmental psychology history cross cultural psychology experimental psychology and psychopathology | tokens | abstract: https://api.openalex.org/works/doi:10.1017/cbo9781139174138 |

### library/frontier-2020s/heath-2023-reusing-natural-experiments.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 8 | business combination laws and the regulation sho pilot | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.13250 |

### library/bench/helbing-2005-self-organized-pedestrian.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | flow patterns and make them more fluid | tokens | abstract: https://api.openalex.org/works/doi:10.1287/trsc.1040.0108 |

### library/bench/henein-2008-crowds-made-of-people.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 8 | the third demonstration includes a reconstruction of the | tokens | abstract: https://api.openalex.org/works/doi:10.22215/etd/2008-06602; full text: https://carleton.scholaris.ca/server/api/core/bitstreams/7f22ac2c-4a80-4357-b40a-558421de5bbe/content |
| 36 | body: Key findings | 8 | can cause injuries and jamming near the front | tokens | abstract: https://api.openalex.org/works/doi:10.22215/etd/2008-06602; full text: https://carleton.scholaris.ca/server/api/core/bitstreams/7f22ac2c-4a80-4357-b40a-558421de5bbe/content |
| 38 | body: Key findings | 7 | often at the cost of slower movement | tokens | abstract: https://api.openalex.org/works/doi:10.22215/etd/2008-06602; full text: https://carleton.scholaris.ca/server/api/core/bitstreams/7f22ac2c-4a80-4357-b40a-558421de5bbe/content |

### library/bench/henrich-2001-evolution-of-prestige.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 7 | potential models and copy the most successful | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1016%2Fs1090-5138%2800%2900071-4%22&resultType=core&format=json |

### library/frontier-2020s/hirshleifer-2026-ai-opinion-ecosystems.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | frontmatter: review > fixes | 7 | more informative retail order flow and lower | tokens | abstract: https://api.openalex.org/works/doi:10.3386/w34807 |

### library/bench/hollander-2017-normalizing-trust.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | body: Key findings | 10 | did not tend to explain themselves by identifying with science | tokens | abstract: https://api.openalex.org/works/doi:10.1111/bjso.12206 |

### library/frontier-2020s/holliday-2025-depolarization-hard.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Key findings | 8 | 5 4 points on a 101 point scale | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12501179&retmode=xml |

### library/bench/home-office-2006-london-bombings-account.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 7 | between king s cross and russell square | tokens | full text: https://assets.publishing.service.gov.uk/media/5a7c7bc840f0b626628ac62e/1087.pdf |
| 38 | body: Key findings | 9 | a fourth explosion on the upper deck of a | tokens | full text: https://assets.publishing.service.gov.uk/media/5a7c7bc840f0b626628ac62e/1087.pdf |

### library/bench/hopkins-2015-explaining-effervescence.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 9 | a month long hindu pilgrimage festival in north india | tokens | abstract: https://api.openalex.org/works/doi:10.1080/02699931.2015.1015969; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4704436&retmode=xml |
| 29 | body: Key findings | 9 | shared identity had an indirect effect on positive experience | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4704436&retmode=xml |

### library/frontier-2020s/house-financial-services-2022-game-stopped.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | body: Key findings | 8 | value at risk charge of 1 3 billion | tokens | full text (title not confirmed): https://democrats-financialservices.house.gov/uploadedfiles/6.22_hfsc_gs.report_hmsmeetbp.irm.nlrf.pdf |
| 30 | body: Key findings | 9 | an excess capital premium charge of 2 2 billion | tokens | full text (title not confirmed): https://democrats-financialservices.house.gov/uploadedfiles/6.22_hfsc_gs.report_hmsmeetbp.irm.nlrf.pdf |
| 32 | body: Key findings | 7 | to 1 2 billion the next day | tokens | full text (title not confirmed): https://democrats-financialservices.house.gov/uploadedfiles/6.22_hfsc_gs.report_hmsmeetbp.irm.nlrf.pdf |

### library/bench/house-of-commons-1980-bristol-disturbance.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | the chief constable of avon and somerset | tokens | full text: https://api.parliament.uk/historic-hansard/commons/1980/apr/03/bristol-disturbance |

### library/frontier-2020s/house-oversight-2021-astroworld-letter.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Key findings | 7 | the concert continued until live nation stopped | tokens | open page: https://oversightdemocrats.house.gov/news/press-releases/maloney-comer-lead-members-in-launching-bipartisan-investigation-into-live |

### library/frontier-2020s/howell-2020-initial-coin-offerings.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Method | 7 | a sample of more than 1 500 | tokens | abstract: https://api.openalex.org/works/doi:10.1093/rfs/hhz131; open page: https://www.ecgi.global/publications/working-papers/initial-coin-offerings-financing-growth-with-cryptocurrency-token-0 |

### library/bench/hrw-2012-world-report-egypt.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 40 | body: Key findings | 8 | more than 12 000 civilians to military tribunals | tokens | full text: https://www.hrw.org/world-report/2012/country-chapters/egypt |

### library/bench/hsieh-2009-human-stampedes-epidemiology.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | frontmatter: librarian_wording_r6 > changed > before | 8 | in the middle east in developing countries outdoors | tokens | abstract: https://api.openalex.org/works/doi:10.1097/dmp.0b013e3181c5b4ba |

### library/frontier-2020s/huang-2023-ai-persuasion-meta-analysis.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | frontmatter: librarian_wording_r6 > changed > before | 7 | ai and human agency on persuasion outcomes | tokens | abstract: https://api.openalex.org/works/doi:10.1093/joc/jqad024; full text: https://www.psyarxiv.org/files/osf/ehg7n_v1/6/AI_meta_preprint0809.pdf |

### library/frontier-2020s/hull-2021-tics-tiktok.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 8 | that social media may contribute to the spread | tokens | abstract: https://api.openalex.org/works/doi:10.1002/mdc3.13267 |

### library/bench/hung-2001-cascades-replication.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | about which of two states had been | compact | full text: https://s3.us-west-2.amazonaws.com/caltechauthors/72/30/c9f2-aed6-4097-9442-1ba7b3703e4b/data?response-content-type=application%2Foctet-stream&response-content-disposition=attachment%3B%20filename%3DHUNaer01.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIARCVIVNNAKP37N3MU%2F20261220%2Fus-west-2%2Fs3%2Faws4_request&X-Amz-Date=20261220T195143Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=6232d0c1e4ce0e30d6e5153cd428280b7a2e3ccec4c1d0445f05a292ff02dd2c |

### library/frontier-2020s/iacopini-2022-critical-mass-groups.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | frontmatter: librarian_wording_r6 > changed > before | 9 | individuals have a limited propensity to change their views | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s42005-022-00845-y; full text: https://www.nature.com/articles/s42005-022-00845-y.pdf?error=cookies_not_supported&code=fdeacd1d-1303-44fa-b810-a43f2e064143 |

### library/frontier-2020s/ibrahim-2026-tiktok-partisan-skew.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | frontmatter: librarian_wording_r6 > changed > before | 7 | about 7 5 more cross partisan content | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41586-026-10447-1; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13293873&retmode=xml |
| 48 | body: Method | 7 | location in new york texas or georgia | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13293873&retmode=xml |
| 55 | body: Key findings | 7 | than videos supporting one s own side | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13293873&retmode=xml |

### library/frontier-2020s/institute-for-government-2021-lockdown-timeline.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | to stop non essential contact and travel | tokens | full text: https://www.instituteforgovernment.org.uk/sites/default/files/timeline-lockdown-web.pdf |
| 44 | body: Key findings | 8 | planned return to school for primary and secondary | tokens | full text: https://www.instituteforgovernment.org.uk/sites/default/files/timeline-lockdown-web.pdf |

### library/frontier-2020s/ipsos-2020-npr-misinformation-poll.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | with oversamples of black and hispanic americans | tokens | open page: https://www.ipsos.com/en-us/news-polls/npr-misinformation-123020 |
| 31 | body: Method | 9 | a credibility interval of plus or minus 3 3 | tokens | open page: https://www.ipsos.com/en-us/news-polls/npr-misinformation-123020 |
| 35 | body: Key findings | 13 | satan worshipping elites who run a child sex ring are trying to control | tokens | open page: https://www.ipsos.com/en-us/news-polls/npr-misinformation-123020 |
| 37 | body: Key findings | 7 | concerned about the spread of false information | tokens | open page: https://www.ipsos.com/en-us/news-polls/npr-misinformation-123020 |

### library/frontier-2020s/islam-2020-covid-infodemic-public-health.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 10 | illness transmission and mortality 24 control measures 21 treatment and | tokens | abstract: https://api.openalex.org/works/doi:10.4269/ajtmh.20-0812; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7543839&retmode=xml |

### library/bench/jachimowicz-2019-default-effects-meta-analysis.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Method | 7 | a literature search and meta analysis of | tokens | abstract: https://api.openalex.org/works/doi:10.1017/bpp.2018.43; full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/67AF6972CFB52698A60B6BD94B70C2C0/S2398063X1800043Xa.pdf/div-class-title-when-and-why-defaults-influence-decisions-a-meta-analysis-of-default-effects-div.pdf |

### library/frontier-2020s/jahani-2023-long-ties-prosperity.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 7 | with a higher fraction of long ties | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2211062120; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10334764&retmode=xml |
| 34 | body: Key findings | 7 | economic mobility individuals with more long ties | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2211062120; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10334764&retmode=xml |

### library/bench/jegadeesh-2010-do-analysts-herd.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 7 | away from the consensus than when it | tokens | abstract: https://api.openalex.org/works/doi:10.1093/rfs/hhp093 |

### library/bench/johnen-2018-digital-outcry.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 9 | an experiment and a content analysis of user comments | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1461444817741883; full text: https://epub.ub.uni-muenchen.de/66266/1/1461444817741883.pdf |

### library/bench/jones-2017-hillsborough-families.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 8 | on 27 april 2016 the day after the | tokens | open page: https://www.gov.uk/government/publications/hillsborough-stadium-disaster-lessons-that-must-be-learnt |

### library/bench/jordan-2016-third-party-punishment-signal.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | body: Key findings | 8 | in a more trustworthy way than non punishers | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fnature16981%22&resultType=core&format=json |

### library/frontier-2020s/juul-2021-cascade-size-matching.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | methods that control for joint cascade statistics | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2100786118 |
| 32 | frontmatter: librarian_wording_r6 > changed > before | 8 | for videos images news and petitions structural differences | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2100786118 |

### library/bench/kadivar-2018-unarmed-collective-violence.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | 103 non democracies from 1990 to 2004 | compact | abstract: https://api.openalex.org/works/doi:10.1177/2378023118773614 |

### library/frontier-2020s/kalla-2020-exclusionary-attitudes.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Key findings | 15 | reduced exclusionary attitudes for at least four months d 0 08 experiments 2 and ... [+1 tokens] | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0003055419000923 |

### library/bench/kaniasty-1993-support-deterioration.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Method | 12 | social embeddedness perceived support from non kin and perceived support from kin | compact | abstract: https://api.openalex.org/works/doi:10.1037/0022-3514.64.3.395 |

### library/frontier-2020s/karger-2025-forecastbench.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 92 | body: Method | 7 | geometric mean geometric mean of log odds | tokens | full text: https://arxiv.org/pdf/2409.19839 |

### library/frontier-2020s/kasper-2025-ingroup-outgroup-sharing.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | politicians and their followers malign actors and | tokens | abstract: https://api.openalex.org/works/doi:10.1037/xge0001683; full text: https://pure.uva.nl/ws/files/286674184/Do_People_Prefer_to_Share_Political_Information_That_Boosts_Their_Ingroup_or_Derogates_the_Outgroup.pdf |

### library/bench/kassin-2017-killing-kitty-genovese.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 13 | was cited by the us supreme court in miranda v arizona 1966 the | compact | abstract: https://api.openalex.org/works/doi:10.1177/1745691616679465 |

### library/frontier-2020s/katsagounos-2021-superforecasting-reality-check.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | frontmatter: redteam_r7 > reasons | 8 | that more training does not necessarily lead to | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631&retmode=xml |
| 97 | frontmatter: second_key_r7 > checked | 8 | for group b than group a 0 437 | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7333631&retmode=xml |

### library/bench/katz-2006-rediscovering-tarde.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 13 | social networks interpersonal influence diffusion of innovation and the aggregation of public opinion | tokens | abstract: https://api.openalex.org/works/doi:10.1080/10584600600808711; full text: https://repository.upenn.edu/server/api/core/bitstreams/730ae3b9-5e34-43db-9459-060d12a37445/content |

### library/bench/kelley-2013-how-wise-are-crowds.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 12 | cash flow information only passive net buying follows negative returns consistent with | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.12028 |

### library/frontier-2020s/kelly-2025-rushing-to-judgment.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 49 | frontmatter: review_2026_12_19b > checks | 7 | 24 billion of available for sale securities | compact | full text: https://www.chicagofed.org/-/media/publications/working-papers/2025/wp2025-04.pdf |
| 71 | body: Key findings | 7 | 24 billion of available for sale securities | compact | full text: https://www.chicagofed.org/-/media/publications/working-papers/2025/wp2025-04.pdf |

### library/frontier-2020s/kennedy-2023-trust-scientists-decline.md (6)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 45 | body: Key findings | 13 | a fair amount of confidence in scientists to act in the public s | tokens | open page: https://www.pewresearch.org/science/2023/11/14/americans-trust-in-scientists-positive-views-of-science-continue-to-decline/ |
| 49 | body: Key findings | 9 | science has had a mostly positive effect on society | tokens | open page: https://www.pewresearch.org/science/2023/11/14/americans-trust-in-scientists-positive-views-of-science-continue-to-decline/ |
| 50 | body: Key findings | 8 | not too much or no confidence in scientists | tokens | open page: https://www.pewresearch.org/science/2023/11/14/americans-trust-in-scientists-positive-views-of-science-continue-to-decline/ |
| 51 | body: Key findings | 7 | at least a fair amount of confidence | tokens | open page: https://www.pewresearch.org/science/2023/11/14/americans-trust-in-scientists-positive-views-of-science-continue-to-decline/ |
| 52 | body: Key findings | 9 | science has had a mostly positive effect on society | tokens | open page: https://www.pewresearch.org/science/2023/11/14/americans-trust-in-scientists-positive-views-of-science-continue-to-decline/ |
| 57 | body: Replication and critique | 7 | at least a fair amount of confidence | tokens | open page: https://www.pewresearch.org/science/2023/11/14/americans-trust-in-scientists-positive-views-of-science-continue-to-decline/ |

### library/frontier-2020s/kennedy-2026-confidence-scientists-2025-wave.md (5)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Method | 11 | confidence in scientists to act in the public s best interests | tokens | open page: https://www.pewresearch.org/science/2026/01/15/americans-confidence-in-scientists/ |
| 43 | body: Key findings | 8 | have at least a fair amount of confidence | tokens | open page: https://www.pewresearch.org/science/2026/01/15/americans-confidence-in-scientists/ |
| 44 | body: Key findings | 7 | during the first two years of the | tokens | open page: https://www.pewresearch.org/science/2026/01/15/americans-confidence-in-scientists/ |
| 46 | body: Key findings | 9 | 22 percentage points between april 2020 and december 2021 | tokens | open page: https://www.pewresearch.org/science/2026/01/15/americans-confidence-in-scientists/ |
| 50 | body: Key findings | 7 | the us is losing ground in science | compact | open page: https://www.pewresearch.org/science/2026/01/15/do-americans-think-the-country-is-losing-or-gaining-ground-in-science/ |

### library/bench/khan-2016-collective-participation-identity.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 8 | a month long hindu festival in north india | tokens | abstract: https://api.openalex.org/works/doi:10.1111/pops.12260 |

### library/frontier-2020s/kim-2025-correlated-llm-errors.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: review > signoff > fixes | 7 | more accurate models have highly correlated errors | tokens | abstract: https://export.arxiv.org/api/query?id_list=2506.07962; full text: https://arxiv.org/pdf/2506.07962 |

### library/bench/kirilenko-2017-flash-crash.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 9 | audit trail transaction level data for the e mini | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.12498 |
| 36 | body: Key findings | 9 | high frequency traders did not change when prices fell | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.12498 |

### library/frontier-2020s/kirk-2025-relationship-seeking-ai.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 112 | body: Key findings | 8 | emotional conversations showed no difference 0 01 sd | compact | full text: https://arxiv.org/pdf/2512.01991 |

### library/frontier-2020s/klinger-2023-campaigns-uglier.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 10 | 12 countries during the 2014 and 2019 european parliament election | tokens | abstract: https://api.openalex.org/works/doi:10.1080/10584609.2022.2133198 |
| 33 | frontmatter: librarian_wording_r6 > changed > before | 8 | negative emotion negative campaigning dramatization and populist content | tokens | abstract: https://api.openalex.org/works/doi:10.1080/10584609.2022.2133198 |
| 35 | frontmatter: librarian_wording_r6 > changed > before | 8 | negative emotion negative campaigning dramatization and populist content | tokens | abstract: https://api.openalex.org/works/doi:10.1080/10584609.2022.2133198 |
| 37 | frontmatter: librarian_wording_r6 > changed > before | 7 | reactions in 2014 but not in 2019 | tokens | abstract: https://api.openalex.org/works/doi:10.1080/10584609.2022.2133198 |

### library/bench/knuckey-2012-suppressing-protest.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | body: Key findings | 9 | the park in the middle of the night on | tokens | full text: https://hrp.law.harvard.edu/wp-content/uploads/2013/06/suppressing-protest-2.pdf |

### library/frontier-2020s/kogan-2024-cryptos-different.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | the same traders follow a momentum like | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.jfineco.2024.103897 |

### library/frontier-2020s/korea-2023-disaster-safety-act-crowd-duty.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: review > checks | 16 | 재난 및 안전관리 기본법 약칭 재난안전법 시행 2026 7 22 법률 제21313호 2026 1 ... [+2 tokens] | tokens | full text (title not confirmed): https://www.law.go.kr/LSW/lsInfoR.do?lsiSeq=282883&chrClsCd=010202&efYd=20260722&ancYnChk=0; open page (title not confirmed): https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=282883 |

### library/bench/kross-2019-counting-emotion-words.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | data from 4 experience sampling studies of | tokens | abstract: https://api.openalex.org/works/doi:10.1037/emo0000416; full text: https://cris.maastrichtuniversity.nl/ws/files/64271738/Verduyn_2019_Does_Counting_Emotion_Words.pdf |

### library/bench/kumar-2006-retail-sentiment-comovement.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 10 | a database of more than 1 85 million retail investor | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.2006.01063.x |

### library/bench/kumkale-2004-sleeper-effect-meta.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 14 | a meta analysis of the available judgment and memory data on the sleeper effect | tokens | abstract: https://api.openalex.org/works/doi:10.1037/0033-2909.130.1.143 |
| 36 | body: Key findings | 8 | ability or motivation to think about the message | tokens | abstract: https://api.openalex.org/works/doi:10.1037/0033-2909.130.1.143 |

### library/frontier-2020s/kyrychenko-2024-social-identity-ukraine.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 22 | 1 6 million posts from ukrainian news source pages on facebook and twitter and ... [+8 tokens] | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11445580&retmode=xml; abstract: https://api.openalex.org/works/doi:10.1038/s41467-024-52179-8 |
| 31 | body: Method | 8 | mentions in group solidarity and out group hostility | compact | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11445580&retmode=xml; abstract: https://api.openalex.org/works/doi:10.1038/s41467-024-52179-8 |
| 31 | body: Method | 10 | shares likes and other reactions before and after the 2022 | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41467-024-52179-8; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11445580&retmode=xml |
| 34 | body: Key findings | 9 | generally more strongly associated with engagement than negative positive | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41467-024-52179-8; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11445580&retmode=xml |

### library/bench/lederrey-2018-when-sheep-shop.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 16 | a high first rating on one site and a low first rating on the ... [+2 tokens] | tokens | abstract: https://api.openalex.org/works/doi:10.1145/3178876.3186160 |
| 34 | body: Key findings | 7 | on average half a standard deviation higher | tokens | abstract: https://api.openalex.org/works/doi:10.1145/3178876.3186160 |

### library/bench/lee-1991-closed-end-fund-puzzle.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | at a premium or a small discount | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.1991.tb03746.x |

### library/frontier-2020s/lemahieu-2025-social-media-abstinence.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Method | 7 | positive affect negative affect and life satisfaction | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11880199&retmode=xml |
| 32 | body: Key findings | 8 | on positive affect negative affect or life satisfaction | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41598-025-90984-3; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11880199&retmode=xml |

### library/frontier-2020s/leong-2025-sentiment-replication.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 9 | the predictive strength of sentiment indicators can shift or | tokens | abstract: https://api.openalex.org/works/doi:10.1111/ecin.13290 |

### library/bench/leung-2014-systematic-trading-omxh.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Key findings | 7 | large trades by both individuals and institutions | tokens | abstract: https://api.openalex.org/works/doi:10.1093/rof/rft045 |

### library/bench/levine-2008-responsive-bystander.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 7 | the bystander effect is not a generic | tokens | abstract: https://api.openalex.org/works/doi:10.1037/a0012634 |

### library/bench/lewandowsky-2019-science-by-social-media.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 9 | did or did not support the scientific consensus on | tokens | abstract: https://api.openalex.org/works/doi:10.3758/s13421-019-00948-y; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6823293&retmode=xml |

### library/frontier-2020s/liang-2023-vaccine-mobility-107-countries.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | frontmatter: librarian_wording_r6 > changed > before | 8 | in lower income countries up to 7 9 | tokens | abstract: https://api.openalex.org/works/doi:10.7189/jogh.13.06009; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10078856&retmode=xml |

### library/frontier-2020s/liang-2024-seoul-crowd-crush.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | frontmatter: librarian_wording_r6 > changed > before | 9 | average crowd pressure peaked at 1 063 n m | tokens | abstract: https://api.openalex.org/works/doi:10.1371/journal.pone.0306764; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11244771&retmode=xml |

### library/bench/liebst-2019-sources-effervescence.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 8 | of being in a crowd of people the | tokens | abstract: https://api.openalex.org/works/doi:10.15195/v6.a2 |

### library/bench/london-assembly-2006-7-july-review.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 41 | body: Key findings | 7 | 4 000 people were directly caught up | tokens | full text: https://www.london.gov.uk/sites/default/files/gla_migrate_files_destination/archives/assembly-reports-7july-report.pdf |

### library/bench/lorenz-spreen-2019-accelerating-attention.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 9 | google books 100 years movie ticket sales 40 years | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6465266&retmode=xml |
| 34 | body: Key findings | 8 | top 50 for 17 5 hours on average | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6465266&retmode=xml |

### library/frontier-2020s/lu-2023-inoculation-meta.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 27 | frontmatter: librarian_fix > resolved | 7 | misinformation credibility assessment main effect 0 36 | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10498317&retmode=xml |

### library/bench/luo-2018-agenda-setting-meta.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Method | 9 | empirical agenda setting studies published from 1972 to 2015 | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1077699018804500 |

### library/bench/mackenzie-2003-constructing-market.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Key findings | 8 | in the first half of the 20th century | tokens | abstract: https://api.openalex.org/works/doi:10.1086/374404 |

### library/bench/macy-2019-opinion-cascades.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Key findings | 8 | by republicans and opposed by democrats in one | tokens | abstract: https://api.openalex.org/works/doi:10.1126/sciadv.aax0754; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6713491&retmode=xml |

### library/frontier-2020s/mancini-2022-gamestop-consensus.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 8 | the model cannot be validated with available data | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41598-022-17925-2; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9374300&retmode=xml |

### library/bench/mark-2008-cost-interrupted-work.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 8 | openness to experience and need for personal structure | tokens | abstract: https://api.openalex.org/works/doi:10.1145/1357054.1357072 |

### library/frontier-2020s/marks-2025-ingroup-solidarity-crises.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 10 | engagement with 62 118 posts by 484 us partisan accounts | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2512765122; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12415245&retmode=xml |
| 33 | frontmatter: librarian_wording_r6 > changed > before | 10 | out group hostility is typically the dominant predictor of engagement | compact | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2512765122; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12415245&retmode=xml |
| 46 | body: Method | 8 | for in group solidarity and out group hostility | compact | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12415245&retmode=xml; abstract: https://api.openalex.org/works/doi:10.1073/pnas.2512765122 |

### library/bench/martin-2003-source-status-processing.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 9 | when the message argued for a negative personal outcome | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.146 |

### library/bench/martin-2016-limits-prediction.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Method | 7 | information about users content and past performance | tokens | abstract: https://api.openalex.org/works/doi:10.1145/2872427.2883001; full text: https://arxiv.org/pdf/1602.01013 |
| 40 | body: Key findings | 7 | quality or slight variation in quality across | tokens | abstract: https://api.openalex.org/works/doi:10.1145/2872427.2883001; full text: https://arxiv.org/pdf/1602.01013 |

### library/frontier-2020s/matz-2024-generative-ai-personalized-persuasion.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Method | 7 | seven sub studies total n 1 788 | compact | abstract: https://api.openalex.org/works/doi:10.1038/s41598-024-53755-0; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10897294&retmode=xml |

### library/frontier-2020s/mccabe-2024-deplatforming-january-6.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 58 | body: Method | 7 | more than 500 000 active twitter users | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41586-024-07524-8%22&resultType=core&format=json |

### library/bench/mcclure-2017-tulipmania-timing.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 8 | the price boom began in mid november 1636 | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0968565017000154; full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/20BEB345A7BB4BF2E84C07F9077361A1/S0968565017000154a.pdf/div-class-title-explaining-the-timing-of-tulipmania-s-boom-and-bust-historical-context-sequestered-capital-and-market-signals-div.pdf |
| 35 | body: Key findings | 7 | in the first week of february 1637 | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0968565017000154 |

### library/bench/mccombs-1972-agenda-setting.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Key findings | 7 | the media may set the agenda of | tokens | abstract: https://api.openalex.org/works/doi:10.1086/267990 |

### library/bench/mcdougall-1920-group-mind.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 28 | body: Thesis | 7 | above the level of its average member | tokens | full text: https://ia801005.us.archive.org/12/items/groupmindsketcho00mcdouoft/groupmindsketcho00mcdouoft_djvu.txt |

### library/bench/mcgrattan-2004-irving-fisher-right.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 9 | before the crash that fundamentals were strong and the | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.0020-6598.2004.00295.x |

### library/bench/mclean-2016-academic-research-predictability.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 11 | portfolio returns are 26 lower out of sample and 58 lower | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.12365 |
| 38 | body: Key findings | 7 | for predictors with higher in sample returns | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.12365 |
| 39 | body: Key findings | 11 | portfolios concentrated in stocks with high idiosyncratic risk and low liquidity | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.12365 |

### library/bench/mercier-2017-how-gullible.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 7 | gullibility religion demagoguery propaganda political campaigns advertising | tokens | abstract: https://api.openalex.org/works/doi:10.1037/gpr0000111 |

### library/frontier-2020s/mertens-2021-effectiveness-of-nudging.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Key findings | 7 | a moderate publication bias toward positive results | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2107346118; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8740589&retmode=xml |

### library/bench/meyer-2004-protest-opportunities.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | of the political opportunity or political process | tokens | abstract: https://api.openalex.org/works/doi:10.1146/annurev.soc.30.012703.110545 |

### library/bench/mian-2009-mortgage-credit-expansion.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Method | 7 | share of subprime borrowers as of 1996 | tokens | abstract: https://api.openalex.org/works/doi:10.1162/qjec.2009.124.4.1449 |
| 38 | body: Key findings | 7 | in mortgage credit from 2002 to 2005 | tokens | abstract: https://api.openalex.org/works/doi:10.1162/qjec.2009.124.4.1449 |

### library/bench/milgram-1969-drawing-power-crowds.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 7 | a greater proportion of passersby adopted the | compact | abstract: https://api.openalex.org/works/doi:10.1037/h0028070 |

### library/bench/mitchell-2002-limited-arbitrage.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 7 | uncertainty about the distribution of returns and | tokens | abstract: https://api.openalex.org/works/doi:10.1111/1540-6261.00434 |

### library/frontier-2020s/moore-2023-untrustworthy-websites-2020.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 40 | body: Method | 10 | 7 5 million website visits from 1 151 american adults | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-023-01564-2%22&resultType=core&format=json; full text: https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/c11a5dbadecf26432125d375040079d8fa8f50a7a0677699ac6410cfda3a1a87?response-content-disposition=attachment%3B+filename%3D%22Exposure+to+Untrustworthy+Websites+in+the+2020+US+Election_R1_fixed+formatting.pdf%22%3B+filename%2A%3DUTF-8%27%27Exposure%2520to%2520Untrustworthy%2520Websites%2520in%2520the%25202020%2520US%2520Election_R1_fixed%2520formatting.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195419Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=aee9a40762986b500e98f4371f3abc83e6f81d364a251de3f297a9c148182d96 |
| 43 | body: Key findings | 11 | 26 2 of americans were exposed to untrustworthy websites in 2020 | tokens | full text: https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/c11a5dbadecf26432125d375040079d8fa8f50a7a0677699ac6410cfda3a1a87?response-content-disposition=attachment%3B+filename%3D%22Exposure+to+Untrustworthy+Websites+in+the+2020+US+Election_R1_fixed+formatting.pdf%22%3B+filename%2A%3DUTF-8%27%27Exposure%2520to%2520Untrustworthy%2520Websites%2520in%2520the%25202020%2520US%2520Election_R1_fixed%2520formatting.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195419Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=aee9a40762986b500e98f4371f3abc83e6f81d364a251de3f297a9c148182d96; abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-023-01564-2%22&resultType=core&format=json |

### library/bench/mori-2010-asch-without-confederates.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | japanese undergraduates 40 men and 64 women | tokens | abstract: https://api.openalex.org/works/doi:10.1080/00207591003774485 |

### library/frontier-2020s/mrkva-2020-moderating-loss-aversion.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 9 | fuel economy were less loss averse for that attribute | tokens | abstract: https://api.openalex.org/works/doi:10.1002/jcpy.1156 |
| 37 | body: Key findings | 7 | older consumers were more loss averse across | tokens | abstract: https://api.openalex.org/works/doi:10.1002/jcpy.1156 |
| 38 | body: Key findings | 20 | claims that loss aversion is a fallacy or is fully explained by status quo ... [+6 tokens] | tokens | abstract: https://api.openalex.org/works/doi:10.1002/jcpy.1156 |

### library/bench/mueller-2019-russian-interference-report.md (5)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 57 | frontmatter: skeptic_fix_r7 > changed > new | 8 | posts reached at least 29 million us persons | compact | full text: https://www.justice.gov/archives/sco/file/1373816/dl |
| 58 | frontmatter: skeptic_fix_r7 > changed > why | 9 | posts reached at least 29 million u s persons | tokens | full text: https://www.justice.gov/archives/sco/file/1373816/dl |
| 67 | frontmatter: second_key_r7 > checked | 10 | the ira controlled accounts made over 80 000 posts before | tokens | full text: https://www.justice.gov/archives/sco/file/1373816/dl |
| 67 | frontmatter: second_key_r7 > checked | 18 | posts reached at least 29 million u s persons and may have reached an ... [+4 tokens] | tokens | full text: https://www.justice.gov/archives/sco/file/1373816/dl |
| 93 | body: Key findings | 8 | posts reached at least 29 million us persons | compact | full text: https://www.justice.gov/archives/sco/file/1373816/dl |

### library/bench/mullen-1992-ingroup-bias-meta.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 9 | of 137 tests of the in group bias hypothesis | compact | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.2420220202 |

### library/frontier-2020s/muravyev-2025-anomalies-short-sale-costs.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 8 | return is a significant 0 14 per month | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.13501 |
| 36 | body: Key findings | 7 | anomalies are not profitable even before fees | tokens | abstract: https://api.openalex.org/works/doi:10.1111/jofi.13501 |

### library/bench/national-commission-2004-911-report.md (7)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 46 | body: Key findings | 8 | that he would wait to hear from the | tokens | full text: https://www.govinfo.gov/content/pkg/GPO-911REPORT/pdf/GPO-911REPORT.pdf |
| 47 | body: Key findings | 7 | building was safe and that they should | tokens | full text: https://www.govinfo.gov/content/pkg/GPO-911REPORT/pdf/GPO-911REPORT.pdf |
| 49 | body: Key findings | 7 | as a result of the announcement many | tokens | full text: https://www.govinfo.gov/content/pkg/GPO-911REPORT/pdf/GPO-911REPORT.pdf |
| 50 | body: Key findings | 7 | were not part of the fire safety | tokens | full text: https://www.govinfo.gov/content/pkg/GPO-911REPORT/pdf/GPO-911REPORT.pdf |
| 50 | body: Key findings | 7 | her supervisor who was in the group | tokens | full text: https://www.govinfo.gov/content/pkg/GPO-911REPORT/pdf/GPO-911REPORT.pdf |
| 51 | body: Key findings | 7 | could begin an orderly evacuation if conditions | tokens | full text: https://www.govinfo.gov/content/pkg/GPO-911REPORT/pdf/GPO-911REPORT.pdf |
| 52 | body: Key findings | 7 | within 12 minutes of the north tower | compact | full text: https://www.govinfo.gov/content/pkg/GPO-911REPORT/pdf/GPO-911REPORT.pdf |

### library/frontier-2020s/newburn-2021-urban-riot.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | frontmatter: librarian_wording_r6 > changed > before | 7 | proposes a life cycle model of riots | tokens | abstract: https://api.openalex.org/works/doi:10.1146/annurev-criminol-061020-124931 |

### library/bench/ni-2014-ice-bucket-transmissibility.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 7 | 2 1 days median 1 day higher | tokens | abstract: https://api.openalex.org/works/doi:10.1136/bmj.g7185; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4267700&retmode=xml |
| 38 | body: Key findings | 10 | 1 06 to 2 50 adjusted for age and sex | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4267700&retmode=xml |

### library/bench/notturno-2013-soros-popper.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 7 | that economics is an uncertain science and | tokens | abstract: https://api.openalex.org/works/doi:10.1080/1350178x.2013.859412 |

### library/bench/novelli-2013-crowdedness-identification.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 7 | between feeling less crowded and positive emotion | tokens | abstract: https://api.openalex.org/works/doi:10.1371/journal.pone.0078983; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3827307&retmode=xml |

### library/core-50/nyhan-2023-like-minded-sources.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: librarian_wording_r6 > changed > before | 10 | affective polarization ideological extremity candidate evaluations and belief in false | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41586-023-06297-w; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10396953&retmode=xml |

### library/frontier-2020s/oconnell-2021-pandemic-panic-buying-uk.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 8 | fast moving consumer goods in the united kingdom | tokens | abstract: https://api.openalex.org/works/doi:10.1111/1475-5890.12271; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8209877&retmode=xml |

### library/frontier-2020s/odgers-2024-great-rewiring.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 23 | body: Thesis | 12 | children s brains and causing an epidemic of mental illness is not | tokens | full text: https://www.nature.com/articles/d41586-024-00902-2.pdf?error=cookies_not_supported&code=947ac862-74c3-4e6f-9e27-6ddd1860ecbe |

### library/bench/odonnell-2018-professor-priming-rrr.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | performance on a 30 item general knowledge | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1745691618755704 |

### library/bench/ogorman-1986-discovery-pluralistic-ignorance.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 23 | body: Thesis | 12 | floyd h allport and his students daniel katz and richard l schanck | tokens | abstract: https://api.openalex.org/works/doi:10.1002/1520-6696(198610)22:4<333::aid-jhbs2300220405>3.0.co;2-x |

### library/bench/oliver-1985-critical-mass.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Key findings | 7 | the critical mass pays the start up | tokens | abstract: https://api.openalex.org/works/doi:10.1086/228313 |

### library/bench/orben-2019-adolescent-wellbeing-digital-technology.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 10 | between digital technology use and adolescent well being is negative | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-018-0506-1%22&resultType=core&format=json; full text: https://ora.ox.ac.uk/objects/uuid:5d844350-a359-47d3-b10c-4bfb93ce613b/files/m1139efb332d78a15e737adf5b68292a6 |
| 35 | body: Key findings | 10 | at most 0 4 of the variation in well being | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2Fs41562-018-0506-1%22&resultType=core&format=json; full text: https://ora.ox.ac.uk/objects/uuid:5d844350-a359-47d3-b10c-4bfb93ce613b/files/m1139efb332d78a15e737adf5b68292a6 |

### library/frontier-2020s/orben-2022-windows-developmental-sensitivity.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Thesis | 8 | between social media use and life satisfaction is | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8960761&retmode=xml; abstract: https://api.openalex.org/works/doi:10.1038/s41467-022-29296-3 |
| 32 | body: Key findings | 8 | between social media use and life satisfaction is | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8960761&retmode=xml; abstract: https://api.openalex.org/works/doi:10.1038/s41467-022-29296-3 |

### library/core-50/osc-2015-reproducibility.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Key findings | 7 | the 95 confidence interval of the replication | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.aac4716; full text: https://discovery.dundee.ac.uk/ws/files/7385883/RPP_SCIENCE_2015.pdf |

### library/bench/packer-2008-systematic-disobedience.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | of data from eight of milgram s | compact | abstract: https://api.openalex.org/works/doi:10.1111/j.1745-6924.2008.00080.x |
| 34 | body: Key findings | 7 | studies disobedience was most likely at 150 | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1745-6924.2008.00080.x |
| 36 | body: Key findings | 8 | disobedience was not associated with the learner s | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1745-6924.2008.00080.x |
| 37 | body: Key findings | 8 | the experiment as overriding the experimenter s orders | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1745-6924.2008.00080.x |

### library/bench/paez-2015-perceived-emotional-synchrony.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Key findings | 7 | collective identity identity fusion and social integration | tokens | abstract: https://api.openalex.org/works/doi:10.1037/pspi0000014 |

### library/frontier-2020s/papasavva-2022-gospel-according-to-q.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 8 | drops 4 961 unique from six aggregation sites | tokens | full text: https://ojs.aaai.org/index.php/ICWSM/article/download/19330/19102 |

### library/bench/park-2000-groupthink-empirical.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | from 64 four person ad hoc groups | tokens | abstract: https://api.openalex.org/works/doi:10.1002/1099-1379(200012)21:8<873::aid-job56>3.0.co;2-8 |

### library/bench/park-2018-long-range-ties.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 10 | 56 million twitter users and 58 million mobile phone subscribers | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.aau9735 |

### library/bench/peisakhin-2018-russian-television-ukraine.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | frontmatter: librarian_wording_r6 > changed > before | 7 | support for parties and candidates with a | tokens | abstract: https://api.openalex.org/works/doi:10.1111/ajps.12355 |

### library/bench/peplow-2018-public-inquiries-bristol-riot.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 8 | more militant groups and the black youth who | tokens | abstract: https://api.openalex.org/works/doi:10.1093/tcbh/hwx021 |

### library/bench/perry-2019-credibility-incredulity.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Method | 9 | an unpublished study by milgram s assistant taketo murata | tokens | abstract: https://api.openalex.org/works/doi:10.1177/0190272519861952 |
| 35 | body: Key findings | 8 | about the reliability of milgram s questionnaire data | tokens | abstract: https://api.openalex.org/works/doi:10.1177/0190272519861952 |

### library/bench/pew-2011-tea-party-religion.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 9 | and 86 of them voted for republican house candidates | tokens | open page: https://www.pewresearch.org/religion/2011/02/23/tea-party-and-religion/ |
| 37 | body: Key findings | 10 | 86 of registered voters had heard of the tea party | tokens | open page: https://www.pewresearch.org/religion/2011/02/23/tea-party-and-religion/ |
| 39 | body: Key findings | 7 | supporters said government is almost always wasteful | tokens | open page: https://www.pewresearch.org/religion/2011/02/23/tea-party-and-religion/ |

### library/frontier-2020s/pew-2020-qanon-five-facts.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 8 | heard a lot or a little about qanon | tokens | open page: https://www.pewresearch.org/short-reads/2020/11/16/5-facts-about-the-qanon-conspiracy-theories/ |

### library/frontier-2020s/pew-2025-public-trust-government.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 28 | body: Thesis | 13 | who say they trust the government in washington to do what is right | tokens | full text: https://www.pewresearch.org/politics/2025/12/04/public-trust-in-government-1958-2025/ |
| 38 | body: Key findings | 9 | trust reached a three decade high shortly after the | tokens | full text: https://www.pewresearch.org/politics/2025/12/04/public-trust-in-government-1958-2025/ |

### library/bench/pfaff-2003-exit-voice-dynamics.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Method | 14 | data set on migration and protest in the east german revolution of 1989 90 | tokens | abstract: https://api.openalex.org/works/doi:10.1086/378342 |

### library/frontier-2020s/pfander-2025-news-judgements-meta.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: librarian_wording_r6 > changed > before | 7 | 303 effect sizes from 67 experimental articles | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41562-024-02086-1; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12018262&retmode=xml |
| 27 | frontmatter: librarian_wording_r6 > changed > before | 8 | more accurate than false news cohen s d | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41562-024-02086-1; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12018262&retmode=xml |
| 37 | body: Thesis | 7 | true news from fact checked false news | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12018262&retmode=xml |

### library/bench/phillips-2011-explosive-behavior.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 7 | new limit theory for mildly explosive processes | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1468-2354.2010.00625.x |

### library/frontier-2020s/philpot-2020-cctv-intervention.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Method | 10 | the largest systematic study of real life bystander intervention in | tokens | abstract: https://api.openalex.org/works/doi:10.1037/amp0000469 |

### library/frontier-2020s/piccardi-2025-feed-reranking.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | body: Method | 7 | for antidemocratic attitudes and partisan animosity and | tokens | full text: https://arxiv.org/pdf/2411.14652 |

### library/bench/pinckney-2016-nonviolent-discipline.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 8 | thousands of nonviolent and violent actions with a | tokens | open page: https://www.nonviolent-conflict.org/making-or-breaking-nonviolent-discipline-in-civil-resistance-movements/ |
| 37 | body: Key findings | 7 | in an inclusive and non hierarchical way | tokens | open page: https://www.nonviolent-conflict.org/making-or-breaking-nonviolent-discipline-in-civil-resistance-movements/ |

### library/bench/pontiff-1996-costly-arbitrage.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | when interest rates are high these factors | tokens | abstract: https://api.openalex.org/works/doi:10.2307/2946710 |

### library/bench/pooley-2013-invasion-misremembered.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 8 | between hadley cantril the credited author and paul | tokens | open page: https://ijoc.org/index.php/ijoc/article/view/2117 |
| 37 | body: Key findings | 10 | work of lazarsfeld s bureau of applied social research the | tokens | open page: https://ijoc.org/index.php/ijoc/article/view/2117 |

### library/bench/pooley-2013-panic-myth.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 7 | six new york city hospitals six weeks | tokens | full text: https://slate.com/culture/2013/10/orson-welles-war-of-the-worlds-panic-myth-the-infamous-radio-broadcast-did-not-cause-a-nationwide-hysteria.html |

### library/bench/potter-2003-letters-fcc-war-worlds.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | body: Key findings | 8 | the new york times switchboard counted 875 calls | tokens | open page: https://www.archives.gov/publications/prologue/2003/fall/war-of-worlds.html |

### library/bench/pressgrove-2017-what-is-contagious.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 28 | body: Thesis | 7 | social currency triggers emotion practical value public | tokens | abstract: https://api.openalex.org/works/doi:10.1002/nvsm.1586 |

### library/frontier-2020s/prime-ministers-office-2021-step-4.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 7 | the government s four tests for easing | tokens | open page: https://www.gov.uk/government/news/prime-minister-confirms-move-to-step-4; open page: https://www.gov.uk/api/content/government/news/prime-minister-confirms-move-to-step-4 |
| 37 | body: Key findings | 7 | weeks so more adults could be vaccinated | tokens | open page: https://www.gov.uk/government/news/prime-minister-confirms-move-to-step-4; open page: https://www.gov.uk/api/content/government/news/prime-minister-confirms-move-to-step-4 |

### library/frontier-2020s/prollochs-2021-emotions-rumors.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 43 | frontmatter: review > previous > reasons | 7 | calculation of scores for sentiment and emotions | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8608927&retmode=xml |
| 58 | frontmatter: librarian_update > checks | 7 | calculation of scores for sentiment and emotions | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8608927&retmode=xml |
| 73 | body: Method | 7 | calculation of scores for sentiment and emotions | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8608927&retmode=xml |

### library/frontier-2020s/prri-2021-qanon-american-politics.md (4)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Method | 7 | who run a global child sex trafficking | tokens | full text: https://prri.org/research/qanon-conspiracy-american-politics-report/ |
| 35 | body: Method | 12 | will sweep away the elites in power and restore the rightful leaders | tokens | full text: https://prri.org/research/qanon-conspiracy-american-politics-report/ |
| 44 | body: Key findings | 7 | of those who most trust far right | tokens | full text: https://prri.org/research/qanon-conspiracy-american-politics-report/ |
| 44 | body: Key findings | 8 | of those who most trust fox news and | tokens | full text: https://prri.org/research/qanon-conspiracy-american-politics-report/ |

### library/bench/quarantelli-1954-panic.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 12 | data gathered by the disaster team of the national opinion research center | tokens | abstract: https://api.openalex.org/works/doi:10.1086/221536 |

### library/frontier-2020s/rajkumar-2022-weak-ties-causal.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 9 | 2 billion new ties and 600 000 new jobs | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.abl4476 |
| 35 | body: Key findings | 7 | by mutual connections and the weakest ties | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.abl4476 |

### library/frontier-2020s/rathje-2021-outgroup-animosity.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: librarian_wording_r6 > changed > before | 8 | as often as posts about the in group | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2024292118; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8256037&retmode=xml |
| 27 | frontmatter: librarian_wording_r6 > changed > before | 10 | out group language was about 4 8 times as strong | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2024292118; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8256037&retmode=xml |

### library/bench/reicher-1985-psychological-theory-intergroup.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 8 | street disturbances in st pauls bristol in 1980 | tokens | abstract: https://api.openalex.org/works/doi:10.1177/001872678503800206 |

### library/bench/reicher-2001-crowd-dynamics.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 15 | the challenge of crowd psychology classic models of the crowd models of crowd sociality ... [+1 tokens] | tokens | abstract: https://api.openalex.org/works/doi:10.1002/9780470998458.ch8 |

### library/bench/reicher-2007-knowledge-based-policing.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 8 | anti globalisation protests and the euro 2004 football | tokens | abstract: https://api.openalex.org/works/doi:10.1093/police/pam067 |

### library/frontier-2020s/reintgen-kamphuisen-2026-dynamic-norms-meta.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Key findings | 10 | the overall effect of dynamic norms on pro environmental behaviour | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.jenvp.2026.103060 |
| 29 | body: Key findings | 8 | of dynamic norms on pro environmental behaviour is | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.jenvp.2026.103060 |

### library/bench/rennung-2016-synchrony-prosociality-meta.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 8 | synchrony condition with at least one control condition | tokens | abstract: https://api.openalex.org/works/doi:10.1027/2151-2604/a000252; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5137339&retmode=xml |
| 32 | body: Method | 8 | movements or sensations of two or more people | tokens | abstract: https://api.openalex.org/works/doi:10.1027/2151-2604/a000252; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5137339&retmode=xml |

### library/bench/richardson-2013-stock-market-crash-1929.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 40 | body: Key findings | 8 | new york s discount rate reached 6 percent | tokens | full text: https://www.federalreservehistory.org/essays/stock-market-crash-of-1929 |

### library/core-50/richerson-2004-not-by-genes-alone.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | anthropology political science sociology and economics and | tokens | abstract: https://api.openalex.org/works/doi:10.7208/chicago/9780226712130.001.0001 |
| 37 | body: Key findings | 9 | only a darwinian theory of cultural evolution can explain | tokens | abstract: https://api.openalex.org/works/doi:10.7208/chicago/9780226712130.001.0001 |

### library/frontier-2020s/robertson-2023-negativity-news.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 10 | 5 7 million clicks and more than 370 million impressions | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10202797&retmode=xml |
| 36 | body: Key findings | 7 | for a headline of average length each | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41562-023-01538-4; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10202797&retmode=xml |
| 36 | body: Key findings | 7 | the click through rate by 2 3 | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41562-023-01538-4; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10202797&retmode=xml |

### library/bench/romero-2011-hashtag-diffusion.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Key findings | 10 | the first large scale validation of the complex contagion principle | tokens | abstract: https://api.openalex.org/works/doi:10.1145/1963405.1963503 |

### library/frontier-2020s/roos-2024-narratives-economics.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | it must be a sense making story | tokens | abstract: https://api.openalex.org/works/doi:10.1111/joes.12576 |
| 36 | body: Key findings | 8 | from a topic and from other kinds of | tokens | abstract: https://api.openalex.org/works/doi:10.1111/joes.12576 |

### library/frontier-2020s/rose-2023-walmart-lockdown-stringency.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 50 | body: Method | 8 | oxford covid 19 government response tracker stringency index | tokens | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10050284&retmode=xml |

### library/frontier-2020s/ross-arguedas-2022-echo-chambers-review.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 8 | in politically partisan online news echo chambers in | tokens | full text: https://ora.ox.ac.uk/objects/uuid:6e357e97-7b16-450a-a827-a92c93729a08/files/rzw12z639q |
| 36 | body: Key findings | 7 | partisan online news echo chambers in the | tokens | full text: https://ora.ox.ac.uk/objects/uuid:6e357e97-7b16-450a-a827-a92c93729a08/files/rzw12z639q |

### library/bench/rubin-2005-london-bombings-stress.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 39 | body: Key findings | 7 | by mobile phone odds ratio 1 7 | tokens | abstract: https://api.openalex.org/works/doi:10.1136/bmj.38583.728484.3a |

### library/bench/ruck-2019-ira-twitter-polls.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | ira re tweets predicted a one percent | tokens | abstract: https://api.openalex.org/works/doi:10.5210/fm.v24i7.10107 |

### library/bench/salganik-2009-web-experiments-cultural-markets.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 11 | 2 930 participants listened to rated and downloaded 48 songs by | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1756-8765.2009.01030.x |

### library/frontier-2020s/salvi-2025-conversational-persuasiveness-gpt4.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 8 | topic of low medium or high opinion strength | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41562-025-02194-6; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12367540&retmode=xml |
| 32 | frontmatter: librarian_wording_r6 > changed > before | 11 | odds of higher post debate agreement 95 confidence interval 26 0 | tokens | abstract: https://api.openalex.org/works/doi:10.1038/s41562-025-02194-6; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12367540&retmode=xml |

### library/bench/satyanath-2017-bowling-for-fascism.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Method | 8 | in 229 towns and cities in interwar germany | tokens | abstract: https://api.openalex.org/works/doi:10.1086/690949 |

### library/bench/saudi-moh-2015-mina-statements.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 8 | state of emergency was declared at 9 am | tokens | open page (title not confirmed): https://www.moh.gov.sa/en/ministry/mediacenter/news/pages/news-2015-09-24-007.aspx |

### library/bench/scharfstein-1990-herd-behavior-investment.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Key findings | 7 | the model to corporate investment the stock | tokens | open page: https://econpapers.repec.org/article/aeaaecrev/v_3a80_3ay_3a1990_3ai_3a3_3ap_3a465-79.htm |

### library/bench/schkade-2010-deliberation-extremism.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 9 | two deliberative exercises one among self identified liberals and | tokens | abstract: https://api.openalex.org/works/doi:10.1080/08913811.2010.508634 |
| 35 | body: Key findings | 7 | participants views became more extreme after deliberation | tokens | abstract: https://api.openalex.org/works/doi:10.1080/08913811.2010.508634 |

### library/bench/schularick-2012-credit-booms-gone-bust.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 40 | body: Key findings | 8 | in the second half of the twentieth century | tokens | abstract: https://api.openalex.org/works/doi:10.1257/aer.102.2.1029 |

### library/frontier-2020s/schultz-2024-short-squeezes.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 7 | for most stocks the probability of a | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0022109022001533; full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/63F30135D28474EEFE7AC0C47967FE98/S0022109022001533a.pdf/div-class-title-short-squeezes-and-their-consequences-div.pdf |
| 37 | body: Key findings | 7 | trading costs from squeezes are high and | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0022109022001533; full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/63F30135D28474EEFE7AC0C47967FE98/S0022109022001533a.pdf/div-class-title-short-squeezes-and-their-consequences-div.pdf |

### library/bench/scraton-2013-legacy-hillsborough.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 7 | crush at an fa cup semi final | tokens | abstract: https://api.openalex.org/works/doi:10.1177/0306396813499488 |

### library/bench/selb-2018-hitler-speeches.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | use a semi parametric difference in differences | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0003055418000424 |

### library/frontier-2020s/shen-2021-self-censorship.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 9 | can be compared across countries over time and across | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0007123419000735; full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BC47657718E97A0BBED98CC391F06F88/S0007123419000735a.pdf/div-class-title-in-search-of-self-censorship-div.pdf |

### library/bench/sheppard-2006-panic-prone-public.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 7 | the public is not prone to panic | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1057%2Fpalgrave.jphp.3200083%22&resultType=core&format=json |
| 37 | body: Key findings | 7 | and acts of commission such as taking | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1057%2Fpalgrave.jphp.3200083%22&resultType=core&format=json |

### library/bench/shleifer-1997-limits-of-arbitrage.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | body: Key findings | 7 | are likely to appear and why arbitrage | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1540-6261.1997.tb03807.x |

### library/bench/sigelman-1986-birg-replication.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 8 | for winning and losing candidates for public office | tokens | abstract: https://api.openalex.org/works/doi:10.2307/2786860 |

### library/bench/simon-1998-collective-identification.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | the older people s movement in germany | tokens | abstract: https://api.openalex.org/works/doi:10.1037/0022-3514.74.3.646 |
| 32 | body: Method | 7 | the gay movement in the united states | tokens | abstract: https://api.openalex.org/works/doi:10.1037/0022-3514.74.3.646 |

### library/frontier-2020s/simon-2021-autopsy-of-a-metaphor.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 8 | information does not spread like a virus and | tokens | abstract: https://api.openalex.org/works/doi:10.1177/14614448211031908 |

### library/bench/sjoberg-2006-meaning-of-affect.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 11 | severity of consequences emerges as a major factor in perceived risk | tokens | abstract: https://api.openalex.org/works/doi:10.1080/13669870500446068 |

### library/bench/snow-1986-frame-alignment.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Method | 11 | field research on two religious movements the peace movement and several | tokens | abstract: https://api.openalex.org/works/doi:10.2307/2095581 |
| 37 | body: Key findings | 10 | frame bridging frame amplification frame extension and frame transformation the | tokens | abstract: https://api.openalex.org/works/doi:10.2307/2095581 |

### library/bench/sohn-2017-ice-bucket-delivers.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 7 | who had a large social media following | tokens | full text: https://www.nature.com/articles/550S113a.pdf?error=cookies_not_supported&code=04beaceb-dba4-4913-93ee-efd180d99827 |

### library/bench/sperber-2010-epistemic-vigilance.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 8 | philosophy linguistics cognitive psychology and the social sciences | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1468-0017.2010.01394.x; full text: https://discovery.ucl.ac.uk/id/eprint/1331363/1/Wilson_Epistemic%20Vigilance%20revised%20final.pdf |

### library/frontier-2020s/spiro-2026-oracles-fingerprint.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Thesis | 7 | human biases rather than creating new ones | tokens | full text: https://arxiv.org/pdf/2605.00844 |

### library/bench/ssci-2019-russian-social-media.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: review > fixes | 9 | over 61 500 facebook posts 116 000 instagram posts | tokens | full text: https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-documents-report-volume2.pdf |
| 48 | frontmatter: recheck_r7 > checked | 9 | over 61 500 facebook posts 116 000 instagram posts | tokens | full text: https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-documents-report-volume2.pdf |

### library/frontier-2020s/steffens-2021-leader-prototypicality.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 7 | a moderate to large effect of prototypicality | tokens | abstract: https://api.openalex.org/works/doi:10.1177/2041386620962569 |

### library/frontier-2020s/sternisko-2021-national-narcissism.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | frontmatter: librarian_wording_r6 > changed > before | 7 | and less support for public health policies | tokens | abstract: https://api.openalex.org/works/doi:10.1177/01461672211054947 |

### library/bench/stott-2008-tackling-hooliganism.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 9 | in large part to the non paramilitary policing style | tokens | abstract: https://api.openalex.org/works/doi:10.1037/a0013419 |

### library/bench/stott-2018-normative-dimensions-riot.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 9 | rioting in the london borough of haringey in 2011 | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.2376 |
| 31 | body: Method | 7 | a thematic analysis of 41 interview accounts | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.2376 |
| 34 | body: Key findings | 8 | from collective attacks on police targets to looting | tokens | abstract: https://api.openalex.org/works/doi:10.1002/ejsp.2376 |

### library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 56 | frontmatter: review_r6sign > checked | 9 | seen engagement rate with toxicity engagement rate with political | tokens | full text: https://arxiv.org/pdf/2603.19626 |
| 92 | body: Key findings | 9 | in the gap between in party and out party | compact | full text: https://arxiv.org/pdf/2603.19626 |

### library/frontier-2020s/sun-2023-mental-health-134-cohorts.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | frontmatter: librarian_wording_r6 > changed > before | 7 | high risk of bias in many studies | tokens | abstract: https://api.openalex.org/works/doi:10.1136/bmj-2022-074224; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9992728&retmode=xml |
| 39 | frontmatter: librarian_wording_r6 > changed > before | 8 | high risk of bias in many studies and | tokens | abstract: https://api.openalex.org/works/doi:10.1136/bmj-2022-074224; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9992728&retmode=xml |

### library/frontier-2020s/sutin-2022-personality-change-pandemic.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 7 | about one tenth of a standard deviation | tokens | abstract: https://api.openalex.org/works/doi:10.1371/journal.pone.0274542; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9518853&retmode=xml |

### library/bench/swann-2009-identity-fusion.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 13 | were more willing to fight or die for the group than non fused | compact | abstract: https://api.openalex.org/works/doi:10.1037/a0013668 |

### library/frontier-2020s/tay-2026-short-format-claims.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Method | 8 | outcome in a setting and time frame where | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.metip.2026.100286 |

### library/frontier-2020s/terren-2021-echo-chambers-systematic-review.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: librarian_wording_r6 > changed > before | 7 | that found clear evidence of echo chambers | tokens | abstract: https://api.openalex.org/works/doi:10.12840/issn.2255-4165.028 |

### library/bench/tewari-2012-mass-gatherings-wellbeing.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | well being and symptoms of ill health | tokens | abstract: https://api.openalex.org/works/doi:10.1371/journal.pone.0047291; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3474838&retmode=xml |

### library/frontier-2020s/thomas-2023-disrupting-hate-deplatforming.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 76 | body: Method | 9 | placebo tests on the last two pre treatment periods | compact | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10268571&retmode=xml |

### library/frontier-2020s/thorp-2024-context-matters.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | body: Key findings | 9 | time on the site but did not substantially change | tokens | abstract: https://api.openalex.org/works/doi:10.1126/science.adt2983 |

### library/bench/tucker-2011-popularity-information-field.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 7 | a website that lists wedding service vendors | tokens | abstract: https://api.openalex.org/works/doi:10.1287/mnsc.1110.1312 |
| 34 | body: Key findings | 8 | more visits than equally popular broad appeal vendors | tokens | abstract: https://api.openalex.org/works/doi:10.1287/mnsc.1110.1312 |

### library/bench/tufekci-2012-tahrir-participation.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | body: Thesis | 7 | information the regime could not easily control | tokens | abstract: https://api.openalex.org/works/doi:10.1111/j.1460-2466.2012.01629.x |

### library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md (7)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_fix_r7 > opened | 8 | with at least a fair amount of confidence | tokens | full text: https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ |
| 66 | frontmatter: librarian_fix_r7b > read_from_text | 10 | with and without a four year degree have strong confidence | tokens | full text: https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ |
| 96 | frontmatter: recheck_r7b > observation | 7 | differences in confidence by race and ethnicity | tokens | full text: https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ |
| 114 | body: Key findings | 18 | a great deal or a fair amount of confidence in scientists to act in ... [+4 tokens] | tokens | full text: https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ |
| 114 | body: Key findings | 14 | fair amount of confidence in scientists to act in the public s best interests | tokens | full text: https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ |
| 121 | body: Key findings | 8 | views on scientists judgment and role in policymaking | tokens | full text: https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ |
| 128 | body: Replication and critique | 7 | at least a fair amount of confidence | tokens | full text: https://www.pewresearch.org/science/2024/11/14/public-trust-in-scientists-and-views-on-their-role-in-policymaking/ |

### library/frontier-2020s/us-house-2020-hres-1154-qanon.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 16 | with high confidence that fringe political conspiracy theories including qanon very likely motivate some ... [+2 tokens] | tokens | open page (title not confirmed): https://www.govinfo.gov/content/pkg/BILLS-116hres1154eh/html/BILLS-116hres1154eh.htm |
| 38 | body: Key findings | 7 | removed or blocked qanon groups and content | tokens | open page (title not confirmed): https://www.govinfo.gov/content/pkg/BILLS-116hres1154eh/html/BILLS-116hres1154eh.htm |

### library/frontier-2020s/us-senate-2021-capitol-attack-security-review.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 38 | body: Key findings | 9 | at 2 13 p m two minutes after rioters | tokens | full text: https://www.rules.senate.gov/imo/media/doc/Jan%206%20HSGAC%20Rules%20Report.pdf |

### library/bench/vakili-2016-mina-news-discourse.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | 24 news reports from the two countries | tokens | abstract: https://api.openalex.org/works/doi:10.18869/acadpub.ijal.19.1.207 |

### library/frontier-2020s/valgardsson-2025-crisis-political-trust.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: librarian_wording_r6 > changed > before | 9 | trust in implementing institutions has been stable or rising | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0007123424000498; full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7EF4EDA709F27C691380CFC1BCECF6B8/S0007123424000498a.pdf/div-class-title-a-crisis-of-political-trust-global-trends-in-institutional-trust-from-1958-to-2019-div.pdf |
| 38 | frontmatter: librarian_wording_r6b > changed > before | 10 | by 50 projects in 143 countries between 1958 and 2019 | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s0007123424000498; full text: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7EF4EDA709F27C691380CFC1BCECF6B8/S0007123424000498a.pdf/div-class-title-a-crisis-of-political-trust-global-trends-in-institutional-trust-from-1958-to-2019-div.pdf |

### library/bench/van-den-bulte-2004-contagion-income-heterogeneity.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 34 | body: Key findings | 7 | products with competing standards have a higher | tokens | abstract: https://api.openalex.org/works/doi:10.1287/mksc.1040.0054 |

### library/bench/van-dick-2018-identity-leadership-global.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Method | 8 | identification trust in the leader job satisfaction innovative | tokens | abstract: https://api.openalex.org/works/doi:10.1111/joop.12223 |

### library/bench/vanzomeren-2008-simca.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | frontmatter: librarian_wording_r6 > changed > before | 7 | non affective injustice and non politicized identity | tokens | abstract: https://api.openalex.org/works/doi:10.1037/0033-2909.134.4.504 |

### library/frontier-2020s/vilanova-2025-astroworld-blame.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | frontmatter: librarian_wording_r6 > changed > before | 10 | the festival s coverage in 11 major news and popular | tokens | abstract: https://api.openalex.org/works/doi:10.1080/15295036.2025.2533469 |
| 44 | frontmatter: librarian_wording_r6b > changed > before | 8 | 50 000 attendees and injured thousands of others | tokens | abstract: https://api.openalex.org/works/doi:10.1080/15295036.2025.2533469 |

### library/frontier-2020s/vohs-2021-ego-depletion-multisite.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 35 | body: Key findings | 8 | 4 times more likely under the null than | tokens | abstract: https://api.openalex.org/works/doi:10.1177/0956797621989733 |

### library/bench/voigtlander-2015-nazi-indoctrination.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 29 | body: Thesis | 8 | germans who grew up under the nazi regime | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.1414822112 |
| 37 | body: Key findings | 10 | more negative among those born in the 1920s and 1930s | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.1414822112 |

### library/bench/von-rueden-2016-status-reproductive-success.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 7 | from 46 studies in 33 nonindustrial societies | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.1606800113 |
| 26 | body: Method | 8 | mating success wife quality fertility offspring mortality and | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.1606800113 |
| 32 | body: Key findings | 16 | offspring mortality only in polygynous societies r 0 08 and with wife quality only ... [+2 tokens] | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.1606800113 |

### library/bench/wagenmakers-2016-facial-feedback-rrr.md (3)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 26 | body: Method | 12 | the difference in funniness ratings between the smile and pout conditions the | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1745691616674458 |
| 29 | body: Key findings | 9 | difference of 0 82 units on a 10 point | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1745691616674458 |
| 30 | body: Key findings | 8 | 0 03 units with a 95 confidence interval | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1745691616674458 |

### library/frontier-2020s/wan-2025-reach-reinforcement.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 11 | by a 5 margin in only 22 of the parameter space | tokens | abstract: https://api.openalex.org/works/doi:10.1073/pnas.2422892122; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12280932&retmode=xml |

### library/bench/watts-1998-small-world-networks.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 11 | elegans the power grid of the western united states and the | tokens | abstract: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1038%2F30918%22&resultType=core&format=json |

### library/bench/weng-2013-virality-community.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 30 | body: Key findings | 9 | a few viral memes spread across many communities like | tokens | abstract: https://api.openalex.org/works/doi:10.1038/srep02522; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3755286&retmode=xml |

### library/bench/wermers-1999-mutual-fund-herding.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 37 | body: Key findings | 8 | by growth oriented funds stocks that herds buy | tokens | abstract: https://api.openalex.org/works/doi:10.1111/0022-1082.00118 |

### library/frontier-2020s/westgate-2023-pandemic-boredom.md (2)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: review > checks | 7 | the research group but not formally preregistered | tokens | full text: https://www.psyarxiv.org/files/osf/78kma_v1/3/Psycorona.Boredom.preprint.pdf |
| 36 | frontmatter: review > fixes | 7 | small and not robust to analytic choices | tokens | full text: https://www.psyarxiv.org/files/osf/78kma_v1/3/Psycorona.Boredom.preprint.pdf |

### library/frontier-2020s/who-2020-situation-report-13-infodemic.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 7 | data as reported by 2 february 2020 | tokens | full text: https://www.who.int/docs/default-source/coronaviruse/situation-reports/20200202-sitrep-13-ncov-v3.pdf |

### library/bench/williamson-2011-tea-party-remaking.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 40 | body: Key findings | 8 | a mixed record in the november general election | tokens | abstract: https://api.openalex.org/works/doi:10.1017/s153759271000407x |

### library/bench/windrum-2007-empirical-validation-abm.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 11 | indirect calibration the werker brenner approach and the history friendly approach | tokens | full text: https://www.jasss.org/10/2/8.html |

### library/frontier-2020s/wolf-2025-online-experience-sharing.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 25 | frontmatter: librarian_wording_r6 > changed > before | 12 | watched a video on a shared screen together with pre recorded partners | tokens | abstract: https://api.openalex.org/works/doi:10.5817/cp2025-1-3; full text: https://cyberpsychology.eu/article/download/38751/33882 |

### library/bench/wulff-2018-description-experience-meta.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 32 | body: Method | 7 | the sampling paradigm of decisions from experience | tokens | abstract: https://api.openalex.org/works/doi:10.1037/bul0000115 |

### library/bench/yamagishi-2008-shared-group-membership.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | body: Method | 12 | a dictator game experiment with two conditions in the common knowledge condition | tokens | abstract: https://api.openalex.org/works/doi:10.1177/1043463107085442 |

### library/bench/yanagizawa-drott-2014-propaganda-rwanda.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: librarian_wording_r6 > changed > before | 11 | the broadcasts had a significant effect on participation in killings by | tokens | abstract: https://api.openalex.org/works/doi:10.1093/qje/qju020 |

### library/frontier-2020s/yang-2024-crowd-disaster-database.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | frontmatter: librarian_wording_r6b > changed > before | 7 | 293 crowd disasters from 1989 to 2021 | tokens | abstract: https://api.openalex.org/works/doi:10.1016/j.ijdrr.2024.104653 |

### library/frontier-2020s/yudkin-2022-transformative-mass-gatherings.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 33 | body: Method | 9 | 6 field studies and 22 online follow up studies | compact | abstract: https://api.openalex.org/works/doi:10.1038/s41467-022-29600-1; full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9142525&retmode=xml |

### library/bench/zadrozny-2018-three-conspiracy-theorists-qanon.md (1)

| line | section | tokens | shared run | found by | matched |
|---|---|---|---|---|---|
| 36 | body: Key findings | 9 | two moderators of the 4chan board where q posted | tokens | full text: https://www.nbcnews.com/tech/tech-news/how-three-conspiracy-theorists-took-q-sparked-qanon-n900531 |

## Quote-rule hits

Rule 3: at most one quote per source, under 15 words. Listed: notes with more than one distinct matched quote of 5 or more words, or a quote with 15 or more words from the source. A quote matches when half or more of its words sit in runs shared with the source. Two quotes of the same passage count once.

### library/frontier-2020s/chen-2023-youtube-subscriptions.md

Why: 2 distinct quoted spans of 5 or more words match the source (the rule breaks only when frontmatter quotes are counted).

| line | section | quote words | shared words | longest shared run | matched |
|---|---|---|---|---|---|
| 33 | frontmatter: redteam_r6 > reasons > contradicted_by | 7 | 7 | gender and racial resentment these viewers often | abstract: https://api.openalex.org/works/doi:10.1126/sciadv.add8080 |
| 37 | frontmatter: redteam_r6 > also_missing | 5 | 5 | social media extremism and radicalization | full text: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10468121&retmode=xml |

### library/frontier-2020s/kakhbod-2023-finfluencers.md

Why: 2 distinct quoted spans of 5 or more words match the source (the rule breaks only when frontmatter quotes are counted).

| line | section | quote words | shared words | longest shared run | matched |
|---|---|---|---|---|---|
| 33 | frontmatter: review > fixes | 5 | 5 | a popular stock picking platform | abstract: https://api.crossref.org/works/10.2139/ssrn.4428232 |
| 50 | frontmatter: redteam_round2 > fixes | 8 | 5 | tweet level data from a | abstract: https://api.crossref.org/works/10.2139/ssrn.4428232 |

### library/frontier-2020s/kim-2025-correlated-llm-errors.md

Why: a matched quote of 15 or more words (longest: 15) (the rule breaks only when frontmatter quotes are counted).

| line | section | quote words | shared words | longest shared run | matched |
|---|---|---|---|---|---|
| 42 | frontmatter: redteam_r7 > reasons | 14 | 8 | more accurate models have highly correlated errors even | abstract: https://export.arxiv.org/api/query?id_list=2506.07962 |
| 42 | frontmatter: redteam_r7 > reasons | 8 | 8 | more accurate models have highly correlated errors even | abstract: https://export.arxiv.org/api/query?id_list=2506.07962 |
| 42 | frontmatter: redteam_r7 > reasons | 15 | 15 | larger and more accurate models have highly correlated errors even with distinct architectures and ... [+1 tokens] | abstract: https://export.arxiv.org/api/query?id_list=2506.07962 |

### library/bench/mueller-2019-russian-interference-report.md

Why: 2 distinct quoted spans of 5 or more words match the source (the rule breaks only when frontmatter quotes are counted).

| line | section | quote words | shared words | longest shared run | matched |
|---|---|---|---|---|---|
| 67 | frontmatter: second_key_r7 > checked | 6 | 6 | at least 29 million us persons | full text: https://www.justice.gov/archives/sco/file/1373816/dl |
| 68 | frontmatter: second_key_r7 > checked | 6 | 6 | posts reached at least 29 million | full text: https://www.justice.gov/archives/sco/file/1373816/dl |

### library/frontier-2020s/velez-2026-stealth-ai-persuasion.md

Why: 3 distinct quoted spans of 5 or more words match the source (body quotes alone break the rule).

| line | section | quote words | shared words | longest shared run | matched |
|---|---|---|---|---|---|
| 60 | frontmatter: review_r6sign > checked | 6 | 6 | our chatbot struggled at both steps | full text: https://arxiv.org/pdf/2611.36730 |
| 80 | body: Key findings | 5 | 5 | how much persuasion was delivered | full text: https://arxiv.org/pdf/2611.36730 |
| 84 | body: Key findings | 6 | 6 | our chatbot struggled at both steps | full text: https://arxiv.org/pdf/2611.36730 |
| 92 | body: Key findings | 5 | 5 | how stealth persuasion was perceived | full text: https://arxiv.org/pdf/2611.36730 |

### library/frontier-2020s/welch-2022-robinhood-crowd.md

Why: 2 distinct quoted spans of 5 or more words match the source (the rule breaks only when frontmatter quotes are counted).

| line | section | quote words | shared words | longest shared run | matched |
|---|---|---|---|---|---|
| 31 | frontmatter: redteam_round4 > fixes | 10 | 9 | toward stocks with high past share volume and dollar | abstract: https://api.openalex.org/works/doi:10.1111/jofi.13128 |
| 31 | frontmatter: redteam_round4 > fixes | 7 | 7 | had both good timing and good alpha | abstract: https://api.openalex.org/works/doi:10.1111/jofi.13128 |

## Exempt runs

| note | line | section | class | tokens | shared run | matched |
|---|---|---|---|---|---|---|
| library/frontier-2020s/abels-2025-hybrid-human-llm-crowds.md | 33 | frontmatter: review_r6sign > checked | numbers | 11 | 0 652 0 611 0 641 0 654 0 678 weightedaverage | fulltext |
| library/frontier-2020s/abels-2025-hybrid-human-llm-crowds.md | 33 | frontmatter: review_r6sign > checked | numbers | 10 | 0 701 0 749 0 777 0 752 0 813 | fulltext |
| library/frontier-2020s/agostini-2021-collective-action-meta.md | 32 | frontmatter: librarian_wording_r6b > changed > before | numbers | 10 | 1 235 effects from 403 samples total n 123 707 | abstract, fulltext |
| library/frontier-2020s/alkalai-tavori-2026-disaster-myths-responders.md | 34 | frontmatter: librarian_wording_r6 > changed > before | names | 7 | scopus pubmed jstor sciencedirect and google scholar | abstract, fulltext |
| library/frontier-2020s/allcott-2024-deactivation-2020-election.md | 64 | frontmatter: librarian_fix_r6s > confirmed | numbers | 11 | 0 026 units p 0 015 q 0 076 95 ci | fulltext |
| library/frontier-2020s/allcott-2024-deactivation-2020-election.md | 74 | frontmatter: librarian_fix_r6s > changed > after | numbers | 11 | 0 026 units p 0 015 q 0 076 95 ci | fulltext |
| library/frontier-2020s/allcott-2024-deactivation-2020-election.md | 111 | body: Key findings | numbers | 11 | 0 026 units p 0 015 q 0 076 95 ci | fulltext |
| library/bench/andersen-2014-vpin-dispute.md | 26 | body: Method | names | 7 | easley lopez de prado and o hara | abstract, fulltext |
| library/bench/andersen-2014-vpin-dispute.md | 36 | body: Replication and critique | names | 7 | easley lopez de prado and o hara | abstract, fulltext |
| library/frontier-2020s/asimovic-2021-facebook-deactivation-bosnia.md | 26 | frontmatter: review > checked | numbers | 9 | 0 21 sd se 0 112 p 0 10 | fulltext |
| library/frontier-2020s/asimovic-2021-facebook-deactivation-bosnia.md | 26 | frontmatter: review > checked | numbers | 9 | 0 37 sd se 0 108 p 0 01 | fulltext |
| library/bench/averill-2005-wtc-occupant-behavior.md | 39 | body: Key findings | numbers | 9 | in wtc 2 at 8 46 30 a m | fulltext |
| library/frontier-2020s/becker-2021-crowd-classification.md | 64 | frontmatter: librarian_fix_r6l2 > opened | reference | 17 | 2015 the power of social influence on estimation accuracy j behav decis mak 28 ... [+3 tokens] | fulltext |
| library/frontier-2020s/becker-2021-crowd-classification.md | 82 | frontmatter: review_r6sign2 > checked | reference | 23 | gurcay b mellers ba baron j 2015 the power of social influence on estimation ... [+9 tokens] | fulltext |
| library/frontier-2020s/beknazar-yuzbashev-2025-toxic-content-engagement.md | 26 | frontmatter: review > checks | numbers | 7 | 2 3 and 0 5 ad impressions | fulltext |
| library/frontier-2020s/beknazar-yuzbashev-2026-toxicity-mental-health.md | 28 | frontmatter: review > confirmed | numbers | 12 | 0 151 0 051 0 158 0 051 0 121 0 047 | fulltext |
| library/frontier-2020s/beknazar-yuzbashev-2026-toxicity-mental-health.md | 31 | frontmatter: review > confirmed | numbers | 7 | s e 0 05 p 0 0030 | fulltext |
| library/frontier-2020s/beknazar-yuzbashev-2026-toxicity-mental-health.md | 45 | frontmatter: review_fulltext_fail > confirmed | numbers | 7 | s e 0 05 p 0 0030 | fulltext |
| library/frontier-2020s/beknazar-yuzbashev-2026-toxicity-mental-health.md | 106 | body: Key findings | numbers | 7 | s e 0 05 p 0 0030 | fulltext |
| library/frontier-2020s/bentall-2021-pandemic-buying.md | 25 | frontmatter: review > notes | numbers | 8 | n 1 041 52 and 31 days after | abstract, fulltext |
| library/frontier-2020s/bentall-2021-pandemic-buying.md | 59 | body: Method | names | 9 | uk n 2 025 and the republic of ireland | abstract, fulltext |
| library/frontier-2020s/bergeron-boutin-2026-untrustworthy-sources-meta.md | 69 | body: Key findings | numbers | 7 | and from 2 5 to 0 8 | fulltext |
| library/frontier-2020s/bowes-2023-conspiratorial-mind-meta.md | 26 | body: Method | numbers | 14 | 170 studies 257 samples 52 variables 1 429 effect sizes and 158 473 participants | abstract |
| library/frontier-2020s/brackley-2025-panic-buying-newspapers.md | 32 | body: Method | names | 8 | at city st george s university of london | fulltext |
| library/frontier-2020s/brady-2021-social-learning-outrage.md | 31 | body: Method | numbers | 7 | 7 331 users and 12 7 million | abstract, fulltext |
| library/frontier-2020s/brohmer-2021-goal-contagion-meta.md | 35 | body: Key findings | numbers | 7 | g 0 30 95 ci 0 21 | abstract |
| library/frontier-2020s/brohmer-2021-goal-contagion-meta.md | 36 | body: Key findings | numbers | 7 | g 0 15 95 ci 0 02 | abstract |
| library/frontier-2020s/candia-2026-moral-saturation.md | 26 | body: Method | numbers | 14 | twitter n 530 104 reddit n 1 048 653 and 8chan n 42 390 | abstract |
| library/frontier-2020s/carrillo-2026-talk2ai-llm-persuasion.md | 26 | frontmatter: review > checked | numbers | 8 | 0 255 0 339 0 442 0 240 | fulltext |
| library/frontier-2020s/carrillo-2026-talk2ai-llm-persuasion.md | 26 | frontmatter: review > checked | numbers | 8 | 0 111 0 174 0 214 0 055 | fulltext |
| library/frontier-2020s/carrillo-2026-talk2ai-llm-persuasion.md | 26 | frontmatter: review > checked | numbers | 8 | 0 442 0 554 0 642 0 434 | fulltext |
| library/bench/cftc-2015-sarao-spoofing-complaint.md | 26 | body: Method | names | 11 | in the us district court for the northern district of illinois | page |
| library/bench/cftc-2015-sarao-spoofing-complaint.md | 29 | body: Key findings | names | 9 | at the request of the us department of justice | page |
| library/frontier-2020s/cftc-2022-ftx-complaint.md | 32 | body: Method | names | 12 | in the us district court for the southern district of new york | page |
| library/bench/cftc-sec-2010-flash-crash-findings.md | 37 | body: Key findings | numbers | 8 | between 2 45 13 and 2 45 27 | fulltext |
| library/bench/cftc-sec-2010-flash-crash-findings.md | 39 | body: Key findings | numbers | 9 | and 3 00 p m over 20 000 trades | fulltext |
| library/bench/cftc-sec-2010-flash-crash-findings.md | 39 | body: Key findings | numbers | 8 | 60 or more away from their 2 40 | fulltext |
| library/bench/cha-2010-million-follower-fallacy.md | 35 | body: Key findings | reference | 7 | that indegree alone reveals very little about | fulltext |
| library/frontier-2020s/chowhan-2026-stampede-prevention-review.md | 36 | frontmatter: librarian_wording_r6 > changed > before | names | 9 | pubmed scopus web of science google scholar and the | abstract, fulltext |
| library/frontier-2020s/chu-2026-anonymity-cyber-aggression.md | 35 | body: Key findings | numbers | 7 | cyber aggression r 463 95 ci 342 | abstract |
| library/frontier-2020s/cinelli-2020-covid-infodemic.md | 31 | body: Method | names | 7 | platforms twitter instagram youtube reddit and gab | fulltext |
| library/frontier-2020s/cipriani-2024-tracing-bank-runs.md | 50 | frontmatter: review_gate5_recheck > checks | numbers | 8 | publicly traded 0 062 0 058 0 052 | fulltext |
| library/frontier-2020s/cipriani-2024-tracing-bank-runs.md | 87 | frontmatter: review_2026_12_19b > checks | numbers | 7 | 0 034 0 005 0 038 0 | fulltext |
| library/bench/cocking-2013-talking-hillsborough.md | 32 | body: Method | title | 7 | of four survivors accounts of the 1989 | abstract |
| library/bench/cohen-cole-2008-implausible-network-effects.md | 29 | body: Method | names | 9 | the national longitudinal study of adolescent health add health | abstract, fulltext |
| library/bench/cohen-cole-2008-implausible-network-effects.md | 33 | body: Key findings | numbers | 8 | headaches 1 47 0 93 to 2 33 | abstract, fulltext |
| library/bench/cohen-cole-2008-implausible-network-effects.md | 33 | body: Key findings | numbers | 7 | 0 18 0 15 to 0 26 | abstract, fulltext |
| library/frontier-2020s/dahlke-2026-ai-untrustworthy-websites-2024.md | 58 | body: Key findings | numbers | 9 | 26 1 in 2020 and 44 3 in 2016 | abstract, fulltext |
| library/frontier-2020s/dahlke-2026-ai-untrustworthy-websites-2024.md | 62 | body: Key findings | numbers | 7 | rose from 4 4 to 6 0 | fulltext |
| library/bench/dellavigna-2007-fox-news.md | 56 | frontmatter: review_r6sign > checked | numbers | 8 | 0 4 to 0 7 percentage points in | abstract |
| library/frontier-2020s/dellavigna-2022-rcts-to-scale.md | 33 | body: Key findings | numbers | 8 | 1 4 percentage points an 8 0 increase | abstract |
| library/bench/demirel-pegg-2018-gezi-escalation.md | 25 | frontmatter: review > checks | names | 7 | journal of balkan and near eastern studies | fulltext |
| library/frontier-2020s/dim-2025-social-media-analysts-skill.md | 37 | frontmatter: librarian_fix_r6s > change | numbers | 8 | 280 514 articles and 7 3 million comments | fulltext |
| library/frontier-2020s/edelmann-2026-stadium-crushes.md | 37 | frontmatter: librarian_wording_r6b > changed > before | numbers | 12 | gdp per capita p 0 20 and facility age p 0 15 | abstract, fulltext |
| library/frontier-2020s/ernst-2022-loneliness-meta-analysis.md | 25 | frontmatter: redteam_round5 > checked | numbers | 7 | 8 studies logor 0 33 0 04 | abstract |
| library/bench/fcic-2011-financial-crisis-inquiry-report.md | 29 | frontmatter: review > notes | numbers | 8 | dateissued 25 feb 2011 origdateissued 2011 02 25 | page |
| library/frontier-2020s/federal-reserve-2023-svb-review.md | 88 | body: Key findings | names | 9 | the economic growth regulatory relief and consumer protection act | fulltext |
| library/frontier-2020s/federal-reserve-2023-svb-review.md | 93 | body: Replication and critique | names | 8 | the federal reserve s office of inspector general | fulltext |
| library/bench/forssberg-2019-pre-movement-time.md | 75 | body: Key findings | numbers | 8 | c 0 b 40 5 a 5 8 | fulltext |
| library/bench/forssberg-2019-pre-movement-time.md | 85 | body: Key findings | numbers | 8 | c 0 b 25 6 a 5 3 | fulltext |
| library/bench/forssberg-2019-pre-movement-time.md | 85 | body: Key findings | numbers | 8 | c 0 b 40 5 a 5 8 | fulltext |
| library/bench/forssberg-2019-pre-movement-time.md | 88 | body: Key findings | reference | 7 | utrymning av nattklubb resultat fran tva fullskaleforsok | fulltext |
| library/bench/fowler-2008-spread-happiness.md | 35 | body: Key findings | numbers | 8 | coresident spouses 8 0 2 to 16 siblings | abstract, fulltext |
| library/frontier-2020s/gauthier-2026-x-feed-algorithm.md | 50 | body: Key findings | numbers | 7 | 0 12 s d 95 ci 0 | fulltext |
| library/frontier-2020s/go-2026-coordinated-llm-comments.md | 45 | body: Key findings | numbers | 8 | 0 29 lgcm and 0 27 macm on | fulltext |
| library/frontier-2020s/go-2026-coordinated-llm-comments.md | 45 | body: Key findings | numbers | 11 | d 0 19 and 0 16 vs human both p 005 | fulltext |
| library/frontier-2020s/go-2026-coordinated-llm-comments.md | 47 | body: Key findings | numbers | 7 | 0 27 vs 0 29 p 781 | fulltext |
| library/frontier-2020s/go-2026-coordinated-llm-comments.md | 49 | body: Key findings | numbers | 7 | variance ratio ci 0 83 0 93 | fulltext |
| library/frontier-2020s/go-2026-coordinated-llm-comments.md | 50 | body: Key findings | numbers | 8 | cells d 0 26 to 0 34 all | fulltext |
| library/frontier-2020s/godel-2021-crowdsourced-fact-checking.md | 25 | frontmatter: review > checks | names | 8 | journal of online trust and safety 1 1 | fulltext |
| library/frontier-2020s/godel-2021-crowdsourced-fact-checking.md | 39 | body: Method | names | 8 | journal of online trust and safety 1 1 | fulltext |
| library/bench/gorringe-2012-facilitating-ineffective-protest.md | 26 | body: Method | names | 8 | the nato parliamentary assembly in edinburgh november 2009 | abstract, fulltext |
| library/frontier-2020s/gu-2025-collective-oscillations.md | 42 | body: Method | names | 7 | at the san fermin festival in spain | fulltext |
| library/frontier-2020s/hackenburg-2026-ai-out-persuades-experts.md | 112 | body: Method | numbers | 7 | 18 978 conversations from 6 923 people | abstract, fulltext |
| library/bench/hale-2018-futures-bitcoin-prices.md | 38 | body: Key findings | names | 7 | trading on the chicago mercantile exchange the | page |
| library/bench/hartgerink-2015-cyberball-meta.md | 81 | frontmatter: review_2026_12_19i > failed | numbers | 7 | d 2 05 95 ci 2 44 | fulltext |
| library/bench/hartgerink-2015-cyberball-meta.md | 102 | frontmatter: librarian_fix_2026_12_19c > confirmed | numbers | 7 | d 2 05 95 ci 2 44 | fulltext |
| library/bench/hartgerink-2015-cyberball-meta.md | 103 | frontmatter: librarian_fix_2026_12_19c > confirmed | numbers | 9 | intercept 0 20 p 052 95 ci 0 402 | fulltext |
| library/bench/hartgerink-2015-cyberball-meta.md | 120 | frontmatter: librarian_fix_2026_12_19c > changed > after | numbers | 7 | d 2 05 95 ci 2 44 | fulltext |
| library/bench/hartgerink-2015-cyberball-meta.md | 143 | body: Key findings | numbers | 7 | d 2 05 95 ci 2 44 | fulltext |
| library/bench/helbing-2012-love-parade.md | 28 | body: Thesis | names | 7 | at the 2010 love parade in duisburg | fulltext |
| library/bench/home-office-2011-disorder-overview.md | 36 | body: Key findings | names | 7 | in tottenham on saturday 6 august 2011 | fulltext |
| library/bench/hornsey-2008-historical-review.md | 28 | body: Thesis | title | 7 | social identity theory and self categorization theory | abstract |
| library/frontier-2020s/horta-ribeiro-2023-parler-deplatforming.md | 35 | body: Method | names | 12 | locals gab rumble bitchute 8kun telegram 4chan mewe dlive minds and parler | fulltext |
| library/bench/hrw-2012-world-report-egypt.md | 39 | body: Key findings | names | 7 | the supreme council of the armed forces | fulltext |
| library/frontier-2020s/iida-2026-rescue-breathing-non-cardiac-arrest.md | 26 | frontmatter: review > checks | numbers | 7 | 154 137 patients 20 124 13 1 | abstract |
| library/frontier-2020s/iida-2026-rescue-breathing-non-cardiac-arrest.md | 38 | frontmatter: librarian_wording_r6b > changed > before | numbers | 8 | 154 137 patients 20 124 13 1 received | abstract |
| library/frontier-2020s/institute-for-government-2021-lockdown-timeline.md | 34 | body: Key findings | title | 7 | march 2020 to march 2021 16 march | fulltext |
| library/bench/jachimowicz-2019-default-effects-meta-analysis.md | 32 | body: Key findings | numbers | 8 | d 0 68 95 confidence interval 0 53 | abstract, fulltext |
| library/frontier-2020s/jack-2023-tic-incidence-covid.md | 34 | frontmatter: redteam_round2 > checked | names | 7 | uk clinical practice research datalink cprd aurum | abstract, fulltext |
| library/frontier-2020s/jack-2023-tic-incidence-covid.md | 104 | body: Key findings | numbers | 11 | 2015 2019 1 861 in 2020 and 2 271 in 2021 | fulltext |
| library/frontier-2020s/jaidka-2026-elite-effect.md | 65 | body: Key findings | numbers | 7 | 6 79 6 79 and 6 35 | fulltext |
| library/frontier-2020s/karger-2025-forecastbench.md | 70 | frontmatter: review_r6sign > checked | names | 11 | gpt 4o claude 3 5 sonnet and gemini 1 5 pro | fulltext |
| library/frontier-2020s/liang-2023-vaccine-mobility-107-countries.md | 31 | frontmatter: librarian_wording_r6 > changed > before | names | 12 | google covid 19 community mobility reports the oxford covid 19 government response | abstract, fulltext |
| library/frontier-2020s/liang-2023-vaccine-mobility-107-countries.md | 49 | body: Method | numbers | 8 | from 15 february 2020 to 6 february 2022 | fulltext |
| library/frontier-2020s/liang-2023-vaccine-mobility-107-countries.md | 58 | body: Key findings | numbers | 7 | 95 ci 15 1 to 23 2 | abstract, fulltext |
| library/frontier-2020s/linvill-2020-troll-factories.md | 43 | frontmatter: librarian_wording_r6 > changed > before | names | 8 | right troll left troll news feed hashtag gamer | abstract |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 39 | frontmatter: redteam_round2 > checked | numbers | 7 | 0 20 0 06 to 0 33 | fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 39 | frontmatter: redteam_round2 > checked | numbers | 7 | 0 20 0 13 to 0 28 | fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 39 | frontmatter: redteam_round2 > checked | numbers | 7 | 0 35 0 79 to 0 09 | fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 39 | frontmatter: redteam_round2 > checked | numbers | 7 | 0 79 to 0 09 p 12 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 53 | frontmatter: redteam_round3 > checked | numbers | 7 | 0 20 0 06 to 0 33 | fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 53 | frontmatter: redteam_round3 > checked | numbers | 7 | 0 20 0 13 to 0 28 | fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 53 | frontmatter: redteam_round3 > checked | numbers | 7 | 0 35 0 79 to 0 09 | fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 53 | frontmatter: redteam_round3 > checked | numbers | 7 | 0 79 to 0 09 p 12 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 74 | frontmatter: librarian_wording_r6b > changed > before | numbers | 11 | real information sharing intention d 0 09 95 ci 0 03 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 75 | frontmatter: librarian_wording_r6b > changed > after | numbers | 7 | d 0 09 95 ci 0 03 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 76 | frontmatter: librarian_wording_r6b > changed > before | numbers | 13 | misinformation sharing intention d 0 35 95 ci 0 79 to 0 09 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 77 | frontmatter: librarian_wording_r6b > changed > after | numbers | 10 | d 0 35 95 ci 0 79 to 0 09 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 99 | body: Key findings | numbers | 12 | misinformation credibility d 0 36 95 ci 0 50 to 0 23 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 100 | body: Key findings | numbers | 10 | real information credibility d 0 20 95 ci 0 06 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 101 | body: Key findings | numbers | 7 | d 0 09 95 ci 0 03 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 102 | body: Key findings | numbers | 10 | d 0 35 95 ci 0 79 to 0 09 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 103 | body: Key findings | numbers | 7 | d 0 20 95 ci 0 13 | abstract, fulltext |
| library/frontier-2020s/lu-2023-inoculation-meta.md | 104 | body: Key findings | numbers | 7 | d 0 18 95 ci 0 12 | abstract, fulltext |
| library/core-50/mackay-1841-delusions.md | 29 | body: Key findings | names | 7 | the mississippi scheme the south sea bubble | page |
| library/frontier-2020s/madigan-2023-youth-depression-anxiety-meta.md | 48 | body: Key findings | numbers | 7 | smc 0 26 95 ci 0 19 | abstract |
| library/frontier-2020s/mertens-2021-effectiveness-of-nudging.md | 32 | body: Method | title | 7 | a meta analysis of choice architecture interventions | fulltext |
| library/frontier-2020s/mertens-2021-effectiveness-of-nudging.md | 35 | body: Key findings | numbers | 9 | cohen s d 0 45 95 ci 0 39 | abstract, fulltext |
| library/frontier-2020s/moore-2023-untrustworthy-websites-2020.md | 43 | body: Key findings | numbers | 8 | 95 confidence interval 22 5 to 29 8 | abstract |
| library/frontier-2020s/moore-2023-untrustworthy-websites-2020.md | 44 | body: Key findings | numbers | 10 | 44 3 95 confidence interval 40 8 to 47 7 | abstract |
| library/frontier-2020s/mosleh-2025-news-quality-seven-platforms.md | 48 | body: Method | names | 10 | x twitter bluesky truth social gab gettr mastodon and linkedin | abstract, fulltext |
| library/frontier-2020s/oconnell-2021-pandemic-panic-buying-uk.md | 64 | frontmatter: review_r6sign > checked | numbers | 7 | 1 january 2019 to 9 august 2020 | fulltext |
| library/bench/odonnell-2018-professor-priming-rrr.md | 31 | body: Method | numbers | 8 | those 23 direct replications total n 4 493 | abstract |
| library/frontier-2020s/petherick-2021-pandemic-fatigue-adherence.md | 50 | body: Method | names | 19 | canada denmark finland france germany italy japan the netherlands norway singapore south korea spain ... [+5 tokens] | fulltext |
| library/frontier-2020s/petherick-2021-pandemic-fatigue-adherence.md | 52 | body: Method | names | 7 | oxford covid 19 government response tracker oxcgrt | fulltext |
| library/frontier-2020s/philpot-2020-cctv-intervention.md | 29 | body: Method | names | 8 | the united kingdom the netherlands and south africa | abstract |
| library/frontier-2020s/pizarro-2022-collective-effervescence-meta.md | 31 | body: Key findings | numbers | 9 | identity r 0 52 collective efficacy r 0 37 | fulltext |
| library/frontier-2020s/prati-2021-lockdown-meta-analysis.md | 25 | frontmatter: review > notes | numbers | 7 | g 0 17 s e 0 05 | abstract, fulltext |
| library/frontier-2020s/prati-2021-lockdown-meta-analysis.md | 33 | frontmatter: redteam_round4 > checked | numbers | 16 | g 0 17 s e 0 05 95 ci 0 06 0 24 p ... [+2 tokens] | abstract, fulltext |
| library/frontier-2020s/prati-2021-lockdown-meta-analysis.md | 33 | frontmatter: redteam_round4 > checked | numbers | 7 | 95 ci 0 33 to 0 09 | abstract, fulltext |
| library/frontier-2020s/prati-2021-lockdown-meta-analysis.md | 46 | body: Key findings | numbers | 9 | 95 ci 0 06 0 24 p 0 001 | abstract, fulltext |
| library/frontier-2020s/prati-2021-lockdown-meta-analysis.md | 47 | body: Key findings | numbers | 7 | 95 ci 0 33 to 0 09 | abstract, fulltext |
| library/frontier-2020s/prime-ministers-office-2021-step-4.md | 31 | body: Method | names | 7 | prime minister s office 10 downing street | page |
| library/frontier-2020s/pringsheim-2021-functional-tic-like-behaviors.md | 30 | frontmatter: librarian_wording_r6 > changed > before | names | 9 | in canada the united states the united kingdom germany | abstract, fulltext |
| library/frontier-2020s/prollochs-2021-emotions-rumors.md | 33 | frontmatter: review > checks | reference | 7 | emotions in online rumor diffusion epj data | fulltext |
| library/frontier-2020s/rauchfleisch-2020-bot-detection-false-positives.md | 33 | body: Method | names | 7 | members of the 115th u s congress | fulltext |
| library/frontier-2020s/rose-2023-walmart-lockdown-stringency.md | 27 | frontmatter: redteam_round5 > checked | numbers | 9 | 0 1 25 26 50 51 75 76 100 | fulltext |
| library/frontier-2020s/rose-2023-walmart-lockdown-stringency.md | 38 | frontmatter: review > notes | numbers | 8 | 0 1 25 26 50 51 75 76 | fulltext |
| library/frontier-2020s/rose-2023-walmart-lockdown-stringency.md | 48 | body: Method | names | 7 | through the safegraph covid 19 data consortium | fulltext |
| library/frontier-2020s/rose-2023-walmart-lockdown-stringency.md | 50 | body: Method | names | 7 | the oxford covid 19 government response tracker | fulltext |
| library/frontier-2020s/rose-2023-walmart-lockdown-stringency.md | 50 | body: Method | numbers | 9 | 0 1 25 26 50 51 75 76 100 | fulltext |
| library/bench/salamati-2016-mina-stampede-intervention.md | 38 | body: Key findings | numbers | 26 | 1 426 in 1990 270 in 1994 118 in 1998 35 in 2001 14 ... [+12 tokens] | abstract, fulltext |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 45 | frontmatter: librarian_fix_r6s > confirmed | numbers | 12 | 0 19 sd 0 19 t 60 0 19 p 0 850 | fulltext |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 68 | frontmatter: review_r6sign > checked | numbers | 7 | t 30 2 35 p 0 026 | fulltext |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 68 | frontmatter: review_r6sign > checked | numbers | 12 | 0 19 sd 0 19 t 60 0 19 p 0 850 | fulltext |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 68 | frontmatter: review_r6sign > checked | numbers | 8 | f 12 354 2 64 p 0 002 | fulltext |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 100 | body: Key findings | numbers | 7 | t 30 2 35 p 0 026 | fulltext |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 101 | body: Key findings | numbers | 7 | t 60 0 19 p 0 850 | fulltext |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 102 | body: Key findings | numbers | 7 | t 60 2 16 p 0 017 | fulltext |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 102 | body: Key findings | numbers | 7 | t 60 1 78 p 0 040 | fulltext |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 103 | body: Key findings | numbers | 7 | gpt 3 5 turbo instruct 0 25 | fulltext |
| library/frontier-2020s/schoenegger-2024-silicon-crowd.md | 106 | body: Key findings | numbers | 8 | f 12 354 2 64 p 0 002 | fulltext |
| library/bench/simoiu-2019-wisdom-at-scale.md | 49 | frontmatter: review_r6sign > checked | numbers | 11 | 66 s e 0 8 and 60 s e 0 6 | fulltext |
| library/frontier-2020s/spiro-2026-oracles-fingerprint.md | 48 | body: Key findings | numbers | 7 | 0 201 p 0 007 n 179 | fulltext |
| library/frontier-2020s/stein-2023-realtime-user-ratings.md | 30 | frontmatter: review > signoff > checks | numbers | 8 | 61 1 ate 3 9 p 0 049 | fulltext |
| library/frontier-2020s/stein-2023-realtime-user-ratings.md | 49 | body: Key findings | numbers | 8 | 64 0 in independent groups ate 4 4 | fulltext |
| library/frontier-2020s/sternisko-2021-national-narcissism.md | 31 | frontmatter: librarian_wording_r6 > changed > before | names | 8 | in the united states and the united kingdom | abstract |
| library/frontier-2020s/stott-2025-columbus-dialogue-policing.md | 36 | frontmatter: librarian_wording_r6 > changed > before | names | 7 | framework public order and public safety pops | abstract |
| library/frontier-2020s/stray-2026-prosocial-ranking-challenge.md | 96 | body: Key findings | names | 7 | uprank bridging downrank toxic and add news | fulltext |
| library/frontier-2020s/sutin-2022-personality-change-pandemic.md | 43 | body: Method | names | 7 | longitudinal data from the understanding america study | fulltext |
| library/frontier-2020s/urman-2021-telegram-hong-kong.md | 26 | frontmatter: review > notes | names | 7 | the national security law in july 2020 | fulltext |
| library/bench/vanzomeren-2008-simca.md | 30 | frontmatter: librarian_wording_r6 > changed > before | title | 7 | social identity model of collective action simca | abstract |
| library/frontier-2020s/varmann-2023-fusion-meta.md | 25 | frontmatter: review > notes | numbers | 7 | 55 reports 106 effects n 36 880 | abstract |
| library/bench/ventre-1981-crowd-ingress.md | 36 | body: Key findings | names | 7 | task force on crowd control and safety | fulltext |
| library/frontier-2020s/yudkin-2022-transformative-mass-gatherings.md | 33 | body: Method | title | 7 | secular multi day mass gatherings in the | abstract, fulltext |

## Notes with neither abstract nor full text (unchecked)

- library/core-50/aliber-2023-manias-panics-crashes.md
- library/bench/allcott-2011-social-norms-energy.md
- library/frontier-2020s/allen-2021-volkswagen-short-squeeze.md
- library/bench/anderson-1997-cascades-laboratory.md
- library/bench/antonakis-2010-causal-claims.md
- library/frontier-2020s/ardia-2025-revisiting-retail-order-imbalance.md
- library/bench/arendt-1951-origins-totalitarianism.md
- library/core-50/asch-1956-minority-of-one.md
- library/core-50/bail-2021-social-media-prism.md
- library/bench/baker-2012-global-local-sentiment.md
- library/bench/ball-2012-representing-riots.md
- library/bench/ball-2012-violent-urban-disturbance.md
- library/bench/bargh-1996-automaticity-social-behavior.md
- library/frontier-2020s/benedetti-2021-digital-tulips.md
- library/bench/bergquist-2019-social-norms-field-meta.md
- library/bench/bernhardt-2006-who-herds.md
- library/frontier-2020s/bhargavan-2026-cctv-early-warning.md
- library/bench/brier-1950-verification-probability-forecasts.md
- library/bench/brogaard-2018-hft-extreme-price-movements.md
- library/bench/campbell-2010-getting-it-wrong.md
- library/core-50/canetti-1960-crowds-power.md
- library/core-50/centola-2018-how-behavior-spreads.md
- library/bench/cftc-2015-sarao-spoofing-complaint.md (short open page compared)
- library/frontier-2020s/cftc-2021-tether-bitfinex-order.md (short open page compared)
- library/frontier-2020s/cftc-2022-ftx-complaint.md (short open page compared)
- library/bench/chenoweth-2011-why-civil-resistance-works.md
- library/bench/chertkoff-1999-dont-panic.md
- library/bench/choi-2009-industry-herding.md
- library/core-50/cialdini-2021-influence.md
- library/frontier-2020s/cookson-2024-social-signal.md
- library/bench/coval-2007-asset-fire-sales.md
- library/bench/crockett-2017-moral-outrage-digital-age.md
- library/bench/cuddy-2018-postural-feedback-p-curve.md
- library/frontier-2020s/desmet-2022-psychology-totalitarianism.md
- library/bench/diener-1976-halloween-deindividuation.md
- library/bench/durkheim-1912-elementary-forms.md
- library/bench/eade-1991-contesting-the-sacred.md
- library/frontier-2020s/eaton-2022-brokerage-outages.md
- library/bench/efferson-2008-conformists-mavericks.md
- library/bench/ellul-1965-propaganda.md
- library/frontier-2020s/fatfouta-2021-collective-narcissism-replication.md
- library/bench/fcic-2011-financial-crisis-inquiry-report.md (short open page compared)
- library/frontier-2020s/fed-oig-2023-svb-material-loss-review.md (short open page compared)
- library/frontier-2020s/fichera-2022-mass-formation-fact-check.md (short open page compared)
- library/core-50/freud-1921-group-psychology.md (short open page compared)
- library/bench/frey-2014-measuring-fund-herding.md
- library/bench/froot-1999-location-of-trade.md
- library/bench/fruin-1971-pedestrian-planning.md
- library/bench/gallup-2019-wellcome-global-monitor.md (short open page compared)
- library/frontier-2020s/gallup-2026-confidence-institutions.md (short open page compared)
- library/bench/galton-1907-vox-populi.md (short open page compared)
- library/bench/gausby-2015-microsoft-attention-spans.md
- library/bench/girard-1961-deceit-desire-novel.md
- library/bench/glynn-1997-spiral-silence-meta.md
- library/bench/greenwood-2019-bubbles-for-fama.md
- library/bench/haghani-2019-push-shove.md
- library/core-50/haidt-2024-anxious-generation.md
- library/bench/hale-2018-futures-bitcoin-prices.md (short open page compared)
- library/frontier-2020s/haslam-2023-dual-agency-capitol.md
- library/bench/heemeijer-2009-expectations-feedback.md
- library/bench/hegselmann-2002-bounded-confidence.md (short open page compared)
- library/bench/henrich-1998-conformist-transmission.md
- library/core-50/henrich-2016-secret-of-our-success.md
- library/bench/hillsborough-independent-panel-2012-report.md (short open page compared)
- library/core-50/hoffer-1951-true-believer.md
- library/bench/hogg-2007-uncertainty-identity.md
- library/bench/horton-1956-para-social-interaction.md
- library/frontier-2020s/house-oversight-2021-astroworld-letter.md (short open page compared)
- library/bench/howard-2018-ira-polarization-report.md (short open page compared)
- library/frontier-2020s/hsieh-2020-attention-herding.md
- library/bench/huang-2016-anonymity-conformity-meta.md (short open page compared)
- library/frontier-2020s/ipcc-2020-thematic-study-public-order-events.md (short open page compared)
- library/frontier-2020s/ipsos-2020-npr-misinformation-poll.md (short open page compared)
- library/frontier-2020s/jacobs-2020-anomalies-across-globe.md
- library/bench/janis-1982-groupthink.md
- library/frontier-2020s/jiang-2024-bank-fragility-2023.md
- library/bench/johnson-1979-valence-of-cues.md
- library/bench/jones-2017-hillsborough-families.md (short open page compared)
- library/core-50/kahneman-2011-thinking-fast-slow.md
- library/bench/karremans-2006-beyond-vicary.md
- library/bench/katz-1955-personal-influence.md
- library/frontier-2020s/kennedy-2023-trust-scientists-decline.md (short open page compared)
- library/frontier-2020s/kennedy-2026-confidence-scientists-2025-wave.md (short open page compared)
- library/bench/klonick-2016-reshaming-debate.md (short open page compared)
- library/bench/kuligowski-2011-wtc-pre-evacuation.md
- library/core-50/kuran-1995-private-truths.md
- library/bench/lakonishok-1992-institutional-trading.md
- library/core-50/lebon-1895-crowd.md (short open page compared)
- library/core-50/lippmann-1922-public-opinion.md (short open page compared)
- library/bench/lowenthal-1949-prophets-deceit.md
- library/core-50/mackay-1841-delusions.md (short open page compared)
- library/bench/maguire-2015-protest-policing.md (short open page compared)
- library/bench/maruyama-1963-second-cybernetics.md
- library/bench/maybin-2017-attention-span-myth.md (short open page compared)
- library/bench/mazerolle-2013-procedural-justice-review.md
- library/bench/mcguire-1961-belief-defense-immunity.md
- library/bench/merton-1948-self-fulfilling-prophecy.md
- library/bench/meyer-2015-two-cheers-corporate-experimentation.md (short open page compared)
- library/core-50/milgram-1974-obedience.md
- library/bench/minsky-1986-stabilizing-unstable-economy.md
- library/bench/mogan-2017-synchrony-meta.md
- library/bench/moscovici-1969-group-polarizer.md
- library/core-50/moscovici-1980-conversion.md
- library/bench/muthukrishna-2016-conformist-transmission.md
- library/bench/myers-1976-group-polarization.md
- library/bench/noelle-neumann-1984-spiral-of-silence.md
- library/frontier-2020s/ntontis-2020-emergent-groups.md
- library/bench/nyhan-2010-when-corrections-fail.md
- library/bench/pariser-2011-filter-bubble.md
- library/bench/pastor-2006-nasdaq-bubble.md
- library/bench/petty-1986-elaboration-likelihood-model.md
- library/bench/pew-2011-tea-party-religion.md (short open page compared)
- library/bench/pew-2012-viral-kony-video.md (short open page compared)
- library/frontier-2020s/pew-2020-qanon-five-facts.md (short open page compared)
- library/bench/pinckney-2016-nonviolent-discipline.md (short open page compared)
- library/bench/piven-1991-collective-protest.md
- library/bench/pooley-2013-invasion-misremembered.md (short open page compared)
- library/bench/potter-2003-letters-fcc-war-worlds.md (short open page compared)
- library/bench/pratkanis-1992-cargo-cult-subliminal.md (short open page compared)
- library/frontier-2020s/prime-ministers-office-2021-step-4.md (short open page compared)
- library/bench/proulx-1991-underground-evacuation-messages.md
- library/bench/ranehill-2015-power-posing-robustness.md
- library/core-50/reicher-2011-mad-mobs.md
- library/core-50/rogers-2003-diffusion-innovations.md
- library/bench/ronson-2015-publicly-shamed.md
- library/bench/rosenthal-1964-thirty-eight-witnesses.md
- library/bench/saudi-moh-2015-mina-statements.md (short open page compared)
- library/bench/scharfstein-1990-herd-behavior-investment.md (short open page compared)
- library/bench/scheibehenne-2016-towel-reuse-synthesis.md
- library/core-50/schelling-1978-micromotives.md
- library/bench/schlag-1998-why-imitate.md
- library/bench/schroepfer-2014-research-at-facebook.md (short open page compared)
- library/bench/schwartz-2015-broadcast-hysteria.md
- library/frontier-2020s/select-committee-2022-january-6-final-report.md
- library/core-50/sherif-1936-social-norms.md
- library/core-50/shiller-2015-irrational-exuberance.md
- library/core-50/shiller-2019-narrative-economics.md
- library/bench/shiwakoti-2019-obstacle-near-exit.md
- library/bench/sibley-2016-information-content-sentiment.md
- library/bench/simon-1971-information-rich-world.md
- library/bench/smarandescu-2015-limits-subliminal-persuasion.md
- library/bench/socolow-2008-hyped-panic.md (short open page compared)
- library/core-50/soros-1987-alchemy-finance.md
- library/bench/stambaugh-2012-short-of-it.md (short open page compared)
- library/core-50/surowiecki-2004-wisdom-of-crowds.md
- library/core-50/tajfel-1979-intergroup-conflict.md
- library/core-50/tetlock-2015-superforecasting.md
- library/bench/thompson-2007-tulipmania-artifact.md
- library/bench/turner-1987-rediscovering-social-group.md
- library/frontier-2020s/us-house-2020-hres-1154-qanon.md (short open page compared)
- library/bench/van-knippenberg-2011-embodying.md
- library/bench/verma-2014-expression-of-concern-kramer.md
- library/bench/weber-1978-economy-society.md
- library/bench/welch-2000-herding-security-analysts.md
- library/bench/wilson-1993-source-effects-meta.md
- library/bench/wood-2019-elusive-backfire-effect.md
- library/bench/yong-2012-kahneman-priming-letter.md
- library/bench/zimbardo-1969-human-choice.md

## Notes with a full text but no abstract

- library/bench/allport-1924-social-psychology.md
- library/bench/aronson-2018-social-animal.md
- library/frontier-2020s/assemblee-nationale-2021-maintien-ordre.md
- library/bench/averill-2005-wtc-occupant-behavior.md
- library/frontier-2020s/beknazar-yuzbashev-2025-toxic-content-engagement.md
- library/frontier-2020s/bernardini-2021-terrorist-acts-videos.md
- library/core-50/bernays-1928-propaganda.md
- library/bench/bikhchandani-2000-herd-behavior-financial-markets.md
- library/bench/bree-2013-lppl-testing.md
- library/bench/bundestag-1994-enquete-sed-diktatur.md
- library/bench/cai-2019-bond-herding.md
- library/bench/carney-2016-power-poses-position.md
- library/bench/cftc-sec-2010-flash-crash-findings.md
- library/frontier-2020s/chenoweth-2020-three-point-five-rule.md
- library/frontier-2020s/cookson-2026-social-media-bank-run.md
- library/frontier-2020s/cornelli-2023-crypto-shocks-retail-losses.md
- library/frontier-2020s/doj-oig-2024-fbi-sources-january-6.md
- library/bench/echr-2019-kavala-v-turkey.md
- library/frontier-2020s/federal-reserve-2023-svb-review.md
- library/frontier-2020s/fsoc-2022-digital-asset-risks.md
- library/frontier-2020s/gerlach-2021-loveparade-ursachen.md
- library/frontier-2020s/gric-2023-sentiment-meta-analysis.md
- library/frontier-2020s/haidt-2026-social-media-harm.md
- library/bench/hampton-2014-social-media-spiral.md
- library/bench/home-office-2006-london-bombings-account.md
- library/bench/home-office-2011-disorder-overview.md
- library/frontier-2020s/house-financial-services-2022-game-stopped.md
- library/bench/house-of-commons-1721-committee-of-secrecy.md
- library/bench/house-of-commons-1980-bristol-disturbance.md
- library/bench/hrw-2012-world-report-egypt.md
- library/frontier-2020s/institute-for-government-2021-lockdown-timeline.md
- library/bench/kahneman-2017-priming-comment.md
- library/frontier-2020s/kishi-2020-acled-summer-demonstrations.md
- library/bench/knuckey-2012-suppressing-protest.md
- library/frontier-2020s/korea-2023-disaster-safety-act-crowd-duty.md
- library/frontier-2020s/landgericht-duisburg-2020-loveparade-einstellung.md
- library/bench/london-assembly-2006-7-july-review.md
- library/frontier-2020s/maier-2022-nudging-publication-bias.md
- library/bench/mcdougall-1920-group-mind.md
- library/bench/mueller-2019-russian-interference-report.md
- library/bench/national-commission-2004-911-report.md
- library/bench/navajas-2018-debates.md
- library/bench/newson-2018-football-warriors.md
- library/frontier-2020s/nyc-doi-2020-nypd-floyd-protests.md
- library/frontier-2020s/odgers-2024-great-rewiring.md
- library/frontier-2020s/pew-2025-public-trust-government.md
- library/bench/pooley-2013-panic-myth.md
- library/frontier-2020s/prri-2021-qanon-american-politics.md
- library/frontier-2020s/prri-2022-persistence-of-qanon.md
- library/bench/richardson-2013-stock-market-crash-1929.md
- library/core-50/schroeder-2026-ai-swarms.md
- library/bench/sec-2003-global-research-settlement.md
- library/frontier-2020s/sec-2021-gamestop-staff-report.md
- library/bench/sobkowicz-2009-opinion-physics-reality.md
- library/bench/sohn-2017-ice-bucket-delivers.md
- library/bench/ssci-2019-russian-social-media.md
- library/bench/tarde-1890-laws-of-imitation.md
- library/frontier-2020s/texas-task-force-2022-concert-safety.md
- library/frontier-2020s/tyson-2024-trust-scientists-policymaking.md
- library/frontier-2020s/un-hrc-2023-korea-concluding-observations.md
- library/bench/us-doj-2016-neshoba-murders-report.md
- library/frontier-2020s/us-senate-2021-capitol-attack-security-review.md
- library/frontier-2020s/who-2020-situation-report-13-infodemic.md
- library/bench/windrum-2007-empirical-validation-abm.md
- library/bench/zadrozny-2018-three-conspiracy-theorists-qanon.md

## PDFs with unread pages

Pages with almost no text layer. They were not compared; read them by eye.

- library/bench/alevy-2007-cascades-market-professionals.md: pages 16, 17 of 24 (https://ageconsearch.umn.edu/nanna/record/18976/files/cp03al01.pdf?withWatermark=0&withMetadata=0&registerDownload=1&version=1)
- library/bench/averill-2005-wtc-occupant-behavior.md: pages 2, 6, 32, 52, 59, 63, 64, 104, 110, 142, 208, 248, 254, 274, 298, 299, 300 of 300 (https://nvlpubs.nist.gov/nistpubs/Legacy/NCSTAR/ncstar1-7.pdf)
- library/frontier-2020s/baisnee-2021-violence-gilets-jaunes-framing.md: pages 14 of 16 (https://revue.surlejournalisme.com/slj/article/download/452/427)
- library/frontier-2020s/bernardini-2021-terrorist-acts-videos.md: pages 55 of 59 (https://iris.univpm.it/bitstream/11566/291498/3/POSTPRINT_1-s2.0-S0925753521002496-main.pdf)
- library/frontier-2020s/brady-2023-overperception-outrage.md: pages 7, 27 of 27 (https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/89f55b04f67bb55a21d238ca0fc98b84b8427e13a3d6dfe20ec8413fce65194f?response-content-disposition=attachment%3B+filename%3D%22MainText_Bradyetal_OutrageOverperception_preprint.pdf%22%3B+filename%2A%3DUTF-8%27%27MainText_Bradyetal_OutrageOverperception_preprint.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195309Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=c02af20f85d72628ea6d85d588b5795117c7c2a04f1bcf2dff3a8da11f8678bc)
- library/bench/brunnermeier-2005-predatory-trading.md: pages 40 of 40 (https://w4.stern.nyu.edu/facdir/lpederse/papers/predatory_trading.pdf)
- library/bench/bundestag-1994-enquete-sed-diktatur.md: pages 221, 307, 308 of 308 (https://dserver.bundestag.de/btd/12/078/1207820.pdf)
- library/frontier-2020s/burton-2021-reconsidering-moral-contagion.md: pages 18, 19 of 19 (https://eprints.bbk.ac.uk/id/eprint/46928/5/46928.pdf)
- library/bench/cantoni-2017-curriculum-ideology.md: pages 91, 92 of 117 (https://researchonline.lse.ac.uk/id/eprint/91515/1/Yuchtman_Curriculum-and-ideology.pdf)
- library/bench/centola-2010-online-network-experiment.md: pages 12 of 31 (https://repository.upenn.edu/server/api/core/bitstreams/0fcdc75a-f702-4e68-9f58-0dd55a9e2c3c/content)
- library/bench/centola-2018-tipping-points.md: pages 18 of 24 (https://openaccess.city.ac.uk/id/eprint/20031/1/CM_CRO_Version.pdf)
- library/bench/cftc-sec-2010-flash-crash-findings.md: pages 63 of 104 (https://www.sec.gov/news/studies/2010/marketevents-report.pdf)
- library/frontier-2020s/cookson-2026-social-media-bank-run.md: pages 51 of 54 (https://hal.science/hal-04660083/document)
- library/core-50/costello-2024-ai-conspiracy-dialogues.md: pages 38, 39, 41, 42, 44, 45, 46, 47, 48, 49, 53, 58, 59, 60, 70, 71, 73, 74 of 78 (https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/06018ffb0343eb7e29c9947a991bb0e74ffef41230235a6c2f0efb414b4e70c2?response-content-disposition=attachment%3B+filename%3D%22Durably+reducing+conspiracy+beliefs+through+dialogues+with+AI+%28Full+manuscript%2C+RR%2C+Science+Preprint%29.pdf%22%3B+filename%2A%3DUTF-8%27%27Durably%2520reducing%2520conspiracy%2520beliefs%2520through%2520dialogues%2520with%2520AI%2520%2528Full%2520manuscript%252C%2520RR%252C%2520Science%2520Preprint%2529.pdf&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20261220%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20261220T195234Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=ff2e52d2594585b4303110f8ba9ca42e657db94bf1263f36fdbe7243ad9ea06f)
- library/frontier-2020s/costello-2025-just-the-facts.md: pages 38 of 91 (https://arxiv.org/pdf/2611.05572)
- library/bench/demirel-pegg-2018-gezi-escalation.md: pages 20, 21, 22, 23 of 28 (https://scholarworks.indianapolis.iu.edu/server/api/core/bitstreams/bec3376f-8d83-4174-a21b-499f6d6d9802/content)
- library/frontier-2020s/federal-reserve-2023-svb-review.md: pages 10, 14, 40, 106, 117 of 118 (https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf)
- library/frontier-2020s/gerlach-2021-loveparade-ursachen.md: pages 34, 35, 36, 37, 38 of 124 (https://svpt.uni-wuppertal.de/fileadmin/bauing/svpt/Loveparade_2010/Loveparade_Aufarbeitung_Gerlach.pdf)
- library/bench/golec-de-zavala-2009-collective-narcissism.md: pages 80 of 87 (https://research.gold.ac.uk/id/eprint/9605/1/Microsoft%20Word%20-%20agolecdezavala_collectivenarcissism.pdf)
- library/bench/henein-2008-crowds-made-of-people.md: pages 146 of 218 (https://carleton.scholaris.ca/server/api/core/bitstreams/7f22ac2c-4a80-4357-b40a-558421de5bbe/content)
- library/bench/home-office-2006-london-bombings-account.md: pages 1, 41 of 42 (https://assets.publishing.service.gov.uk/media/5a7c7bc840f0b626628ac62e/1087.pdf)
- library/bench/home-office-2011-disorder-overview.md: pages 35 of 35 (https://assets.publishing.service.gov.uk/media/5a748264ed915d0e8bf18ddf/overview-disorder-aug2011.pdf)
- library/frontier-2020s/house-financial-services-2022-game-stopped.md: pages 1, 34, 36 of 138 (https://democrats-financialservices.house.gov/uploadedfiles/6.22_hfsc_gs.report_hmsmeetbp.irm.nlrf.pdf)
- library/frontier-2020s/kadivar-2024-online-calls-iran.md: pages 13 of 46 (https://ora.ox.ac.uk/objects/uuid:6a1f7c8e-fb4e-4fd6-8410-bcbcbae4e28b/files/srx913r81z)
- library/bench/khan-2016-collective-participation-identity.md: pages 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33 and 4 more of 37 (https://discovery.dundee.ac.uk/ws/files/9752567/Khan_et_al_Political_Psychology.pdf)
- library/bench/knuckey-2012-suppressing-protest.md: pages 179, 180, 181 of 195 (https://hrp.law.harvard.edu/wp-content/uploads/2013/06/suppressing-protest-2.pdf)
- library/bench/london-assembly-2006-7-july-review.md: pages 1, 2, 3, 8, 9, 15, 24, 25, 26, 28, 32, 36, 44, 45, 62, 63, 71, 81, 87, 91, 100, 101, 105, 122, 123, 126, 127, 145, 156 of 157 (https://www.london.gov.uk/sites/default/files/gla_migrate_files_destination/archives/assembly-reports-7july-report.pdf)
- library/bench/madestam-2013-tea-party-protests.md: pages 41 of 60 (https://cf003.cdn.4science.cloud/4s-assetstore-prod--harvard--dash/cited-documents/7312037d-4ef4-6bd4-e053-0100007fdf3b/d83abfd9d0388a99502a2b725fe82415c3d8eb5577bc6ec0356c40f2851d6487.pdf?response-content-type=application%2Fpdf&response-content-disposition=attachment%3B+filename%3D%22%3D%3FUTF-8%3FQ%3FTeaParty%3D5FProtests.pdf%3F%3D%22%3B+filename*%3DUTF-8%27%27TeaParty_Protests.pdf&Expires=1797797214&Signature=YXJWFe~H7z89tODoxN1R2vp-8YZChA-E1N-0LfEPfPK2Xa5nNU7iFiQRhkThyLveFyVpBF775NkjBekRRZiov9YvST4WpopgmRSd-aNDtFnGIU3Mq6WrFbq7FoR95qsm0A56ArncxdHPxwb5eW3ydlLqc9jGNYVZlUUD2oTHUvzDSYSE1aORGEwKhi8v6a~5neQO90IW-0b1rVzH1Q8LpH9r4ysVFszwHWl3twuOnWrbun3dgiijSeA0lS7XnQKNOygiBHAn1rovW~BxkDNwni-jtArGTpHRVkqSApSQY0UsH-PHZb3V93NDq1S17YpacahAgr3tHEnhOUHQBCGcwg__&Key-Pair-Id=K1M0LPFHJMTXJX)
- library/bench/national-commission-2004-911-report.md: pages 1, 2, 4, 8, 10, 12, 162, 342, 466 of 585 (https://www.govinfo.gov/content/pkg/GPO-911REPORT/pdf/GPO-911REPORT.pdf)
- library/frontier-2020s/nyc-doi-2020-nypd-floyd-protests.md: pages 28, 31, 33, 92, 93 of 115 (https://www.nyc.gov/assets/doi/reports/pdf/2020/DOIRpt.NYPD%20Reponse.%20GeorgeFloyd%20Protests.12.18.2020.pdf)
- library/core-50/osc-2015-reproducibility.md: pages 32 of 84 (https://discovery.dundee.ac.uk/ws/files/7385883/RPP_SCIENCE_2015.pdf)
- library/frontier-2020s/petherick-2021-pandemic-fatigue-adherence.md: pages 18, 19 of 19 (https://www.nature.com/articles/s41562-021-01181-x.pdf?error=cookies_not_supported&code=7ad05115-0b7d-4e81-bd06-f369eda9e044)
- library/frontier-2020s/ross-arguedas-2022-echo-chambers-review.md: pages 11, 42 of 42 (https://ora.ox.ac.uk/objects/uuid:6e357e97-7b16-450a-a827-a92c93729a08/files/rzw12z639q)
- library/frontier-2020s/sec-2021-gamestop-staff-report.md: pages 42 of 45 (https://www.sec.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf)
- library/bench/us-doj-2016-neshoba-murders-report.md: pages 32, 34, 35, 36, 37, 39, 40, 43, 44 of 48 (https://www.justice.gov/crt/case-document/file/1041791/dl)
- library/frontier-2020s/us-senate-2021-capitol-attack-security-review.md: pages 1 of 128 (https://www.rules.senate.gov/imo/media/doc/Jan%206%20HSGAC%20Rules%20Report.pdf)
- library/bench/ventre-1981-crowd-ingress.md: pages 2, 8, 39, 40, 43, 44, 47, 48, 50, 60, 76, 79, 107, 115, 116, 152, 163, 164 of 164 (https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir81-2361.pdf)

## Full texts whose title was not confirmed

The fetched text does not carry the note's title. It was still compared.

- library/frontier-2020s/brohmer-2021-goal-contagion-meta.md: https://rips-irsp.com/articles
- library/frontier-2020s/dezeeuw-2020-tracing-normiefication.md: https://firstmonday.org/ojs/index.php/fm/article/view/10643
- library/bench/echr-2019-kavala-v-turkey.md: https://hudoc.echr.coe.int/app/conversion/docx/?library=ECHR&id=001-199515&filename=CEDH.docx
- library/bench/gallup-2019-wellcome-global-monitor.md: https://wellcome.org/insights/reports/wellcome-global-monitor-2018
- library/bench/gargano-2018-pay-attention.md: https://minerva-access.unimelb.edu.au/handle/11343/219238
- library/bench/gitlin-2013-occupys-predicament.md: https://researchonline.lse.ac.uk/id/eprint/49102/1/Calhoun_Occupy_Wall_Street_2013.pdf
- library/bench/goldhaber-1997-attention-economy-net.md: https://firstmonday.org/ojs/index.php/fm/article/view/519
- library/frontier-2020s/house-financial-services-2022-game-stopped.md: https://democrats-financialservices.house.gov/uploadedfiles/6.22_hfsc_gs.report_hmsmeetbp.irm.nlrf.pdf
- library/bench/house-of-commons-1721-committee-of-secrecy.md: https://ia800503.us.archive.org/32/items/bim_eighteenth-century_the-several-reports-of-t_great-britain-parliamen_1721/bim_eighteenth-century_the-several-reports-of-t_great-britain-parliamen_1721_djvu.txt
- library/frontier-2020s/ipcc-2020-thematic-study-public-order-events.md: https://www.ipcc.gov.hk/en/public_communications/ipcc_thematic_study_report.html
- library/frontier-2020s/korea-2023-disaster-safety-act-crowd-duty.md: https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=282883
- library/frontier-2020s/korea-2023-disaster-safety-act-crowd-duty.md: https://www.law.go.kr/LSW/lsInfoR.do?lsiSeq=282883&chrClsCd=010202&efYd=20260722&ancYnChk=0
- library/frontier-2020s/rose-2023-speed-size-bank-runs.md: https://fred.stlouisfed.org/
- library/bench/ruck-2019-ira-twitter-polls.md: https://firstmonday.org/ojs/index.php/fm/article/view/10107
- library/bench/satyanath-2017-bowling-for-fascism.md: https://www.zora.uzh.ch/handle/20.500.14742/130796
- library/bench/saudi-moh-2015-mina-statements.md: https://www.moh.gov.sa/en/ministry/mediacenter/news/pages/news-2015-09-24-007.aspx
- library/bench/sec-2003-global-research-settlement.md: https://www.sec.gov/newsroom/press-releases/2003-54-ten-nations-top-investment-firms-settle-enforcement-actions-involving-conflicts-interest-between
- library/bench/sec-2003-global-research-settlement.md: https://www.sec.gov/newsroom/press-releases/2003-54-ten-nations-top-investment-firms-settle-enforcement-actions-involving-conflicts-interest-between
- library/frontier-2020s/un-hrc-2023-korea-concluding-observations.md: https://digitallibrary.un.org/nanna/record/4028052/files/CCPR_C_KOR_CO_5-EN.pdf?withWatermark=0&withMetadata=0&registerDownload=1&version=1
- library/frontier-2020s/us-house-2020-hres-1154-qanon.md: https://www.govinfo.gov/content/pkg/BILLS-116hres1154eh/html/BILLS-116hres1154eh.htm

## OpenAlex title differs from the note title

The DOI resolves on OpenAlex to a title that shares under half of its long words with the note's title. Check the DOI before trusting the abstract comparison.

None.

## Hosts dropped after a refusal

Two refusals in a row (401, 403 or a bot check), one 429, a proxy refusal or three network errors. The host was not called again.

- academic.oup.com: 403, 2 in a row
- cris.maastrichtuniversity.nl: 403, 2 in a row
- dl.acm.org: 403, 2 in a row
- doi.apa.org: 403, 2 in a row
- econtent.hogrefe.com: 403, 2 in a row
- escholarship.org: 403, 2 in a row
- journals.sagepub.com: 403, 2 in a row
- keele-repository.worktribe.com: 403, 2 in a row
- onlinelibrary.wiley.com: 403, 2 in a row
- papers.ssrn.com: 403, 2 in a row
- pure.mpg.de: 403, 2 in a row
- research.vu.nl: 403, 2 in a row
- sussex.figshare.com: 202, 2 in a row
- www.annualreviews.org: 403, 2 in a row
- www.cairn.info: 403, 2 in a row
- www.cochranelibrary.com: 429, 1 in a row
- www.pnas.org: 403, 2 in a row
- www.sciencedirect.com: 403, 2 in a row
- www.ssrn.com: errors: redirects only to the dropped host papers.ssrn.com
- www.tandfonline.com: 403, 2 in a row

## Fetch failures (host | status | error: count)

- api.openalex.org | 200 | OpenAlex record has no abstract: 139
- api.crossref.org | 200 | Crossref record has no abstract: 90
- doi.org | None | host not called: dropped earlier (errors: redirects only to : 60
- doi.org | 200 | page has almost no text (script-only page): 32
- pmc.ncbi.nlm.nih.gov | 200 | page has almost no text (script-only page): 27
- onlinelibrary.wiley.com | None | host not called: dropped earlier (403, 2 in a row): 25
- doi.org | 403 | HTTP 403: 18
- doi.org | None | host not called: dropped earlier (403, 2 in a row): 14
- journals.sagepub.com | None | host not called: dropped earlier (403, 2 in a row): 13
- www.nber.org | 403 | HTTP 403: 12
- www.sciencedirect.com | None | host not called: dropped earlier (403, 2 in a row): 9
- papers.ssrn.com | None | host not called: dropped earlier (403, 2 in a row): 8
- www.tandfonline.com | None | host not called: dropped earlier (403, 2 in a row): 8
- dl.acm.org | None | host not called: dropped earlier (403, 2 in a row): 7
- pmc.ncbi.nlm.nih.gov | 200 | bot check or access page instead of the text: 6
- www.pnas.org | None | host not called: dropped earlier (403, 2 in a row): 6
- iris.unil.ch | 200 | page has almost no text (script-only page): 5
- sociologicalscience.com | 404 | HTTP 404: 4
- www.ebi.ac.uk | 503 | HTTP 503: 3
- ink.library.smu.edu.sg | 200 | page has almost no text (script-only page): 3
- cdr.lib.unc.edu | None | URLError: <urlopen error [Errno 104] Connection reset by pee: 3
- academic.oup.com | None | host not called: dropped earlier (403, 2 in a row): 3
- dl.acm.org | 403 | HTTP 403: 2
- www.tandfonline.com | 403 | HTTP 403: 2
- journals.sagepub.com | 403 | HTTP 403: 2
- onlinelibrary.wiley.com | 403 | HTTP 403: 2
- www.pnas.org | 403 | HTTP 403: 2
- escholarship.org | 403 | HTTP 403: 2
- www.cairn.info | 403 | HTTP 403: 2
- research.vu.nl | 403 | HTTP 403: 2
- www.govinfo.gov | 200 | page has almost no text (script-only page): 2
- www.sciencedirect.com | 403 | HTTP 403: 2
- hdl.handle.net | 403 | HTTP 403: 2
- www.annualreviews.org | 403 | HTTP 403: 2
- cris.maastrichtuniversity.nl | 403 | HTTP 403: 2
- eprints.keele.ac.uk | 403 | HTTP 403: 2
- dspace.mit.edu | 405 | HTTP 405: 2
- www.ebi.ac.uk | 500 | HTTP 500: 2
- eutils.ncbi.nlm.nih.gov | 200 | XML holds no body (full text not released): 2
- www.dklevine.com | None | URLError: <urlopen error [Errno 104] Connection reset by pee: 2
- osf.io | 200 | page has almost no text (script-only page): 2
- www.annualreviews.org | None | host not called: dropped earlier (403, 2 in a row): 2
- archive.nyu.edu | 503 | HTTP 503: 1
- hdl.handle.net | 202 | HTTP 202 (request held, likely a browser check): 1
- uwe-repository.worktribe.com | 403 | HTTP 403: 1
- www.ebi.ac.uk | None | TimeoutError: The read operation timed out: 1
- urn.kb.se | 200 | bot check or access page instead of the text: 1
- europepmc.org | 403 | HTTP 403: 1
- www.physiology.org | 403 | HTTP 403: 1
- www.ocf.berkeley.edu | None | URLError: <urlopen error [Errno 104] Connection reset by pee: 1
- www.sociologicalscience.com | 404 | HTTP 404: 1
- arks.princeton.edu | None | too many redirects: 1
- www.nejm.org | 403 | HTTP 403: 1
- academic.oup.com | 403 | HTTP 403: 1
- dash.harvard.edu | 200 | PDF has almost no text layer (32 pages): unread: 1
- repec.org | None | URLError: <urlopen error [Errno 104] Connection reset by pee: 1
- hudoc.echr.coe.int | 200 | page has almost no text (script-only page): 1
- scholar.harvard.edu | 503 | HTTP 503: 1
- www.cochranelibrary.com | 429 | HTTP 429: 1
- web.archive.org | None | URLError: <urlopen error [Errno 104] Connection reset by pee: 1
- gala.gre.ac.uk | 403 | HTTP 403: 1
- downloads.hindawi.com | 403 | HTTP 403: 1
- doi.org | 202 | HTTP 202 (request held, likely a browser check): 1
- pure.mpg.de | None | host not called: dropped earlier (403, 2 in a row): 1
- projecteuclid.org | 200 | page has almost no text (script-only page): 1
- www.cogitatiopress.com | 200 | empty response: 1
- repository.ubn.ru.nl | 403 | HTTP 403: 1
- scholar.colorado.edu | 403 | HTTP 403: 1
- www.mdpi.com | 200 | page has almost no text (script-only page): 1
- www.jneurosci.org | 403 | HTTP 403: 1
- researchdatabase.minneapolisfed.org | 403 | HTTP 403: 1
- www.bmj.com | 403 | HTTP 403: 1
- scholarworks.calstate.edu | 403 | HTTP 403: 1
- figshare.com | 202 | HTTP 202 (request held, likely a browser check): 1
- www.chronicle.com | 403 | HTTP 403: 1
- ijal.khu.ac.ir | None | URLError: <urlopen error [Errno 104] Connection reset by pee: 1
- www.journals.uchicago.edu | 403 | HTTP 403: 1
- digitalcommons.chapman.edu | 403 | HTTP 403: 1
- hdl.handle.net | None | host not called: dropped earlier (403, 2 in a row): 1
- pure.au.dk | 403 | HTTP 403: 1
- www.aeaweb.org | 403 | HTTP 403: 1
- ejpr.onlinelibrary.wiley.com | 403 | HTTP 403: 1
- direct.mit.edu | 403 | HTTP 403: 1
- escholarship.org | None | host not called: dropped earlier (403, 2 in a row): 1
- econtent.hogrefe.com | 403 | HTTP 403: 1
- researchonline.gcu.ac.uk | 403 | HTTP 403: 1
- ourarchive.otago.ac.nz | 200 | page has almost no text (script-only page): 1
- api.crossref.org | 404 | HTTP 404: 1
- www.resuscitationjournal.com | 403 | HTTP 403: 1
- pmc.ncbi.nlm.nih.gov | 404 | HTTP 404: 1
- doi.org | None | URLError: <urlopen error Tunnel connection failed: 502 Bad G: 1
- eprints.soton.ac.uk | 401 | HTTP 401: 1
- osf.io | 410 | HTTP 410: 1
- nottingham-repository.worktribe.com | 403 | HTTP 403: 1
- sro.sussex.ac.uk | 202 | HTTP 202 (request held, likely a browser check): 1
- www.crimrxiv.com | 403 | HTTP 403: 1
- www.govinfo.gov | None | over the 40 MB cap: 1
- digitallibrary.un.org | 202 | HTTP 202 (request held, likely a browser check): 1
- scholarspace.manoa.hawaii.edu | 200 | bot check or access page instead of the text: 1
