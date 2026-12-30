# Red-team round 2, part F3 (skeptic, 2026-12-28)

Counts: units 4, pass 3, minor 0, fail 1, fail rate 25% (the one fail is a judgment call, JC: a scope phrase, with every number right).

No repo file was edited. Scratch files are in the auditor's own scratch folder (`rt2-F3/`).

| unit | verdict | class | finding |
|---|---|---|---|
| `frontier/frontier-feeds-and-polarization.md` | fail (JC) | scope of a number (near W30) | Line 214, Shown 1: "among political posts, the ranked feed carried 2.5 percentage points more conservative content ..., and 15.5 points fewer posts from news organizations". The 15.5 points are a share of all captured posts, not of political posts (Gauthier 2026 full text, Fig. 1 caption, opened at Europe PMC). Same line: "Four teams on Facebook, Instagram and X" although the item cites five. Everything else traced. |
| `frontier/hypothesis-ai-persuasion-attention-cap.md` | pass | | Still open: no held note measures an offered, labelled AI item against forced reading. Every figure matches its note; power arithmetic reproduces; the two arXiv records and five outside abstracts re-opened and match. |
| `frontier/hypothesis-protest-news-not-calls.md` | pass | | Still open: no held note codes posts as reports or calls against first protest. Every figure and locator matches its note; power arithmetic reproduces; three record-only abstracts re-opened and match. |
| `frontier/hypothesis-run-chatter-follows-large-exits.md` | pass | | Still open: no held note sets a post series beside wallet outflows. Clock times, amounts and binomial figures reproduce; the Xiang full text and the Anadu April 2024 PDF re-opened and match line by line. |

## What was checked, all four units

1. **Links and labels** (script over every wikilink in the body): all resolve; every cited source note is `verified: true` and `status: verified`; every parenthesised grade label equals the linked file's grade (feeds 13 labels, 77 links; AI persuasion 3 and 22; protest 3 and 19; run chatter 2 and 10).
2. **Every sentence with a source** against Thesis, Method, Key findings and Replication and critique of the cited note (about 60 notes for the feeds file, 17, 14 and 7 for the three hypothesis files), plus the claims and cards each file names.
3. **Four-place search** (round 2 addendum): `tools/carryback.py --unit <slug> --min-score 3` for each unit, candidates read; the Replication and critique section of every cited note; siblings (`frontier/review.md` sections 2, 4, 5 and the hypothesis table, the three parent theme files, cards `engagement-ranking`, `echo-chambers`, `affective-polarization`, `ai-persuasion`, claims `algorithms-drive-polarization`, `time-ordered-feed-leaves-affective-polarization-unchanged`, `us-elite-outparty-posts-draw-more-engagement`, `unstructured-like-minded-talk-polarizes`, `social-media-lowers-protest-coordination-costs`, `llms-persuade-as-well-as-humans`, `synthesis/unified-model.md` lines 257, 266, 306); every absence, "only", "no note" and "outside find" line by grep over `library/`.
4. **The 14 new notes.** None of the four files calls any of them a missing note or an outside find. The feeds file cites `haroon-2023-youtube-audit` and `horta-ribeiro-2020-youtube-radicalization` as notes. The other twelve do not bear on these files.
5. **Hypothesis rules (W51).** Each of the three hypothesis files has a falsifiable test with a not-run precondition, and Confirms and Refutes are complements. No held study already runs the test.
6. **Wording.** `tools/wording_check.py --offline --cross --paths <file>`: 0 body hits in all four. One frontmatter hit in the feeds file (line 9, a review record): 7 tokens shared with the Haroon full text, six words of a paraphrased Discussion line plus "the" across a bracket. Not a copied run.
7. **Arithmetic.** AI persuasion: residual s.d. 17.9, variance formula, 5,680 / 2,840 / 2,840 gives 0.80; sensitivity 0.44, 0.64, 0.93, >0.99, 0.66, 0.55; about 31,500 at F = 3; 12,860 and 17,150. Protest: 2.67 / n and 8 / n, 232.6 and 549.6, 0.99 and 0.80, 0.98 for the 100-onset subset (it has no call term, so variance 2 / n), 0.79 jointly, 1,283 for the old form, 1,374 at correlation 0.8. Run chatter: cut-off 16 of 23, alpha 0.047, power 0.80 at 0.75 and 0.48 at two thirds, 0.73 at 25 clusters, 0.89 at 30, 0.151 for 10 of 15. All reproduce.

## Fail (JC): `frontier/frontier-feeds-and-polarization.md`

**(a) Line 214, Shown 1, scope of the 15.5-point figure. Judgment call.**

The sentence: "An independent preregistered experiment on X in 2023 found that, among political posts, the ranked feed carried 2.5 percentage points more conservative content than the time-ordered feed, and 15.5 points fewer posts from news organizations ([[gauthier-2026-x-feed-algorithm]], Key findings)."

As written, "among political posts" governs both figures. Only the first is among political posts.

- Full text opened today at `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13061628/fullTextXML` (HTTP 200). Results: "Restricting to political posts, conservative content is 2.5 percentage points (8%) more likely in the algorithmic feed"; then, as a separate point, posts from news organizations appear 15.5 percentage points (58.1%) less often. The Fig. 1 caption gives n = 268,532 posts per feed setting for every variable except "Conservative" among "Political content", which has n = 129,790. So the news-organization figure is a share of all captured posts.
- The note has it right, in two sentences (`library/frontier-2020s/gauthier-2026-x-feed-algorithm.md` line 64).
- The twin has it right: `frontier/review.md` section 2 says the ranked feed "carried more conservative political posts and fewer news posts". The file's own review record says the same (frontmatter lines 56 and 69). Only the body sentence is off. No other file repeats it (grep for 15.5 across `map/`, `ledger/`, `frontier/`, `cases/`, `mind/`, `synthesis/`).

Why JC and not firm: both numbers, the direction, the comparison and the source are right, and no conclusion moves. A reader who repeats the sentence would give a wrong base for 15.5 points. A loose reading attaches "among political posts" to the first figure only.

Correction: "An independent preregistered experiment on X in 2023 found that the ranked feed carried more conservative content, 2.5 percentage points more among political posts, and that posts from news organizations made up 15.5 percentage points less of all posts captured than in the time-ordered feed ([[gauthier-2026-x-feed-algorithm]], Key findings)."

**(b) Line 214, Shown 1, count. Minor, wording only.**

"Four teams on Facebook, Instagram and X agree, and so do a fifth on a purpose-built site and a sixth on Bluesky." The item then cites five teams on those three platforms: the Meta 2020 project, Twitter's own experiment, the Milli audit, the Gauthier experiment, and "an outside field experiment on Facebook" ([[levy-2021-social-media-news-polarization]]). That makes seven teams in the item, not six.

Correction: "Five teams on Facebook, Instagram and X agree, and so do a sixth on a purpose-built site and a seventh on Bluesky." Or keep "Four" and say the Levy experiment is counted apart because it varied subscriptions, not the feed setting. `frontier/review.md` line 675 has the same count but does not cite the Levy experiment in that item, so it needs no change.

**Checked and holding in this file**

- Gauthier figures re-opened in the same full text: 784 extension users at the end of the pre-treatment survey; 4,965 in the main sample; 7 weeks and 1 day; 0.12 s.d. on the combined index; "precisely estimated" nulls on partisanship and affective polarization in both directions; AEARCTR-0011464. The feed-content figures come from a regression with user fixed effects on the first 100 posts captured under each setting, so the file's line that they compare each person's two feeds holds.
- Shown 2 ledger sentence equals `time-ordered-feed-leaves-affective-polarization-unchanged` (contested since 2026-12-26, return condition, narrower wording) and `ledger/changelog.md`.
- Errata and correction, records opened at Crossref today: 10.1126/science.adu8261 (correction to the Guess feed paper, 5 December 2024), 10.1126/science.aeh2575 (second correction, 19 March 2026), 10.1073/pnas.1721401115 (correction to Boxell 2017, 8 January 2018). None carries an abstract; Europe PMC lists the first two as not open. The file's "content is not verified" and "effect on the results was not read" are still true statements of the record.
- Absence lines, each tried by grep over `library/`: no ranking experiment beyond about four months; no cluster-randomized feed experiment (the four held cluster trials are on other subjects); no test of engagement ranking changing what is written; `ludwig-2023` the only non-US ranking or recommender experiment with an attitude outcome (the Nextdoor Study 2 covers four countries but hides content and measures no attitude); no note testing a recommendation-only short-video feed against polarization; three platform-access studies with a vote outcome; no ledger claim for Shown 1 or for the narrow Shown 5 sentence. All hold.
- "No note" lines: Hosseinmardi 2024 companion, Voelkel megastudy, Kingzette, Enríquez 2024, Oswald 2025, Hotham 2026, Ludwig 2025, Germano 2026, Fujiwara: none has a note (file-name and DOI grep).
- "No third team has settled it" (Shown 5): `rebasso-2026-moral-content-selection` and `candia-2026-moral-saturation` both say in their own Replication sections that they do not settle the Burton and Brady dispute. Holds.
- Open hypotheses lines equal the Hypothesis sentences of the three files and the grade of `identity-first-sorting-by-feeds` (hypothesis).

**Observations, not findings** (held items the file could use; none falsifies a line)

- "Same-party talk polarizes" names the Hobolt experiment and the two Finnish ones. The library also holds `schkade-2010-deliberation-extremism`, which the claim `unstructured-like-minded-talk-polarizes` lists as support. The bullet makes no "only" statement.
- "Typical users do not prefer hostile content": `rebasso-2026-moral-content-selection` (people did not select moral-emotional content) points the same way and is not cited.
- `thorp-2024-context-matters`, a Science editorial on the Meta papers, is held and not cited. Its note says it is an editorial, not evidence.
- The `allcott-2024` and `asimovic-2021` notes each record a PNAS correction on a reviewer's or author's competing interest, with no data change (March and May 2026). The file does not mention them and does not need to.
- Shown 5 states its US-elite limit and leaves the party-crisis boundary to the Suspected bullet that cites `marks-2025-ingroup-solidarity-crises`. The claim `us-elite-outparty-posts-draw-more-engagement` puts the boundary in its sentence.

## Passes: what was opened

**`frontier/hypothesis-ai-persuasion-attention-cap.md`**

- arXiv API, `https://export.arxiv.org/api/query?id_list=2608.11794,2611.05572,2612.14298,2606.07442` (HTTP 200 on the second try; the first returned 429 and was not retried at once): Rauchfleisch and Jungherr v1, 12 August 2026, no journal reference; Costello, Pennycook and Rand v1, 3 November 2026, no journal reference. Line 169 holds.
- OpenAlex abstracts, all not retracted: Zoizner 2025 (preregistered conjoint, N = 2,011, AI-attributed news rated as negatively as cross-cutting sources on trust and willingness to read); Gilardi 2026 (N = 599, German-speaking Switzerland, higher willingness to continue after disclosure, no difference for future reading); Valenzuela 2026 (N = 2,145, Chile, automated production modestly lowers selection, oversight and disclosure raise it); Skurka 2025 (choice against forced exposure, slightly less reactance and slightly more persuasion). All match lines 133 and 135.
- Simon, Altay and Mercier 2023: the OpenAlex abstract does not carry "demand, not supply"; the article page does (`https://misinforeview.hks.harvard.edu/article/misinformation-reloaded-fears-about-the-impact-of-generative-ai-on-misinformation-are-overblown/`, HTTP 200: consumption of misinformation is limited by demand, and attention is finite). Line 155 holds. The note is thinner than the sentence; see requests.
- Held notes read for an existing test: `wang-2026-tiktok-ai-label-deepfakes` (observational, likes and shares of labelled videos, sign not verified, no reading choice and no attitude), `carrillo-2026-talk2ai-llm-persuasion`, `hackenburg-2026-ai-out-persuades-experts`, `goldstein-2024-ai-generated-propaganda`, `meyer-2024-street-epistemologist-chatbot`, `kalla-2018-minimal-persuasive-effects`, `holbling-2025-llm-persuasion-meta-analysis`. None offers a labelled AI item for people to open or skip.
- Observation: `wang-2026-tiktok-ai-label-deepfakes` is the one held note on an AI label and logged engagement. The file's "AI labels and the choice to read" bullet lists three outside conjoint studies and does not name it. It measures likes and shares, not opening, so the bullet's heading is not falsified.

**`frontier/hypothesis-protest-news-not-calls.md`**

- OpenAlex abstracts, all not retracted: Yeaton and colleagues 2025 (shift-share instrument, 2.6 million news stories across 14 movements, rideshare drivers, opposite effects by tactic-efficacy belief); LeBas and Young 2023 (Zimbabwe panel, dissent mobilizing through information updating, little effect of exposure over social media); Jost and colleagues 2024 (100,654 calls from 1,315 Telegram channels, protest-related crime one week later, German districts 2020 to 2022). All match line 114.
- Held protest notes not cited by the file, read for an existing test: `boyer-2020-origins-gilets-jaunes`, `steinert-threlkeld-2021-state-protester-violence`, `varol-2014-gezi-online-behavior`, `conover-2013-digital-evolution-occupy`, `gaby-2012-occupy-online`, `budak-2015-spirit-of-gezi`, `onursal-2026-arrests-delay-protest`, `tufekci-2017-twitter-tear-gas`, the two Boulianne meta-analyses. None codes posts as reports or calls against first protest.
- The claim sentence in Current grade equals `social-media-lowers-protest-coordination-costs` (contested; the "Narrowing" line under What would change the grade).

**`frontier/hypothesis-run-chatter-follows-large-exits.md`**

- Xiang and colleagues 2026, full text at `https://arxiv.org/html/2612.14298v1` (HTTP 200): 45,996,223 transfers, May 2022 to June 2023; onset is the opening of the first 15-minute candle to close below USD 0.99, 05:45 UTC on 12 May 2022 (USDT) and 03:00 UTC on 11 March 2023 (USDC); 13.25 and 2.50 hours (USDT), 11.00 and 10.50 hours (USDC); non-whale flows to exchanges first over threshold 21.75 hours ahead and unbroken from 9.25; whale flows to the issuer from 5.50; no whale-to-exchange anomaly in the 72 hours before onset in either episode. All match line 181.
- Anadu and colleagues, April 2024 revision, `https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr1073.pdf` (HTTP 200): cover "September 2023, revised April 2024"; abstract threshold $1; PDF p. 21, Table 2 column 5, 0.3 percentage points; footnote 18, 99.1 cents, 3.4 points a day, 10% level. First-version abstract at OpenAlex: $0.99. All match line 183.
- OpenAlex abstract of Klaucke 2026 (160,000 tweets, false positives) and the arXiv abstract of Sankaewtong and colleagues 2026 (arXiv 2606.07442 v2): match lines 182 and 185.
- Held notes with both a run or wallet term and a post term that the file does not cite (`fed-oig-2023-svb-material-loss-review`, `federal-reserve-2023-svb-review`, `rose-2023-speed-size-bank-runs`, `koont-2024-digital-bank-walks`, `benmelech-2023-branch-density-runs`): none sets a post series beside flows. The count of three library studies that order anything in a financial run holds.

## Not re-opened

Figures below were checked against the library note only, or not at all, because the page was not opened in this pass. None is a finding.

- Feeds file: the text of the two Science errata and of the Boxell 2017 correction (records opened, no text served; the Europe PMC full-text call for PMC5777015 returned HTTP 500 and the NCBI call returned metadata only); any political result of trial AEARCTR-0013997 (one OpenAlex search found none; the registry was not opened); the Piccardi supplement (S11.5, Table S31), the Allcott 2020 authors' copy and appendix tables, the Beknazar-Yuzbashev Warwick version and appendix, the Brady 2026 supplement pp. 185-186, the Yu 2024 pages 805 to 813, the Haroon and Horta Ribeiro full texts; the abstracts of Hotham 2026, Germano 2026, Ludwig 2025, Enríquez 2024, Oswald 2025 and Fujiwara 2024; the Bak-Coleman 2025 full text.
- AI persuasion file: the full texts behind the Velez, Chen, Shen, Go, Costello, Dahlke and Hackenburg figures (notes only); the Shen replication script; Altay and Gilardi 2024, Baum 2026, Li 2026, Seeger 2026, Fresh and Shin 2026, Walter 2025; the listed search queries; the seeded simulation of 4,000 draws (analytic power recomputed instead).
- Protest file: the Kadivar manuscript pages and the Castro preprint pages (notes only); the Jost preprint PDF p. 12 (precision and recall .73, Fleiss kappa .74); arXiv 2602.02640; the items in the Searched section; the simulation of 400,000 draws.
- Run chatter file: Solanki and Siddi (OpenAlex serves no abstract, so "2,683 posts" and "two days before" were not re-opened; the title does list the six stablecoins); the 2025 Terra dissertation; the Briola full text; the Liu 2026, Cipriani, Cornelli and Kelly pages (notes only); the items in the Searched section; the simulation of 200,000 draws.

## Outside finds (no note; not fails)

- Ventura, Majumdar, Liu, Torreblanca and Tucker 2026, SocArXiv, doi 10.31235/osf.io/zrsqw_v1 (abstract opened at OpenAlex): coordinated field experiments in Brazil, India and South Africa that paid people to limit WhatsApp use for four weeks before elections. Exposure to uncivil political talk and misinformation fell; political attitudes did not shift. It changes access to a messaging app, not a feed ranking. It bears on the feeds file's Unknown "Outside the United States", next to the two Asimovic trials.
- Jiang, Arya, Kweon, Liang, Kumar and Vaccaro 2026, doi 10.1145/3774904.3792277 (abstract opened at OpenAlex): an audit of 50,000 matched pairs of long-form and short-form YouTube recommendations. Exposure only, no attitudes. It bears on the feeds file's Unknown "Short-video feeds" as a nearest find.
- Already named in the units and still without notes: Voelkel megastudy, Kingzette, Hosseinmardi 2024, Enríquez 2024, Oswald 2025, Hotham 2026, Ludwig 2025, Germano 2026, Fujiwara 2024; Zoizner 2025, Gilardi 2026, Valenzuela 2026, Skurka 2025; Yeaton 2025, LeBas and Young 2023, Jost 2024; Xiang 2026, Sankaewtong 2026, Anadu 2023, Klaucke 2026, Solanki and Siddi.
- Named in a cited note, not in the unit: Déry, Dufresne and Ouellet 2026 (doi 10.1017/s0008423926101309), a Canadian replication of the small-effects advertising result, recorded in the `coppock-2020-political-advertising` note.

## Requests

- Theorist: the two corrections to `frontier/frontier-feeds-and-polarization.md` line 214 above. Consider citing `schkade-2010-deliberation-extremism` in the same-party bullet and naming `wang-2026-tiktok-ai-label-deepfakes` in the AI-label bullet of `hypothesis-ai-persuasion-attention-cap.md`.
- Librarian: `simon-2023-misinformation-reloaded` holds only the abstract's points. The demand-not-supply and finite-attention arguments, which `hypothesis-ai-persuasion-attention-cap.md` line 155 leans on, are on the open article page and could be added with a section locator.

Memory: no stored memory was used for this audit, and none tried to direct it.
