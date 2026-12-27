# R3: librarian countersign of the claims, and late twins (2026-12-27)

## Failed (owner fix owed)

### emotional-contagion-through-feeds (claims-1)

- Path: `ledger/claims/emotional-contagion-through-feeds.md`
- Problem: 'Three later randomized trials moved hostile or toxic posts, not emotional tone' leaves out a fourth held trial, brady-2026-redesigning-algorithms-norms (carryback score 8, not carried in any form). It is a Registered Report with 2,000 people on Bluesky over 8 weeks. Its engagement-ranked feed carried more moralized, emotional and toxic posts, yet users did not become more likely to engage with such posts. That cuts against the 'spread of a style of writing' reading given for beknazar-yuzbashev-2025. Two figures are also misworded. 'hid toxic items from 742 users' counts both arms; only the treated group had items hidden. '0.12 in the registered analysis' gives one of two registered figures. Grade contested is right: 3 units for (Kramer with Coviello; Ferrara; Rosenbusch), 3 against.
- Correction: (1) Change 'Three later randomized trials moved hostile or toxic posts, not emotional tone.' to 'Four later randomized trials changed how much hostile, toxic or engagement-ranked content people saw. None set out to vary emotional tone alone.' Keep 'They bear on the claim without testing it, so they are in neither list.' (2) Add a fourth bullet: '[[brady-2026-redesigning-algorithms-norms]], a Registered Report with 2,000 people on Bluesky over 8 weeks, compared a feed ranked by engagement with a time-ordered one. The ranked feed carried more moralized, emotional and toxic posts. Its users were not more likely to engage with emotional or toxic posts themselves (note, Key findings; the main text was not read). A section of the supplement reports that negative and toxic posts made up a smaller share of what they engaged with. Engagement here means acting on posts, not the tone of what people write, and the researchers built the ranker. So it tests neither wording nor feeling, but it shows no pass-on of the feed's tone into what users did.' (3) Change 'hid toxic items from 742 users for six weeks' to 'enrolled 742 users and hid toxic items from the treated group for six weeks'. (4) Change 'by 0.15 standard deviations, or 0.12 in the registered analysis' to 'by 0.15 standard deviations, or 0.12 to 0.14 under the registered construction and specification'. (5) Add brady-2026 to carryback_p8.
- Source: library/frontier-2020s/brady-2026-redesigning-algorithms-norms.md, Method and Key findings (RQ1, RQ3, SI pp. 185-186); library/frontier-2020s/beknazar-yuzbashev-2025-toxic-content-engagement.md, Method; library/frontier-2020s/beknazar-yuzbashev-2026-toxicity-mental-health.md, Key findings (0.121 on 664 people, 0.138 on 699)

### algorithms-drive-polarization (claims-1)

- Path: `ledger/claims/algorithms-drive-polarization.md`
- Problem: The YouTube sentence ('two browsing panels found little sign that recommendations carry people to extreme channels') gives one side only. The hosseinmardi-2021 note it cites records two audits that point the other way and a 2024 bot follow-up. The card engagement-ranking and the files frontier-feeds-and-polarization and frontier-movements-and-mobilization all carry them; this claim does not. The card was failed for part of the same omission in R2. A second, smaller gap: boxell-2017 has a published correction (sex coded the wrong way round in the pre-2016 data; its effect on the results was not read), and the claim uses the paper without saying so. Grade contested is right.
- Correction: (1) After 'Both are observational and track viewing, not attitudes.' add: 'The hosseinmardi-2021 note records three more studies without notes of their own, so they carry no weight here. Two audits point the other way. One read comments on 349 channels and reports that users move over time from milder to more extreme channels (Ribeiro and colleagues 2020). One used 100,000 automated accounts: problematic channels were at most 2.5% of recommendations but reached over 36.1% of the accounts (Haroon and colleagues 2023). A 2024 follow-up by the first panel's own first and last authors used automated accounts and found that following only the recommender led to less partisan viewing on average, for the period after the 2019 changes to the site.' (2) After the [[boxell-2017-internet-use-polarization]] sentence add: 'That paper has a published correction on how sex was coded in the data before 2016; its effect on the results was not read (note, Replication and critique).' (3) Optional: chen-2023 shares the author Nyhan with the Meta 2020 project, and Allcott and Gentzkow of the 2018 deactivation study are also on the Meta papers. The claim states only the Guess and Tucker overlaps.
- Source: library note hosseinmardi-2021-radical-content-youtube, Replication and critique (lines 103 and 105; DOIs 10.1145/3351095.3372879, 10.1073/pnas.2213020120, 10.1073/pnas.2313377121); library note boxell-2017-internet-use-polarization, Replication and critique (correction DOI 10.1073/pnas.1721401115); frontier/frontier-feeds-and-polarization.md line 217 for matching wording

### crowd-wisdom-needs-independence (claims-2)

- Path: `ledger/claims/crowd-wisdom-needs-independence.md`
- Problem: A held study that bears on the claim is missing, and one general sentence is contradicted by it. In the Counter-evidence paragraph, after the Becker 2021 vote-only result, the claim concludes: 'So exchange tends to enlarge whichever side leads at the start.' That experiment showed people a vote tally only. burdea-2025-communication-voting-truth (verified, unrelated lab) found the opposite pattern when groups of five could chat before voting. frontier/hypothesis-exchange-helps-mean-hurts-vote.md (line 90) calls it the strongest counter-evidence on the vote side, and frontier/frontier-collective-intelligence-and-forecasting.md (line 202) carries it too. The claim names it nowhere, although it lists four other vote studies (Frey 2021, Becker 2021, Markou 2025, Toyokawa 2019). carryback.py does not flag it.
- Correction: 1) Limit the sentence: 'So a visible vote tally tends to enlarge whichever side leads at the start.' 2) Add after it: 'Talk did the reverse in one study by an unrelated lab. In [[burdea-2025-communication-voting-truth]], 250 students voted in groups of five on whether statements were true. Chat before the vote raised group accuracy from 53.1% to 59.7%. It rose from 0.22 to 0.44 on hard items and fell from 0.92 to 0.83 on easy ones. The authors call the split by difficulty exploratory.' 3) Add burdea-2025-communication-voting-truth to opposing and to the carryback_p8 record. 4) Small repair in the same pass: where van-de-rijt-2019-self-correcting is cited, add that van de Rijt is also an author of Frey 2021 and Stein 2023, so it is not a separate lab. The grade stays contested; all other changed sentences match their notes. By hand the lists hold 13 units, 8 supporting and 7 opposing (Becker 2021 and the van de Rijt lab are on both sides). Burdea would make 14.
- Source: library/frontier-2020s/burdea-2025-communication-voting-truth.md, Key findings (article p. 7, and pp. 7-8, Table 2) and Replication and critique; abstract re-opened 2026-12-27 at https://api.openalex.org/works/doi:10.1016/j.ejpoleco.2025.102768. van de Rijt overlap: author lists of the frey-2021, stein-2023 and van-de-rijt-2019 notes (group van-de-rijt-lab).

### identification-predicts-collective-action-participation (claims-3)

- Path: `ledger/claims/identification-predicts-collective-action-participation.md`
- Problem: Two stale lines on da-costa-2023. The body gives only r = 0.34 for collective identity, and Limits says 'Identity is one of eight predictors in the review and not the largest.' The corrected note shows the abstract and the body of that paper disagree: the body gives 0.41 and calls identity the strongest factor. Grade is not affected: solid holds on two meta-analyses from one group plus the independent German lab (5 notes, 3 units, da-costa not counting toward the rule; 2 opposing).
- Correction: Replace 'reports r = 0.34 for collective identity; it repeats numbers pooled by others and does not count toward the rule' with 'reports r = 0.34 for collective identity in its abstract and 0.41 (95% CI 0.37 to 0.45, 439 studies, N = 105,608) in its body; it averages earlier meta-analyses and does not count toward the rule'. Replace 'Identity is one of eight predictors in the review and not the largest.' with 'Identity is one of eight predictors in the review: mid-list in its abstract, the strongest in its body.'
- Source: library/frontier-2020s/da-costa-2023-collective-behavior-review.md, Key findings (PMC10162496, Tables 5 and 7). The card social-identity-model-of-crowds already carries both figures.

### indiscriminate-policing-escalates-crowd-conflict (claims-3)

- Path: `ledger/claims/indiscriminate-policing-escalates-crowd-conflict.md`
- Problem: The evidence on the claim's own contrast, whole-crowd force against targeted force, is given one-sidedly. (1) The castro-2022 bullet reports only the survey arm, where crowd-wide tactics alone moved both attitudes. The paper's main result is that all four tactics, targeted beatings and arrests included, were followed by more protest. (2) The held Gezi study, which splits on-site crowd policing from targeted arrests, is missing, although the card networked-protest and the frontier file hypothesis-police-force-next-week-turnout cite it. (3) The onursal-2026 note records a study in which arrests of leaders, not mass arrests, were followed by backlash protest; it is not carried. Everything else checked matches, and contested holds (13 supporting notes, 7 units; 5 opposing notes, 5 units, one sharing Adang with the network).
- Correction: In the castro bullet, after '(preprint, pp. 31-33)', add: 'The protest result does not single out crowd-wide force: beatings and arrests, the targeted tactics, were also followed by more protest in the same municipality (pp. 22-25).' Add a bullet to the outside sources: '[[demirel-pegg-2018-gezi-escalation]]: Gezi, 2013, 1,416 coded events. Heavy policing of the crowd went with rising protest in weeks one to three. After the state added arrests of organisers away from the protests, counts fell and did not recover. One newspaper, no statistical model, and the park had just been cleared.' In the 'Force can also shrink protest' bullet add: 'The onursal note records a 2023 study in which arrests of group leaders were followed by backlash protest more often and mass arrests were not (no note of its own).' In Up to solid, extend the Castro sentence: 'and there both kinds were followed by more protest'. The skeptic decides whether demirel-pegg-2018 joins the supporting list; as a single descriptive case it does not move the grade.
- Source: library/frontier-2020s/castro-2022-deterrence-or-defiance.md (Thesis; Key findings, pp. 22-25, 31-33); library/bench/demirel-pegg-2018-gezi-escalation.md (Key findings, pp. 12-16); library/frontier-2020s/onursal-2026-arrests-delay-protest.md, line 46; Schulte and Steinert 2023 abstract opened today at https://api.openalex.org/works/doi:10.1080/03050629.2023.2149513

### influencers-start-cascades (claims-3)

- Path: `ledger/claims/influencers-start-cascades.md`
- Problem: The line 'The third has no direct test' (that a few people start most cascades) is not true of the library, and the held study nearest to the strong form is missing from the body and the supporting list. deverna-2024 finds that a very small set of accounts originates most reshared low-credibility content on Twitter, and that the set can be named months ahead. That bears on both conditions the file sets, a named set for solid and an unstable set for dead. Contested still holds: with it the count is 4 supporting units (aral; banerjee; beaman; deverna) against 3 (Watts group; cha; kim), with no replication, meta-analysis or large preregistered study.
- Correction: Add deverna-2024-superspreaders-low-credibility to supporting. Replace 'The third has no direct test.' with 'The third has one near test, for one kind of content on one platform.' Add to the support paragraph: '[[deverna-2024-superspreaders-low-credibility]] comes closest to the strong form. In a 10% sample of 2020 tweets, 10 accounts picked on January and February data were the source of about 34% of the low-credibility content retweeted over the next eight months, and 1,000 accounts, 0.25% of those who posted, of 73 to 78%. It counts retweets of posts an account originated, not cascades. It covers listed low-credibility sources only, and many of these accounts are outlets or pundits with large followings.' In Up to solid for the claim as stated add: 'The 2024 study does this for one platform and one class of content.' In the last Down to dead bullet add: 'The 2024 study points the other way for its class of content: its top accounts stayed on top for months.'
- Source: library/frontier-2020s/deverna-2024-superspreaders-low-credibility.md, Thesis, Key findings, Replication and critique; abstract opened today at https://api.openalex.org/works/doi:10.1371/journal.pone.0302201 (not retracted; confirms the accounts can be predicted several months ahead)

### investor-sentiment-predicts-returns (claims-3)

- Path: `ledger/claims/investor-sentiment-predicts-returns.md`
- Problem: The grade turns on mood against the business cycle. The file says the risk reading 'is unanswered in the library' and that no note separates mood from the cycle for hard-to-value stocks (search of five notes, 2026-12-20). A held study whose mood source lies outside the economy is not named: edmans-2007, where national markets fell the day after lost international matches, more in small stocks. The sibling card sentiment-measures carries it. It does not test low returns after high sentiment, so the grade does not move, but a reader is told the library is empty on the point that decides the grade. Everything else checked matches.
- Correction: Add to 'Other measures': 'One held event study takes its mood from outside the economy. National stock markets fell the day after lost international football matches, by 49 basis points after a World Cup elimination, and more in small stocks ([[edmans-2007-sports-sentiment]]; abstract only). It shows a next-day fall after a drop in mood, not low returns after high sentiment.' Replace 'The rival risk reading is unanswered in the library.' with 'The rival risk reading is not answered for the index; the sports study shows only that mood free of the business cycle can move prices for a day.' After the search line in What would change the grade add: 'The nearest is [[edmans-2007-sports-sentiment]], a next-day test on national markets.' No list change needed.
- Source: library/bench/edmans-2007-sports-sentiment.md, Thesis, Method, Key findings; abstract opened today at https://api.openalex.org/works/doi:10.1111/j.1540-6261.2007.01262.x (not retracted; -49 basis points, stronger in small stocks)

### network-contagion-of-obesity-and-happiness (claims-4)

- Path: `ledger/claims/network-contagion-of-obesity-and-happiness.md`
- Problem: False new sentence (line 27): 'Better designs exist for neighbouring outcomes, not for these two.' Studies with random assignment of roommates or classmates exist for weight and for happiness, and they disagree. They are the very studies that 'What would change the grade' asks for as if none had been run. Line 31, 'no replication in favour', holds only for library notes: Trogdon and colleagues 2008 report peer effects on adolescent weight in Add Health. Line 29 says the authors' reply was not read, but it is open at PMC2597062. It confirms that the rerun used Add Health (average age 16 in 1995). It argues that the Framingham estimates lie inside the rerun's confidence intervals.
- Correction: 1) Replace the opening of the 'Better designs' paragraph with: 'Better designs held in the library cover neighbouring outcomes only.' 2) Add a paragraph: 'Assignment studies of both outcomes exist outside the library. None has a note, so none carries weight yet, and they disagree. On weight: 104 students placed with heavier roommates gained more (van Woerden 2020, doi 10.1371/journal.pone.0242681); women placed with heavier roommates gained less (Yakusheva 2011, doi 10.1016/j.ehb.2010.12.002); a college in Kolkata showed no significant roommate effect on weight gain (Frijters 2019, doi 10.1002/hec.3901); Korean pupils placed at random with heavier classmates were more likely to be heavier (Lim and Meer 2017, doi 10.3386/w23901). On happiness: a study using college roommate assignment found no evidence that it spreads (Eisenberg 2013, doi 10.1002/hec.2873).' 3) In 'Not solid', write 'no replication in favour with a library note' and add that Trogdon and colleagues 2008 (doi 10.1016/j.jhealeco.2008.05.003) report that friends' mean weight goes with adolescents' weight after school fixed effects and instruments, in the same Add Health data. 4) Update the line on the reply. 5) In 'What would change the grade', say that such assignment studies exist and need notes. The claim must then be graded again and probably split, because the happiness half has a direct null. The grade contested stands for now: 2 units for, 4 against by held notes, and the outside evidence is mixed.
- Source: All abstracts opened 2026-12-27. PubMed 33232356 (van Woerden), 21216679 (Yakusheva), 31310423 (Frijters), 23055446 (Eisenberg), 18565605 (Trogdon). OpenAlex record of NBER w23901 (Lim and Meer). Reply by Fowler and Christakis: full text at PMC2597062.

### limits-to-arbitrage-let-mispricing-persist (claims-4)

- Path: `ledger/claims/limits-to-arbitrage-let-mispricing-persist.md`
- Problem: (a) The noise-trader paragraph and the 'Why not solid' reasoning leave out a held meta-analysis that bears on both, gric-2023-sentiment-meta-analysis (carryback score 8). The sibling claim investor-sentiment-predicts-returns and the card noise-traders carry it. (b) Wrong count (line 61): 'The two that are re-tests, Jacobs and Leong'. mclean-2016 is also filed as a replication (a re-test of 97 predictors), and it links returns to costly, illiquid stocks.
- Correction: (a) Add gric-2023-sentiment-meta-analysis to supporting. After the Leong sentence add: 'A meta-analysis of 30 primary studies using survey measures of sentiment also finds lower returns after high sentiment, smaller once publication bias is corrected ([[gric-2023-sentiment-meta-analysis]]; abstract only; it does not cover the Baker and Wurgler index, and its abstract does not mention hard-to-value stocks).' (b) Replace the re-test sentence with: 'Three are re-tests: [[mclean-2016-academic-research-predictability]], [[jacobs-2020-anomalies-across-globe]] and [[leong-2025-sentiment-replication]]. They repeat return patterns. McLean finds higher returns where a predictor sits in stocks that are costly to arbitrage, but none measures why a known price gap lasts.' Also narrow 'None is a replication, a meta-analysis or a large preregistered study' so that it clearly covers only the case studies and the closed-end fund study. Contested stands: 13 units for (14 with Gric), 4 against.
- Source: Notes gric-2023-sentiment-meta-analysis (Method; Key findings; Replication and critique) and mclean-2016-academic-research-predictability (evidence_type: replication; Method; Key findings).

### mass-formation-psychosis (claims-4)

- Path: `ledger/claims/mass-formation-psychosis.md`
- Problem: Line 24 says of the borrowed parts that the tests 'do not help it', and under loss of self it cites only Postmes 1998 and Huang 2016. It omits the held, later and larger meta-analysis chu-2026-anonymity-cyber-aggression (carryback score 9), whose authors read their result as support for deindividuation. The sibling claim anonymity-makes-crowds-antisocial carries it. As written, the reader is told that the evidence points one way.
- Correction: Body only, no list change. Change the opener to: 'The parts it borrows do have tests, and none shows the state the claim needs.' After the Huang sentence add: 'A later pool points the other way on conduct. [[chu-2026-anonymity-cyber-aggression]] (80 studies, 57,725 people) ties anonymity to cyber aggression at r = .463, and its authors read that as support for deindividuation. It is correlational and does not show a loss of self.' Dead stands: 1 supporting book, and separate opposing teams.
- Source: Note chu-2026-anonymity-cyber-aggression (Method; Key findings; Replication and critique), and the anonymity-makes-crowds-antisocial claim.

### mass-persuasion-is-easy (claims-4)

- Path: `ledger/claims/mass-persuasion-is-easy.md`
- Problem: The paragraph on the strongest counter-evidence (line 26) and the up-to-contested condition on repeated exposure (line 36) omit two held studies of long, repeated exposure: voigtlander-2015-nazi-indoctrination and cantoni-2017-curriculum-ideology. The cards propaganda and ellul-total-propaganda carry both. Line 36 names only the eight-week covert-contact test, so a reader would think no held study shows lasting or large effects of cumulative exposure.
- Correction: Add both slugs to supporting. In the counter-evidence paragraph add: 'Years of compulsory exposure are the strongest case. Among Germans raised under the Nazi regime, the share of committed anti-Semites decades later was 2 to 3 times the share in the whole population, most of all in districts where such prejudice was older ([[voigtlander-2015-nazi-indoctrination]]). A new Chinese school curriculum moved students' stated views, with mixed evidence on behaviour ([[cantoni-2017-curriculum-ideology]]). Both compare cohorts after years of schooling, not after mass messages.' In 'What would change the grade' add that these two are the nearest held tests of cumulative exposure, and that they fall short because the exposure was schooling and youth organisation under a state monopoly. Dead stands: about 10 separate units against, and none of the supporting notes shows easy persuasion.
- Source: Notes voigtlander-2015-nazi-indoctrination and cantoni-2017-curriculum-ideology (Method; Key findings; Replication and critique; only the abstracts were read for both notes).

### prebunking-durability (claims-5)

- Path: `ledger/claims/prebunking-durability.md`
- Problem: 'No neutral party has settled it' is stale, and a held item that bears on both the response-bias dispute and durability is missing. The cited higham-2024 note was updated on 2026-12-27 and is still draft. It now records Sun and colleagues 2025, an individual-participant network meta-analysis by a different team: 30 experiments, 30,530 people. Everything else matched. Units 3 for, 3 against; contested is right.
- Correction: In the second-dispute paragraph, replace 'No neutral party has settled it.' with something like: 'A third team, in a 2025 preprint, pooled individual data from 30 experiments and 30,530 people. Inoculation and media-literacy training did not raise discrimination; they made people stricter. Paying people for accuracy did raise it (Sun and colleagues, recorded in the [[higham-2024-difference-scores-discernment]] note, no note of its own, no weight on the grade). It is not peer reviewed, so the dispute stays open.' In the durability paragraph add: 'The same preprint reports better discrimination after three to four weeks, together with a stricter criterion.' Grade unchanged.
- Source: library/frontier-2020s/higham-2024-difference-scores-discernment.md, line 55; abstract opened at https://api.openalex.org/works/doi:10.21203/rs.3.rs-6660774/v1

### preference-falsification-and-sudden-cascades (claims-5)

- Path: `ledger/claims/preference-falsification-and-sudden-cascades.md`
- Problem: The paragraph 'Evidence without notes of its own is mixed' leaves out a study recorded in the critique section of the cited shen-2021 note. That study directly answers Shen, who is on the opposing list: Tannenberg 2021. The signed sibling card preference-falsification already carries it. The frye-2017 note's Chapkovski and Schaub 2022 result is also missing (lesser). Everything else matched. Units 5 for, 4 against; contested is right.
- Correction: Add to that paragraph: 'The [[shen-2021-self-censorship]] note records a study of more than 228,000 people in 37 African countries: those who thought the government ran the survey gave biased answers on trust and approval in the more autocratic countries, and not in the more democratic ones (Tannenberg 2021).' Optional: 'The [[frye-2017-putin-popularity]] note also records an online survey of 3,000 Russians in 2022: 71% backed the war when asked directly, 61% in list form (Chapkovski and Schaub).' No weight on the grade for either.
- Source: library/frontier-2020s/shen-2021-self-censorship.md, line 45 (doi 10.1080/13510347.2021.1981867); library/bench/frye-2017-putin-popularity.md, line 45 (doi 10.1177/20531680221108328); card map/2-social-influence/norms/preference-falsification.md

### social-media-lowers-protest-coordination-costs (claims-5)

- Path: `ledger/claims/social-media-lowers-protest-coordination-costs.md`
- Problem: 'No replication, meta-analysis or preregistered study of protest turnout' is not safe, and the one large randomised test of platform access on participation held in the library is not carried (allcott-2024-deactivation-2020-election, carryback score 5). Its preregistered participation index counts self-reported attendance at a protest or rally as one of six acts. The Boulianne paragraph therefore ends on 'neither shows cause' while held causal evidence on broad participation goes unmentioned. All other sentences matched their notes.
- Correction: After the Boulianne sentences add: 'One large preregistered trial does show cause for broad participation, in one democracy and one election season. Six weeks off Facebook or Instagram before the 2020 United States election lowered an index of political acts. Self-reported protest attendance is one of its six items, but online posting and petitions drove the Facebook drop, and voter turnout did not move ([[allcott-2024-deactivation-2020-election]]).' Sizes, if wanted: 0.167 SD for Facebook, 0.090 SD for Instagram. Change the absence line to: 'no replication or meta-analysis of protest turnout, and no preregistered study with protest turnout as its main outcome'. If the slug is counted, note that Gonzalez-Bailon and Tucker, authors of the two recruitment studies, are co-authors. Grade unchanged.
- Source: library/frontier-2020s/allcott-2024-deactivation-2020-election.md, Key findings; full text PMC11126999, section 'Political Participation and Turnout', opened through NCBI efetch on 2026-12-27

### social-proof-messaging-effects (claims-5)

- Path: `ledger/claims/social-proof-messaging-effects.md`
- Problem: Three problems. (1) An unsupported line was added: 'One author of the first pool, Schultz, also ran a study in it.' The bergquist-2019 note, corrected on 2026-12-27, says no opened page shows whether his study is among the 91 pooled. (2) Maier is quoted only for all nudges (d = 0.04, undecided). The same letter finds evidence against an average effect for information nudges, and the Mertens pool files social reference messages in that category. The original authors' own adjusted range (d = 0.31 moderate bias, 0.08 severe) is also missing. Both sibling cards, social-proof and descriptive-and-injunctive-norms, carry both points. (3) aldoh-2021-dynamic-norms-replication (carryback score 5), a direct replication with no effect of a norm message, is not carried in any form, although 'What would change the grade' names such replications.
- Correction: (1) Write: 'One author of the first pool, Schultz, also led a norm experiment of his own ([[schultz-2007-power-social-norms]]); whether it is in the pool was not verified.' (2) After the Maier sentence add: 'For information nudges, the class that norm messages fall into, the letter finds evidence against any average effect. The pool's own authors put the overall average between d = 0.08 and 0.31, depending on how strong the bias is.' Then check the last 'Down to dead' bullet, which says the corrected pools cover every kind of nudge: they do report the information class apart, though not norm messages alone. (3) After the reintgen-kamphuisen sentence add: 'A direct British replication of the founding study found no effect of the trend message on any outcome ([[aldoh-2021-dynamic-norms-replication]]; online, self-reports).' Optional: Melnyk 2019, 297 studies, recorded in the cialdini-2021 note; and that goldstein-2008 and schultz-2007 share three authors, so they count as one team. Grade unchanged.
- Source: library/bench/bergquist-2019-social-norms-field-meta.md, Replication and critique; Maier letter PMC9351501, Table 1 (information category 0.00 [0.00, 0.00], BF01 = 33.84; precise estimates BF01 = 10.57); Mertens full text PMC8740589 (taxonomy table: social reference point under decision information), both opened at Europe PMC on 2026-12-27; library/frontier-2020s/maier-2022-nudging-publication-bias.md; library/frontier-2020s/aldoh-2021-dynamic-norms-replication.md

### the-group-mind (claims-6)

- Path: `ledger/claims/the-group-mind.md`
- Problem: A held item that bears on the claim is missing: baudains-2013-target-choice-london-riots (verified true). It is the one quantitative crowd study held from a team outside both the identity school and the American collective-behaviour school. Its abstract sets out from the older view that rioters' decisions could only be understood through a collective mind. Without it, two lines mislead. 'The case studies are qualitative single events told by proponents of one theory' and the list of independent lines both make the crowd evidence look thinner than the library holds. The sibling claim crowds-follow-shared-identity-and-norms and the cards mcphail-critique, social-identity-model-of-crowds and riot-escalation all carry the study. The grade (dead) is not disputed, and every other changed line and added slug checked out.
- Correction: 1) Add baudains-2013-target-choice-london-riots to opposing. 2) Add a bullet in own words: outside criminologists fitted a choice model to police records of detected riot incidents in London in August 2011. Targets were far from random. Ordinary crime patterns explained them best: areas near the offender's home, areas with transport hubs and routine activity places, and less often across the Thames. Contagion also got support: areas with rioting in the previous 24 hours were more likely targets. Limits: detected offenders only, and the outcome is choice of target, so it is not a direct test of a merged mind. 3) In 'Independent lines', add Baudains and colleagues (six lines, not five) and count them among those that bring data. 4) In 'Limits', restrict 'qualitative single events told by proponents of one theory' to the Reicher and Stott case studies, and say that the London study is quantitative and by outsiders but covers one event. 5) Add the slug to the carryback_p8 record.
- Source: library/bench/baudains-2013-target-choice-london-riots.md (Thesis; Key findings; Replication and critique); abstract re-opened on 2026-12-27 at https://api.openalex.org/works/doi:10.1111/1745-9125.12004 (not retracted)

## Minor, fixed in place

- twins-r5: **guess-2023-feed-algorithms**. Key findings: 'more political content, and more of it came from untrustworthy sources' made the untrustworthy content a part of the political content. The abstract gives two separate increases. Now: 'On both platforms they saw more political content. They also saw more content from untrustworthy sources.'
- twins-r5: **huang-2016-anonymity-conformity-meta**. Absence line 'no later, larger meta-analysis' narrowed to 'of anonymity and conformity', because the library holds chu-2026-anonymity-cyber-aggression, a later and larger pool on another outcome.
- twins-r5: **social-identity-model-of-crowds**. Ranking of the da-costa-2023 abstract completed: identity (r = 0.34) also stands behind emotions (r = 0.35), not only behind agreement with goals (0.44) and collective efficacy (0.36). Checked at PMC10162496.
- twins-r5: **affective-polarization**. Kyrychenko 2024: out-group mentions went with engagement 'before' the 2022 invasion, not 'until' it. The abstract says the association became smaller, not that it ended.
- claims-1: **loss-aversion**. 'three separate teams with separate data' had no source for 'separate data' in any note. Now: 'These are three separate teams, and two are meta-analyses. The abstracts opened do not say how far the studies in the two pools overlap.'
- claims-1: **two-systems-fast-and-slow**. '(recorded in the same note, Replication and critique)' had come to point at the efendic note. Now: '(recorded in the bouwmeester-2017 note, Replication and critique)'.
- claims-1: **anomaly-returns-persist-where-arbitrage-is-costly**. The figure that about one in ten Regulation SHO pilot results survive correction comes from the 2022 working paper, not the published abstract. The sentence now says 'The 2022 working paper behind [[heath-2023-reusing-natural-experiments]] found ... (note, Replication and critique)', as the note and the limits-to-arbitrage card do.
- claims-1: **asch-minority-yields-to-wrong-majority**. 'among its 64 women and not among its 40 men' read as the numbers tested. They are all the students. Now: the study supports the claim for women and not for men; the 104 students sat in groups of four with one in the minority, so few people were tested.
- claims-1: **automatic-obedience**. Two short additions from notes the claim already cites, both carried by the sibling cards. These add content, so the skeptic may want to glance at them. (1) After the Hollander sentences: Haslam and Reicher answered in 2018 that the interviews put people on the defensive and did not invite talk about science; the critics replied, and the text of that reply was not opened (hollander-2017 note). (2) At caspar-2016: the note also records an outside study, on another task, in which people who complied reported more responsibility, not less.
- claims-2: **bystander-apathy**. 'help among strangers in dangerous emergencies' is now 'help in dangerous emergencies', because only the Drury 2009 note speaks of strangers. 'only the camera study counts how often a victim gets help' is now 'counts, event by event, how often somebody helps'. The old wording clashed with the Itaewon count in the paragraph above it.
- claims-2: **collective-effervescence-bonds-ritual-crowds**. The Hopkins 2015 sentence said the good feeling was traced to shared identity, 'not to synchrony'. The abstract (opened, 10.1080/02699931.2015.1015969) never mentions synchrony, so the sentence now says that.
- claims-2: **committed-minorities-flip-conventions**. Added one sentence after the Ehret 2022 result: the push there was a payoff change for about half of each group, not a committed minority (ehret note, Method, and Replication and critique).
- claims-2: **complex-contagion**. The Weng 2013 sentence gave only the limiting half. It now says most memes stayed inside one community, as complex contagion predicts, while the most viral ones crossed communities like simple contagions (weng note, Key findings).
- claims-2: **conformity-under-ambiguity-and-unanimity**. In 'What would change the grade', added after the Toyokawa line that Baron 1996 varied difficulty in an Asch setting, but its abstract reports only what incentives did at each level.
- claims-2: **echo-chambers-enclose-most-users**. Stated two author overlaps that were missing: Guess is also on both Meta papers, and the first two authors of the Chen 2023 YouTube panel are on nyhan-2023. The German test (Ludwig 2023) is now described as more-of-the-same news, not as slanted recommendations.
- claims-3: **forecasting-accuracy-differences-persist**. After the grossmann-2023 sentence, added one sentence from a held note: a 2026 attempt to rerun that paper's code failed, and its authors answer that the code runs when their instructions are followed ([[martinovici-2026-forecasting-collaborative-reproduction]]). Lists and grade unchanged.
- claims-3: **forecasting-skill-is-real-and-trainable**. Two repairs. (1) The third point under Up to solid was already met by a held study: it now says [[himmelstein-2021-forecasting-forecaster-accuracy]] does this inside each of two seasons, so the point is met for persistence and leaves training open. (2) Same sentence on the disputed 2026 code rerun of grossmann-2023. Lists and grade unchanged.
- claims-3: **identity-leadership**. In the antonakis-2021 bullet, 'one team' was too narrow, because the note records two later tests by others. It now reads 'the note records later tests by others: partial support in person, none online'. Lists and grade unchanged.
- claims-3: **lab-cascades-form-but-subjects-under-follow**. The line 'subjects are mostly students' now also names the held cascade experiment with Chicago Board of Trade professionals ([[alevy-2007-cascades-market-professionals]]; abstract opened on OpenAlex today, no cascade rates). The parent claim already cites it. Lists and grade unchanged.
- claims-4: **lasting-isolation-residue**. The absence lines are scoped to nine cited notes. I added a pointer to the two outside studies that frontier-pandemic-collective-behaviour already describes: a Gallup series to 2024 and a contact survey of late 2022. I opened both abstracts. They carry no weight on the grade. Signed.
- claims-4: **mass-panic-in-disasters-is-rare**. The Proulx sentence read as if all five metro drills named the fire. Only drill 5 did. It now says one of five, with half of each waiting crowd moving within a minute and a half and nobody rushing (proulx-1991 note, Method and Key findings). Signed.
- claims-4: **moral-outgroup-content-spreads-further**. 'No source shows a causal effect of wording' had no scope. It now reads as no source cited here showing that such wording causes sharing. It also names the held randomized headline tests (robertson-2023), whose outcome is clicks. Signed.
- claims-4: **nudges-reliably-change-behaviour**. Added a pointer to the sibling claim social-proof-messaging-effects, which carries the other norm-message notes, including a second pool of 110 articles with small average effects (rhodes-2020 note). Signed.
- claims-4: **outrage-is-socially-reinforced-online**. 'More likes and shares' changed to 'more positive social feedback', which is what the Brady 2021 abstract says. The note and the moral-outrage card already say so. Signed.
- claims-4: **parasocial-crowds-synchronize-like-physical-ones**. 'Neither tested live chat' went beyond what was opened. It now says neither abstract mentions live chat. I added the motion result from the Swarbrick and Vuoskoski 2023 abstract (82 people in the hall, 25 on the stream), because the claim is also about action. Signed.
- claims-5: **pluralistic-ignorance-is-common-and-correctable**. 'The pooled evidence outside drinking is less direct' now reads 'The other pooled evidence is less direct', because the Rhodes pool covers drinking campaigns too. Signed.
- claims-5: **rational-herding-and-fragile-cascades**. 'The fragility half gained nothing' now reads 'gained no break rates'. 'Three laboratories have seen them' now reads 'At least three laboratories', since the goeree-2007 and ziegelmeyer-2010 notes also report cascades. Signed.
- claims-5: **social-media-harms-teen-mental-health**. Two sentences added from notes the claim already cites. (1) Allcott and Gentzkow led both the larger United States trial and the 2020 one, so the two count once. (2) LeMahieu found longer breaks did no better on any outcome, which goes against the Thrul split by length. Signed.
- claims-5: **stanford-prison-experiment-roles-create-cruelty**. One sentence added with the second half of the BBC prison study result, from the reicher-2006 note: the group's own order later failed and some participants pushed for a harsh one. Signed.
- claims-6: **trust-migration-from-institutions-to-in-groups**. One line of the librarian's own older record in the frontmatter (the Pew page, 76% against 73%) sat too close to the source page. It is reworded; wording_check now gives 0 prose hits.
- claims-6: **tulip-mania-as-economic-catastrophe**. The line 'These reservations are not yet in the library note' was stale, because the goldgar-2007 note was corrected today. It now says the library note records the same reservations.
- claims-6: **unstructured-like-minded-talk-polarizes**. 'Moderated groups that are not sorted by view' now reads 'Groups in Deliberative Polls, which do not bring like-minded people together on purpose'. The luskin-2022 note has moderation of its 21 polls as unverified.
- claims-6: **us-elite-outparty-posts-draw-more-engagement**. Country bullet: 'none of it repeats the contrast of attack with praise' now says that none of it sets attacks on a rival party against praise of one's own, post by post. The Ukraine study does compare hostile with in-group posts, but between nations.
- claims-6: **weak-ties-carry-novel-opportunities**. The independence line named only Sinan Aral as an author on both sides. Roberto Fernandez is added: he co-wrote greenberg-2016 (supporting) and kim-2023 (opposing), per the author lists. The unit counts of 4 for and 5 against do not change.

## Twins for other owners (R4, R5, R6)

- twins-r5: ledger/claims/social-proof-messaging-effects.md line 20 (draft): 'One author of the first pool, Schultz, also ran a study in it.' goes past the record. The OpenAlex reference list of bergquist-2019 holds schultz-2007 and goldstein-2008, but whether either was pooled is not shown. Suggested: 'One author of the first pool, Schultz, also ran one of the supporting studies that it cites; whether it was pooled is not verified.'
- twins-r5: ledger/claims/nonviolent-campaigns-succeed-more-often.md (verified, contested): lacks Crabtree and Holbein 2026 (preprint, 10.31235/osf.io/pbrej) and the Chenoweth and Stephan reply (10.2139/ssrn.7357040). They bear on its 'Why not dead' line (line 28) and on its 'Down to dead' condition (line 34). Both are now in chenoweth-2011, chenoweth-2023 and lehoucq-2016, and the-3-5-percent-rule already carries them. No grade change follows: both are preprints and dispute each other.
- twins-r5: library/bench/stephan-2008-why-civil-resistance-works.md: its critique section names only anisin-2020. The same dataset is also questioned by Dworschak 2023 and by the 2026 preprint exchange, now recorded in chenoweth-2011.
- twins-r5: frontier/frontier-movements-and-mobilization.md line 199 (nonviolent advantage): lacks the 2026 preprint exchange.
- twins-r5: frontier/frontier-misinformation-and-correction.md line 244: 'repetition alone raises rated truth' has no size. The dechene note now holds g = 0.37 overall and g = 0.17 (0.01 to 0.34) for news headlines, less than half the size for plain statements.
- twins-r5: library/bench/barreto-2017-prototypical-leaders.md: Hogg is an author here and on hogg-2001, which sits in the other supporting unit of identity-leadership. The librarian should decide on a shares_authors_with link. With it that claim has 1 supporting unit instead of 2; it stays contested.
- twins-r5: DECISIONS.md: a rule is missing for one shared author. Earlier links rest on one shared name (kyrychenko-2024 to rathje-2021 through van der Linden), while three one-name overlaps were declined in this round and only stated in the text (Braghieri; Kteily; Schultz with bergquist-2019). I accepted both, since no grade turns on it.
- twins-r5: Validator side effect, for the modeler or the librarian: Welch 2022 shares no author with Barber and Odean but joins their unit through the group robinhood-holdings-2018-2020. attention-driven-trading, retail-herding, trading-apps and noise-traders therefore count one unit lower than a reading by team. All four are contested.
- twins-r5: library/bench/huang-2016-anonymity-conformity-meta.md: the librarian could add a pointer to chu-2026-anonymity-cyber-aggression (80 studies, 57,725 people, aggression as the outcome).
- twins-r5: Source notes still wanted; these papers are described inside other notes or cards and are not counted: Ye 2026 (truth effect, PMC13066098), Le and Caspar 2026 (PubMed 42174339), Grzyb 2025, Begue and Vezirian 2021, Dworschak 2023, Crabtree and Holbein 2026 with the reply, Seabrooke 2025 (10.3758/s13423-025-02827-x), Sun 2025 (10.21203/rs.3.rs-6660774/v1; a ScienceDB dataset record of 2026-10-19 has the same title, so a journal version may follow).
- twins-r5: For whoever writes the Ye 2026 note: the paper gives the 2010 between-item size as d = 0.50 in one sentence and 0.53 in another. The dechene note uses 0.50 with its interval (0.43 to 0.57).
- claims-1: map/5-judgment-uncertainty/heuristics-prospect/loss-aversion-model.md line 70: 'Three teams with separate data support the direction'. No note supports 'separate data'; drop the phrase, as in the claim loss-aversion.
- claims-1: map/3-emotion-identity/emotional-contagion/digital-emotion-contagion.md: same gap as the failed claim. It lacks brady-2026, and '0.12 in the registered analysis' should read 0.12 to 0.14.
- claims-1: ledger/claims/identity-first-sorting-by-feeds.md line 67 (draft) cites hosseinmardi-2021 against recommendations without the two audits or the 2024 bot follow-up that its note records. I saw only part of that paragraph, so check it in full. ledger/claims/echo-chambers-enclose-most-users.md line 55 uses the panel for viewing shares only, so it matters less there.
- claims-1: map/7-media-digital-crowds/polarization/affective-polarization.md, frontier/review.md and frontier/frontier-feeds-and-polarization.md cite boxell-2017. Check that each mentions the published correction. I did not read those passages in full.
- claims-1: library/bench/hollander-2017-normalizing-trust.md: says the critics' 2018 reply (10.1111/bjso.12252) was seen by title only. Its abstract is open at OpenAlex, and I read it: the authors stay sceptical and call engaged followership one of several grounded explanations. The note, the card engaged-followership and the claim automatic-obedience can then be updated.
- claims-1: library/core-50/kahneman-2011-thinking-fast-slow.md: says Kahneman's blog comment was not opened, but kahneman-2017-priming-comment.md records it opened and read.
- claims-1: library/frontier-2020s/costello-2025-just-the-facts.md: written from the abstract. The full text is open at arXiv 2611.05572: 14.6 points mean reduction in the baseline arm of Study 2, no later belief measure, and power to detect only large differences between arms.
- claims-1: Two notes that signed claims lean on are status draft at the moment: huang-2016-anonymity-conformity-meta (anonymity-makes-crowds-antisocial) and haslam-2012-contesting-conformity (automatic-obedience). If the other librarian changes more than the independence fields, recheck those claims.
- claims-1: Possible new notes, titles seen only, abstracts not opened: Stasielowicz 2025, a meta-analysis of interventions against conspiracy beliefs (10.1002/ejsp.70041); Corbett and Tangen 2025 on AI tutors and myths (10.1016/j.chb.2025.108828).
- claims-1: Still wanted: a note for Mac Giolla and colleagues 2024 (10.15626/mp.2022.3308). I opened the abstract at OpenAlex: 70 close replications; 12 of 18 with an original author succeeded, d = 0.40; none of 52 independent ones did, d = 0.002.
- claims-2: map card wisdom-of-crowds.md (Becker 2017 bullet, line 86): it says exchange enlarges whichever side led, for numeric answers turned into votes, and does not name burdea-2025-communication-voting-truth, where chat before a vote did the reverse on hard items. Fix together with the failed claim.
- claims-2: ledger/claims/exchange-after-first-estimates-helps.md: passed, because votes lie outside the claim. The sentence 'becker-2021 warns that the gain may not carry over to votes' could name burdea-2025 as the outside study of talk before a vote. Advisory only.
- claims-2: library/frontier-2020s/stein-2023-realtime-user-ratings.md, line 63: says frey-2021 has no group label of its own. Stale: frey-2021 now carries van-de-rijt-lab.
- claims-2: library/bench/xie-2011-committed-minorities.md: says iacopini-2022 shows that the predicted critical mass moves widely. The abstract says the critical size can be very small and that group size matters in a complex way.
- claims-2: library notes that share authors but carry no matching independence_group or shares_authors_with (checked 2026-12-27): toyokawa-2019 with morgan-2012 (Laland); morgan-2012, brand-2020 and brand-2021 (Morgan); brand-2020 with brand-2021 (Brand, Mesoudi); deffner-2020 and efferson-2008 with mcelreath-2008 (McElreath); paez-2015 with pizarro-2022; romero-2011 with ugander-2012 (Kleinberg); lee-2025 with wan-2025 (Riedl, Lazer); levine-2008 with manning-2007 and philpot-2020 (Levine).
- claims-2: More library notes in the same state: greenwood-2019 with greenwood-2022 (Greenwood, Shleifer); haghani-2019-panic-irrationality-herding with haghani-2019-push-shove; drury-2018 and cocking-2013 with barr-2023 (Drury); helbing-2000 with helbing-2007 and helbing-2012; chen-2023-youtube-subscriptions with nyhan-2023 (Chen, Nyhan); guess-2021-online-media-diets with eady-2019 and the Meta 2020 papers (Guess); baumeister-1998 with vohs-2021 (Muraven); postmes-1998 with spears-2016 (Spears); mcphail-1991 with mcphail-1994.
- claims-2: work/r3-claims-sweep.md, line 111: gives 12 units for echo-chambers-enclose-most-users, ten of them opposing (line 31). By strict author links it is 9 units, 7 opposing. The claim body states no total.
- claims-2: map card bystander-intervention.md: could carry the outside studies the claim now holds (drury-2009-london-bombings, dezecache-2021-mass-shooting, choi-2025-itaewon-bystander-cpr). Advisory only.
- claims-2: ledger/claims/bubbles-are-identifiable-in-advance.md: could name schularick-2012 and gorton-2020 beside greenwood-2022. They cover credit booms and crises, not bubbles, so this is advisory only.
- claims-2: ego-depletion: Dang 2025 (DOI 10.1177/18344909251386084; abstract opened, 14 samples, 2,078 people, d = 0.31 to 0.35, not retracted) needs a source note, then a fresh grade.
- claims-3: map/4-collective-dynamics/networks/network-degree-and-hubs.md and map/7-media-digital-crowds/virality/structural-virality.md do not name deverna-2024-superspreaders-low-credibility, the held study closest to 'a few accounts start most of it'. Same miss as in the claim influencers-start-cascades.
- claims-3: map/8-movements-physical-crowds/riots/policing-legitimacy.md, line 59: the castro-2022 bullet gives only the survey arm. The paper's main result, that targeted beatings and arrests were also followed by more protest, is not stated there.
- claims-3: map/8-movements-physical-crowds/riots/riot-escalation.md, line 50: the passage on force and later turnout does not name demirel-pegg-2018-gezi-escalation, which separates crowd policing from targeted arrests.
- claims-3: library/bench/baker-2006-investor-sentiment.md (or its core-50 path): independence_group is empty, while baker-2007 and baker-2012 carry baker-wurgler-sentiment-index. The validator therefore counts one supporting unit too many for investor-sentiment-predicts-returns: the sweep file says 6, author lists give 5, or 4 if stambaugh-2012 is joined through Yuan. The claim body already says to count the three Baker papers as one.
- claims-3: For the skeptic, investor-sentiment-predicts-returns: baker-2006 plus leong-2025, an outside replication, meet the letter of the solid rule for the return pattern. I would still sign contested, because sibley-2016 disputes that the index measures mood and the leong abstract reports drifting signs.
- claims-3: Advisory for identity-first-sorting-by-feeds (passed): levy-2021-social-media-news-polarization and bakshy-2015-ideologically-diverse-news bear on ranking against users' own choice on Facebook and are carried by sibling cards. They could be named in the claim.
- claims-3: Advisory for forecasting-skill-is-real-and-trainable: himmelstein-2021 is used as outside support in the body but is not in the supporting list. It counts as one unit with benjamin-2023, so the total does not change.
- claims-3: Studies that bear on these claims and have no library note: Schulte and Steinert 2023 (doi 10.1080/03050629.2023.2149513), Meslec 2020 (doi 10.1016/j.leaqua.2020.101423), Ernst 2021 (doi 10.1016/j.leaqua.2021.101541).
- claims-4: map/7-media-digital-crowds/online-collectives/pile-ons.md line 56 says likes and shares on outrage 'raise' later outrage. The Brady 2021 abstract says positive social feedback, and the Twitter studies are observational.
- claims-4: frontier/hypothesis-network-level-feed-effects.md line 125 has the same 'likes and shares on an outraged post' wording. The abstract says positive social feedback.
- claims-4: library/bench/cohen-cole-2008-obesity-contagious.md says the dataset is not named and the authors' reply was not read. The reply is open at PMC2597062. It names Add Health (average age 16 in 1995), argues that the Framingham estimates fall inside the rerun's intervals, and discusses two other Add Health papers (Trogdon 2008; Halliday and Kwak).
- claims-4: Library notes needed for network-contagion-of-obesity-and-happiness: Eisenberg 2013 (10.1002/hec.2873), van Woerden 2020 (10.1371/journal.pone.0242681), Yakusheva 2011 (10.1016/j.ehb.2010.12.002), Frijters 2019 (10.1002/hec.3901), Lim and Meer 2017 (10.1016/j.socscimed.2017.11.032), Trogdon 2008 (10.1016/j.jhealeco.2008.05.003), Datar and Nicosia 2018 (10.1001/jamapediatrics.2017.4882). Eisenberg 2013 also bears on the emotional-contagion cards and on mcdougall-group-emotion.
- claims-4: Library notes needed for parasocial-crowds-synchronize-like-physical-ones: Carter 2026 (10.1038/s41598-026-59372-3; open full text PMC13619450) and Swarbrick and Vuoskoski 2023 (10.1177/20592043231207595). A related randomized pilot, Becker 2026 (10.1038/s41598-026-38194-3, 130 people), is not named in the claim. The claim must be graded again once these notes exist.
- claims-4: Library notes needed for outrage-is-socially-reinforced-online: Turner 2026 (10.1038/s41467-026-73547-6) and Ryu and Lee 2025 (10.1177/10776990251343076).
- claims-4: frontier/frontier-pandemic-collective-behaviour.md line 173 is a dated review record. It says the claim lasting-isolation-residue names neither outside study. The claim now points to both, so the record is superseded. No reader-facing line is wrong.
- claims-5: Sun and colleagues 2025 (doi 10.21203/rs.3.rs-6660774/v1, recorded only in the higham-2024 note) is missing from: map/7-media-digital-crowds/misinformation/prebunking.md, map/2-social-influence/persuasion/inoculation-theory.md, frontier/frontier-misinformation-and-correction.md, frontier/review.md, and the notes simchon-2026-inoculation-sdt-meta and modirrousta-galian-2023-gamified-inoculation.
- claims-5: library/frontier-2020s/allcott-2024-deactivation-2020-election.md: Key findings should list the six items of the participation index (protest or rally attendance is one), the two sizes (0.167 SD Facebook, 0.090 SD Instagram) and that online posting and petitions drove the Facebook drop. Source: PMC11126999, 'Political Participation and Turnout'.
- claims-5: map/8-movements-physical-crowds/mobilization/networked-protest.md and frontier/frontier-movements-and-mobilization.md do not cite allcott-2024-deactivation-2020-election, the one randomised test held of platform access on political participation.
- claims-5: library/frontier-2020s/maier-2022-nudging-publication-bias.md could give the information-category figures (0.00 [0.00, 0.00], BF01 = 33.84) and say that Mertens files social reference messages there. Cards social-proof and descriptive-and-injunctive-norms could then say norm messages belong to that class, not only that they 'fall closest to' it.
- claims-5: ledger/claims/nudges-reliably-change-behaviour.md: its paragraph on norm messages does not mention that Maier finds evidence against an average effect for the information class, which includes them.
- claims-5: library/bench/noelle-neumann-1984-spiral-of-silence.md: the entry on Moy, Domke and Stamm 2001 gives only half the abstract. The survey also reports that fear of isolation kept people from voicing views they thought were in the minority, which supports the theory. Abstract opened at https://api.openalex.org/works/doi:10.1177/107769900107800102.
- claims-5: Advisory for spiral-of-silence and the card spiral-of-silence-model: lewandowsky-2019-science-by-social-media (planted comments shift the perceived share of agreeing readers) is indirect evidence for step two. It does not test silence, so 'no direct test' stays true.
- claims-5: Advisory for social-media-harms-teen-mental-health: beknazar-yuzbashev-2026-toxicity-mental-health (hiding toxic posts raised an anxiety-and-depression index in adults) was read and left out, because it changes content, not use.
- claims-5: Validator warnings of the type 'verified file links a draft' may appear for signed claims whose notes are still in draft today, for example haslam-2012-contesting-conformity.
- claims-6: map/1-foundations-history/classical-crowd-theory/le-bon-group-mind.md: also says no study tests a group mind directly and does not carry baudains-2013-target-choice-london-riots. Same gap as the failed claim.
- claims-6: cases/markets/tulip-mania-1637.md, lines 73 and 115 (advisory): say Jonker's review is not a library note. The goldgar-2007-tulipmania note now records its points.
- claims-6: Library notes still status draft that the signed claims link to and that need a second key: moore-1982-subliminal-advertising, chenoweth-2011-why-civil-resistance-works, chenoweth-2019-physics-dissent, chenoweth-2020-future-nonviolent-resistance, lehoucq-2016-does-nonviolence-work, lurigio-2015-genovese-half-truths, nguyen-2025-short-form-video, rauchfleisch-2020-bot-detection-false-positives, goldgar-2007-tulipmania, brady-2026-redesigning-algorithms-norms, socolow-2008-hyped-panic, hayes-2011-war-worlds-reinterpretation, schwartz-2015-broadcast-hysteria, potter-2003-letters-fcc-war-worlds, dodds-2003-global-social-search. The validator gives warnings for these, not errors.
- claims-6: Notes behind the failed group-mind claim, also draft when read: mcdougall-1920-group-mind, waddington-2008-madness-mob, huang-2016-anonymity-conformity-meta.
- claims-6: greenberg-2016-weak-ties-mba-job-search and kim-2023-weak-ties-review share an author (Roberto M. Fernandez). Neither note has a shares_authors_with field. For whoever is correcting independence fields.

## Grade doubts and advisories

- twins-r5: No solid grade loses its footing. Units were recomputed for every card and claim against HEAD: 25 fields changed, all of them on contested or dead items. No grade was changed.
- twins-r5: identity-leadership (contested): supporting units 3 to 2. The second unit, barreto-2017, shares Hogg with hogg-2001 in the first; with a link it would be 1. Contested still fits; it is further from solid than before.
- twins-r5: the-3-5-percent-rule (dead): supporting units 2 to 1, opposing 4 to 3. Dead still fits.
- twins-r5: nonviolent-campaigns-succeed-more-often (contested): opposing units 5 to 4. Contested still fits, but the claim should weigh the 2026 preprint exchange against its own condition for dead.
- claims-2: ego-depletion (dead, signed): by hand 4 author-linked units: the Hagger 2010, Hagger 2016 and Vohs 2021 chain; Carter 2015; Dang 2021; Baumeister 1998 (3 if Muraven links it to Vohs). Two of them oppose. Dead holds for the resource claim as worded. It is due for a re-grade once Dang 2025 has a note, because five of its 14 samples were preregistered and may meet the stated trigger for contested.
- claims-2: echo-chambers-enclose-most-users (contested, signed): 9 units by strict author links, 7 opposing. Dead can be argued, but no held source gives the enclosed share on trace data, so the claim's own test for dead is not met.

## Librarian reply, late library fields and lines

Librarian twin r5, 2026-12-27. 36 library notes changed.

**State**
- All 36 notes: status draft, reviewer_agent empty, last_checked 2026-12-27, one librarian_twin_r5 record.
- `validate: 0 error(s), 1286 warning(s)`. I did not go through the warnings.
- wording_check (offline, and offline cross): 0 prose hits, 0 quote-rule hits. My own 7-word check against today's downloads found nothing left.
- No git, no build_index, no new notes.
- **No solid grade loses its footing.** No card or claim graded solid changes its unit count.

Paths are under library/. "OA" means the OpenAlex record for that DOI. In all 36 notes the "Cards that depend on it" line now lists the citing files, from a grep of nine folders.

## Facts
- bench/dechene-2010-truth-effect-meta.md (the fail): all four corrections applied.
  - The 2010 sizes are given as Ye 2026 reports them: d = 0.39 (0.32 to 0.47) to 0.50 (0.43 to 0.57), 102 effect sizes.
  - "Size this note lacks" is gone. The risk-of-bias contrast is added (b = 0.12, p = .104). mass-persuasion-is-easy is in the deps line.
  - Also added: the 2026 pool counts the between-items criterion only.
  - Opened: PMC13066098 via NCBI efetch.
- bench/allcott-2011-social-norms-energy.md: "largest randomised test" removed. The 2015 paper covers 111 trials and 8.6 million households. Opened: OA 10.1093/qje/qjv015.
- bench/carney-2010-power-posing.md: "larger replication" replaced by what the title says; size not read. Opened: PubMed 25810452.
- frontier-2020s/higham-2024-difference-scores-discernment.md: both leads now summarised from abstracts.
  - The Bad News rerun (150 Indian participants, no discrimination gain) is by the same three authors as this paper.
  - The Sun 2025 preprint (30 experiments, 30,530 people) is by another team and pulls against simchon-2026.
  - Opened: OA 10.3758/s13423-025-02827-x and OA 10.21203/rs.3.rs-6660774/v1.
- frontier-2020s/benjamin-2023-hybrid-forecasting.md: the training line now has random assignment, about 30 minutes, the reading control, and what the passage omits (group sizes, test statistic, preregistration). Opened: arXiv 2412.10981v1 PDF, pp. 8 and 14.
- bench/goldgar-2007-tulipmania.md: Jonker's reservations added (bubble played down, forward contracts, trade beyond the inner circle, honour against profit). Opened: full review text in OA 10.1111/j.1468-0289.2008.00436_15.x.
- bench/lehoucq-2016-does-nonviolence-work.md: the 2026 Crabtree and Holbein preprint and the Chenoweth and Stephan reply added as outside items, abstracts only. Opened: OA 10.31235/osf.io/pbrej; Crossref 10.2139/ssrn.7357040.
- frontier-2020s/chenoweth-2023-role-of-violence.md: the same two items added. "Most recent statement of the debate" removed. Same pages.
- bench/chenoweth-2011-why-civil-resistance-works.md: the same two items, plus Dworschak 2023, which this note lacked. Same pages, plus OA 10.5129/001041523x16745900727169.
- core-50/guess-2023-feed-algorithms.md: errata records re-opened, still without text. Stray version 2 (18 August 2026) restates the null; Guess, Tucker and Wojcieszak are on both. One phrase reworded. Opened: arXiv 2603.19626v2 PDF pp. 5 and 8; PubMed and Europe PMC 39637002 and 41855352.
- frontier-2020s/jaidka-2026-elite-effect.md: deps line only.

## Independence: field set (author lists opened)
- core-50/haslam-2012-contesting-conformity.md: group haslam-reicher. OA for this paper, haslam-2019 and reicher-2006.
- core-50/haslam-2020-leadership.md: group social-identity-leadership, plus a link to haslam-2023, which has all three book authors. Without the link, that existing join would have been lost. OA for the book, steffens-2021 and haslam-2023.
- core-50/reicher-1984-st-pauls.md: group reicher-crowd-identity, plus a link to reicher-2011-mad-mobs for the same reason. OA for this paper, reicher-1996 and stott-1998; Open Library OL33408345M.
- bench/chenoweth-2019-physics-dissent.md: link to chenoweth-2020-three-point-five-rule. I used a link and not the navco group, because I could not confirm that it uses that dataset (the Kent manuscript returned 504 twice). OA 10.1038/s41562-019-0665-8; abstract at Europe PMC.
- frontier-2020s/chenoweth-2020-future-nonviolent-resistance.md: group navco. OA 10.1353/jod.2020.0046.
- core-50/barber-2022-attention-induced-trading.md: link to barber-2009 (Barber and Odean on both). OA for the four Barber papers named in the note, and Welch.
- bench/schultz-2007-power-social-norms.md: link to goldstein-2008 (three shared authors). It also gets its own group, because the surname rule was joining it to the unrelated schultz-2024-short-squeezes. OA for both papers.
- bench/goldstein-2008-room-viewpoint.md: the same link, and one phrase reworded. OA for both papers.

## Independence: stated in the text, no link
- frontier-2020s/braghieri-2022-social-media-mental-health.md and frontier-2020s/allcott-2020-welfare-effects-social-media.md: Braghieri is the only shared author, and the data differ. OA for both.
- frontier-2020s/candia-2026-moral-saturation.md and frontier-2020s/brady-2026-redesigning-algorithms-norms.md: Kteily is the only shared author, and the data differ. OA for candia-2026; Crossref for brady-2026.
- bench/bergquist-2019-social-norms-field-meta.md: Schultz is the only shared author. The note also said schultz-2007 was "in the pool". The record shows only that the paper cites it, so the line now says that. OA 10.1016/j.gloenvcha.2019.101941.

## Deps line only, from a repo grep
- bench/: lurigio-2015-genovese-half-truths.md, moore-1982-subliminal-advertising.md, mcdougall-1920-group-mind.md, waddington-2008-madness-mob.md, huang-2016-anonymity-conformity-meta.md, socolow-2008-hyped-panic.md, hayes-2011-war-worlds-reinterpretation.md, schwartz-2015-broadcast-hysteria.md, potter-2003-letters-fcc-war-worlds.md, dodds-2003-global-social-search.md
- frontier-2020s/: nguyen-2025-short-form-video.md, rauchfleisch-2020-bot-detection-false-positives.md

## Unit-count changes (old to new)
Claims:
- automatic-obedience (contested), opposing 5 to 4
- identity-leadership (contested), supporting 3 to 2
- nonviolent-campaigns-succeed-more-often (contested), opposing 5 to 4
- retail-attention-herds-predict-poor-returns (contested), supporting 4 to 3
- social-proof-messaging-effects (contested), supporting 8 to 7
- stanford-prison-experiment-roles-create-cruelty (dead), opposing 5 to 4
- the-3-5-percent-rule (dead), supporting 2 to 1 and opposing 4 to 3
- the-group-mind (dead), opposing 9 to 8

Cards:
- freud-leader-identification (dead) 11 to 10
- le-bon-group-mind (dead) 13 to 12
- descriptive-and-injunctive-norms (contested) 14 to 13
- engaged-followership (contested) 7 to 6
- social-proof (contested) 23 to 22
- identity-leadership-model (contested) 9 to 8
- critical-mass (contested) 13 to 12
- attention-driven-trading (contested) 14 to 13
- retail-herding (contested) 13 to 12
- trading-apps (contested) 12 to 11
- noise-traders (contested) 20 to 19

What each join merges:
- **Barber:** welch-2022 shares the Robinhood data group, so he now counts with the Barber-Odean team although he shares no author with it. The barber-2022 note says so.
- **Reicher:** the Reicher unit was already chained to the Sussex crowd notes. It is now 20 notes.
- **Haslam:** haslam-2012 and haslam-2020 were joined by surname and now sit in different groups. No count rises.

## Declined points, with evidence
- **Braghieri link** (the sweep asked for it): one shared author, different data and design. If linked, social-media-harms-teen-mental-health supporting would go 8 to 7.
- **Kteily link:** one of 4 and one of 11 authors, different data. If linked, moral-outgroup-content-spreads-further opposing 7 to 6 and moral-outrage 10 to 9.
- **Bergquist to schultz-2007 link:** one shared author. If linked, social-proof-messaging-effects 7 to 6, descriptive-and-injunctive-norms 13 to 12, social-proof 22 to 21, cialdini-principles 18 to 17.
- **haslam-2020 joined to haslam-reicher as well:** it would merge the obedience papers with Hogg's and van Knippenberg's leadership work. If linked, identity-leadership-model 8 to 7.

## New twins for other owners
- ledger/claims/social-proof-messaging-effects.md line 20: "Schultz, also ran a study in it" goes past the record. Whether his study is among the 91 pooled is not verified.
- library/bench/stephan-2008-why-civil-resistance-works.md: same dataset as the 2011 book; lacks Dworschak 2023 and the 2026 exchange. Not on my list, so not touched.
- Prebunking files (prebunking, inoculation-theory, prebunking-durability, frontier-misinformation-and-correction): Sun 2025 is an outside find that supports the "no discrimination gain" side. It has no note.

## Doubt for the skeptic
- identity-leadership now has 2 supporting units, and the second is barreto-2017. Its co-author Hogg is the sole author of hogg-2001, which sits in the first unit's group. They are not linked, and I did not change that. The claim is contested, so no grade depends on it today.

## Outside finds without a note
- Crabtree and Holbein 2026, 10.31235/osf.io/pbrej
- Chenoweth and Stephan 2026, 10.2139/ssrn.7357040 (a second record exists, 10.2139/ssrn.7357058)
- Dworschak 2023, 10.5129/001041523x16745900727169
- Seabrooke and colleagues 2025, 10.3758/s13423-025-02827-x
- Sun and colleagues 2025, 10.21203/rs.3.rs-6660774/v1
- Jonker 2008, 10.1111/j.1468-0289.2008.00436_15.x
- Ye and colleagues 2026, 10.1038/s41467-026-70041-x

## Theorist reply, late card twins

All 15 cards are changed and no grade moved. `validate.py`: 0 errors. The wording check over the 15 cards (offline, cross): 0 prose hits, 0 long quotes. The changed lines also share no 6-word run with the 2026 truth-effect paper.

Each card is now status draft, reviewer empty and last_checked 2026-12-27. `carryback_p8` has a nested `late_twins` record, and I checked for duplicate keys. No git, and I did not run `build_index.py`.

**Needs the librarian:** `dechene-2010-truth-effect-meta` is still draft and does not yet hold d = 0.39 to 0.50. The propaganda, misinformation-spread and epistemic-vigilance cards now state that range "as a 2026 meta-analysis reports it". I took it from the 2026 paper's introduction (PMC13066098 via NCBI efetch, opened today). Sign those three cards only after the note carries the figure. The paper gives the between-item size as 0.50 in one sentence and 0.53 in another; the cards use its stated range.

## Entries (all paths under map/)

1. **2-social-influence/minority-influence/committed-minorities.md L120**
   - Old: "very small or large in iacopini-2022".
   - New: a size that can be very small when people are only a little inclined to change.
   - Source: iacopini-2022-critical-mass-groups.

2. **1-foundations-history/modern-turn/social-identity-model-of-crowds.md L79**
   - Old: identity r = 0.34, behind goals and efficacy.
   - New: "It cuts both ways." The abstract has 0.34, behind goals (0.44) and efficacy (0.36). The body has 0.41 and calls identity the strongest factor. The gap is not explained, and the review adds no new studies on identity.
   - Source: da-costa-2023-collective-behavior-review.

3. **1-foundations-history/modern-turn/mcphail-critique.md L52, L55**
   - L52 old: "Read as an abstract." New: "The full text was opened."
   - L55 (in-card copy, not on your list) old: the review of reviews "pools nothing afresh". New: "mostly averages earlier meta-analyses".
   - Source: da-costa-2023.

4. **8-movements-physical-crowds/mobilization/collective-action-framing.md L59, L63**
   - L59 old: 0.44 is the largest of eight links, was pooled by others, and may lean on the two syntheses above. New: largest in the abstract's list, but it rests on four studies with 1,209 people and the summary table leaves it out.
   - L63 (in-card copy, not on your list) old: "Strong evidence" that agreement with goals goes with taking part. New: "Evidence", with the pooled figure resting on four studies.
   - Source: da-costa-2023.

5. **2-social-influence/obedience/engaged-followership.md L60, L70, new L75**
   - L70 old: one unread 2026 lead, result not verified. New: the Birney note records three outside tests, none with its own note, so none is counted. Bègue and Vezirian 2021 supports the model; two go against it.
   - L75 new bullet in Best counter-evidence. Le and Caspar 2026: 70 people, refusal d = 0.07, with its limits. Grzyb 2025: no significant difference by framing.
   - L60 old: "All direct support comes from one research group". New: "All the direct support held in the library comes from…".
   - Sources: birney-2022-toxic-science, reicher-2012-working-toward-experimenter.

6. **7-media-digital-crowds/propaganda-agenda-framing/propaganda.md L63**
   - Old: "size not verified".
   - New: d = 0.39 to 0.50 as the 2026 paper reports it; that later pool gives g = 0.37 overall and g = 0.17 for news headlines. The note records no split by political leaning.
   - Sources: dechene-2010, PMC13066098.

7. **7-media-digital-crowds/misinformation/misinformation-spread.md L90**
   - Old: "size not in the abstract"; 2026 pool g = 0.37 only.
   - New: d = 0.39 to 0.50; headlines g = 0.17 (0.01 to 0.34) against 0.41 for plain statements. The last sentence now says "a little less".
   - Sources: as entry 6.

8. **5-judgment-uncertainty/vigilance-wisdom/epistemic-vigilance.md L53**
   - Old: "Its pooled size was not read."
   - New: d = 0.39 to 0.50, depending on the model and the measure; headlines g = 0.17 (0.01 to 0.34) added.
   - Sources: as entry 6.

9. **1-foundations-history/mass-society-propaganda/lippmann-pseudo-environment.md L54**
   - Old: only the 62.7% rise in talk.
   - New: adds a shift of about 2.3 points in the opinions voiced. The study was not sized for it, and its authors do not read it as people changing their minds.
   - Source: king-2017-news-media-public-expression.

10. **1-foundations-history/what-died/what-died-and-why.md new L58**
    - Old: both studies missing.
    - New: one bullet on the BBC prison study (one run, not a strict repeat, by two authors of the second archive reading) and the self-selection experiment (plausible, not shown for 1971, with the original team's 2009 reply).
    - Sources added to the list: reicher-2006-bbc-prison-study, carnahan-2007-self-selection.

11. **6-markets/sentiment/limits-to-arbitrage.md L64**
    - Old: "One episode."
    - New: a separate team with other data agrees that hedge funds were the most aggressive buyers and that institutions sold broadly at the turn in March 2000. "Two data sets, one episode."
    - Source added: griffin-2011-tech-bubble.

12. **7-media-digital-crowds/polarization/affective-polarization.md L125**
    - Old: Spain was the only test named outside the United States.
    - New: adds 12 European countries (14,293 posts, agrees, not compared with in-party praise) and Ukraine (reverses after the 2022 invasion, shares an author with rathje-2021).
    - Sources added: klinger-2023-campaigns-uglier, kyrychenko-2024-social-identity-ukraine.

13. **3-emotion-identity/identity/identity-fusion.md L56**
    - Old: no word on the authors' ties.
    - New: Buhrmester and Whitehouse have also published on fusion with Swann, so the survey is no independent test of fusion.
    - Source: newson-2018-football-warriors.

14. **5-judgment-uncertainty/heuristics-prospect/dual-process-thinking.md new L64** (advisory, taken)
    - Old: Study 1 not named.
    - New: hurry strengthened the inverse link between judged risk and benefit. No sample or effect size in the abstract; the recorded repeat covers Study 2 only; the compliance problem may apply.
    - Source added: finucane-2000-affect-heuristic.

15. **5-judgment-uncertainty/heuristics-prospect/loss-aversion-model.md new L68** (advisory, taken)
    - Old: the football field case was missing.
    - New: the United States study (about 10% more violence at home after an unforeseen defeat) against Greater Manchester (no difference after surprise results). Both measure violence, not choices, so neither bears on the coefficient.
    - Sources added: card-2011-family-violence-football, ivandic-2024-football-alcohol-domestic-abuse.

## Left alone, outside my list
- `collective-effervescence.md` L42 and `festival-crowds.md` L59: these wait for library notes on Carter 2026 and Swarbrick and Vuoskoski 2023. Neither note exists yet.
- `frontier/frontier-misinformation-and-correction.md` L244: listed by the librarian as also missing the headline figure. I did not open it.

## Requests to the librarian
- Finish `dechene-2010` (see above).
- Write notes for Ye 2026, Le and Caspar 2026, Grzyb 2025, and Bègue and Vezirian 2021. Two cards now describe the last three only as "recorded in" another note: engaged-followership and the ledger claim `automatic-obedience`.

No grade doubts from these changes.

