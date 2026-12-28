---
id: troll-farms-shift-opinion
type: claim
claim: Foreign troll farms and bot networks measurably shifted voters' opinions
grade: contested
supporting: [ruck-2019-ira-twitter-polls]
opposing: [eady-2023-ira-exposure-2016, bail-2020-ira-twitter-attitudes, gonzalez-bailon-2021-bots-less-central]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-28
r6t_p8: {date: 2026-12-28, changed: "Against, the visibility bullet: the two events are called contentious political events, the bots are the unverified ones, and the abstract's second finding (bots drew more attention than ordinary human accounts) is stated; last paragraph: the 0.76 cut-off is given as one earlier study's choice with the 15% share as an assumption; abstract of doi 10.1073/pnas.2013443118 opened at OpenAlex and the full text of doi 10.1371/journal.pone.0241045 at PLOS ONE on 2026-12-28; grade and lists unchanged"}
librarian_r6t_p8: {date: 2026-12-28, checked: "git diff HEAD read; one bullet and one closing passage changed. Bullet against the abstract of doi 10.1073/pnas.2013443118 opened at OpenAlex today: two contentious political events; verified accounts were the more visible group next to unverified bots, by a significant margin; bots drew more attention than human accounts did: match (ordinary is the note's word for the human accounts). Closing passage against the PLOS ONE full text of doi 10.1371/journal.pone.0241045 opened today: Introduction, one study chose 0.43, Keller and Klinger 0.76, a third 0.25 on the complete automation probability; Results, bots assumed at 15% for the resample, and at 0.76, on the resample that pools all the sets, 59% of flagged accounts are bots, 41% people, with about 80% of bots missed: match. Both leads cured. Fixed in place, wording only: the new last clause read as if the paper gave no ground for the old wording; the same Results paragraph says many studies use a high threshold and cites the 0.76 study as its example, as the rauchfleisch-2020 note records, so that clause is added. Lists and the contested grade unchanged and right. wording_check offline cross: 0 prose hits; 7-token test against the abstract and the full text: 0 runs.", verdict: minor}
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one rewritten passage on the Dutta study and one trimmed frontmatter line. Against the dutta-2021 note (Method; Key findings; Replication and critique): users whom IRA accounts had retweeted, replied to and mentioned; 1,839 with under 5,000 followers and 3,056 with 5,000 or more as Table 1 prints them (p. 90:8); six outcomes, all about posting, none on attitude or vote (p. 90:9); tweets and candidate tags rose in all four groups from the six months before first contact to the six months after; overall sentiment moved by 0.008 at most on a scale from -1 to 1; the change is tested inside the contacted groups only; baseline of 8,023 users with no contact date, compared on monthly levels over January 2009 to December 2016 and 2014 to 2016; nothing randomized; the authors do not claim cause and effect (p. 90:21): all match. The absence line (no individual-level study in the library reports a shift in attitudes or vote) agrees with the eady-2023, bail-2020 and dutta-2021 notes. Lists: 4 slugs exist, all verified true (gonzalez-bailon-2021 reads draft pending the g-k signatures). dutta-2021 in neither list is fair: it measures neither opinion nor vote. Units: supporting 1, opposing 3. Grade contested unchanged since 2026-12-13; no history row owed. wording_check offline cross: one 8-token run shared with the eady-2023 abstract in the Eady bullet (the two percentages and the words between them), which predates phase 8. Fixed in place: reworded, same 1% and 70%, checked against the eady-2023 note. Re-run after the fix: 0 prose hits.", verdict: minor}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_r7:
  date: 2026-12-20
  trigger: "Red-team round 7 on bail-2020: individual-level absence statements were wider than the search. Dutta, Hanscom, Zhang, Han and others 2021 (Proceedings of the ACM on Human-Computer Interaction, CSCW, doi 10.1145/3449164) reports behaviour change after first IRA contact."
  changes:
    - "Opening paragraph: 'The best direct tests found no shift' narrowed to attitudes and vote, the outcome this claim is about."
    - "Bail bullet: the 6 measures are named as attitudes and behaviour, as the bail-2020 note states."
    - "Absence line: 'no individual-level study that reports a measurable shift' was too wide, because Bail's measures include behaviour and Dutta 2021 reports a behaviour shift. Narrowed to the library and to attitudes or vote, with a (searched: ...) list, and Dutta named as an outside find with its design limits."
  grade_effect: "none. Dutta measures tweet volume, sentiment and candidate mentions, not opinions, in a before-and-after comparison of contacted users with no randomization, read as an abstract only. It is not support for opinion change. contested stands."
  checked: "https://api.openalex.org/works/doi:10.1145/3449164 (200) opened 2026-12-20: title, seven authors, 2021, PACM HCI; abstract rebuilt; is_retracted false. bail-2020-ira-twitter-attitudes note re-read: 6 measures of political attitudes and behaviour. No sentence in this file said that only two individual-level tests exist; 'The two attitude studies' (Eady, Bail) is a count of the library's attitude studies and is kept."
  status_change: "verified to draft; reviewer_agent cleared for librarian countersign"
ledger_edit_r7:
  date: '2026-12-20'
  agent: skeptic
  trigger: 'Librarian request on countersigning bail-2020 (Monsted wording), and coordinator request to scope any no-comparison-group reading of Dutta.'
  opened:
  - 'https://api.openalex.org/works/doi:10.1371/journal.pone.0184148 (200): Monsted abstract rebuilt: a controlled Twitter experiment that used social bots to spread information in a coordinated way; the word hashtag does not appear.'
  - 'https://arxiv.org/pdf/2008.01273 (200, 5,933,487 bytes; v2, 15 Feb 2021, header Proc. ACM Hum.-Comput. Interact. Vol. 5, CSCW1, Article 90): converted to text. Section Data Collection, Random Baseline of Twitter Users: 8,023 random users kept after the same filters. Section Method: the 12-month periods before and after each user''s first IRA contact; Wilcoxon tests for before against after; Kolmogorov-Smirnov tests against the baseline, which has no before-and-after values. No randomized assignment.'
  changes:
  - location: Why this grade, Not evidence of opinion change
    old: '[[monsted-2017-twitter-bots]] shows bots can spread a hashtag.'
    new: '[[monsted-2017-twitter-bots]] shows coordinated bots can spread a piece of information on Twitter.'
    why: The Monsted abstract has no hashtag.
  - location: Why this grade, Dutta outside find
    added: Two sentences on the full-text design (12-month windows, random baseline of 8,023 uncontacted users, KS tests; a comparison group but no randomization). The closing sentence, 'That is behaviour, not opinion, from a before-and-after design without randomization', shortened to 'What it measures is behaviour, not opinion.'
    why: The body did not say Dutta lacks a comparison group, but the paragraph read as abstract-only. The full text has a non-randomized baseline; stating it keeps the outside find fair.
  note_on_skeptic_fix_r7: 'grade_effect there says "a before-and-after comparison of contacted users with no randomization, read as an abstract only". Kept as the dated record; the full text has now been read and adds a non-randomized random-user baseline. The grade reasoning does not change: the outcomes are on-platform behaviour, not opinion.'
  grade_effect: none; contested stands. No changelog row.
  run_check: 'Changed sentences against the Monsted abstract and the Dutta full text, lower-case letter-and-digit tokens: no shared run of 7 words.'
  status_note: Kept draft for the librarian countersign.
countersign_r7:
  date: '2026-12-20'
  agent: librarian
  verdict: pass
  opened:
  - 'https://api.openalex.org/works/doi:10.1371/journal.pone.0184148 (200): Monsted 2017 abstract rebuilt, is_retracted false.'
  - 'https://arxiv.org/pdf/2008.01273v2 (200, 5,933,487 bytes): Dutta full text, header arXiv 2008.01273v2, 15 Feb 2021, Proc. ACM Hum.-Comput. Interact. 5, CSCW1, Article 90; sections Data Collection and Method, the random-baseline part of Results, and the limitations paragraph of Discussion read.'
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200): Dutta record, seven authors, 2021, is_retracted false.'
  checked:
  - 'Monsted line: the abstract describes a controlled Twitter experiment with social bots making coordinated attempts to spread information, and finds complex contagion fits better. "Coordinated bots can spread a piece of information on Twitter" matches; no hashtag in the abstract.'
  - 'Dutta design: Method sets time zero at first IRA contact and takes the 12-month period before and the 12-month period after (31-day months); Wilcoxon tests for before against after. Data Collection, Random Baseline of Twitter Users: 8,023 users kept after the same filters as the contacted users; Method says these users had no IRA contact, so they have no before-and-after values, and the comparison uses Kolmogorov-Smirnov tests at the 0.05 level. No step assigns users to groups at random. "12-month window on each side", "random baseline of 8,023 uncontacted Twitter users", "KS tests" and "no group was randomized" all match.'
  - 'Fairness note, not a defect: the baseline is random in the authors'' sense. It was grown by snowball sampling from four randomly found seed accounts, then shuffled, and the Discussion says a baseline of uncontacted users on similar topics would compare better and that snowball sampling may add bias. The claim''s wording follows the authors'' label and its conclusion (behaviour, not opinion) does not depend on this.'
  - 'Run check, body only, lower-case letter-and-digit tokens: no 7-word run with the Monsted abstract, the Dutta abstract or the Dutta full text.'
  - 'Every supporting and opposing note is status verified on 2026-12-20: ruck-2019-ira-twitter-polls, eady-2023-ira-exposure-2016, bail-2020-ira-twitter-attitudes, gonzalez-bailon-2021-bots-less-central. Also linked in the body and verified: ferrara-2016-rise-social-bots, monsted-2017-twitter-bots, schroeder-2026-ai-swarms.'
  - 'Grade: contested stands. Dutta measures on-platform behaviour, not opinion or vote, without randomization.'
  status_change: 'draft to verified; reviewer_agent librarian (second key on the skeptic edits).'
ledger_edit_r7b:
  date: '2026-12-20'
  agent: skeptic
  trigger: 'Skeptic recheck r7b of frontier/review.md and frontier-generative-ai-and-synthetic-crowds (Dutta lines), out-of-unit finding on this claim; coordinator request to apply the same correction here.'
  opened:
  - 'https://arxiv.org/pdf/2008.01273v2 (200, 5,933,487 bytes; header arXiv:2008.01273v2, 15 Feb 2021): converted to text. Data Collection, Random Baseline of Twitter Users: four American seed accounts found by generating random user ids, then snowball sampling through follower lists; 8,023 users kept after the same filters as contacted users. Method: 12-month periods before and after first IRA contact; Wilcoxon tests for before against after; the baseline has no before-and-after values, so it enters only through Kolmogorov-Smirnov tests. Results, User Behavior: significance tests use only six months before and after contact. Results, Random Twitter User Baseline: each contacted group tested against the baseline over all months January 2009 to December 2016 and over 2014 to 2016. Discussion: snowball sampling from four seeds may add bias; a topic-matched baseline would compare better. No randomized assignment.'
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200): abstract rebuilt; is_retracted false.'
  changes:
  - location: Why this grade, Dutta outside find, last two sentences
    old: 'The full text (arXiv 2008.01273v2, which carries the CSCW1 Article 90 header; sections Data Collection and Method) sets a 12-month window on each side of first contact and compares contacted users with a random baseline of 8,023 uncontacted Twitter users through distribution (Kolmogorov-Smirnov) tests. So it has a comparison group, but no group was randomized.'
    new: 'The full text (arXiv 2008.01273v2, which carries the CSCW1 Article 90 header; sections Data Collection, Method and Results) tests the change after contact within contacted users only, on six months each side of first contact. It also has a baseline of 8,023 uncontacted Twitter users, snowball-sampled from four randomly found seed accounts, but compares it with contacted users on levels over calendar spans (January 2009 to December 2016, and 2014 to 2016) through distribution (Kolmogorov-Smirnov) tests. So the baseline is no control for the change after contact, and nothing was randomized.'
    why: '"Has a comparison group" read as a control for the change after contact. The baseline test compares levels over calendar spans, and the change is tested within users only. Same correction as frontier/review.md and frontier-generative-ai-and-synthetic-crowds (skeptic_fix_r7b).'
  consistency_with_ledger_edit_r7: 'ledger_edit_r7 (changes, Dutta outside find: "a comparison group but no randomization"; why: "a non-randomized baseline") and its note_on_skeptic_fix_r7 ("adds a non-randomized random-user baseline") are superseded on one point: the baseline exists and is not randomized, which still holds, but it is not a comparison group for the change after contact. The 12-month windows there are the Method windows; the tests use six months. Kept unchanged as dated records; this block is the current reading. countersign_r7 checked list is also a dated record and its fairness note (snowball sampling, topic-matched baseline preferred) agrees with this edit. skeptic_fix_r7 grade_effect ("a before-and-after comparison of contacted users with no randomization") agrees with the corrected reading.'
  grade_effect: none; contested stands. Dutta measures on-platform behaviour, not opinion or vote, and now reads as weaker evidence of a contact effect, not stronger. No changelog row.
  run_check: 'Changed sentences against the Dutta full text and abstract, lower-case letter-and-digit tokens: no shared run of 7 words.'
  status_change: 'verified to draft; reviewer_agent cleared for librarian countersign.'
countersign_r7b:
  date: '2026-12-20'
  agent: librarian
  verdict: pass
  opened:
  - 'https://arxiv.org/pdf/2008.01273v2 (200, 5,933,487 bytes): header arXiv:2008.01273v2, 15 Feb 2021; Proc. ACM Hum.-Comput. Interact. 5, CSCW1, Article 90. Converted to text; sections Data Collection, Method, Results (User Behavior; Random Twitter User Baseline) and Discussion (Limitations) read.'
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200): abstract rebuilt (134 words); is_retracted false.'
  checked:
  - 'Change after contact, within contacted users, six months each side: Method uses Wilcoxon paired tests on before against after for contacted users only; Results, User Behavior says plots show a year each side but significance tests, means and medians use only six months before and after contact. Matches.'
  - 'Baseline of 8,023 uncontacted users, snowball-sampled from four randomly found seeds: Data Collection, Random Baseline of Twitter Users generates random user ids until four American accounts created in 2014 or earlier are found, grows a sample of over three million names by following follower lists, shuffles it, filters the first 10,000, and keeps 8,023. Method says these users had no IRA contact. Matches.'
  - 'Compared on levels over calendar spans with KS tests: Method says the baseline has no before-and-after values, so KS tests replace Wilcoxon; Results, Random Twitter User Baseline tests each contacted group against the baseline over all 96 months from January 2009 to December 2016 and over 2014 to 2016. Matches. "Levels" is a fair plain-word gloss for comparing the distributions of the monthly metrics.'
  - 'Conclusion: the baseline enters no test of the change after contact, and no step assigns users to groups at random, so "no control for the change after contact, and nothing was randomized" holds. The authors also state their intent is correlation, not causality, and that a topic-matched baseline would compare better.'
  - 'Run check, lower-case letter-and-digit tokens: the body shares no 7-word run with the Dutta full text or the rebuilt abstract; the rewritten passage alone shares none. The only frontmatter runs shared with the full text are the journal name and citation header (bibliographic data).'
  - 'Strict YAML load with a duplicate-key constructor: passes, 16 top-level keys, none repeated.'
  - 'Every supporting and opposing note is status verified, verified true: ruck-2019-ira-twitter-polls, eady-2023-ira-exposure-2016, bail-2020-ira-twitter-attitudes, gonzalez-bailon-2021-bots-less-central. Body-linked notes ferrara-2016-rise-social-bots, monsted-2017-twitter-bots and schroeder-2026-ai-swarms also verified.'
  - 'Grade: contested stands. Dutta measures on-platform behaviour, not opinion or vote.'
  status_change: 'draft to verified; reviewer_agent librarian (second key on ledger_edit_r7b).'
skeptic_fix_p8:
  date: 2026-12-20
  agent: skeptic
  triage:
  - 'work/dutta-twins.md, section 2: ledger/claims/troll-farms-shift-opinion.md line 111 (absence-triage-T1 X0049)'
  opened:
  - 'library/frontier-2020s/dutta-2021-ira-contact-behavior.md, read in full (verified: true; status draft, new in phase 8). Page locators are the note''s, from arXiv 2008.01273v2.'
  - 'https://api.openalex.org/works/doi:10.1145/3449164 (200): abstract rebuilt; before-and-after behaviour of contacted users, tweet count, sentiment and candidate mentions; is_retracted false.'
  changes:
  - 'Why this grade, last paragraph: the outside-find wording is replaced by a citation of the new note. Stated from the note: who the users were, six posting outcomes and no attitude or vote outcome, the within-user test on six months each side, the 8,023-user baseline compared on calendar-span levels only, and that the authors claim no cause.'
  - The searched list on the absence sentence now names the dutta-2021 note.
  lists: 'dutta-2021-ira-contact-behavior is in neither supporting nor opposing: the claim is about opinion and vote, and the study has posting outcomes only and no causal design.'
  grade_effect: none; contested stands. The down-to-dead and up-to-solid tests both ask for attitude or vote outcomes, which this study lacks.
  twins: 'python3 tools/twins.py --slug dutta-2021-ira-contact-behavior: copies in frontier/review.md, frontier/frontier-generative-ai-and-synthetic-crowds.md, map/7-media-digital-crowds/ai/synthetic-consensus.md and the library; no other ledger copy. The case cases/digital/ira-troll-farm-2016.md is the analyst''s.'
  status_change: verified to draft; reviewer_agent cleared; needs the librarian countersign.
  pass_2:
    date: 2026-12-26
    agent: skeptic
    triage:
    - 'work/cross-triage-rest.md, item R5: line 29, class reword (frontmatter record ledger_edit_r7, opened)'
    opened:
    - 'library/bench/monsted-2017-twitter-bots.md, Method read as it stood on 2026-12-26 (verified: true): a field experiment with bots acting together on Twitter.'
    changes:
    - 'ledger_edit_r7, first opened line: the line restated a sentence of the source abstract in its own words. It now describes the design in this repositorys words and keeps the URL, the status code and the finding that the word hashtag is absent. The body is unchanged.'
    grade_effect: 'none; contested stands. No changelog row.'
    status_change: 'none. Stays draft; reviewer_agent left empty for the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [goldstein-2024-ai-generated-propaganda, go-2026-coordinated-llm-comments, peisakhin-2018-russian-television-ukraine, mueller-2019-russian-interference-report, rauchfleisch-2020-bot-detection-false-positives], thin_lines_changed: 3}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. All twelve notes behind the changed lines opened (eady, bail, ruck, gonzalez-bailon, dutta, goldstein, go, peisakhin, mueller, rauchfleisch, ssci, dellavigna); abstracts of Eady, Bail, Goldstein and Go re-opened: match. The line that no exposure study exists for Facebook or Instagram was tried by library grep: holds. Units: 1 for, 3 against. Contested stands at the low end. wording_check --offline --cross: 0 prose hits.", verdict: pass}
---
## Why this grade

The seed grade stands, but it sits at the bottom of contested. The best direct tests found no shift in attitudes or vote. The only field evidence for a shift in opinion is one aggregate correlation.

Against the claim:
- [[eady-2023-ira-exposure-2016]] linked survey panels to respondents' own Twitter feeds in 2016. Exposure to Russian accounts was concentrated: a single 1% of users took 70% of the exposures, and they were mostly strong Republicans. Domestic media and politicians swamped it. No meaningful link to change in attitudes, polarization or vote.
- [[bail-2020-ira-twitter-attitudes]] followed 1,239 partisan Twitter users in late 2017. Interaction with troll accounts did not substantially change any of 6 measures of political attitudes and behaviour over one month.
- [[gonzalez-bailon-2021-bots-less-central]] found unverified bots less visible than verified accounts in two contentious political events. The same abstract says bots drew more attention than ordinary human accounts. This bounds reach, not persuasion.

The two attitude studies come from different teams with different data and periods. Both are observational.

For the claim:
- [[ruck-2019-ira-twitter-polls]] found that weekly re-tweets of troll content came one week before moves in one candidate's polls. About 25,000 extra re-tweets predicted a one percent rise. This is a time-series correlation on aggregate data. Campaign events could drive both series; the authors note the tweets tracked major political events.

What such content can do when people are made to read it. One preregistered experiment put claims from foreign propaganda to 8,221 US adults. 24.4% agreed with no article, 47.4% after an article from a real campaign and 43.5% after a machine-written one ([[goldstein-2024-ai-generated-propaganda]]). In an online experiment with 1,000 US adults, comment threads written by AI moved agreement by 0.27 to 0.29 on a 7-point scale, against 0.02 for ordinary human threads ([[go-2026-coordinated-llm-comments]]). Both assign the text and ask in the same session. Neither follows a real campaign to the voters it reached, so neither is listed as support.

Not evidence of opinion change: [[ferrara-2016-rise-social-bots]] is a review that raises alarm about capability. [[monsted-2017-twitter-bots]] shows coordinated bots can spread a piece of information on Twitter. [[schroeder-2026-ai-swarms]] is a forecast about future AI swarms.

Why not dead. The nulls cover one platform, direct exposure and survey samples that cannot detect very small effects. Facebook and Instagram, indirect routes through news coverage, and troll activity in elections outside the United States are untested in the library (searched: library grep for Internet Research Agency, troll, bot and Russia, 2026-12-27). The official reports count output and reach. Facebook put the reach at up to 126 million people, and the report makes no estimate of votes or attitudes changed ([[mueller-2019-russian-interference-report]]; case [[ira-troll-farm-2016]]). An open foreign channel is a different thing: Russian television raised support for pro-Russian candidates and parties in Ukraine in 2014, most among voters who already leaned that way ([[peisakhin-2018-russian-television-ukraine]]). Bail and colleagues say their data cannot settle 2016. The general claim is unproven, not refuted. Narrowed to Twitter exposure in 2016, it is close to dead.

No individual-level study in the library reports a measurable shift in attitudes or vote (searched: OpenAlex, 2026-12-13; the notes eady-2023-ira-exposure-2016, bail-2020-ira-twitter-attitudes, dutta-2021-ira-contact-behavior, gonzalez-bailon-2021-bots-less-central, ruck-2019-ira-twitter-polls). The bail-2020 note records two studies without notes of their own, which carry no weight here: a 2020 thesis that found comments on Reddit turned more favourable to Trump than in a synthetic control, and a RAND experiment on reactions to the propaganda. One individual-level study in the library reports a change in posting. [[dutta-2021-ira-contact-behavior]] took Twitter users whom IRA accounts had retweeted, replied to and mentioned: 1,839 with under 5,000 followers and 3,056 with 5,000 or more, as its Table 1 prints them (note, Method; p. 90:8). It has six outcomes, all about posting: tweet count, overall sentiment, tags of each of the two 2016 candidates, and the sentiment of each set of tagged tweets. It has no attitude or vote outcome (Method; p. 90:9). From the six months before first contact to the six months after, tweets and candidate tags rose in all four of its groups, and overall sentiment moved by 0.008 at most on a scale from -1 to 1 (Key findings; pp. 90:11 to 90:13). That change is tested inside the contacted groups only. The baseline of 8,023 users has no contact date. It is compared with the contacted groups on monthly levels over two calendar spans, January 2009 to December 2016 and 2014 to 2016 (Method; pp. 90:8, 90:9 and 90:17). So the baseline is no control for the change after contact, and nothing was randomized. The authors say they do not claim cause and effect (Replication and critique; Limitations, p. 90:21). The note is listed under neither supporting nor opposing: this claim is about opinion and vote, and the study measures neither.

## What would change the grade

Up to solid:
- Two independent studies with individual-level exposure data, one preregistered or a replication, that find attitude or vote change tied to troll or bot content.
- A platform experiment that removes foreign coordinated accounts for a random set of users and finds a shift.

Down to dead:
- A third independent null on another platform, such as Facebook or Instagram, or a null from another country's election.
- A reanalysis showing the correlation in Ruck and colleagues disappears once campaign events are controlled.

Needed in the library: any study of troll exposure on Facebook or Instagram. The error in bot detection now has a note. At a cut-off of 0.76, the choice of one earlier study, and with bots assumed to be 15% of accounts, about 41% of the accounts flagged would be people and about 80% of the real bots would be missed ([[rauchfleisch-2020-bot-detection-false-positives]], Key findings; full text, Introduction and Results, opened 2026-12-28). The paper names two other studies' cut-offs, 0.43 and, on a second score, 0.25, and does not call 0.76 the usual one, though it says many studies set a high threshold and gives the 0.76 study as its example (Results). Bot counts from such scores are weak evidence on either side.
