---
id: chen-2023-youtube-subscriptions
type: source-note
title: "Subscriptions and external links help drive resentful users to alternative and extremist YouTube channels"
authors: ["Chen, Annie Y.", "Nyhan, Brendan", "Reifler, Jason", "Robertson, Ronald E.", "Wilson, Christo"]
year: 2023
venue: "Science Advances"
doi_or_url: 10.1126/sciadv.add8080
verified: true
verified_via: https://api.openalex.org/works/doi:10.1126/sciadv.add8080
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: chen-nyhan-youtube
shares_authors_with: [nyhan-2023-like-minded-sources]
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. Author lists of this paper, nyhan-2023 and guess-2023 opened at OpenAlex: Chen and Nyhan wrote this one and nyhan-2023, so the link fits the last row of DECISIONS. The label of its own is right: chen-2006 and chen-2014 are by other people named Chen. The line that the Meta studies are no outside support matches the joins. Units of the citing cards and claims recomputed with the validator's functions: as the librarian reports, no solid grade falls below the rule. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
last_checked: 2026-12-27
redteam_r6:
  date: 2026-12-19
  auditor: skeptic
  part: gate 5 red-team round 6, part B
  verdict: fail
  reasons:
  - sentence: 'A systematic review of 23 studies reached a more mixed verdict: 14 implicated the recommender, 7 were mixed, 2 did not (Yesilada and Lewandowsky 2022, DOI 10.14763/2022.1.1652, abstract read on OpenAlex). Many of those studies used bots, not real users.'
    section: Replication and critique, second bullet
    contradicted_by: 'Yesilada and Lewandowsky 2022, Internet Policy Review 11(1), full text https://policyreview.info/pdf/policyreview-2022-1-1652.pdf (22 pages). The second sentence is not in the abstract the note says it read. In the full text, ''bots'' describes one study (Hussein and colleagues, p. 10); four of the 23 built accounts with watch histories (p. 9); most did not model personalisation and many used random walks from seed videos (p. 16). More important: the 14 studies that ''implicated'' the recommender include Chen, Nyhan, Reifler, Robertson and Wilson 2021, the Anti-Defamation League report of this same panel (p. 9; described on p. 13), and the 2 that did not include the 2020 preprint of hosseinmardi-2021 (p. 9). Those two are named as the only studies that followed real users (p. 16).'
    why_fail: 'The sentence is not traceable to the page named, and the note misses a fact that changes what the review may be cited for: the review is not a body of evidence separate from this study, and it reads this study''s own earlier report as implicating the recommender. Three frontier files use the review line as counter-evidence to the two panels.'
  - sentence: "(old wording removed 2026-12-20; see git history) The three Key findings bullets as they stood on 2026-12-19: views concentrated in a small, highly resentful group; arrival by subscription or external link; non-subscribers rarely shown or following recommendations."
    section: Key findings, bullets 1 to 3
    contradicted_by: The abstract at OpenAlex (https://api.openalex.org/works/doi:10.1126/sciadv.add8080). The three bullets follow three abstract sentences in order and share a 7-token run across bullets 1 and 2.
    why_fail: Text too close to the source.
  also_missing:
  - 'Limits in the full text (PMC10468121, opened through NCBI efetch): 1,181 participants drawn from 4,000 YouGov panelists, with two oversamples (778 national sample, 97 high in resentment, 306 heavy YouTube users) and weights; a Chrome or Firefox extension on desktop only, 21 July to 31 December 2020; the authors call their estimate of rabbit-hole events a lower bound.'
  - 'Companion Focus piece in the same issue: Aaron Shaw, on social media, extremism and radicalization, Science Advances 9(35), eadk2031, doi 10.1126/sciadv.adk2031.'
  fix_needed:
  - 'Librarian: rewrite the review bullet from the review''s full text with page locators (pp. 9, 13, 16), stating that the 23 include this panel''s 2021 report among the 14 and the Hosseinmardi preprint among the 2; drop or source the sentence on bots; reword Key findings; add the full-text limits and the Shaw piece.'
  - 'Twins that inherit the review sentence: frontier/review.md line 386, frontier/frontier-feeds-and-polarization.md line 132, frontier/frontier-movements-and-mobilization.md line 155.'
  opened:
  - 'Crossref https://api.crossref.org/works/10.1126/sciadv.add8080 and OpenAlex W4386276968: title, five authors, Science Advances 9(35) eadd8080, 30 August 2023, is_retracted false, no update-to. Metadata and the abstract-level findings are right.'
  - Full text through NCBI efetch; the Europe PMC full-text endpoint answered 500 and 503; science.org was not tried.
  - 'Citing works screened by title: no correction or failed replication.'
librarian_fix_r6:
  date: 2026-12-19
  answers: redteam_r6 (verdict fail)
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10468121 (HTTP 200): full text of this paper, PMC10468121."
    - "https://api.openalex.org/works/doi:10.1126/sciadv.add8080 and https://api.crossref.org/works/10.1126/sciadv.add8080 (both HTTP 200): record, abstract, no update notice, not retracted."
    - "https://policyreview.info/pdf/policyreview-2022-1-1652.pdf (HTTP 200, 22 pages) and https://api.crossref.org/works/10.14763/2022.1.1652 (HTTP 200): the Yesilada and Lewandowsky review, pp. 1, 6 to 9, 10, 13, 15, 16 and 20 read."
    - "https://www.adl.org/resources/report/exposure-alternative-extremist-content-youtube (HTTP 200): the 2021 report by the same five authors."
    - "https://api.crossref.org/works/10.1126/sciadv.adk2031 and https://api.openalex.org/works/doi:10.1126/sciadv.adk2031 (both HTTP 200): the Shaw Focus piece."
    - "https://arxiv.org/pdf/2011.12843v1 (HTTP 200): first version of the Hosseinmardi preprint, to match the title in the review's reference list."
    - "OpenAlex cites filter for W4386276968 (HTTP 200): 149 citing works, titles screened."
  changes:
    - "Review bullet rewritten from the review's full text with page locators. The sentence about bots is gone; the full text applies that word to one study (p. 10). The bullet now says the 14 include the 2021 report of this same panel, the 2 include the 2020 preprint of hosseinmardi-2021, 4 of 23 built accounts, only these two panels followed real users, and the review is therefore not evidence separate from the two panels."
    - "Earlier report recorded as the same panel at an earlier cut: same authors, same 4,000-person survey and oversamples, 915 installers, activity data to 21 October 2020."
    - "Key findings rewritten from the full text with section locators; the three bullets that tracked the abstract are gone."
    - "Method rewritten: 4,000 surveyed, 1,181 installers (778, 97, 306), weights, Chrome or Firefox, no mobile, 21 July to 31 December 2020."
    - "The authors' lower-bound caveat and their numbered limits added. Shaw Focus piece added."
    - "Own-body corrections after reading the full text: 'no sign of algorithmic rabbit holes' became rare but not absent (0.01% of visits, 3.0% of participants); the map sentence that the causal arrow runs from identity to feed was removed, because the authors say they cannot make causal claims; racial resentment is not a significant predictor once hostile sexism is controlled."
  not_confirmed:
    - "Supplementary Materials (tables S6, S7, S10 and others) not opened."
    - "Dataverse and GitHub replication materials not opened."
    - "Shaw Focus piece: record and one-line abstract only; full text not read."
    - "The review's Supplementary Materials S1 to S4 (per-study method tables) not opened, so which four studies built accounts is not listed."
  wording_check: "No run of 7 or more tokens shared with the paper's full text, its abstract, the review PDF, the report page or the Shaw abstract (script check, body and this block)."
review_r6_fix:
  date: 2026-12-19
  reviewer: skeptic
  verdict: minor
  answers: "librarian_fix_r6 (the note failed redteam_r6)"
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10468121 (HTTP 200): full text, PMC10468121, read whole."
    - "https://policyreview.info/pdf/policyreview-2022-1-1652.pdf (HTTP 200, 22 pages by pdfinfo; text extracted page by page; p. 7 is mostly a flow-chart image and was rendered and read by eye): pp. 1, 6 to 10, 13 to 17 and 20 read."
    - "https://www.adl.org/resources/report/exposure-alternative-extremist-content-youtube (HTTP 200): the 2021 report, read whole."
    - "https://api.crossref.org/works/10.1126/sciadv.add8080 and https://api.openalex.org/works/doi:10.1126/sciadv.add8080 (both HTTP 200): five authors, Science Advances 9(35), no update-to, not retracted."
    - "https://api.crossref.org/works/10.1126/sciadv.adk2031 and https://api.openalex.org/works/doi:10.1126/sciadv.adk2031 (both HTTP 200): Shaw, one author, 9(35), 30 August 2023, one-line abstract."
    - "https://api.crossref.org/works/10.14763/2022.1.1652 (HTTP 200): the review record, 31 March 2022, no update-to."
    - "https://arxiv.org/pdf/2011.12843v1 (HTTP 200, 29 pages): first-version title matches the reference on review p. 20."
    - "OpenAlex cites filter for W4386276968 (HTTP 200): 149 works, titles screened."
  checked:
    - "Every Thesis, Method and Key findings statement at its stated section of the full text. All numbers match: 4,000 (2,000, 1,000, 1,000); 1,181 (778, 97, 306); 851; 21 July to 31 December 2020; median 133 days; 15.4% (13.4 to 17.5), 6.1% (4.8 to 7.5), 43.5% (40.7 to 46.3); 1.7% (0.0 to 5.6) and 0.6% (0.0 to 4.6); 60.8% (60.2 to 61.5), 54.7% (53.1 to 56.2), 92.9%, 84.7%; 52.4% (51.9 to 52.9), 46.6% (45.2 to 47.7), 41.7%; 47.9%, 41.1%, 96.4%; the four rabbit-hole tests, 0.01% (0.007 to 0.011), 3.0% (2.0 to 4.0), 0.002%, 1.0% (0.3 to 1.8). Racial resentment not significant once hostile sexism is controlled, each positive alone: Results, Correlates of exposure. Five numbered limits and the lower-bound caveat: Discussion and Introduction."
    - "Searches named in the note re-run on the full text: preregist and pre-regist, 0 hits; Anti-Defamation, 3 hits (one channel list, thanks, funding); ADL, 0 hits."
    - "Report page: five authors; published 5 February 2021 in the page metadata; 4,000 surveyed with the same two oversamples of 1,000; 915 installers; browser activity data 21 July to 21 October 2020; 9.2% and 22.1% from browser history data on 859 participants; no subscription data and the fourth stated limit; no clear evidence for people with neutral or mixed views; desktop or laptop. All match. The page has no rabbit-hole test (the word occurs twice, in the background text and a reference)."
    - "Review PDF: 1,187 and 23 and the 14, 7, 2 count (p. 1 and p. 9); the lists on p. 9 name 13 and 6 citations, counted; Chen and colleagues 2021 is among the 14 (p. 9) and is the Anti-Defamation League report (p. 20); Ledwich and Zaitsev 2019 and Hosseinmardi and colleagues 2020 are the 2 (p. 9, p. 15); 4 of the 23 built accounts (p. 9); bots and staged accounts describes Hussein and colleagues only (p. 10); 9.2%, 22.1% and 90% (p. 13); nine filter-bubble studies (p. 15); only two studies followed real users (p. 16); equal quality assumed (p. 6); searches in November and December 2020 (p. 7); no meta-analysis and dates 2013 to 2021 (p. 8). All match."
    - "Wording: no run of 7 tokens shared between the body or the librarian block and the full text, the abstract, the review PDF, the report page or the Shaw abstract, except the report address itself. One quote, two words."
    - "Critique check: Crossref update-to empty; OpenAlex not retracted; 149 citing titles screened for comment, reply, correction, erratum, replication and re-analysis, none."
  fixes:
    - "Review bullet: the note said the review screened 1,187 records. The flow chart on p. 7 (an image, read by eye) gives 1,177 from databases plus 10 from other sources, 1,000 screened after duplicates were removed, 45 read in full and 23 included; the abstract says eligibility was assessed for 1,187. Reworded to found 1,187, screened 1,000, read 45, kept 23, with the page."
  not_checked:
    - "Supplementary Materials and the Dataverse and GitHub materials, which the note also marks as not opened."
librarian_wording_p8: {date: 2026-12-20, runs: 1, change: "reworded runs shared with the source text; no fact changed"}
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; each reworded sentence compared with its old wording: numbers, units, names, dates, direction, comparison group and hedges unchanged, nothing added or dropped; wording_check offline: 0 prose hits, 0 quote-rule hits. Wording-only change.", verdict: pass}
librarian_twin_r6: {date: 2026-12-27, changed: "shares_authors_with set to nyhan-2023 (Chen and Nyhan wrote both; author lists opened at OpenAlex and Crossref), and a group label of its own so that the surname rule no longer joins it to two finance notes by other Chens; the line on the Meta studies says they are no outside support; deps line lists the citing files"}
librarian_twin_r7: {date: 2026-12-27, changed: "Relation to other notes: the two authors shared with nyhan-2010 are stated and the reason for no link given (another question, other data); author lists re-read at OpenAlex; deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Author lists of chen-2023 and nyhan-2023 opened at OpenAlex: Chen and Nyhan on both, link right. nyhan-2010 shares two names on another question, so no link is right. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
The popular story says YouTube's recommender pulls ordinary viewers down rabbit holes. In a 2020 panel the authors find a different pattern. Viewing of alternative and extremist channels sat with a small group who had scored high on hostile sexism and racial resentment two years earlier. Most of those views came from subscribers or from links on other sites. Recommendations to such videos seldom reached people who did not already subscribe. The authors treat their count of rabbit-hole events as a floor, limit it to one platform after its 2019 change, and say the data cannot show cause.

## Method
A survey-linked browsing panel in the United States. Published in Science Advances 9(35), article eadd8080.

- Sample. YouGov surveyed 4,000 people in three groups: 2,000 drawn to be nationally representative from people who took the 2018 Cooperative Congressional Election Survey; an oversample of 1,000 from that survey who scored high on racial resentment, hostile sexism and denial of institutional racism; and an oversample of 1,000 who said they used YouTube several times a day or more (Materials and Methods, Study participants).
- Who was tracked. Respondents on Chrome or Firefox were offered extra pay to install a browser extension. 1,181 did: 778 came from the national group, 97 from the oversample high in resentment and 306 from the heavy-user oversample (same section).
- Weights. Every estimate uses YouGov weights that correct for the two oversamples. The authors add that the weighted extension group still does not fully represent US adults (same section).
- What was logged. Page views with address and time, plus saved copies of YouTube pages, so the data show what was watched and what was recommended beside it (Results, opening paragraph). Subscription was inferred from the state of the subscribe button on a watched video (Results, Exposure levels).
- Period. 21 July to 31 December 2020, after YouTube's 2019 change; median enrolment 133 days (Introduction).
- Attitude models use the 851 participants who had 2018 scores for hostile sexism and racial resentment (Results, Correlates of exposure).
- Coverage. Chrome and Firefox only, and no mobile devices (Discussion, limitation 1). The 2021 report from the same study says the extension ran on desktop or laptop computers (report page, data section).
- Not an experiment. The full text mentions no preregistration (searched it for `preregist` and `pre-regist`: none). Replication data and code are posted on Harvard Dataverse and GitHub; raw browsing records are withheld for privacy (Materials and Methods; Data and materials availability). Neither repository was opened.

Opened on 2026-12-19:
- Record: https://api.openalex.org/works/doi:10.1126/sciadv.add8080 (abstract; not retracted) and https://api.crossref.org/works/10.1126/sciadv.add8080 (five authors, volume 9, issue 35, no update notice).
- Full text: PMC10468121 through https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10468121. Supplementary Materials not opened.
- The 2021 report: https://www.adl.org/resources/report/exposure-alternative-extremist-content-youtube.
- The review: https://policyreview.info/pdf/policyreview-2022-1-1652.pdf and https://api.crossref.org/works/10.14763/2022.1.1652.
- The Focus piece: https://api.crossref.org/works/10.1126/sciadv.adk2031 and https://api.openalex.org/works/doi:10.1126/sciadv.adk2031.

## Key findings
All numbers are weighted and come from the full text, with 95% intervals as printed.
- Reach was low. Among the 1,181, 15.4% (13.4 to 17.5) watched any alternative-channel video and 6.1% (4.8 to 7.5) any extremist-channel video. 43.5% (40.7 to 46.3) watched one or more from a mainstream media channel (Results, Exposure levels).
- Watch time was very concentrated. 1.7% of participants (0.0 to 5.6) supplied 80% of the minutes spent on alternative-channel videos. For extremist-channel videos the figure was 0.6% (0.0 to 4.6) (Results, Fig. 2).
- Earlier attitudes predict it. Hostile sexism measured in 2018 went with more time on alternative and extremist channels, and not with time on mainstream media channels. Racial resentment was not a significant predictor once hostile sexism was in the model; each was positive when entered alone (Results, Correlates of exposure, Fig. 3; the text cites tables S6 and S7, which were not opened). The abstract's shorter wording names both attitudes.
- Subscribers supply most views. People subscribed to the channel on screen made 60.8% (60.2 to 61.5) of alternative-channel views and 54.7% (53.1 to 56.2) of extremist-channel views. Counting anyone subscribed to a channel of the same type, the shares rise to 92.9% and 84.7% (Results, Fig. 1).
- Outside links matter. Referrers off the platform supplied 52.4% (51.9 to 52.9) of the referrals for alternative-channel videos and 46.6% (45.2 to 47.7) for extremist-channel videos, against 41.7% for mainstream media channels (Results, Internal and external referrers, Fig. 7).
- Recommendations follow what is already on screen. Beside an alternative-channel video, 47.9% of recommendations led to another alternative-channel video; beside an extremist-channel video, 41.1% led to another extremist one. Beside mainstream media and other videos, which were 96.4% of all views, such recommendations were very rare (Results, Fig. 5).
- Rabbit-hole events were rare, not absent. The authors define one by four tests applied in order: the person clicked a recommendation for a video from an alternative or extremist channel; the click took them to a channel type more extreme than the one they were on; they did not subscribe to that channel; they subscribed to no channel of that type. Events passing all four were 0.01% of all video visits (0.007 to 0.011) and occurred for 3.0% of participants (2.0 to 4.0). Those that ended on an extremist-channel video were 0.002% of visits, for 1.0% of participants (0.3 to 1.8) (Results, Recommendations and YouTube rabbit holes).
- The authors' caveat: because of the study's limits, the rabbit-hole figures should be read as a "lower bound" (Introduction; Discussion).
- The authors' reading: in the 2020 data the recommender played a secondary part, while the platform still hosts these channels and lets them earn from a committed audience (Discussion). YouTube changed its recommender in 2019, so the data say nothing about earlier years (Discussion).

## Replication and critique
- **Retraction or correction.** None. Crossref shows no update notice and OpenAlex marks the paper not retracted (both opened 2026-12-19). No comment, reply, correction, re-analysis or failed replication was found (searched 2026-12-19: titles of the 149 citing works returned by the OpenAlex cites filter for W4386276968).
- **Limits the authors state** (Discussion, numbered list). (1) Chrome and Firefox only, no mobile, and heavy consumers of fringe content are hard to recruit. (2) No causal claim: susceptible users may have been affected before the 2019 change, and some may already have subscribed, which would hide new rabbit-hole events in 2020. (3) United States only. (4) Labels are set per channel by outside scholars and experts, not per video. (5) Views, referrals and subscriptions carry measurement error, and attention to the screen cannot be confirmed.
- **Librarian's cautions, not from the paper.** Participants agreed to be tracked, which may alter behaviour. Only 1,181 of the 4,000 surveyed installed the extension, so self-selection into tracking is possible; the weights correct for the oversamples, not for that.
- **Earlier report of this same panel.** Chen, Nyhan, Reifler, Robertson and Wilson 2021, a report for the Anti-Defamation League (page opened 2026-12-19; page metadata dates it 5 February 2021). It has the same five authors and the same 4,000-person YouGov survey with the same two oversamples. At that point 915 people had installed the extension, and the browser activity data ran from 21 July to 21 October 2020 (report, sample and data sections). It reported extremist-channel viewing by 9.2% of participants and alternative-channel viewing by 22.1%, using browser history data on 859 participants (report, results). It stressed that people watching such videos were more likely to be shown, and to follow, recommendations to similar ones (report, summary). Its closing section also says the authors found no clear evidence that YouTube often shows such content to people whose views on race are neutral or mixed, and that recommendations to it from other kinds of video are rare (report, conclusion). The report had no subscription data: it says so, and lists as a limit that it could not tell recommendations from subscribed channels apart from the rest (report, data section and limitations). The paper's shares, 6.1% and 15.4%, are lower and come from browser activity data on 1,181 participants. The paper does not discuss the difference (searched its full text for `Anti-Defamation` and `ADL`: funding, thanks and one channel list only). Treat the paper as the later, peer-reviewed analysis of one panel, not as a second study.
- **Systematic review that overlaps with both panels.** Yesilada and Lewandowsky 2022 (Internet Policy Review 11(1), doi 10.14763/2022.1.1652, open access; Crossref record and the 22-page PDF opened 2026-12-19). It found 1,187 records, screened 1,000 once duplicates were removed, read 45 in full and kept 23 studies (abstract, p. 1; flow chart, p. 7, read by eye), from database searches run in November and December 2020 plus papers sent by colleagues (p. 7). Its count: 14 studies implicated the recommender in pathways to problematic content, 7 were mixed and 2 did not (abstract, p. 1; p. 9. The lists printed on p. 9 name 13 and 6 citations for the 14 and the 7, by my count).
  - The 14 include Chen and colleagues 2021 (p. 9). The reference list gives it as the Anti-Defamation League report described above (p. 20). The review describes that report as a browser plug-in study, repeats its 9.2% and 22.1%, and reads it as showing that the recommender could lead to more problematic content once a first such video was watched (p. 13). It adds that 90% of those views came from participants who scored high on racial resentment (p. 13). It also lists the report among nine studies supporting a filter-bubble effect (p. 15).
  - The 2 that did not implicate the recommender are Ledwich and Zaitsev 2019 and Hosseinmardi and colleagues 2020 (p. 9; p. 15). The second is the 2020 arXiv preprint of [[hosseinmardi-2021-radical-content-youtube]] (reference list, p. 20; the title matches arXiv 2011.12843 version 1, opened 2026-12-19).
  - How the 23 studied the recommender. 4 of them set up accounts with their own search and viewing histories, so as to capture personalisation (p. 9). The review describes one study, Hussein and colleagues 2020, as using bots and staged accounts (p. 10). Most of the studies did not consider personalisation; recommendations were often gathered from seed videos, and many papers used random walks (p. 16).
  - Real users. By the review's own statement, only two studies followed real users and their recommendations: these same two panels (p. 16).
  - What follows. The review is not evidence separate from this paper and the Hosseinmardi panel. Its only real-user data are those two panels, and it places them on opposite sides of its count. Its reading of this panel rests on the 2021 report, which had no subscription data and no rabbit-hole test; both are new in this paper. The 14-7-2 tally is an unweighted count: the review assumed all studies were of equal quality (p. 6), ran no meta-analysis (p. 8), and covers studies dated 2013 to 2021 (p. 8). Cite it for what audit-style studies found the recommender can surface, together with its own caveat that researchers' models may not match how the system really works (abstract, p. 1). Do not cite it as counter-evidence to the two panels.
- **Companion commentary.** Aaron Shaw's Focus article in the same issue (title: Social media, extremism, and radicalization; Science Advances 9(35), eadk2031, doi 10.1126/sciadv.adk2031). Crossref lists one author, volume 9, issue 35; OpenAlex gives 30 August 2023, not retracted, open access. Its one-line summary says worry about recommendation-driven radicalisation is overstated, while platforms keep hosting such material and earning from it (OpenAlex abstract). It is commentary with no new data. Full text not read; no note.
- **Scope.** One platform, one country, about five months, after a design change. Earlier years cannot be checked with these data.
- **Relation to other notes.** The authors say they replicate and extend [[hosseinmardi-2021-radical-content-youtube]] on the size of the audience and on arrivals from outside the platform (Introduction; Results, Internal and external referrers). That gives two panels, from different teams with different data, pointing the same way. Neither is an experiment. The result also fits the Meta 2020 studies in [[guess-2023-feed-algorithms]] and [[gonzalez-bailon-2023-ideological-segregation]]. That is not outside support. Chen and Nyhan are also authors of [[nyhan-2023-like-minded-sources]], from the same Meta project, so this note is linked to it and counts as one source with the Meta papers. The data are separate. Nyhan and Reifler also wrote [[nyhan-2010-when-corrections-fail]], which asks whether corrections backfire. That is another question on other data, so under the author rule of 2026-12-27 (`DECISIONS.md`) the two are not linked.

## What it changes in the map
It is the strongest opposing evidence for a feed-driven sorting claim about YouTube in 2020. Sorting appears, but it runs through subscriptions and outside links, among people whose attitudes were measured before tracking began. The paper does not fix the direction of cause: the authors say they cannot make causal claims, because the recommender may have shaped these users before 2019 (Discussion, limitation 2). Its rabbit-hole figure is small, not zero, and is offered as a floor. The Yesilada and Lewandowsky review cannot be set against it as separate evidence, for the reasons given above.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[engagement-ranking]]`; claims: `[[algorithms-drive-polarization]]`, `[[echo-chambers-enclose-most-users]]`, `[[fake-news-exposure-is-concentrated]]`, `[[identity-first-sorting-by-feeds]]`, `[[untrustworthy-source-volume-is-concentrated]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[frontier-misinformation-and-correction]]`, `[[frontier-movements-and-mobilization]]`, `[[review]]`; other notes: `[[haroon-2023-youtube-audit]]`, `[[horta-ribeiro-2020-youtube-radicalization]]`, `[[hosseinmardi-2021-radical-content-youtube]]`.
