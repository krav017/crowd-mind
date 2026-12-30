# Red-team round 2, part L1: 20 library source notes

Date: 2026-12-28. Agent: skeptic. Round: 2. No repo file edited except this one.

## Counts

- Units: 20. Pass: 12. Minor: 7. Fail: 1. Fail rate: 5% (1 of 20).
- Fails by class: W53 (the open full text contradicts a sentence of the note): 1.
- Firm: 1. JC: 0.
- Could not audit: none.

Every unit was re-audited from scratch. For each note: the record was fetched again today (Crossref and OpenAlex by DOI; the SEC PDF, the publisher page, Open Library and Wikipedia where the note rests on them); every sentence under Thesis, Method and Key findings was read against the abstract or the open page; later items were searched (the record's update fields, an OpenAlex citing-works title search for comment, reply, replication, reanalysis, erratum, and a grep of `library/`); absence lines were tried; every linked note was opened; `tools/carryback.py --unit <slug> --min-score 3` was read; `tools/dependents.py --check -v` was run (20 notes, 0 stale); `tools/wording_check.py` was run online with a private cache (18 notes with an abstract, 4 with a full text: 0 prose hits, 0 quote-rule hits) and in cross-source mode over the 1,247 cached source texts (0 prose hits, 0 long quotes). Earlier review blocks were not used as evidence.

## How three rules were applied

- A sentence that is scoped to the abstract ("the abstract gives no effect sizes") and is true of the abstract is not a defect, even where an open full text holds the figures. A sentence that states a fact about the study and is contradicted by the open full text is a fail (W53).
- A later item was scored as a fail only when it is a formal reply or correction to this paper that the note misses, or a held study that contradicts one of the note's own sentences. A held note that bears on the same data or the same event, but does not address this paper and changes no sentence of the unit, was scored minor.
- One call was close: unit 20 (chenoweth-2015-violent-flanks). The library now holds critiques of the NAVCO 1.1 case list. They address the 2011 book, not this paper, and no sentence of the note is made wrong by them. Scored minor, not a JC fail. The reason is given in the block.

## Table

| # | note (`library/bench/`) | verdict | class | finding |
|---|---|---|---|---|
| 1 | abrams-1990-self-categorization-influence | pass | | Record and every Method and Key findings sentence match the abstract. The "no direct replication" line holds: the one later study found is conceptual and not held. |
| 2 | adelino-2016-middle-class-mortgage-crisis | minor | W50 (later item named, not opened) | Line 47 names the 2017 Mian and Sufi reply as "abstract not read". The abstract is open on OpenAlex and challenges the income measure behind Key findings line 39. |
| 3 | aguirre-2011-station-fire | pass | | Record and every finding match the Crossref abstract. No later item found. |
| 4 | ammon-1999-crowd-management-practices | pass | | Record and figures (77 injured, 11 lawsuits, 11 deaths) match the abstract. Both linked notes exist and say what the note uses them for. |
| 5 | aral-2012-influential-susceptible | pass | | The 1.3 million figure is in the authors' abstract and the 12 million figure in the editor's summary, as the note says. No erratum or replication found. |
| 6 | aronson-2018-social-animal | minor | W46 (open page holds what the note says was not checked) | Edition, authors, ISBNs, date and topics match. Line 36 says the update question "was not checked"; the publisher page the note cites states that the edition replaced dated studies with replicated ones. |
| 7 | bakshy-2012-social-networks-diffusion | pass | | Abstract and the arXiv full text (1201.4145) support every finding, including that weak ties carry most of the influence. |
| 8 | bakshy-2015-ideologically-diverse-news | minor | W44 (loose restatement of held notes) | Findings match the abstract. Line 41 says two 2023 studies found "small effects of changing it"; one of them changed nothing (observational) and the other found no measurable effect on eight outcomes. |
| 9 | banuazizi-1975-methodological-analysis | pass | | Abstract matches. The DeJong comment, the reply and the Bartels textbook count all hold on the opened records. |
| 10 | barabasi-1999-emergence-scaling | pass | | Abstract matches; the arXiv full text contradicts no sentence. The Broido and Clauset line matches the held note. |
| 11 | barbera-2019-who-leads-who-follows | **fail (firm)** | W53 | Line 46 says the study "tests legislators, not newsrooms". The open full text (PMC7672368) has a section on the media: tweets of the 36 largest outlets, and media shifts predict every group's later attention more than the reverse. |
| 12 | baron-1996-task-importance | pass | | Abstract matches. Franzen 2023 (33% and 25%) and the Bailey line match their sources. |
| 13 | baudains-2013-target-choice-london-riots | minor | W50 (held study of the same event not linked) | Every finding matches the abstract. The critique section links stott-2017 but not the held `drury-2020-riot-diffusion`, which studies how the same riots spread between places. |
| 14 | black-1986-noise | pass | | Abstract matches; the quote is 9 words; the Fama lecture passage was confirmed on the open PDF. Two framing details are not re-opened. |
| 15 | boxell-2017-internet-use-polarization | pass | | Abstract matches. The correction (doi 10.1073/pnas.1721401115) is cited and its first sentence matches. The two Allcott lines match the held notes. |
| 16 | cantril-1940-invasion-from-mars | minor | W50 (held critique not linked) | Records match (OpenAlex, Crossref, Open Library). The three relayed figures are in the Slate essay. The critique list omits the held `campbell-2010-getting-it-wrong`, which names itself as a second voice against this book. |
| 17 | carpenter-2014-elm-argument-quality-meta | minor | W44 (attribution not on an opened page) | Findings match the abstract (k = 134). Line 42 credits a circularity argument to kitchen-2014; the Kitchen abstract and the held note only ask for a clearer conception of argument quality. |
| 18 | cftc-sec-2010-flash-crash-findings | pass | | Every figure and clock time in Key findings was found in the executive summary of the SEC PDF. The disclaimer line holds. |
| 19 | cheng-2014-wall-street-housing-bubble | pass | | Every bullet matches the abstract. The FCIC and Brunnermeier lines match the held notes. |
| 20 | chenoweth-2015-violent-flanks | minor | W50 (held critiques of the dataset not linked) | Abstract matches (NAVCO 1.1, 106 campaigns, four cases). The note was last checked before the library gained the Dworschak 2023 and 2026 exchange notes on the NAVCO 1.1 case list. |

## Failed unit

### 11. barbera-2019-who-leads-who-follows: fail, firm, W53

- Note, line 46: "The study tests legislators, not newsrooms. It weakens a top-down reading of agenda setting. It does not refute the media effect measured in [[king-2017-news-media-public-expression]]." Line 33: "Only the abstract was read. Counts of tweets and accounts were not on the opened page: not verified." Line 49 calls the paper "the main counterweight for the agenda-setting card".
- Opened: the published version in PubMed Central, PMC7672368, one of the open-access locations OpenAlex lists for doi 10.1017/S0003055419000352 (fetched through the NCBI efetch API, db=pmc, id=7672368). Sections "Data", "Results", "The Role of the Media", "Discussion and Conclusions".
- What it says:
  - The authors collected all tweets from the Twitter accounts of the 36 largest United States media outlets, as listed by the Pew Research Center, over the same two years (Table 1: 36 accounts, 273,121 tweets).
  - "The Role of the Media" (Figure 6) reports both directions. The attention of party supporters and the attentive public predicts media coverage better than the attention of members of Congress does. In the other direction, a shift in media attention predicts the later attention of every group more strongly than that group's shift predicts the media's. The authors read this as media outlets leading political attention, and say the media are likely to lead the agenda of members of Congress.
  - On the public: legislators follow party supporters most and the attentive public less. The authors report very little support for the idea that legislators respond to the general public, and both parties' priorities are poor predictors of the general public's attention.
  - Counts: legislators sent 651,116 tweets, retweets excluded (95% of members had active accounts). Citizen samples: about 25,000 random United States users, 10,000 attentive users (followers of at least one of five major outlets), 10,000 supporters of each party. A topic model with 100 topics; a vector autoregression with seven daily lags; effects reported as 15-day cumulative responses to a 10-point rise.
  - The authors call the analysis descriptive, not causal, and say it cannot rule out unobserved confounders. That supports the note's line 44.
- Why it matters: the note uses the paper as the counterweight to media agenda setting and says it is silent on newsrooms. The same paper tests newsrooms and finds that they lead. The `agenda-setting` card repeats the line (L56: "It tests politicians, not newsrooms").
- Correction, exact, for line 46: "The full text also tests the media (section 'The Role of the Media', Figure 6; tweets of the 36 largest US outlets). Shifts in media attention predicted the later attention of legislators and of every public sample more strongly than the reverse, and the authors conclude that media outlets lead political attention. The media in turn followed party supporters more than they followed legislators. So the paper weakens a purely top-down reading for politicians and supports the media effect measured in [[king-2017-news-media-public-expression]]."
- Correction for line 33: replace "Only the abstract was read. Counts of tweets and accounts were not on the opened page: not verified." with "Full text read at PMC7672368. Legislators sent 651,116 tweets, retweets excluded. Citizen samples: about 25,000 random US users, 10,000 attentive users, 10,000 supporters of each party; 36 media outlets. 100 topics; seven daily lags."
- Add to Key findings: "Following held for party supporters and, less, for the attentive public. The authors found very little support for responsiveness to the general public."
- Line 49: "It is the main counterweight" should read "It is a counterweight on who leads politicians, not on whether media lead: within the same models the media led every group."
- Twins to carry after the fix (not my units): `map/7-media-digital-crowds/propaganda-agenda-framing/agenda-setting.md` L56; `map/1-foundations-history/mass-society-propaganda/lippmann-pseudo-environment.md` L55; `library/bench/luo-2018-agenda-setting-meta.md` L52; `library/bench/king-2017-news-media-public-expression.md` L55.
- Why firm: an opened page contradicts the note's own sentence on the point the note uses to weigh the study.

## Minor units

### 2. adelino-2016-middle-class-mortgage-crisis (W50, later item named but not opened)
- Line 47: "Mian and Sufi replied in 2017 (DOI 10.1093/rfs/hhw104, record confirmed on Crossref, abstract not read)."
- Opened today: the OpenAlex record of doi 10.1093/rfs/hhw104, "Fraudulent Income Overstatement on Mortgage Applications During the Credit Expansion of 2002 to 2005", with abstract. It argues that income reported on mortgage applications was overstated in the boom, so treating it as true income misleads, and that credit grew most in neighbourhoods with low credit scores. That bears on Key findings line 39 (mortgage growth stayed positively related to income growth).
- The held `mian-2009-mortgage-credit-expansion` note (line 48) already describes the reply as a paper on income overstatement in mortgage applications. The two notes should agree.
- Correction: "Mian and Sufi replied in 2017 (DOI 10.1093/rfs/hhw104, abstract read on OpenAlex). They argue that income on mortgage applications was overstated in the boom, so the individual-level link between mortgage growth and income growth (second finding above) may reflect misreported income. No note is held for the reply."
- Also open today: the abstract of Foote, Loewenstein and Willen (doi 10.1093/restud/rdaa034), which reports a stable allocation of debt across income groups. It sides with this paper. No note is held.

### 6. aronson-2018-social-animal (W46)
- Line 36: "Whether the twelfth edition updated its account was not checked."
- Opened: the Macmillan Learning page for the twelfth edition, the page the note's record rests on. Under what is new, it says the edition puts more weight on replicated and reproducible results and that recent studies replaced dated ones. It does not say which.
- Correction: "The publisher's page says the twelfth edition replaced dated studies with replicated ones. It does not say which, and the book's treatment of the Stanford prison study was not read."
- All else holds: Twelfth Edition, copyright 2018, Elliot Aronson and Joshua Aronson, ISBNs 9781464144189 and 9781464178719, Worth, first edition 1972; the quote is 9 words.

### 8. bakshy-2015-ideologically-diverse-news (W44)
- Line 41: "[[gonzalez-bailon-2023-ideological-segregation]] and [[nyhan-2023-like-minded-sources]], found substantial like-minded exposure but small effects of changing it."
- The held gonzalez-bailon-2023 note describes an observational study: it changed nothing. The held nyhan-2023 note reports that cutting like-minded sources by about a third had no measurable effect on eight attitude outcomes.
- Correction: "[[gonzalez-bailon-2023-ideological-segregation]] found high ideological segregation that grows from potential to actual exposure to engagement (observational). [[nyhan-2023-like-minded-sources]] cut like-minded content by about a third and found no measurable change in eight attitude measures."
- Advisory: the held `levy-2021-social-media-news-polarization` bears on ranking versus choice and is not linked.
- The note's line "The abstract gives no percentages" is true of the authors' abstract. Crossref also carries an editor's summary with two percentages; they are not in the note.

### 13. baudains-2013-target-choice-london-riots (W50, thin link)
- Line 48 closes with crowd-police interaction and links `stott-2017-tottenham-hackney-riots`. The library also holds `drury-2020-riot-diffusion`, from the same research network: interviews with 68 participants on how the 2011 riots spread from place to place. That is the rival reading of the note's contagion finding (line 44). It is not linked. `bonnasse-gahot-2018` (contagion model of the 2005 French riots) is also held and not linked.
- Correction: add "How rioting spread between places is read through shared identity and empowerment in [[drury-2020-riot-diffusion]] (interviews; same network as the Stott study), where this paper models it as a rise in an area's attraction after rioting in the previous 24 hours."
- No sentence of the note is wrong.

### 16. cantril-1940-invasion-from-mars (W50, held critique not linked)
- Line 40 lists four critics. The library also holds `campbell-2010-getting-it-wrong`, whose note calls itself a second, independent scholarly voice against this book, and `potter-2003-letters-fcc-war-worlds`. Both cite this note (the generated line 46 shows it); the critique section links neither.
- Correction: add to line 40 "[[campbell-2010-getting-it-wrong]] (chapter on the War of the Worlds myth; chapter text not read) is a second scholarly voice against the book as proof of mass panic." The Potter note may be linked for the listener letters.
- Confirmed today: Crossref record 10.1515/9781400852833 (edited book, 1982 reissue, Hadley Cantril), OpenAlex record, Open Library (Gaudet and Herzog, 1940). The "about 1 million", "six weeks after" and "more than double" lines are in the Pooley and Socolow essay on Slate.

### 17. carpenter-2014-elm-argument-quality-meta (W44)
- Line 42: "[[kitchen-2014-elm-review-critique]] argues that argument quality is defined by pretesting what persuades, which risks circularity".
- Opened: the OpenAlex abstract of Kitchen and colleagues 2014 (doi 10.1108/EJM-12-2011-0776). It lists four areas of critique and asks for a fuller conception of argument quality. It does not state the pretesting or circularity argument. The held Kitchen note says the same and no more. The full text is closed (publisher) and the repository copy returned 403, so the argument is not re-opened, not refuted.
- Correction: "[[kitchen-2014-elm-review-critique]] asks for a clearer conception of argument quality (abstract). If argument quality is loosely defined, that affects every study pooled here. The circularity point (strong arguments are those that pretests show persuade) is the note-taker's reading and was not read in the paper."
- Twin (not my unit): `map/2-social-influence/persuasion/elaboration-likelihood-model.md` L69 carries the same attribution.

### 20. chenoweth-2015-violent-flanks (W50, held critiques of the dataset not linked)
- The note (line 42) says the study shares data and an author with stephan-2008 and links kadivar-2018, anisin-2020 and chenoweth-2023. `last_checked` is 2026-12-13.
- Held since then and not linked: `dworschak-2023-civil-resistance-streetlight` (the NAVCO 1.1 case list probably misses failed nonviolent campaigns; scope limited to the 2011 book's regressions), `lehoucq-2016-does-nonviolence-work` (13 missing South American campaigns, relayed), `crabtree-2026-peaceful-resistance-evidence` and `chenoweth-2026-evidence-surprisingly-strong`, `onken-2021-criticisms-civil-resistance`.
- Why minor and not a JC fail: none of these notes addresses the flank study. Dworschak states his scope as the book's regressions. No sentence of this note is made wrong. The note already tells the reader the data are shared and not independent, and it links one data critic (anisin-2020). A reader is not misled about what this paper found.
- Correction: add "The 106 campaigns come from the NAVCO 1.1 list. That list is criticised for missing failed nonviolent campaigns ([[dworschak-2023-civil-resistance-streetlight]], [[lehoucq-2016-does-nonviolence-work]]); neither critique tests this paper. The 2026 exchange is in [[crabtree-2026-peaceful-resistance-evidence]] and [[chenoweth-2026-evidence-surprisingly-strong]]."

## Not re-opened

- black-1986-noise: "delivered as an address to the American Finance Association" and "no data and no formal model". The Wiley page returned 403; the abstract does not state either. Page range: Crossref and OpenAlex give 528 to 543 as the note does; the EconPapers record gives 529 to 543.
- carpenter-2014: the full text of Kitchen 2014 (publisher closed, repository 403).
- boxell-2017: the correction beyond its first sentence (PNAS 403; PMC body not served by the API). The Boxell full text beyond the abstract (the PMC API returned the abstract only).
- cftc-sec-2010: "Times are US Eastern." The text layer of the PDF names no time zone. It does say the markets close at 4 p.m., which fits Eastern time. Page 63 has no text layer.
- bakshy-2015: how the 10.1 million users were sampled (full text closed).
- adelino-2016: the open copies (NBER 403; MIT DSpace 405). cheng-2014: the NBER copy (403). baudains-2013 and black-1986: the Wiley PDFs (403). bakshy-2012: the ACM PDF (403; the arXiv copy was used).
- Albanesi and colleagues (named in the Adelino note): no abstract on OpenAlex.
- The online cross-source wording run was stopped at its time limit after 500 of 829 full texts. The offline run on the cache it built (1,247 source texts) gave 0 hits.

## Outside finds (no note held; none is a fail)

- Usto, Drace and Hadziahmetovic 2019, Psihologijske teme 28(3), doi 10.31820/pt.28.3.7: an Asch-type task with in-group, out-group and no-salient-group majorities, N = 95. A conceptual test of the Abrams design, not a direct replication.
- Gilardi, Gessler, Kubli and Müller 2021, doi 10.1080/10584609.2021.1910390: media, party and politician agendas on social media in Switzerland. Not a replication of Barberá 2019 (no public sample).
- Mian and Sufi 2017, doi 10.1093/rfs/hhw104: the reply to Adelino 2016. Abstract open.
- Foote, Loewenstein and Willen, doi 10.1093/restud/rdaa034: debt allocation across income groups in the boom. Abstract open.
- DeJong 1975 (comment on Banuazizi and Movahedi) and Bartels 2015 (textbook coverage): named in the Banuazizi note, no notes held.
- Davies and colleagues 2013, doi 10.1038/srep01303: named in the Baudains note, no note held; open access.
- Lazer 2015, doi 10.1126/science.aab1422: the commentary beside Bakshy 2015, named in the note, no note held.

## Second look

Date: 2026-12-28. Agent: skeptic (second, did not audit this part). No repo file was edited. Each finding was checked against the repo line and the page or note it rests on, not taken from the auditor's record.

| unit | auditor | ruling | firmness |
|---|---|---|---|
| adelino-2016-middle-class-mortgage-crisis | minor | confirmed-minor | na |
| aronson-2018-social-animal | minor | refuted | na |
| bakshy-2015-ideologically-diverse-news | minor | confirmed-minor | na |
| barbera-2019-who-leads-who-follows | fail (firm) | confirmed-fail | firm |
| baudains-2013-target-choice-london-riots | minor | confirmed-minor | na |
| cantril-1940-invasion-from-mars | minor | confirmed-minor | na |
| carpenter-2014-elm-argument-quality-meta | minor | confirmed-minor | na |
| chenoweth-2015-violent-flanks | minor | confirmed-minor | na |

Counts: 8 units ruled. 1 fail confirmed (firm). 6 minors confirmed. 1 minor refuted. No upgrade. The auditor's correction is replaced or narrowed in 6 of the 8 units.

### adelino-2016-middle-class-mortgage-crisis: confirmed-minor

- Opened: note line 47 (as quoted). OpenAlex `https://api.openalex.org/works/doi:10.1093/rfs/hhw104`: Mian and Sufi 2017, Review of Financial Studies 30(6), 1832-1864, abstract present, not retracted. Crossref record of the same DOI: its reference list holds doi 10.1093/rfs/hhw018 (this paper). Held `mian-2009-mortgage-credit-expansion` line 48: describes the 2017 paper as one on income overstatement in mortgage applications.
- Ruling: real and minor. The note names the reply with its DOI and says truthfully that the abstract was not read. No sentence is wrong. No note is held for the reply, so it is an outside item (addendum, item 6). Same class and score as `brady-2023-overperception-outrage` in part L8 (a stale "not read" line).
- The auditor's correction says more than the abstract. The abstract does not name this paper and does not say that the individual-level income measure behind line 39 is application income. That link is the auditor's inference.
- Correction for line 47: "Mian and Sufi replied in 2017 (DOI 10.1093/rfs/hhw104; abstract read on OpenAlex on 2026-12-28; its Crossref reference list includes this paper). The abstract argues that income stated on mortgage applications was fraudulently overstated, that treating it as true income gives wrong conclusions about the 2002 to 2005 credit expansion, and that home-purchase credit grew significantly more in neighbourhoods with low credit scores. The abstract does not name this paper. Whether the income measure behind the second finding above is application income was not read. No note is held for the reply."

### aronson-2018-social-animal: refuted

- Opened: note line 36; the publisher page `https://www.macmillanlearning.com/college/us/product/The-Social-Animal/p/1464144184` (HTTP 200 today).
- What the page says: Twelfth Edition, copyright 2018, Elliot Aronson and Joshua Aronson, e-book ISBN 9781464178719, paperback ISBN 9781464144189. Under "Product Updates" it claims an increased focus on replicated and reproducible results, and says recent studies bearing on current events replaced dated ones. Its four examples are decision making and the internet, information bubbles, social comparison on Facebook, and terrorist groups. The page text has 0 occurrences of "Stanford", "prison", "Zimbardo" or "Milgram".
- Line 36 reads: the Wikipedia article says the book opens with scenarios that include the Stanford prison study; Le Texier reports that most textbook authors ignored criticism of that study; "Whether the twelfth edition updated its account was not checked." "Its account" is the account of the prison study. The page does not say whether that account changed. So the page does not hold what the note says was not checked, and line 36 is right as it stands. The auditor's own block concedes that the page "does not say which".
- The auditor's correction also over-reads the page. The page says recent studies replaced dated ones, under a claim of more weight on replicated results. It does not say that the replacements are replicated studies.
- Optional addition, not a defect: after line 36, "The publisher's page claims an increased focus on replicated and reproducible results and says recent studies on current events replaced dated ones. It names no classic study, so it does not settle the point."

### bakshy-2015-ideologically-diverse-news: confirmed-minor

- Opened: note line 41. OpenAlex abstracts by DOI: 10.1126/science.ade7138 (observational; aggregated data on 208 million US users; segregation is high and rises from potential exposure to actual exposure to engagement); 10.1038/s41586-023-06297-w (like-minded sources are the majority of what users see; a field experiment on 23,377 users cut that content by about one third; no measurable effect on eight preregistered attitude measures; the results are called precisely estimated). Held notes `gonzalez-bailon-2023-ideological-segregation` and `nyhan-2023-like-minded-sources`: both match their abstracts.
- Ruling: real and minor. "Small effects of changing it" fits neither study exactly: one changed nothing, the other reports no measurable effect. The direction a reader takes away (like-minded exposure is common; reducing it did little) is the direction of the held notes. Same score as the dropped hedge in `pfander-2025-news-judgements-meta` (part L12).
- Correction for the sentence in line 41 (the auditor's, with the first clause kept and the sizes added): "Later platform-wide work from one collaboration: [[gonzalez-bailon-2023-ideological-segregation]] (observational, 208 million US users) found high ideological segregation that rose from potential exposure to actual exposure to engagement. [[nyhan-2023-like-minded-sources]] found that like-minded sources supplied most of what users saw; cutting that content by about one third for 23,377 users had no measurable effect on eight preregistered attitude measures."

### barbera-2019-who-leads-who-follows: confirmed-fail, firm (W53)

- Opened: note lines 33, 39, 46 and 49. OpenAlex record of doi 10.1017/S0003055419000352 (lists PMC7672368 as an open location; CC BY). Full text through the NCBI efetch API (`db=pmc&id=7672368`, HTTP 200): Data, Results, "The Role of the Media", Discussion and Conclusions.
- What the full text says, each point read today:
  - Data: all tweets from the Twitter accounts of the 36 largest US media outlets, as listed by the Pew Research Center, over the same period. Table 1: media outlets 36 accounts, 273,121 tweets.
  - "The Role of the Media", Figure 6, left panel: the priorities of politically engaged citizens predict media coverage better than the priorities of members of Congress do. Right panel: in each case a shift in media attention predicts the group's later attention more than the reverse. The authors read this as media outlets leading political attention. Discussion: the media are likely to lead the agenda of members of Congress and to follow party supporters.
  - Discussion: legislators respond mainly to party supporters and, less, to attentive publics; very little support for responsiveness to the general public.
  - Counts: 95% of members had active accounts; 651,116 legislator tweets, retweets excluded; about 25,000 random US users; 10,000 attentive users; 10,000 supporters of each party; 100 topics; seven lags; 15-day cumulative responses to a 10-point rise.
  - Limits: the authors call the analysis descriptive, not causal, and say it cannot rule out unobserved confounders.
- Ruling: line 46, "The study tests legislators, not newsrooms", is a statement about the study and the open full text contradicts it. The note is filed `access: open`. Line 49 then uses the paper as the main counterweight to media agenda setting, while the same models show the media leading every group. That is the addendum's firm class (a page contradicts the unit's own sentence) and the brief's W53. The card `agenda-setting` L56 repeats the false clause ("It tests politicians, not newsrooms").
- Corrections. The auditor's are right in substance. Two changes: "supports the media effect measured in King 2017" is too strong for a descriptive model set against a randomized experiment, and line 39 goes stale once the full text is read.
  - Line 33, last two sentences: replace with "Full text read at PMC7672368 on 2026-12-28. Legislators sent 651,116 tweets, retweets excluded. Citizen samples: about 25,000 random US users, 10,000 attentive users and 10,000 supporters of each party. The media sample is the Twitter accounts of the 36 largest US outlets (273,121 tweets, Table 1). 100 topics; seven daily lags."
  - Key findings, add: "Legislators followed party supporters most and the attentive public less. The authors found very little support for responsiveness to the general public (Discussion)." and "The media led: a shift in media attention predicted each group's later attention more than the reverse. The media in turn followed politically engaged citizens more than they followed legislators (section 'The Role of the Media', Figure 6)."
  - Line 39: replace with "Effects are 15-day cumulative responses to a 10-point rise in attention (Figures 2 and 6). No figure is copied here."
  - Line 46: replace with "The full text also tests the media (section 'The Role of the Media', Figure 6; tweets of the 36 largest US outlets). Shifts in media attention predicted the later attention of legislators and of every public sample more strongly than the reverse, and the authors read this as media outlets leading political attention. The media in turn followed party supporters more than they followed legislators. So the paper weakens a purely top-down reading for politicians. It is consistent with the media effect measured in [[king-2017-news-media-public-expression]], and it is descriptive, not causal, by the authors' own account."
  - Line 49, first sentence: replace with "It is a counterweight on who leads politicians, not on whether the media lead: in the same models the media led every group."
  - Frontmatter line 27 is a dated review record that repeats the false clause. Leave it; record the fix in a new review entry.
- Twins. Only `map/7-media-digital-crowds/propaganda-agenda-framing/agenda-setting.md` L56 carries the false clause and must change in the same commit. `lippmann-pseudo-environment.md` L55, `luo-2018-agenda-setting-meta.md` L52 and `king-2017-news-media-public-expression.md` L55 state nothing false; each should gain the media result. Start each twin from the PMC text, not from this block (W55).

### baudains-2013-target-choice-london-riots: confirmed-minor

- Opened: note line 48. OpenAlex abstracts of doi 10.1111/1745-9125.12004 (matches the note) and doi 10.1002/ejsp.2650 (three riot locations in August 2011, interviews with 68 participants, two routes of influence; its first sentence says earlier research showed that riots spread but did not explain the psychology). Crossref reference list of the Drury paper: it cites this paper and Davies 2013. Held `drury-2020-riot-diffusion`: does not name this paper; says contagion and threshold accounts of spread are not ruled out by interview data. Held `stott-2017-tottenham-hackney-riots` L41, which line 48 links, names both the Drury note and this note. Case `london-riots-2011` L58 uses the two side by side for spread.
- Not re-opened: the Drury full text (the open manuscript at Keele returned 403; not retried).
- Ruling: real and minor. No held file sets the Drury study against a sentence of this note, and the note makes no "only" or absence claim about spread. Line 48 already sends the reader to the identity network's work on the same riots. Same score as `liang-2024-seoul-crowd-crush` (part L11). Not a JC fail: nothing held says the Drury study contradicts or qualifies the 24-hour finding.
- Correction (the auditor's, with the model gloss removed, since "a rise in an area's attraction" is not in the abstract): add to line 48 "How rioting spread between places is read through shared identity and empowerment in [[drury-2020-riot-diffusion]] (interviews with 68 participants in three locations; same network as the Stott study; abstract only). It cites this paper and does not test its model. This paper's own finding on spread is that areas with rioting in the previous 24 hours were more likely to be chosen."

### cantril-1940-invasion-from-mars: confirmed-minor

- Opened: note line 40 and the generated line 46. Held `campbell-2010-getting-it-wrong`: Key findings say the book classes the radio panic as a media-driven myth and that the chapter text was not read; its line 46 calls itself a second, independent voice against this book. Crossref chapter record 10.1525/9780520965119-006: "2. Fright beyond Measure? The Myth of The War of the Worlds", pp. 26-43, in the 2016 edition. OpenAlex record of doi 10.1515/9781400852833: matches the note.
- Ruling: real and minor. Line 40 already states the critique in full, through four linked critics, and the note's rule is to cite the book as history only. A fifth voice on the same point changes nothing a reader concludes. Not a JC fail, unlike `garber-1989-tulipmania` in part L3: there the held critique was the missing substance; here the substance is present and the Campbell chapter is unread.
- The auditor's correction says the Campbell book is a voice "against the book". No opened page shows what the chapter says of Cantril's book; the held note supports only that it classes the panic as a myth.
- Correction, add to line 40: "[[campbell-2010-getting-it-wrong]] classes the radio panic as a media-driven myth (chapter 2 of the 2016 edition, pp. 26-43; chapter text not read, so what it says of this book is not verified). Its author is outside the Pooley and Socolow group." Optional: link [[potter-2003-letters-fcc-war-worlds]] for the listener letters and [[schwartz-2015-broadcast-hysteria]] for the same event.

### carpenter-2014-elm-argument-quality-meta: confirmed-minor

- Opened: note line 42. OpenAlex abstract of doi 10.1108/EJM-12-2011-0776: it lists the areas of critique and asks for "a greater conceptualization of argument quality"; it does not mention pretesting or circularity. Held `kitchen-2014-elm-review-critique`: "Argument quality needs a clearer definition"; Method says only the record and abstract were read. Card `elaboration-likelihood-model` L69 carries the same attribution.
- Not re-opened: the Kitchen full text (the auditor reports 403; not tried again).
- Ruling: real and minor. The library never opened the Kitchen full text, so the pretesting and circularity argument is credited to a paper on no opened page. No opened page contradicts it. Round 1 scored the same defect minor (`mcphail-1994-dark-side-purpose`, part L4: a critique credited to an unread chapter). If the full text is later opened and does not hold the argument, the line becomes a firm fail.
- Correction for the sentence in line 42 (the auditor's, kept, with the access line added): "[[kitchen-2014-elm-review-critique]] asks for a clearer conception of argument quality (abstract; full text not read). If argument quality is loosely defined, that affects every study pooled here. The circularity point, that strong arguments are those that pretests show persuade, is this note's reading and was not read in that paper."
- Twin: `map/2-social-influence/persuasion/elaboration-likelihood-model.md` L69. Fix it from the Kitchen abstract, not from this note.

### chenoweth-2015-violent-flanks: confirmed-minor

- Opened: note lines 32 and 42. OpenAlex abstract of doi 10.17813/1086-671x-20-4-427: NAVCO 1.1, 106 mainly nonviolent campaigns, 1900 to 2006, two paired comparisons over four cases; matches the note. Held notes `dworschak-2023-civil-resistance-streetlight` (scope stated as the 2011 book's regressions on NAVCO 1.1; the missing-cases argument is tested with simulated cases, no real missed campaign is coded), `lehoucq-2016-does-nonviolence-work` (the count of 13 missing campaigns is relayed by Dworschak, not read in the essay), `crabtree-2026-peaceful-resistance-evidence` (abstract only; names no dataset), `chenoweth-2026-evidence-surprisingly-strong`, `onken-2021-criticisms-civil-resistance`. `grep` for "flank", "chenoweth-2015" and "Schock" in those five notes: only two author lists. `tools/carryback.py --unit chenoweth-2015-violent-flanks --min-score 3`: four candidates, all by hop through other notes, none answering this note directly.
- Ruling: real and minor. The held critiques test the success-rate comparison of the 2011 book, not the flank finding, and none names this paper. The note already says the data are shared and not independent and links one data critic. No sentence is wrong and a reader is not misled about what this paper found. The auditor's reasoning holds. Of the nine notes with `independence_group: navco`, six link the Dworschak note and three do not (this one, `chenoweth-2017-structural-conditions`, `pinckney-2016-nonviolent-discipline`; grep today). The other two were not audited here.
- The auditor's correction says the list "is criticised for missing failed nonviolent campaigns" and files the 2026 exchange under the case list. The held notes support less: Dworschak argues and simulates, the Lehoucq count is relayed, and the Crabtree abstract names no dataset.
- Correction, add to line 42: "The 106 campaigns come from the NAVCO 1.1 list. [[dworschak-2023-civil-resistance-streetlight]] argues that this list probably under-records failed nonviolent campaigns; a count of 13 missing South American campaigns from [[lehoucq-2016-does-nonviolence-work]] is relayed there. Both address the 2011 book's success-rate regressions. Neither tests this paper. A 2026 exchange over the same book, two preprints read as abstracts, is in [[crabtree-2026-peaceful-resistance-evidence]] and [[chenoweth-2026-evidence-surprisingly-strong]]."

### Not re-opened (second look)

- The Drury 2020 full text: the Keele manuscript returned 403; not retried and no other route used.
- The Kitchen 2014 full text: not tried again after the auditor's 403.
- Open Library and Wikipedia records for the Aronson book: the ruling turns on the publisher page only.
- The Campbell chapter text: record only.
