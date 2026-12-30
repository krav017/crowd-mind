---
id: synthetic-consensus
type: model-card
title: Synthetic consensus
branch: 7
grade: hypothesis
sources: [schroeder-2026-ai-swarms, go-2026-coordinated-llm-comments, lewandowsky-2019-science-by-social-media, kreps-2023-ai-constituent-letters, goldstein-2024-ai-generated-propaganda, simon-2023-misinformation-reloaded, bail-2020-ira-twitter-attitudes, gonzalez-bailon-2021-bots-less-central, ferrara-2016-rise-social-bots, centola-2018-tipping-points, dutta-2021-ira-contact-behavior, ehret-2022-group-identities-tipping, jakesch-2023-ai-language-heuristics, ye-2021-inertia-trend-seeking, mlakar-2026-consistent-minorities-tipping, andreoni-2021-social-tipping, monsted-2017-twitter-bots, eady-2023-ira-exposure-2016, ruck-2019-ira-twitter-polls, rauchfleisch-2020-bot-detection-false-positives]
related: [ai-persuasion, social-proof, pluralistic-ignorance, spiral-of-silence-model, normative-conformity, informational-conformity, committed-minorities, critical-mass, simple-versus-complex-contagion, propaganda, preference-falsification, epistemic-vigilance]
status: verified
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-30
redteam_fix_r2: {date: 2026-12-30, changed: "Evidence, last bullet: which bot experiment varied the number by design, and how exposure arose in the Twitter one"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "last Evidence bullet against the Ye bullet of this card and the PLOS ONE full text, opened today (39 bots; all bots followed any account that followed one back; attempted, not actual, exposures; retweets as outcome): match; grade hypothesis untouched. Fixed in place: seven words shared with an abstract in an older review record reworded", verdict: minor}
r6t_p8: {date: 2026-12-27, changed: "Best counter-evidence, bots bullet: the size word for the visibility gap is the abstract's, against unverified bots, with centrality attributed to the title and the classifier limit added; How it fails or backfires: the held test of bot-score cut-offs added with its conditions; absence line in Evidence extended to the new source; grade untouched"}
skeptic_r6t_p8: {date: 2026-12-27, checked: "git diff HEAD read. Bots bullet against the OpenAlex abstract of 10.1073/pnas.2013443118 and the Europe PMC full text PMC7980437 (opened on 2026-12-28 UTC): verified accounts significantly more visible than unverified bots; bots drew more attention than humans did; the title and the Results put verified media accounts above bots on retweet centrality: match. Botometer bullet against the PLOS full text of 10.1371/journal.pone.0241045: 0.76 is the cut-off of one cited study; resample with 15% bots; precision 0.59, so 41% of flagged accounts human; recall 0.2, so about 80% of bots missed; accounts above and below the line within the three months; Botometer v3: match. That the version no longer exists and that the test predates language-model accounts come from the note. The absence line in Evidence stays true with the new source. rauchfleisch-2020 is verified and in sources. Grade hypothesis unchanged. All five leads cured. wording_check --offline --cross: 0 prose hits; own 7-word run test against both full texts: 0 (one 6-word run, the abstract's visibility phrase).", fix: "Bots bullet, last sentence: the PNAS paper built its own classifier (full text, Methods), and the test under How it fails or backfires is of a different tool; the sentence now says both, so the labels are not taken for Botometer scores.", verdict: minor}
skeptic_carryback_p8: {date: 2026-12-27, checked: "diff against 81371a7 read. Every note in sources opened and each added sentence compared on direction, design, sample and hedge; the four machine-only context notes under Mechanism step 7 compared again (2% to 67%; 3%, 16%, 35%; split states; leakage critique). Carryback list from score 3, replication sections, sibling cards and absence lines tried. Grade hypothesis unchanged: no held study measures perceived majority after coordinated AI accounts. wording_check --offline --cross: 0 prose hits. Fixed in place: the 50-52% belongs to the three main experiments of the jakesch-2023 study, not to all six (note, Key findings, p. 2).", verdict: minor}
skeptic_recheck_p8: {date: 2026-12-26, checked: "git diff ebc3b01: the first counter-evidence bullet and one search record changed, one source added. Compared with the bail-2020-ira-twitter-attitudes note (verified; Method, Key findings): panel of 1,239, no substantial change on 6 measures of political attitudes and behaviour after interaction with the troll accounts, reach mostly among the already polarized. Compared with the dutta-2021-ira-contact-behavior note (verified; Method, Key findings, Replication and critique): users reached by retweet, reply and mention; tweets and candidate tags up after first contact; paired before-and-after test inside contacted groups; the baseline compares calendar levels and is no control for the change; no attitude or vote measure. The card states the posting result with these limits and keeps it apart from attitudes. Search record: the source list now has eleven notes and the record says ten before 2026-12-20, which is right. Grade hypothesis unchanged, proposed test still present; troll-farms-shift-opinion label matches (contested). wording_check --offline --cross: 0 prose hits.", verdict: pass}
glossary:
  synthetic consensus: an appearance of wide agreement produced by AI accounts that pose as separate people
  AI swarm: many coordinated AI agents that act as distinct personas without a human writing each post
  astroturfing: staged activity made to look like spontaneous grassroots support
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Opened all eight source notes; each is verified: true. Re-fetched the abstracts of Kreps and Kriner 2023 and Goldstein 2024; the numbers (32,398 emails, 7,132 legislators, 2% gap, 1,239 users, 6 measures, roughly 25%) match the notes."
    - "Grade hypothesis stands. Supply and reply-rate evidence exist, but no cited source measures a change in perceived majority opinion. A proposed test is present. There is no ledger claim yet."
    - "Counter-evidence (troll-farm nulls, bot reach, the supply critique, weak reply outcome) is stated fairly. Four rival explanations. The card is framed for detection and defence and gives no guidance on building fake crowds."
    - "Search found one direct experiment with no library note: Go and colleagues 2026, EMNLP, 10.18653/2026.emnlp-main.1862, abstract opened at OpenAlex. It is a single conference study with mixed results and cannot move the grade until it has a verified note."
  fixes:
    - "Evidence: the Goldstein bullet said curated model text matched real propaganda; the abstract says under certain conditions. Qualifier added."
    - "Evidence: 'No source tests' narrowed to 'No cited source tests', because an uncited direct test exists."
    - "Real example: 'on policy issues' and 'Legislators later described ways to screen' were not in the abstract; reworded to what the abstract supports."
redteam_round4_fix:
  - date: 2026-12-14
    agent: theorist
    changed: "Evidence, Goldstein bullet: 'Sample size: not verified.' replaced by the final sample of 8,221 US adults, which the goldstein-2024-ai-generated-propaganda note records from the full text (Europe PMC PMC10878360; Method and review notes). Grade unchanged (hypothesis): the number concerns supply, not a change in perceived majority. Status set to draft, reviewer_agent cleared."
    why: "Gate 5 red-team round 4 routed fix: the note now holds the sample size from the opened full text."
    resolved: "2026-12-14, skeptic, verdict pass. 8,221 US adults is in the goldstein-2024 note's Method, from the Europe PMC full text; the card cites it as supply evidence only."
crossfile_fix:
  - date: 2026-12-14
    agent: theorist
    where: "sources; Mechanism lead and step 7; Evidence; Best counter-evidence; Diagnostic questions"
    changed: "go-2026-coordinated-llm-comments (verified) added to sources and to Evidence as a partial test: +0.29 and +0.27 against +0.02 on a 7-point scale, variance down 11.9% for the coordinated campaign only, labels lowered believability without reliably stopping the shift; no perceived-majority outcome, no account-share dose, undirected human baseline. lewandowsky-2019-science-by-social-media (verified) added to sources and Evidence for comments shifting perceived consensus with human writers. 'No cited source tests' narrowed to perceived majority and account share. Coordinated-versus-independent null (+0.27 against +0.29, p = .781) added to Best counter-evidence. Weak spot W23: one bounded context line under Mechanism step 7 from ashery-2025 (2% to 67% by model), passaro-2026 (hubs 3%, random 16%, low-degree 35%), mehdizadeh-2026 (split states) and barrie-2025 (leakage caveat), marked context, not support, and not added to sources; Diagnostic question 7 on central positions. Grade unchanged: hypothesis."
    why: "Skeptic cross-file absence check, item 14, and handoff weak spot W23."
    resolved: "2026-12-14, skeptic, verdict minor. go-2026 (verified) and lewandowsky-2019 (verified) are in sources and Evidence. Numbers checked against the go-2026 note at p. 42366: +0.29 and +0.27 against +0.02 on a 7-point scale; variance down 11.9% for the coordinated campaign only; more initial opponents won over; coordinated against independent +0.27 against +0.29, p = .781 (Best counter-evidence); labels lower believability without reliably stopping the shift (p. 42367); no perceived-majority result, no account-share dose, undirected human baseline (What it changes; Replication and critique). Goldstein 8,221 matches the goldstein-2024 note (Method, from Europe PMC PMC10878360). Context line under step 7 checked against ashery-2025 (2% to 67% by model), passaro-2026 (3%, 16%, 35% on the most heterogeneous network; same group; extracted rules), mehdizadeh-2026 (unrelated group; centralised networks settle into split states) and barrie-2025 (recall of coordination games): it is labelled context, not support, says no person took part, and none of the four is in sources; Diagnostic question 7 says lead, not measured effect, and 'about a sixth' is the passaro note's abstract figure. The grade stays hypothesis: no cited source measures perceived majority or varies the share of fake accounts. Fixed in place: lewandowsky-2019 'In a lab study' to 'In an experiment' (neither note nor abstract says lab), and 'written by people' cited to go-2026 (Replication and critique); passaro sentence now names the network the medians come from. No 7-word run shared with the go-2026, lewandowsky-2019, goldstein-2024, ashery-2025, passaro-2026, mehdizadeh-2026 or barrie-2025 abstracts."
theorist_fix_r6:
  date: 2026-12-20
  agent: theorist
  pass: T-B1
  changes:
    - "Evidence, Lewandowsky bullet (sweep g1 F3-1 twin; sign-r6-results S1a, line 71): 'The comments were written by people ([[go-2026-coordinated-llm-comments]], Replication and critique) and not presented as fake; the note gives no effect sizes' replaced from the verified lewandowsky-2019 note: 393 adults, one session, a unanimous thread of ten comments under ten invented names written by the blog's team (Method); about 16 points on the perceived share out of every 100 readers (Key findings, Table 3, footnote 4); own support moved less; no total effect on climate attitudes, only an indirect path (Key findings); no control cell, ten commenters every time, no reply (Replication and critique). The misplaced go-2026 locator was removed."
    - "Evidence, absence bullet: narrowed to AI-written accounts and to the number or share of fake accounts, since planted accounts written by people have moved a perceived share. Grade unchanged: hypothesis."
  not_in_scope: "HANDOFF weak spot W23 not touched, per the pass brief."
recheck_r6:
  date: 2026-12-20
  verdict: pass
  agent: skeptic
  checked:
    - "F3-1 twin resolved. Evidence, Lewandowsky bullet: 393 US adults, one session, a unanimous thread of ten comments under ten invented names written by the blog's team (note Method); readers' estimate out of every 100 readers moved about 16 points between agreeing and opposing threads (Key findings, Table 3, footnote 4: 16.64 and 15.7); own support moved less; no effect on climate attitudes in the full sample, an indirect path only (Key findings, Mediation); no no-comment cell, ten commenters, no reply (Replication and critique). The misplaced go-2026 locator for 'written by people' is gone. lewandowsky-2019 is verified: true, status: verified, and in sources."
    - "Absence bullet narrowed to AI-written accounts and to the number or share of fake accounts; it ends in '(searched: ...)' naming the ten cited notes and the Searched section of hypothesis-synthetic-majority-perception (2026-12-13 to 2026-12-19), which exists and covers that. Go 2026 (AI-written) has no perceived-majority result and no account-share dose, so the bullet holds. Mechanism lead ('Steps 5 to 7, as stated for AI accounts, are untested in people') agrees. Grade hypothesis stands: no cited source measures perceived majority under AI-written accounts."
    - "No 7-word run shared with the Lewandowsky abstract (re-fetched 2026-12-20). Detection and defence framing intact; no recipe."
  opened:
    - "https://api.openalex.org/works/doi:10.3758/s13421-019-00948-y (200)"
theorist_fix_r6b:
  date: 2026-12-20
  agent: theorist
  pass: T-L
  changes:
    - {where: "Evidence, Tipping bullet", old: "a committed minority of roughly 25% overturned a convention; one lab", new: "adds the base, 10 groups of 20 to 30 people, and the bracket, largest failure 21% and smallest success 25%; locators added; 'roughly 25%' and 'One lab' kept", note: "centola-2018-tipping-points (verified: true, status verified), Method p. 4; Key findings, Figure 1 caption p. 9", finding: "optional twin of the centola note's librarian fix (sweep g3 F6-2)"}
  not_changed: "Grade hypothesis; no other sentence touched."
recheck_r6b:
  date: 2026-12-20
  auditor: skeptic
  verdict: pass
  scope: "Skeptic recheck of theorist_fix_r6b (pass T-L: Evidence, Tipping bullet), work/gate5/recheck-r6.md."
  checked:
    - "Tipping bullet against centola-2018-tipping-points (verified: true, status verified): 10 groups of 20 to 30 people (Method, p. 4); largest failure 21%, smallest success 25% (Key findings, Figure 1 caption, p. 9); confederates who never gave way (Method); 10-cent stakes (Method, p. 13, and Replication and critique); one lab (Replication and critique). Number, scope and direction match; locators correct."
    - "Accepted manuscript re-read at PDF pp. 4 and 9: 10 groups of 20 to 30; dashed lines at 21% (largest unsuccessful) and 25% (smallest successful)."
    - "Twins agree: ledger/claims/committed-minorities-flip-conventions.md:128, map/2-social-influence/minority-influence/committed-minorities.md:82, map/4-collective-dynamics/thresholds-tipping/critical-mass.md Evidence bullet."
    - "Wording: 7-word shingle check of the bullet against the OpenAlex abstract and manuscript text, and of the whole body against the abstract: 0 shared."
    - "Grade hypothesis unaffected: the bullet supports step 6 for scripted human confederates only."
  opened:
    - "https://openaccess.city.ac.uk/id/eprint/20031/1/CM_CRO_Version.pdf (200; accepted manuscript)"
    - "https://api.openalex.org/works/doi:10.1126/science.aas8827 (200; abstract)"
  fixes: []
theorist_fix_p8:
  date: '2026-12-20'
  agent: theorist
  triage:
  - dutta-twins section 2, related line
  opened:
  - library/frontier-2020s/dutta-2021-ira-contact-behavior.md, read in full (Thesis, Method, Key findings, Replication and critique).
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200): abstract. https://arxiv.org/pdf/2008.01273v2 (200, 5,933,487 bytes): full text converted to text, used for the copied-run check.'
  - Note bail-2020-ira-twitter-attitudes, Thesis and Key findings.
  changes:
  - 'Best counter-evidence, first bullet: "left no trace" narrowed to no measured trace on attitudes; the Bail measures labelled as attitudes and behaviour; one sentence added on the Dutta posting result with its limits (within contacted users, no calendar control, no attitude or vote measure).'
  - 'Evidence, last bullet: the search record now says "the ten notes cited before 2026-12-20", because the source list has eleven.'
  run_check: 'Copied-run check, new sentences, lower-case letter-and-digit tokens, 7 words, against every abstract or text listed under opened: no shared run.'
  status_change: verified to draft, reviewer_agent cleared; needs the skeptic recheck.
  sources_added:
  - dutta-2021-ira-contact-behavior
carryback_p8: {date: 2026-12-27, added: [ehret-2022-group-identities-tipping, jakesch-2023-ai-language-heuristics, ye-2021-inertia-trend-seeking, mlakar-2026-consistent-minorities-tipping, andreoni-2021-social-tipping, monsted-2017-twitter-bots, eady-2023-ira-exposure-2016, ruck-2019-ira-twitter-polls], thin_lines_changed: 1}
---
## Claim
Coordinated AI accounts that pose as separate people could make a minority view look like the majority view, and real people would then adjust what they say and believe.

## Mechanism
This is a proposed chain. Steps 1 to 3 have evidence. Step 4 has one partial test in people: planted AI comments shifted private agreement, but perceived majority was not measured. Steps 5 to 7, as stated for AI accounts, are untested in people.
1. A language model writes varied, native-sounding text at near-zero cost.
2. An operator runs many personas.
3. Readers and gatekeepers cannot reliably tell the text from human writing.
4. The personas enter a community and voice the same view in different words.
5. Members count voices. They infer that many independent people hold the view ([[social-proof]], [[informational-conformity]]).
6. Dissenters see themselves as outnumbered and go quiet ([[spiral-of-silence-model]], [[pluralistic-ignorance]]).
7. If the fake share passes a tipping size, the visible norm flips ([[committed-minorities]], [[critical-mass]]).
   Context, not support: in machine-only naming games, a block of language-model agents that never switched moved the population at shares from 2% to 67% of agents, depending on the model ([[ashery-2025-llm-conventions]], Key findings). Simulations by the same group, on their most uneven network, put the median share at 3% for a block on hubs, against 16% at random and 35% on poorly linked nodes ([[passaro-2026-network-llm-tipping]], Key findings). An unrelated group found that centralised networks of such agents can stall with several names in use ([[mehdizadeh-2026-llm-naming-topology]], Key findings). A reply argues the convergence may come from recall of known coordination games, not from interaction ([[barrie-2025-llm-data-leakage]], Thesis). No person took part in any of these runs.

## Boundary conditions
- It needs a setting where people judge opinion by counting visible voices: comment threads, reviews, letters to officials.
- It needs weak identity checks. Verified identity or offline contact breaks step 3.
- It should work best in small or new communities, where a few accounts are a large share.
- It should fail where the audience already holds firm views, or where the accounts get no attention. In a paid coordination game, neutral groups moved to a new norm after a change in payoffs, and groups whose choices carried party labels stayed stuck ([[ehret-2022-group-identities-tipping]]). No accounts were planted there.
- No measured swarm attack is documented in the cited sources.

## Evidence
- The threat model. A policy forum by 22 authors describes agent swarms that join communities and fake agreement ([[schroeder-2026-ai-swarms]]). It reports no experiment. Its claims are forecasts. The note records a later paper led by the same author, without a source note, which says there is no clear evidence yet of fully autonomous swarms at scale.
- Supply. In a preregistered survey experiment, GPT-3 articles raised agreement with propaganda theses. With human editing or curation they matched real foreign propaganda under some conditions ([[goldstein-2024-ai-generated-propaganda]]). The final sample was 8,221 US adults, recorded in the note from the full text (Method).
- Undetectability. A field experiment sent 32,398 emails to 7,132 US state legislators. Offices replied to GPT-3 letters almost as often as to human letters. The gap was 2% ([[kreps-2023-ai-constituent-letters]]). In a study of six experiments with 4,600 people, readers of short personal profiles named the source correctly 50-52% of the time in the three main ones, against a chance level of 50% ([[jakesch-2023-ai-language-heuristics]]). Both used models that are now old.
- Tipping. In an online naming game played in 10 groups of 20 to 30 people, a committed minority of roughly 25% overturned a convention; the largest share that failed was 21% and the smallest that succeeded was 25% ([[centola-2018-tipping-points]], Method, p. 4; Key findings, Figure 1 caption, p. 9). The minority were scripted confederates. Stakes were minimal. One lab, and no direct replication. A second lab planted steadfast bots in paid coordination games of 12 seats. With 2, 3 or 4 bots, the regular players all switched at some round in 16 of 20 groups, with no rise as bots were added, and some switches did not last ([[ye-2021-inertia-trend-seeking]]). With 3 bots of 12, 30 of 56 groups ended fully on the bots' choice ([[mlakar-2026-consistent-minorities-tipping]]). These are paid choices between neutral options, not opinions. With real costs of moving first, groups often stay in a harmful norm ([[andreoni-2021-social-tipping]]).
- Spread. In a field experiment on Twitter, coordinated bots pushed chosen items, and a model in which each added source raises sharing fitted better than a simple one ([[monsted-2017-twitter-bots]]). It measured passing on, not belief.
- History of the concern. A 2016 review warned that social bots could harm online ecosystems ([[ferrara-2016-rise-social-bots]]). It measured no effect.
- Partial test. In an online experiment with 1,000 US adults, AI comments under news articles pulled readers toward the campaign's side by +0.29 (independent AI) and +0.27 (coordinated AI) on a 7-point agreement scale, against +0.02 for human comments. Only the coordinated campaign narrowed opinion, cutting its variance by 11.9%, and it won over more readers who started opposed ([[go-2026-coordinated-llm-comments]], Key findings, p. 42366). Detector labels lowered how believable readers found the comments but did not reliably stop the shift (same note, p. 42367). It measured private agreement, not perceived majority share. It did not vary the share of fake accounts. Its human baseline was undirected threads, not a directed human campaign (same note, What it changes in the map; Replication and critique). One conference study, one sitting, no replication.
- Planted comments and perceived consensus, with human writers. In one online session, 393 US adults read a blog post and then a unanimous thread of ten comments under ten invented names, written by the blog's team ([[lewandowsky-2019-science-by-social-media]], Method). Readers estimated how many of every 100 readers backed the post. Agreeing comments raised that estimate by about 16 points against opposing comments (same note, Key findings, Table 3 and footnote 4). The same comments moved readers' own support for the post less, and did not move climate attitudes in the full sample; the route to attitudes is an indirect path in a mediation model (same note, Key findings). There was no cell without comments, every thread had ten commenters, and readers could not reply (same note, Replication and critique). So step 5 has support for planted accounts written by people, in one sitting, with no dose.
- No cited source tests whether AI-written accounts change what people think the majority believes, or whether any change grows with the number or share of fake accounts (searched: the ten notes cited before 2026-12-20, and the library and database searches of 2026-12-13 to 2026-12-19 recorded in [[hypothesis-synthetic-majority-perception]], section Searched). The eight sources added on 2026-12-27 do not measure it either, and nor does the test of a bot classifier cited under How it fails or backfires. Two bot experiments above bear on number, with other outcomes. One varied the number of bots by design ([[ye-2021-inertia-trend-seeking]]). In the other, 39 bots acted together throughout, and how many of them reached a user was not assigned: it followed from which users had followed the bots back ([[monsted-2017-twitter-bots]]). Hence the grade: hypothesis.

## Best counter-evidence
- A real human-run operation left no measured trace on attitudes. A panel of 1,239 US Twitter users showed no substantial change on 6 measures of political attitudes and behaviour after interaction with Russian troll accounts. The trolls mostly reached people already polarized ([[bail-2020-ira-twitter-attitudes]]). Posting is a separate outcome: among users whom the troll accounts had retweeted, replied to and mentioned, tweets and candidate tags rose after first contact, in a before-and-after comparison inside contacted users with no control for the election calendar and no attitude or vote measure ([[dutta-2021-ira-contact-behavior]], Method and Key findings). The ledger grades [[troll-farms-shift-opinion]] as contested, near the bottom.
- A second team reached the same null for 2016. It linked 1,496 US survey respondents to their own Twitter feeds. Exposure to the Russian accounts fell mostly on 1% of users and on strong Republicans, and showed no meaningful link to attitudes, polarization or vote ([[eady-2023-ira-exposure-2016]]). The contrary evidence is one aggregate series, in which troll re-tweets ran a week ahead of one candidate's polls ([[ruck-2019-ira-twitter-polls]]).
- Bots lack reach. In two contentious events, verified accounts were significantly more visible than unverified bots, and the paper's title ranks bots below verified accounts on centrality ([[gonzalez-bailon-2021-bots-less-central]], Key findings). Bots did attract more attention than ordinary human accounts. The bot labels came from the authors' own classifier and carry error; a test of a different bot classifier is under How it fails or backfires.
- Supply is not the limit. A critique argues that attention and demand cap the effect of more and better content ([[simon-2023-misinformation-reloaded]]). It addresses misinformation supply, not fake majorities, and has no new data.
- A reply rate is a weak outcome. Offices send form answers. Equal replies do not show that votes moved.
- These nulls concern older operations. They lower the prior. They do not test AI swarms.
- Coordination added little on average. In the one direct experiment, coordinated AI comments moved the average reader no more than independent AI comments (+0.27 against +0.29, p = .781); the extra effect sat among readers who started opposed ([[go-2026-coordinated-llm-comments]], Key findings, p. 42366).

## Rival explanations
- Independent people responding to the same signal. Many similar posts can follow one news event. Similar wording can come from one shared article.
- Selection, not influence. Fake accounts collect followers who already agree. Agreement around them marks who chose to follow.
- Real coordination by real people. Fan groups and party activists post in unison without automation.
- Platform ranking. An algorithm that boosts one view makes it look common with no fake accounts at all.

## Real example
Kreps and Kriner sent human-written and GPT-3 letters to sitting US state legislators and counted replies. Machine letters were answered at nearly the human rate. The paper's qualitative evidence points to ways legislators might guard against misuse. The case shows that fake grassroots volume can reach a gatekeeper who uses letter counts as a signal of public opinion. It does not show that any vote changed.

## How to use it
This card is for detection and defence. Fabricated social proof is out of scope.
- Marketing: use only real reviews and real counts. Show that they are verified. Audit your own review and comment channels for clusters of new accounts.
- Sales: when a buyer cites "everyone says", ask where the voices come from. Offer named, checkable references.
- Trading: treat the volume of online sentiment about an asset as a cheap signal. Weigh costly signals more: verified identity, disclosed positions, actual flows.
- Proposed test: run a preregistered experiment in a closed, consented forum. Vary the share of disclosed-afterwards AI personas backing a neutral position. Measure members' estimate of majority opinion, their own stated view and their willingness to post.

## How it fails or backfires
- Exposure. A revealed fake crowd discredits the cause and the platform.
- Over-suspicion. People who expect fakes may dismiss real majorities as bots.
- Trusting a bot score. A test of Botometer, a widely used bot classifier, on labelled accounts found that a fixed cut-off errs both ways. At 0.76, a high cut-off taken from one earlier study, and with bots assumed to be 15% of accounts, about 41% of the accounts flagged would be humans and about 80% of the real bots would be missed. Scores also moved over the three months of the test, so some accounts sat on both sides of the line ([[rauchfleisch-2020-bot-detection-false-positives]], Key findings). The tool version tested no longer exists and the test predates language-model accounts. It shows that a score threshold is weak evidence of a fake crowd; it does not show how well AI personas can be detected.
- No attention. Accounts with no followers change nothing.
- Calling every surge "bots" hides real shifts in opinion.

## Diagnostic questions
1. How old are the accounts, and did many appear together?
2. Do the voices have ties outside this topic, or only to each other?
3. Is the timing of posts independent of news events and of time zones?
4. Do costly signals agree with the visible count: votes, purchases, turnout, named people?
5. Who gains if this view looks like the majority?
6. Did anyone's stated estimate of majority opinion actually change?
7. Do the accounts pushing the view sit in central positions, such as moderators, high-follower hubs or top-ranked comment slots? In machine-only simulations a block placed on hubs tipped a convention at about a sixth of the share random placement needed ([[passaro-2026-network-llm-tipping]], Key findings). That is a lead for where to look, not a measured effect on people.
