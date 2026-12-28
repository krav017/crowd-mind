---
id: keane-2021-consumer-panic-covid
type: source-note
title: "Consumer panic in the COVID-19 pandemic"
authors: ["Keane, Michael", "Neal, Timothy"]
year: 2021
venue: "Journal of Econometrics, 220(1), 86-105"
doi_or_url: 10.1016/j.jeconom.2020.07.045
verified: true
verified_via: https://api.crossref.org/works/10.1016/j.jeconom.2020.07.045
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Full fresh review; diff against ebc3b01. Open full text (PMC7447232 through NCBI efetch) and the Crossref record opened. Every Method and Key-findings figure matched at its section, among them the panic index values and dates for the regional average, the UK, Australia, France and Italy, the impulse responses, the Table 3 Model 2 coefficients, the case effects, the fit limits and the quoted sales figures. The reworded UK sentence matched to the open full text of the purchase-data paper (PMC8209877): staples and household supplies both peaked on 14 March. Online appendix and figure images not opened, as the note says. Dependents line matches grep.", verdict: pass}
review:
  verdict: pass
  date: 2026-12-13
  notes:
    - "Record re-opened 2026-12-13 at Crossref (Journal of Econometrics 220(1), 86-105, two authors) and abstract at Europe PMC (PMID 32863535): Google-search panic index, 54 countries, 1 Jan to 30 Apr 2020, panic mostly in March with wide variation; movement restrictions caused short-run panic largely gone in a week to ten days; early ones more; stimulus smaller; travel restrictions none. All match. Note: the week-to-ten-days figure is the model's estimate for restriction-induced panic, which the note states correctly."
librarian_fix_r6s:
  date: 2026-12-19
  agent: librarian
  answers: "work/gate5/sweep-r6-g2.md, finding 1.2 (note written from the abstract; full text unread)"
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7447232&retmode=xml (HTTP 200, 228,828 bytes): full text, PMC7447232; sections 1 to 5, Tables 1 to 4, figure captions and footnotes 1 to 21 read."
  changes:
    - "Thesis: the trigger named as internal restrictions with its three parts; the UK and late-country pattern added."
    - "Method: the five search terms, the index definition (schools, gatherings, movement; 0 to 5; dated at announcement), the model, and what was and was not opened. The sentence that the full text was not read is removed."
    - "Key findings: abstract bullets kept and marked; added the 11 March average peak, the 13 to 24 March policy window, the late-acting countries, the UK passage and footnote 20, Australia, France and Italy, the impulse responses with dates, Table 3 Model 2 coefficients, case effects, fit limits, and the source of the weekly sales figures. The bullet that the abstract gives no effect sizes is removed."
    - "Replication and critique and What it changes in the map: the timing sentence rewritten against the dated UK purchase peak; the foreign-signal caution added."
  not_confirmed:
    - "Figure images (Figs 1 to 9) and the online appendix (MMC S1) not opened; statements about figures rest on the text and captions."
  sweep_figures: "All figures the sweep gives for this paper were found at the stated places. One detail added that the sweep does not give: section 2.1 prints 31 April and T = 122."
  wording_check: "No run of 7 or more tokens shared with the full text or its abstract (script check on the body and on this block)."
review_r6sign:
  date: 2026-12-20
  verdict: pass
  opened:
    - "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7447232&retmode=xml (HTTP 200, 228,828 bytes)"
    - "https://api.openalex.org/works/doi:10.1016/j.jeconom.2020.07.045 (HTTP 200): published 2020-08-25, not retracted; abstract field empty"
    - "https://api.crossref.org/works/10.1016/j.jeconom.2020.07.045 (HTTP 429 on first try, HTTP 200 on retry): Journal of Econometrics 220(1) 86-105, January 2021"
  checked:
    - "Every Key-findings item read in the PMC full text: ten search terms in 23 languages, five panic terms; index scoring of schools, gatherings (over 500 or 50 to 500) and movement, half points, range 0 to 5, dated at announcement; model in section 3.4 with two lags, day-of-week dummies, WLS, N 54, T 119, and the paper's own April 31st and T 122 slip; average index 0.40 to 2.80 on 11 March; Fig. 5 country lists; UK peak before domestic restrictions and footnote 20; Australia 1.3 to 7.9; France 1.75 on 16 March; Italy peak 22 March; impulse responses 19%, 30% on day 2, 20% on 13 March, none on 1 April; 13% in the domestic-only model; Sims test 6.907 in Model 1; Table 3 Model 2 coefficients, standard errors and R-squared 0.404; cases 8% and 23%; fit half to two-thirds; footnote 21; section 4.6 robustness."
    - "Own words: no 7-word run shared with the abstract or full text outside the title. evidence_type primary-study, access open (free copy at PMC), no independence_group: right."
    - "Supplementary material (MMC S1) not opened; the note does not cite it."
redteam_fix_r1: {date: 2026-12-26, changed: "Replication and critique: one sentence reworded to remove a run of words shared with the cited purchase-data paper; no fact changed; dependents line regenerated."}
---
## Thesis
Panic buying in early 2020 tracked both the spread of the virus and government announcements, at home and abroad. Announced internal restrictions (school closures, bans on gatherings, limits on movement) set off short bursts of panic that faded within about a week to ten days. In several countries, the United Kingdom among them, panic peaked before the domestic announcements came.

## Method
The authors build a daily index of consumer panic from Google searches, for 54 countries, 1 January to 30 April 2020, and join it to daily counts of COVID-19 cases and to a record of what each government announced.

Index (section 2.1). Search shares come from the Google Health Trends API. Ten terms were collected and translated into 23 languages. Factor analysis split them into two groups, and the panic index uses the five that move together: toilet paper, panic, panic buying, hoarding and supermarket. Pasta, rice, flour, vegetables and fruit fell into a second factor that the authors read as online shopping and leave out.

Policy (section 2.2). Three indices are coded by the authors for each country and day. A policy enters on the day it is announced, not the day it takes effect. The internal restrictions index is a sum of three parts and runs from 0 to 5:
- Schools: 1 if primary and secondary schools are closed nationally.
- Gatherings: 1 for a ban on gatherings above 500 people, 2 for a ban on gatherings of 50 to 500.
- Movement: 1 when working from home is strongly encouraged, public spaces are heavily restricted and most shops and entertainment venues are shut; 2 when many non-essential industries are also shut.

Half points cover cases that are hard to class, such as action by some states only. A one-unit step can therefore be a school closure or a gathering ban, not only a limit on movement; the authors give exactly those two examples (sections 4.1 and 4.4). Travel restrictions and stimulus announcements are separate indices. The authors say the coding involves some subjectivity.

Model (section 3.2). A country fixed-effects regression of the log index on same-day and one-day-lagged changes in each domestic policy index, the average change in the same index across the other countries, the domestic change multiplied by the average level abroad, case growth at home and abroad, two lags of the index and day-of-week dummies, fitted by weighted least squares. The note to Table 3 gives N = 54 and T = 119.

Full text read on 2026-12-19 at PMC7447232 (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7447232&retmode=xml): sections 1 to 5, Tables 1 to 4, all figure captions and footnotes 1 to 21. The figure images and the online appendix were not opened. Crossref gives the issue as January 2021; OpenAlex gives online publication on 25 August 2020. The Crossref record has no abstract; the abstract was first read at Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1016/j.jeconom.2020.07.045%22&resultType=core&format=json; PMID 32863535). One slip in the text: section 2.1 prints the last day as 31 April with T = 122, where the abstract and the conclusion say 30 April.

## Key findings
From the abstract:
- Panic was widespread, mostly in March 2020, with large differences between countries in timing and severity.
- Both domestic and world virus spread added to panic.
- Internal restrictions, whether announced at home or abroad, caused substantial short-run panic that largely disappeared within a week to ten days. Early announcements of such restrictions caused more panic than later ones.
- Stimulus announcements moved the index less. Travel restrictions did not appear to cause panic.

From the full text, each at the place named:
- Average timing. The Europe and North America average of the index rose from about 0.40, its usual level, to about 2.80 at its peak on 11 March (section 2.1, text on Fig. 2). Most policy change fell between 13 and 24 March, when the average internal restrictions index went from one to more than three (section 2.2, text on Fig. 3). The regional peak date is two days before that window opens (this note's comparison of the two dates).
- Panic ahead of domestic announcements, late-acting countries. In seven countries that acted late (India, Mexico, Qatar, Singapore, Sweden, the United Arab Emirates and Vietnam) the index peaked well before tight measures came. In seven that acted early, panic followed the policy index closely (section 2.2, text on Fig. 5).
- Panic ahead of domestic announcements, United Kingdom. The UK peak clearly came before domestic restrictions were announced, at about the time of the Italian and French peaks (section 2.2, text on Fig. 6). Footnote 20 adds that UK panic rose sharply before there were substantial domestic cases or internal restrictions, and puts the early March rise largely down to cases and policies abroad.
- Australia. The index went from 1.3 on 2 March to 7.9 on 4 March. The authors find no matching jump in domestic cases and no important policy announcement; a travel ban on Iran announced on 1 March seems to them too minor to be the cause. Limits on gatherings announced on 13 March coincide with a second peak (section 2.2).
- France and Italy fit the announcement pattern better. The French index peaked at 1.75 on 16 March, the day a national lockdown was announced. The Italian index reached its peak, triple its usual level, on 22 March, shortly after a national lockdown was announced on 20 March (section 2.2).
- Effect sizes (section 4.4, Fig. 7). A one-unit rise in domestic internal restrictions on 21 February raises the index by about 19% the same day and by 30% at the peak on day 2; the effect has faded a week to ten days later. The same step on 13 March peaks at 20% on day 2. On 1 April the response is not significant, though imprecisely estimated. Each date is evaluated at the average level of restrictions abroad on that day.
- The model with domestic variables only gives about 13% on the same day, but it fails the specification tests: future policy changes predict present panic until the foreign variables are added (sections 4.1 and 4.3).
- Table 3, Model 2, the main specification (coefficient, standard error in brackets). Change in domestic internal restrictions 0.191 (0.072); its one-day lag 0.261 (0.075). Change in the foreign average 0.457 (0.182); its lag 0.106 (0.224). Domestic change times foreign level -0.055 (0.029), and -0.086 (0.030) for the lag; the negative sign means later movers saw less panic. Domestic stimulus 0.237 (0.099). Domestic travel restrictions 0.034 (0.034). R-squared 0.404.
- Cases (section 4.4, Fig. 8). A typical March daily rise in domestic cases lifts the index by about 8% at once; a typical March rise in cases worldwide lifts it by about 23%. Both fade in about a week. Cases abroad move the index more than cases at home.
- Fit limits (section 4.5). In the UK and the US the model reproduces only between roughly a half and two thirds of the peak rise. It cannot explain the Australian spike of 4 March, and the authors list Japan, Taiwan, Singapore and Germany as other countries with large spikes that are hard to explain. Footnote 21 adds early spikes that the model under-predicts in the Netherlands, the US, the UK, Canada and Mexico.
- Robustness (section 4.6, Table 4). Index weights estimated country by country give very similar results.
- The weekly sales figures in the Introduction are not the paper's own data. They are quoted from an industry tracker, cited as IRI 2020: in the week ending 15 March, spending on paper products was up on a year earlier as follows: Italy 50%, France 108%, Germany 109%, UK 134%, Spain 210%, US 217% (section 1).

## Replication and critique
No retraction or correction in Crossref or OpenAlex (checked 2026-12-13). The outcome is search interest, a proxy for buying, not purchases. The only check against sales is a visual match between the index and the industry tracker for six countries: the US, the UK, Germany, France, Italy and Spain (section 2.1, Fig. 1). Policy is coded by the authors at country level, with half points for partial action, and they call the coding partly subjective (section 2.2). The paper's own descriptive sections show panic leading domestic announcements in the UK and in the late-acting countries, so the regression result (announcements raise panic for a week to ten days) holds alongside a foreign-signal channel, not in place of it.

Purchase data from the UK: [[oconnell-2021-pandemic-panic-buying-uk]] dates the peak of spending on staples and on household supplies to 14 March 2020, before the lockdown of 23 March. That fits this paper's statement that UK panic peaked ahead of domestic restrictions. Survey data on who over-bought: [[bentall-2021-pandemic-buying]].

## What it changes in the map
It ties panic buying to policy news, not only to fear of the disease. It also shows the spike is brief, which matters for any forecast of shortages.

The full text adds two cautions. The trigger index is wider than limits on movement: it also counts school closures and gathering bans. And signals from abroad moved the index before domestic announcements did, most clearly in the UK, so a domestic announcement date does not mark the start of the surge in every country.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[hypothesis-stockpiling-follows-announcements]]`, `[[review]]`; other notes: `[[nagy-2025-online-media-fuel-panic-buying]]`, `[[oconnell-2021-pandemic-panic-buying-uk]]`.
