# Red-team round 1, part L5: 30 library source notes

- Date: 2026-12-26. Agent: skeptic. No repo file edited except this one.
- Units: 30. Pass: 18. Minor: 9. Fail: 3. **Fail rate: 3 of 30 (10.0%).**
- Fails by class: W48/W50 absence or "unverified" line that a held note answers: 3 (moscovici-1980, vosoughi-2018, schroeder-2026).
- Two of the three are judgement calls and are marked as such: vosoughi-2018 (the omitted items are contrary held studies, not formal replies; same kind as centola-2007 in part L1) and schroeder-2026 (the held study is a laboratory test, so "crowd-scale impact is untested" is false only on a wide reading). moscovici-1980 is clear. Without the two, the rate is 1 of 30 (3.3%).
- Seven of the nine minors are judgement calls (marked in the table). None would become a fail under the rule below.
- All 30 audited. Every record was fetched today from Crossref, OpenAlex or Open Library. Also opened: arXiv, PubMed, PMC through NCBI efetch, Retraction Watch, the DOJ report PDF, the Allcott 2020 authors' PDF, the AEA page, the Arslan blog post and the Groningen copy of Spears 2016.
- Not re-opened today (details at the end): the text of the Verma notice, the Wilson and Sherrell abstract, and every Wikipedia page used by five notes.

## How two rules were applied

- **W42 ("Cards that depend on it").** All 30 notes name topics, not files. Known repo-wide open item; listed once below; sets no verdict. If W42 is counted per unit, all 18 passes become minor; the fail count does not change.
- **W50 / W48 (later item held in the library).** Same rule as part L1, with one line added so that it can be applied mechanically:
  - **Fail** when the note carries an explicit absence or "unverified" statement ("not opened", "untested", "not from an opened critique") that a held, verified note answers today, or when the omitted item is a formal reply, comment or correction to this paper.
  - **Minor** when the note is silent on a held note that records a tension on a secondary point, a different outcome, or a friendly critique whose content the note already states from another source. Also minor: "later item unopened" (the note says an item was not opened and an abstract or open text is available today).

## Table

| # | note | verdict | class | finding |
|---|---|---|---|---|
| 1 | bench/tufekci-2017-twitter-tear-gas | pass | | Record and publisher description match. Kübler review and Tufekci reply: both records still carry no abstract. "Not tested on a systematic sample" is scoped to records opened and holds. |
| 2 | bench/turner-1987-rediscovering-social-group | minor | W49 twin drift (judgement) | Calls barreto-2017 and steffens-2021 "independent" support. Hogg co-wrote this book and barreto-2017; the steffens note calls independence its main problem. |
| 3 | bench/us-doj-2016-neshoba-murders-report | pass | | Every date, clock time and count traced in the report text (PDF opened, 200). |
| 4 | bench/van-dick-2018-identity-leadership-global | pass | | 5,290, more than 20 countries, 13 languages: match. Barreto comparison (.60 vs .35) matches that note. |
| 5 | bench/verma-2014-expression-of-concern-kramer | pass | | Record, date and update-to relation match at Crossref. Notice text not re-opened (see end). "No direct replication is in the library": holds. |
| 6 | bench/voigtlander-2015-nazi-indoctrination | pass | | 1996 and 2006 surveys, 2 to 3 times, pre-1914 districts: match. |
| 7 | bench/wagenmakers-2016-facial-feedback-rrr | pass | | 17 labs, 0.82, 0.03, -0.11 to 0.16: match. Noah 2018, Coles 2019 and coles-2022 lines match. Outside find: Strack's 2016 reply. |
| 8 | bench/weber-1978-economy-society | pass | | Edition record matches Open Library. Charisma content comes from a Wikipedia page, as the note says: not re-opened (429). |
| 9 | bench/weingarten-2016-primed-concepts-action | pass | | 352, 133, 84, d 0.332 and 0.352: match. Mac Giolla 2024 figures match. No bias-corrected reanalysis found among citing works: line holds. Cards line says "Planned" claim; the claim now exists. |
| 10 | bench/wilson-1993-source-effects-meta | minor | later item unopened | Pornpitakpan 2004 is "found at Crossref but not opened"; its abstract is open on OpenAlex. 9% and 16% not re-opened. |
| 11 | bench/wimmer-2010-beyond-racial-homophily | pass | | Matches the abstract. Kossinets and McPherson lines match those notes. |
| 12 | bench/yechiam-2019-acceptable-losses | pass | | Matches the PubMed abstract. Zeif, Mrkva, Brown, Ruggeri lines match. walasek-2024 is held and unlinked (advisory). |
| 13 | bench/ziegelmeyer-2010-fragility-cascades | pass | | One-third and 15%: match. No-replication line tried on OpenAlex citing works: holds. |
| 14 | bench/zimbardo-1969-human-choice | pass | | Record matches. Belgian-soldier reversal and "twice as long" found in the open copy of Spears 2016. |
| 15 | core-50/bak-coleman-2021-stewardship | pass | | Matches. Both letter records have no abstract at Crossref; OpenAlex holds only the first lines of the reply and wrong text for the letter. "No other critique" tried: holds. |
| 16 | core-50/capraro-2025-consensus-statement | pass | | Matches Crossref (v3, 128 authors, Haidt among them). Every point attributed to Arslan is on the blog page. |
| 17 | core-50/costello-2024-ai-conspiracy-dialogues | minor | W50-adjacent (judgement) | Silent on held same-lab note costello-2026-unfolding-conspiracies, which reports mixed follow-up at 1 to 2 months. All correction history verified. |
| 18 | core-50/gonzalez-bailon-2023-ideological-segregation | minor | W50-adjacent (judgement) | Summarises the Freiling and Scheufele reply but not the letter it answers, written by this paper's first two authors. The freiling note's review block already records that letter. |
| 19 | core-50/guess-2023-reshares | pass | | Matches the abstract. Critique lines match the held notes. Same omission as unit 18, less direct here (advisory). |
| 20 | core-50/haidt-2024-anxious-generation | minor | W50-adjacent (judgement) | Reports the Odgers review but not the author's held reply (haidt-2026-social-media-harm); lemahieu-2025 and ferguson-2025 also unlinked. |
| 21 | core-50/milgram-1974-obedience | pass | | 26 of 40, Burger (70 adults, 150 V), Perry 18 of 23 and the other cross-claims match records and notes. Wikipedia-sourced details not re-opened. |
| 22 | core-50/moscovici-1980-conversion | **fail** | W48, W50 | Says Martin and Hewstone's work was not opened and must not be cited "until source notes exist". martin-2003-source-status-processing is held and verified, and names this note. |
| 23 | core-50/richerson-2004-not-by-genes-alone | minor | W48-adjacent (judgement) | "One critique of the conformist-bias argument is in the library." Two are held: eriksson-2007 and acerbi-2016. |
| 24 | core-50/schelling-1978-micromotives | minor | later item unopened | Bruch and Mare reply: "no abstract available, argument not read". Full text is open at PMC4214614 and reports the code error. |
| 25 | core-50/schroeder-2026-ai-swarms | **fail** | W48, W50 (judgement) | "Crowd-scale impact is untested." go-2026-coordinated-llm-comments, held and verified, is an experiment on a coordinated LLM campaign and names this paper. The note omits it. |
| 26 | core-50/soros-1987-alchemy-finance | minor | W50-adjacent (judgement) | Names the 2013 special issue "and replies" but links only Notturno. cross-2013 (says it "targets" this note) and hommes-2013 are held and unlinked. |
| 27 | core-50/tetlock-2015-superforecasting | pass | | Matches Open Library description and the Mellers 2014, Mellers 2015, Hauenstein, Mandel and Katsagounos records and notes. |
| 28 | core-50/vosoughi-2018-true-false-news | **fail** | W50, W48 (judgement) | Names only juul-2021. drolsbach-2023 ("clearest direct counter-result") and cinelli-2020 ("main opposing data") are held and omitted; the scope limit is called "not a number from an opened critique". |
| 29 | frontier-2020s/allcott-2020-welfare-effects-social-media | minor | W49 / W50-adjacent (judgement) | Every full-text figure and page locator checked: all match. The well-being dispute is stated one-sidedly: thrul-2025 and the 2020 trial's own well-being paper (in the twin note) are missing. |
| 30 | frontier-2020s/allcott-2024-deactivation-2020-election | pass | | All full-text figures match PMC11126999; correction text matches PMC13011935; AEJ paper matches; SSRN paper still has no abstract. |

## Failed units

### 22. moscovici-1980-conversion: fail (W48, W50; clear)

- Note, Replication and critique, last two sentences: "Rival single-process models (Latané and Wolf's social impact account, Tanford and Penrod's model) and later elaboration-based models (Martin and Hewstone) are reported to dispute that two distinct processes exist. Those works were not opened in this batch, so that sentence is unverified and must not be cited as support or opposition until source notes exist."
- Evidence: `library/bench/martin-2003-source-status-processing.md` (verified: true, status: verified, doi 10.1002/ejsp.146, evidence_type critique). Its line 43: "Experiment 1 supports [[moscovici-1980-conversion]]. Experiment 2 reverses it under personal stakes, so the paper works as a boundary critique of the two-process account." `library/bench/moscovici-1969-consistent-minority.md` is also held, links to this note, and is not linked from it. No note exists for Latané and Wolf or for Tanford and Penrod (`ls library/*/`).
- Correction. Replace the two sentences with: "The library holds one direct test, [[martin-2003-source-status-processing]] (Martin and Hewstone 2003). In its first experiment only the minority source produced careful processing of the arguments, which fits conversion theory. In its second, when the message argued for an outcome that was bad for the person, only the majority source did. The authors name defensive, self-interested processing as the moderator. So the two-process account holds under a boundary condition, on two experiments from one lab without preregistration. The experiment behind the theory is [[moscovici-1969-consistent-minority]]. Rival single-process models (Latané and Wolf; Tanford and Penrod) have no source note here; do not cite them as support or opposition."
- Everything else passes: record at Crossref and OpenAlex, no abstract; Wood 1994 (97 experiments) matches its abstract. The Wikipedia page used for the summary was not re-opened (429).

### 28. vosoughi-2018-true-false-news: fail (W50, W48; judgement call)

- Note, Replication and critique: "The main critique is [[juul-2021-cascade-size-matching]]." and "This limit is the librarian's reading of the sampling design, not a number from an opened critique." No other opposing note is named (grep for `drolsbach`, `cinelli`, `altay` in the note: no hit).
- Evidence, three held and verified notes that name this one:
  - `library/frontier-2020s/drolsbach-2023-community-fact-checked.md` line 54: "This is the clearest direct counter-result to [[vosoughi-2018-true-false-news]]: same platform, same kind of cascade measure, opposite sign. The authors attribute the difference partly to sample selection." Line 48: misleading posts received 36.62% fewer retweets.
  - `library/frontier-2020s/cinelli-2020-covid-infodemic.md` line 40: "This is the main opposing data for the faster-and-farther claim."
  - `library/frontier-2020s/altay-2023-misinformation-on-misinformation.md` line 43: "On speed it targets the general reading of [[vosoughi-2018-true-false-news]]".
- Correction. Replace the last sentence of the section ("This limit is ... opened critique.") with: "The library holds opposing data. [[drolsbach-2023-community-fact-checked]] found, among community fact-checked posts on the same platform, that misleading posts received 36.62% fewer retweets than posts rated not misleading; its authors put the difference partly down to sample selection, which is the scope limit above. [[cinelli-2020-covid-infodemic]] found no difference in spreading pattern between reliable and questionable sources; it classifies sources, not stories, and covers one topic. [[altay-2023-misinformation-on-misinformation]] argues against the general reading of the speed result."
- Why a judgement call: the omitted items are contrary studies, not replies to this paper (the L1 centola-2007 case). It is the stronger of the two judgement fails, because two held notes describe themselves as the main counter-evidence to this one.
- Everything else passes: 126,000 stories, 3 million people, 4.5 million shares, 95 to 98% agreement match the abstract; Crossref `updated-by` empty; Juul summary matches its note. Cross-mode wording hit (line 54, "more than 4.5 million times by", shared with prollochs-2021 full text) is a number phrase, not a copy.

### 25. schroeder-2026-ai-swarms: fail (W48, W50; judgement call)

- Note, Replication and critique, last sentence: "Evidence that AI persuasion works at the individual level comes from studies such as [[costello-2024-ai-conspiracy-dialogues]]; crowd-scale impact is untested." The note names no test of coordinated accounts (grep for `go-2026`: no hit).
- Evidence: `library/frontier-2020s/go-2026-coordinated-llm-comments.md` (verified: true, verified_on 2026-12-13, doi 10.18653/2026.emnlp-main.1862). Its Key findings: 1,000 U.S. adults; a coordinated multi-agent LLM campaign against independent AI comments and human comments; coordinated and independent AI did not differ on the whole sample (+0.27 vs +0.29, p = .781); among readers who started opposed the coordinated campaign was stronger (d = +0.17, p = .028); only the coordinated campaign cut the variance of opinion (11.9%). Its critique section: "The authors frame their result as early evidence for the swarm risk set out in [[schroeder-2026-ai-swarms]]." `library/frontier-2020s/costello-2026-llm-bunking-conspiracies.md` line 45 also calls itself "the measured version of the risk described in" this note.
- Correction. Replace "crowd-scale impact is untested." with: "impact at platform scale is untested in the field. The library holds one laboratory test of a coordinated campaign, [[go-2026-coordinated-llm-comments]] (1,000 U.S. adults). Coordinated AI comments moved the average reader no more than independent AI comments (+0.27 against +0.29 on a 7-point scale, p = .781). They moved more of the readers who started opposed (d = +0.17, p = .028) and were the only condition that narrowed the spread of opinion (variance down 11.9%). Its authors present it as early evidence for the risk set out here. It is one study with one exposure session."
- Why a judgement call: "crowd-scale" can be read as "in the field, at platform scale", and on that reading the line is true and the unit is a minor (held test omitted). I fail it because a reader of this note is told no test exists while the library holds the one direct test.
- Everything else passes: Crossref record (22 authors, Science 391(6783), 354-357, 22 January 2026), arXiv 2506.06299, and both follow-up preprints match. "Binding" in the note is an inference from the arXiv abstract, not its word (advisory).

## Minor units

### 2. turner-1987-rediscovering-social-group: minor (W49, judgement call)

- Note: "Direct experimental tests came from the same group in [[abrams-1990-self-categorization-influence]]. Independent quantitative support for one derived prediction ... comes from [[barreto-2017-prototypical-leaders]] and [[steffens-2021-leader-prototypicality]]."
- Evidence: this note's own `authors` field lists Hogg, Michael A.; `barreto-2017` authors are Barreto and Hogg, and its note says "It does not supply independent, adversarial confirmation." `steffens-2021` line 45: "Independence is the main problem ... The theory's authors are pooling a literature they largely produced."
- Correction: replace "Independent quantitative support" with "Meta-analytic support, not independent of the theory's authors," and add after the two links: "(Hogg co-wrote this book and the first; the second is by the theory's later developers)".
- Why minor and a judgement call: the only card that cites the note is graded `contested`, so no grade rests on the word. On a strict reading a wrong independence statement is a fail.

### 10. wilson-1993-source-effects-meta: minor (later item unopened)

- Note: "A later narrative review by Pornpitakpan (2004, doi 10.1111/j.1559-1816.2004.tb02547.x) was found at Crossref but not opened."
- Evidence: https://api.openalex.org/works/doi:10.1111/j.1559-1816.2004.tb02547.x carries the abstract.
- Correction: replace "was found at Crossref but not opened" with "(abstract read on OpenAlex) covers five decades of studies. Main-effect studies favour the high-credibility source. Interaction studies show that credibility can be a liability under some conditions. The moderators fall into five groups: source, message, channel, receiver and destination. It is a narrative review and gives no pooled size."

### 17. costello-2024-ai-conspiracy-dialogues: minor (W50-adjacent, judgement call)

- Evidence: `library/frontier-2020s/costello-2026-unfolding-conspiracies.md`: "Follow-up 1 to 2 months later gave mixed results" and "That contrasts with the 2-month persistence reported in the 2024 paper." The 2024 note's body does not link it.
- Correction: add after the Boissin sentence: "The lab's own later study of fresh conspiracy theories, [[costello-2026-unfolding-conspiracies]], found mixed results at follow-up after 1 to 2 months. Durability did not fully repeat there."
- Verified today: PubMed 39264999 (2190 believers; erratum 22 October 2026; expression of concern 11 June 2026), Crossref abstract (2044), Retraction Watch page (screening criteria, public dataset, Nyhan's two experiments), erratum record (no open text: the note's "could not open" still holds), Ballot 2026, Meyer 2024, Boissin 2025. No published direct replication by another lab among citing works on OpenAlex: line holds.

### 18. gonzalez-bailon-2023-ideological-segregation: minor (W50-adjacent, judgement call)

- Evidence: `library/frontier-2020s/freiling-2025-industry-control-reply.md` review block: "the letter answered is Gonzalez-Bailon and Lazer, PNAS 122, e2522011122, whose Crossref record was opened (no abstract)". Crossref record https://api.crossref.org/works/10.1073/pnas.2522011122: "Scientific standards suffer from misrepresenting past work", 17 November 2025.
- Correction: add after the Freiling sentence: "That letter replies to one by this paper's first two authors (González-Bailón and Lazer 2025, PNAS 122(47), e2522011122, doi 10.1073/pnas.2522011122; record opened, no abstract, text not read)."
- Advisory: "Two points bear on this paper directly" does not say whose points they are.

### 20. haidt-2024-anxious-generation: minor (W50-adjacent, judgement call)

- Evidence: `library/frontier-2020s/odgers-2024-great-rewiring.md`: "The targets replied. In [[haidt-2026-social-media-harm]], Haidt and Rausch say the three longitudinal studies the review cites do not support its reverse-direction-only reading". The book note names the review and not the reply.
- Correction: add after the Odgers sentence: "Haidt and Rausch answered that review in [[haidt-2026-social-media-harm]]; the reply comes from the book's author and was not checked against the studies. Pooled experiments are in [[lemahieu-2025-social-media-abstinence]] and [[ferguson-2025-social-media-experiments]]."

### 23. richerson-2004-not-by-genes-alone: minor (W48-adjacent, judgement call)

- Note: "One critique of the conformist-bias argument is in the library."
- Evidence: `library/bench/acerbi-2016-conformity-signatures.md` (evidence_type critique): the S-shaped curve used as the mark of conformist copying appears with no conformist bias.
- Correction: "Two critiques that bear on the conformist-bias argument are in the library." and add: "[[acerbi-2016-conformity-signatures]] shows that the population-level curve taken as the sign of conformist copying can arise without it."
- Why a judgement call: Acerbi targets the evidence for conformity, not the book's models.

### 24. schelling-1978-micromotives: minor (later item unopened)

- Note: "(doi 10.1086/597599; record opened at https://api.crossref.org/works/10.1086/597599, no abstract available, argument not read)".
- Evidence: full text opened today through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4214614&retmode=xml. The Introduction reports an error in the authors' code and states that the 2006 findings on continuous functions were wrong.
- Correction: replace the bracket with "(doi 10.1086/597599; full text open at PMC4214614). They report an error in their code, state that their 2006 results for continuous functions were wrong, and agree that continuous functions with a strong enough response to racial mix produce segregation. They keep their broader claim about the form of preferences."
- Advisory: field tests of tipping held in the library, card-2008-tipping-segregation and easterly-2009-racial-tipping-point, are not linked.

### 26. soros-1987-alchemy-finance: minor (W50-adjacent, judgement call)

- Evidence: `library/bench/cross-2013-reflections-soros.md` line 36: "This is a friendly critique ... It targets [[soros-1987-alchemy-finance]]." `library/bench/hommes-2013-reflexivity-expectations-feedback.md` line 48 and `library/bench/bond-2012-real-effects-financial-markets.md` line 43 also name this note. All three are from, or bear on, the special issue the note describes.
- Correction: add after the Notturno sentence: "Two more papers from that issue are in the library. [[cross-2013-reflections-soros]] drops the claim of a clean line between economics and the physical sciences and keeps the dynamic claim. [[hommes-2013-reflexivity-expectations-feedback]] restates reflexivity as expectations feedback that can be tested. [[bond-2012-real-effects-financial-markets]] covers a narrower feedback, through rational learning from prices."
- Why minor: the philosophical objection is already stated through Notturno.

### 29. allcott-2020-welfare-effects-social-media: minor (W49 / W50-adjacent, judgement call)

- Note: "The well-being gain is also disputed: pooled abstinence experiments in [[lemahieu-2025-social-media-abstinence]] and [[ferguson-2025-social-media-experiments]] find no reliable average effect."
- Evidence: `library/frontier-2020s/thrul-2025-reanalysis-abstinence-length.md` (breaks of 1 week or longer: d = 0.156; exploratory split). `library/frontier-2020s/allcott-2024-deactivation-2020-election.md`, "Later work": the 2020 trial's well-being paper (doi 10.1257/pol.20240806) reports a 0.060 SD gain after six weeks off Facebook.
- Correction: add after that sentence: "A reanalysis, [[thrul-2025-reanalysis-abstinence-length]], splits those experiments by length and reports a gain for breaks of 1 week or longer (d = 0.156); the split is exploratory. The 2020 trial's own well-being paper (doi 10.1257/pol.20240806, described in [[allcott-2024-deactivation-2020-election]]) reports a 0.060 SD gain after six weeks off Facebook; same team, so not independent."
- Verified today in the authors' copy (https://web.stanford.edu/~gentzkow/research/facebook.pdf, 200, 121 pages, dated November 8, 2019): 2,743; $102; 1,661 = 580 + 1,081; 81% match; 1,341; 0.03 (0.03), p 0.32, control mean 0.71; 0.02 (0.02) on 1,661; 0.02 (0.03) on 818; -0.03 (0.02), p 0.18; 43%; 0.07 (0.06), p 0.27; -0.04 (0.02), p 0.06, q 0.08; -0.00 (0.02), p 0.91; -0.16 (0.04); -0.20 (0.05); -0.10 (0.04), p 0.01; -0.06 (0.04), p 0.16; p 0.09 in footnote 22. Page locators checked for pp. 13, 15, 16, 21, 22 and OA pp. 19, 21, 22, 23: all right. The AEA page carries the full last sentence of the abstract, as the note says.

## Not re-opened

- **verma-2014**: `verified_via` https://pmc.ncbi.nlm.nih.gov/articles/PMC4115552/ returned a reCAPTCHA page; the PNAS PDF returned 403; Europe PMC full-text XML returned 500. Not worked around. The record (Crossref 10.1073/pnas.1412469111, 3 July 2014, update-to Kramer 2014) matches. Every Thesis and Key findings sentence of this note is therefore unchecked against the notice text today. It agrees with the held notes kramer-2014 and goldenberg-2020. Side note: PubMed attaches DOI 10.1073/pnas.1412583111 to this notice; Crossref gives that DOI to a separate Correction. Not a note defect.
- **wilson-1993**: `verified_via` https://link.springer.com/article/10.1007/BF02894421 returned 503 twice. Crossref and OpenAlex hold no abstract; Semantic Scholar says the abstract is withheld by the publisher. The figures 9% and 16%, and "only studies that reported significant findings", were not re-opened.
- **Wikipedia** returned 429 on two spaced attempts. Not re-opened: the charisma content of weber-1978 (four Key findings bullets); the summary content of haidt-2024; the procedural details of milgram-1974 beyond those confirmed in the Milgram 1963 and Burger abstracts; the summary of moscovici-1980; "little interest for decades" in soros-1987; the licence line in tufekci-2017.
- Details not on the page read (W44; none contradicted): vosoughi-2018, Method: the analysis repeated with bot accounts removed (not in the abstract). gonzalez-bailon-2023 and guess-2023-reshares: "It credits [[bagchi-2024-algorithms-curb-misinformation]]" (not in the Freiling abstract; the freiling note's review block ties it to the reference list). schroeder-2026: "binding".
- Texts the notes themselves say are unread, still closed today: Costello erratum (Crossref and OpenAlex: no text); Allcott, Kiefer and Tangkitvanich, SSRN 5341362 (no abstract); Kübler 2019 and Tufekci's reply; Wagner 2023; Gifford 2008 and Sokol 2007; Cheong and Jones 2021 (PMC holds a PDF only).
- Books not opened (record and jacket text only): turner-1987, tetlock-2015, richerson-2004, schelling-1978, soros-1987, milgram-1974, haidt-2024, weber-1978, tufekci-2017. The zimbardo-1969 chapter itself was not opened; its design was confirmed second-hand in Spears 2016.

## Outside finds (W40, no library note)

- Strack 2016, "Reflection on the Smiling Registered Replication Report", Perspectives on Psychological Science, doi 10.1177/1745691616674460. The original author's reply to unit 7; the note does not mention it. Title seen in citing works, not opened.
- González-Bailón and Lazer 2025, doi 10.1073/pnas.2522011122 (unit 18), and the paper it answers, Krause, Freiling and Scheufele 2025, doi 10.1073/pnas.2400928121. Records only.
- The Japan preregistration cited in costello-2024 (doi 10.17605/osf.io/5kpd4) mentions an earlier U.S. replication of Study 2A by the same outside team. No published record found.
- Bruch and Mare 2009 reply, PMC4214614 (unit 24; already reported by part L1).
- Pornpitakpan 2004 (unit 10).
- Seen in citing-work searches only, not opened: Payne, Brown-Iannuzzi and Loersch 2016, doi 10.1037/xge0000201 (priming, supporting side); Frydman and Krajbich 2021, doi 10.1287/mnsc.2021.3994 (cascades); Matias, Waldrip and Lazer 2026, doi 10.51685/jqd.2026.007 (replication of platform studies); Heiss and Freiling 2026, doi 10.1057/s41599-026-06690-6; Turner and colleagues 2025, doi 10.1073/pnas.2501819122.
- Already named in the notes, still without a note: Noah, Schul and Mayo 2018; Coles, Larsen and Lench 2019; Mac Giolla and colleagues 2024; Clark 1991; van de Rijt, Siegel and Macy 2009; Dienlin's review; Bronk 2018; Wagner 2023; Fraxanet 2025; the two Schroeder follow-up preprints.

## W42, listed once

Free-text "Cards that depend on it" in all 30 notes. Cited by no card, only by a claim or a case: us-doj-2016 (one case), weingarten-2016, capraro-2025, haidt-2024, richerson-2004, tetlock-2015 (claims only), guess-2023-reshares (claims and one case). Cited by no card, claim or case at all: bak-coleman-2021 (named only in a review block of `frontier/hypothesis-protest-news-not-calls.md`). Stale "Planned" wording: weingarten-2016 ("Planned ledger claim on behavioural priming"; `ledger/claims/behavioural-priming.md` exists and cites it), richerson-2004 and tetlock-2015 ("Planned cards").

## Tool coverage note

`wording_check.py --offline` reported 0 prose hits and 0 quote-rule hits for all 30. Cross mode gave one hit (vosoughi-2018, a number phrase; not a copy). The cache held neither abstract nor full text for 11 notes: haidt-2024, milgram-1974, moscovici-1980, schelling-1978, soros-1987, tetlock-2015, turner-1987, verma-2014, weber-1978, wilson-1993, zimbardo-1969. Compared by eye with a text fetched today, no run of 7 words: tetlock-2015 (Open Library description), schelling-1978 (Open Library description), moscovici-1980 (Wood 1994 abstract), zimbardo-1969 (Spears 2016, by script), plus richerson-2004 and yechiam-2019 against their fetched texts. A script check of allcott-2020, allcott-2024, costello-2024 and capraro-2025 against the full texts and pages fetched today found only a number string and two URLs. Not compared with any source text, because none could be opened: verma-2014, wilson-1993, weber-1978, haidt-2024, milgram-1974, soros-1987, turner-1987. W54 is unchecked for those seven.
