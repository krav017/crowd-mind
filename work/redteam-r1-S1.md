# Red-team round 1, part S1 (4 cases)

Auditor: skeptic. Date: 2026-12-26. Each case was audited from scratch under case procedure 2. No repo file other than this one was edited.

## Counts

| | units | pass | minor | fail | fail rate |
|---|---|---|---|---|---|
| Firm findings only | 4 | 0 | 2 | 2 | 50% |
| With judgement calls (J) counted | 4 | 0 | 0 | 4 | 100% |

Fails by class, firm: W52 1 (two lines in one case), W48 1 (with a rule 5 counter-account defect). Added by judgement calls: W50 1, W54 1.

Every J item is marked "J" below. A unit marked "minor; fail if J" is minor on firm evidence alone.

## Table

| path | verdict | class | one-line finding |
|---|---|---|---|
| `cases/digital/facebook-emotional-contagion-2014.md` | fail | W52 | Two absence lines say Jouhki gives no dates for the first author's post or the first critics. Jouhki's reference list, p. 83, dates the post 29 June 2014, the first blog quoted 28 June 2014 and the Guardian poll 30 June 2014. |
| `cases/digital/qanon-2017-2021.md` | fail | W48, rule 5 | Counter-account says no post-6 January official finding is in the sources and that a librarian request stands. The library holds the Select Committee final report (verified 2026-12-13); its section 6.9, pp. 525-527, is on QAnon. |
| `cases/markets/bitcoin-bubble-2017.md` | minor; fail if J | W50 (J), W40 | All 8 Timeline bullets and all who-moved-first claims trace. Firm slips are wording. J: the held BIS bulletin on retail entry (2015-2022, late 2017 named) is not used where the case says entry order is not established. |
| `cases/markets/tulip-mania-1637.md` | minor; fail if J | W52 (minor), W54 (J) | All 6 Timeline bullets and 4 who-moved-first claims trace. Firm slip: "no dates" for Mackay's legal steps, but the chapter gives a November 1636 cut-off. J: 8-token run shared with the French abstract. |

## Blocks

### 1. `cases/digital/facebook-emotional-contagion-2014.md` : fail

Checked: 7 Timeline bullets, 9 who-moved-first claims, every number, every absence line, 4 mechanism labels, the counter-account. Opened today: Jouhki PDF (https://www.cogitatiopress.com/mediaandcommunication/article/download/579/436, printed pp. 75-85, all pages); Verma notice (PMC4115552); Schroepfer page (about.fb.com); Kramer PMC record through NCBI efetch (metadata and author contributions only) and the Crossref record; OpenAlex or PubMed abstracts of Panger, Kross, Coviello, Ferrara, Flick, Meyer, Goldenberg; PLOS PDFs of Ferrara and Coviello; the Kross PDF.

Everything cited to Jouhki pp. 75, 78, 79 and abstract, Verma paras 1-3, Schroepfer paras 4-6, Meyer, Ferrara, Kross, Panger, Flick, Goldenberg and Coviello holds. Card and ledger labels are right. The Kross and Ferrara "word counts" twin is not in this case. wording_check: 0 hits.

Firm fail 1 (W52). Timeline, bullet "After the criticism" (line 46): "The essay gives no date for that post (searched: [[jouhki-2016-facebook-experiment-research-ethics]], pp. 75-85, full text)."
- Evidence: Jouhki PDF, p. 83, reference list: "Kramer, A. (2014). A post on 29.6.2014. Facebook."
- Correction: head the bullet "29 June 2014", cite `([[jouhki-2016-facebook-experiment-research-ethics]], p. 78; p. 83, reference list)`, and delete the absence sentence.

Firm fail 2 (W52). Who moved first (line 58): "Neither source that describes the early reaction gives days or an order among the critics (searched: Jouhki pp. 75-85, full text; Meyer abstract)."
- Evidence: same PDF, p. 83. The first blogger quoted, Grimmelmann, has the URL `laboratorium.net/archive/2014/06/28/...` (28 June 2014). The first author's post is 29 June 2014. The Guardian poll is "Fishwick, C. (2014, June 30)". Rushe is "2014, October 2" (p. 84).
- Correction: replace the sentence with: "Per the reference list of Jouhki and colleagues, the first blog they quote is dated 28 June 2014, the first author's reply 29 June 2014 and the Guardian poll 30 June 2014 ([[jouhki-2016-facebook-experiment-research-ethics]], p. 83). That is 26 days after the paper went online on 2 June 2014. The essay gives no order beyond these dates."

J1 (rule 3, two reports differ). Who moved first (line 54) says, per Jouhki p. 79, Facebook's researcher collected the data and the two Cornell co-authors analysed them. The paper's own record says otherwise. Evidence: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4066473 , author contributions: "A.D.I.K. performed research; A.D.I.K. analyzed data". Correction: give both and name each: "Per Jouhki and colleagues, p. 79, the Cornell co-authors analysed the data; the paper's author-contribution line credits the Facebook author alone with performing the research and analysing the data ([[kramer-2014-facebook-emotional-contagion]], record)."

J2 (absence lines wider than their lists). Five "None of the sources read ..." lines (lines 66, 68, 86, 98 and the feed-test count) list 2 to 4 of the 11 sources. I found nothing that contradicts them. Correction: write "the N sources searched" in each, or list all 11.

Minor. The Coviello sentence cites `abstract` for shared authorship and for "Facebook's internal data". The abstract says only "data from millions of Facebook users"; authorship is in the record. Correction: locator `abstract; record`.

### 2. `cases/digital/qanon-2017-2021.md` : fail

Checked: 18 Timeline bullets, 15 who-moved-first claims, every poll figure, every absence line, 5 mechanism labels, the counter-account. Opened today: Papasavva arXiv v3 PDF (https://arxiv.org/pdf/2101.08750v3); the NBC article (51 body paragraphs); de Zeeuw full HTML on firstmonday.org; H. Res. 1154 engrossed text (govinfo); Pew, Ipsos and both PRRI pages; abstracts of Enders, Uscinski, McCabe; Horta Ribeiro and Thomas full texts through NCBI efetch; the Select Committee final report PDF.

All 18 bullets and all who-moved-first claims hold at their locations. The papasavva hint does not bite here: the case gives November 2017 from Table 5 and names the other date. All five cards are `contested` and labelled so.

Firm fail (W48; rule 5, counter-account not the strongest held). Strongest counter-account, line 134: "The strongest official account is the House resolution of 2 October 2020". Line 144: "No post-6 January official finding on QAnon's role is in the eleven sources read (...). A librarian request is filed for one." Frontmatter line 67: "The librarian request for the House select committee report stands."
- Evidence in the repo: `library/frontier-2020s/select-committee-2022-january-6-final-report.md`, `verified: true`, `status: verified`, `verified_on: 2026-12-13`. `cases/movements/capitol-january-6-2021.md` already cites it. The note has no QAnon line.
- Evidence on the page: https://www.govinfo.gov/content/pkg/GPO-J6-REPORT/pdf/GPO-J6-REPORT.pdf , section 6.9 "QAnon: 'Operation Occupy the Capitol'", report pp. 525-527 (PDF pp. 551-553); also p. 501. The committee says QAnon adherents came to Washington after the President's tweet, calls the movement a "bricks-and-mortar force powerful enough to help obstruct" the joint session, and names individuals. It gives no count of QAnon adherents charged, so that absence line still holds.
- Correction: add `select-committee-2022-january-6-final-report` to `sources`. Replace the absence sentence and the request line with the committee's account, cited `([[select-committee-2022-january-6-final-report]], section 6.9, pp. 525-527)`. State where it disagrees (the movement as a physical force on the day, against the case's narrow reading) and where it agrees (named individuals, no count). Remove the "request stands" line at line 67. Change "the eleven sources read" to the true number; the frontmatter lists 13. Librarian: add a QAnon paragraph to the note.

J1 (rule 3, two reports differ, one of them read in full by the case). Lines 93 and 114 give r/CBTS_Stream "created in November 2017" and r/greatawakening "created in January 2018", banned "early September 2018", all from Papasavva section 5.3. De Zeeuw, section "Bridge platforms? YouTube and Reddit" (firstmonday.org full HTML) says r/CBTS_Stream was created roughly six weeks after Q's first post (about 9 December 2017), that r/greatawakening was created after the CBTS ban, and that it was banned on 12 September 2018. The order of steps three and four in Who moved first (Reddit communities, then curators with a site registered in December 2017) rests on the November date. Correction: give both reports, name each, and say the order of steps three and four is not settled.

J2 (W54). Line 114: 12 tokens equal to Papasavva section 5.3: "20% of users made over 90% of the comments on QAnon subreddits". Lines 128 and the frontmatter repeat 7 to 8 of them. Correction: "a fifth of users wrote more than nine in ten of the comments in the QAnon subreddits".

J3 (wording). Line 128: "The card predicts that removing a small set of accounts cuts reach." The `misinformation-spread` card has no removal text. Correction: "It follows from the card's first step that ...".

Not counted: de Zeeuw's Introduction dates Twitter's removal of over 7,000 accounts to 21 July 2020 and Facebook's ban to October 2020, while the Timeline gives years only; de Zeeuw's Findings link news coverage to activity spikes, which the agenda-setting paragraph does not use.

### 3. `cases/markets/bitcoin-bubble-2017.md` : minor; fail if J

Checked: 8 Timeline bullets, 4 who-moved-first claims, every number, 11 absence lines, 5 mechanism labels, the counter-account. Opened today: the San Francisco Fed letter (https://www.frbsf.org/research-and-insights/publications/economic-letter/2018/05/how-futures-trading-changed-bitcoin-prices/ , 17 text paragraphs, numbering confirmed); CFTC release 8450-21 (https://www.cftc.gov/PressRoom/PressReleases/8450-21 , paragraph numbering confirmed); the Benedetti working-paper abstract (https://api.crossref.org/works/10.2139/ssrn.3182169); OpenAlex abstracts of Howell, Griffin and Shams, Liu and Tsyvinski, Kogan.

Every figure traces: 1,150 USD and 22 February 2017 (para 2); 19,511 USD on 17 December 2017 (para 2); 10 and 17 December (para 8); about 12,000 against 200,000 bitcoins (para 12); the two earlier falls and late April (para 10); 7 May 2018; 1 June 2016 (CFTC para 6); 27.6% of days in a 26-month sample (para 7); audits not completed (para 8); 1 March 2016 to 31 December 2018 and peer-to-peer funding (paras 9-10); 15 October 2021; 2,390, 179%, 16 days; more than 1,500 and 12.9 billion USD. All five cards are `contested` and labelled so. No buy or sell instruction. wording_check: 0 hits.

Firm minor 1. Counter-account: "The San Francisco Fed letter is the official rival on the turn". The page states that opinions in the Economic Letter do not necessarily reflect the views of the bank's management or the Board of Governors. Correction: "the central-bank staff rival; the page says the views are the authors'".

Firm minor 2. Timeline, "From January 2017": "nearly all of the 2,390 completed token sales ... took place from January 2017 onward". The abstract reads "2390 completed ICOs, which raised a total of $12 billion in capital, nearly all since January 2017"; "nearly all" attaches to the capital. Correction: "the 2,390 completed sales raised 12 billion US dollars, nearly all of it from January 2017 onward".

Firm minor 3. Limits-to-arbitrage paragraph: "It peaked on the day the larger futures market opened (para 8)". The peak day is in paras 2 and 3; para 8 has the launch dates. Correction: locator `para 2; para 8`.

J1 (W50, held later item omitted; counted as fail only if J). Who moved first says no source gives entry-order data, "so the order in which groups of buyers entered in 2017 is not established". The crypto-cycles paragraph says buying after rises "was seen in account data from one platform".
- Evidence in the repo: `library/frontier-2020s/cornelli-2023-crypto-shocks-retail-losses.md` (verified): app data for over 200 exchange apps in 95 countries, August 2015 to December 2022; rises in user numbers lagged rises in the bitcoin price by about two months on average (p. 3). `cases/markets/crypto-cycle-2021.md` uses it for this same mechanism.
- Evidence on the page: https://www.bis.org/publications/bulletin-69-crypto-shocks-and-retail-losses.pdf , p. 2: during the rapid price increase of late 2017 around 100 million new users joined (cited there to Auer and colleagues 2022). The note does not record that line.
- Why J: the absence line is scoped to "the sources read" and is true as written; the bulletin gives price-then-users, not an order among buyer groups.
- Correction: add the slug to `sources`; in Who moved first add "Per the BIS bulletin, new app users followed price rises by about two months on average over 2015-2022 ([[cornelli-2023-crypto-shocks-retail-losses]], p. 3); price led and users followed"; in the crypto-cycles paragraph change "one platform" to name both data sets.

J2 (card agreement). The Minsky-Kindleberger paragraph lists "Easy money" and "Fraud in the boom" as checklist stages. The card's six steps are displacement, boom, euphoria, distress, panic, backstop; it has no fraud step. Correction: mark those two labels as Aliber's chapter vocabulary ([[aliber-2023-manias-panics-crashes]], record), not the card's.

Not counted: the crypto-cycles paragraph cites Grobys and Sapkota 2019 but not Grobys and Shahzad 2025, which the Liu note also holds. The Tether absence line (line with "grep ... on 2026-12-13") is still true today: seven notes mention Tether, none from the issuer. The "no card covers false assurance" line is still true today.

### 4. `cases/markets/tulip-mania-1637.md` : minor; fail if J

Checked: 6 Timeline bullets, 4 who-moved-first claims, every number, 10 absence lines, 5 mechanism labels, the counter-account. Opened today: OpenAlex abstracts of Garber 1989, Garber 2000, McClure and Thomas, French (opening text), Sornette; the Goldgar publisher abstract (https://api.openalex.org/works/W4252842391); the Thompson abstract (https://ideas.repec.org/a/kap/pubcho/v130y2007i1p99-114.html); the full Jonker review (https://api.openalex.org/works/doi:10.1111/j.1468-0289.2008.00436_15.x); the Mackay contents and Tulipomania chapter in `library/open-texts/mackay-1841-extraordinary-popular-delusions.txt` (lines 143-148, 3619-3900).

All dated bullets trace: 1634-1637; mid November 1636; twenty-six times in January 1637 and one-twentieth a week later, both second-hand from Garber 1989 p. 556 through French; first week of February 1637 and Haarlem; the options conversion; 1841 and the Beckmann citation. All five cards are `contested` and labelled so; the ledger labels are right. No library note for Jonker exists yet, so "not yet a library note" is still true. No buy or sell instruction.

Firm minor (W52, slip). Timeline closing paragraph: Mackay's chapter "dates none of these steps and cites no record". Counter-account: "with no dates and no records cited (searched: ... [[mackay-1841-delusions]], chapter 'The Tulipomania')".
- Evidence: open text, lines 3857-3862: the deputies agreed that contracts made "prior to the month of November 1636" be void and later ones settled at ten per cent. Lines 3875-3877: the Council deliberated three months. Lines 3684-3692: the florin prices are placed in 1635. Lines 3700-3704: the chapter cites an author "of that day" for one price list.
- Correction: "it gives no date for the meetings, the referral or the judges' refusal; its only date inside these steps is the November 1636 cut-off in the deputies' agreement, and it cites no record for them".

J1 (W54; counted as fail only if J). Line 36 of the file (Timeline, February bullet): "one-twentieth of its peak price a week", 8 tokens shared with the French opening text. It is a figure string. Correction: "a week after its peak it stood at a twentieth of that price".

J2 (who moved first narrower than what the case read). "On the way up, the abstracts read do not name the first buyers." The Jonker review, which the case read in full, gives an order: connoisseurs paid large sums for prized bulbs first, and some contracts later spread outside that circle. Correction: add that sentence, attributed to Jonker's review.

J3. Rival 1 says "The modern sources read do not report either" and lists 3 of the 7 modern abstracts. Nothing contradicts it. Correction: list all 7.

Not counted: the librarian request for a Jonker note is 13 days old and four paragraphs lean on that review.

## Not re-opened

- Kramer 2014 full text. PNAS returned 403 and PubMed Central showed a captcha; I did not go round either. Every `kramer ... para N` locator in the Facebook case (paras 4, 5, 6, 7, 8, 11, 12, 15), 11-18 January 2012, the 10% to 90% omission range, d = 0.02 and d = 0.001 are not re-opened. The case itself marks the d values "not re-opened". Second-hand support exists for 689,003, three million posts, 122 million words and the Data Use Policy sentence (Jouhki pp. 75, 78, 79; Verma para 2).
- Europe PMC full-text XML: HTTP 500 on every try today.
- Garber 1989, p. 556 (the Witte Croonen figures): not opened; the case says they are second-hand.
- Books not opened: Goldgar 2007, Garber 2000, Sornette 2003, Aliber 2023. The cases cite abstracts or records only.
- The two CFTC orders and the journal version of Benedetti and Kostovetsky: not opened; the case says so.
- Hattori and Ishida 2020 (doi 10.1016/j.najef.2020.101322): no abstract on OpenAlex or Crossref.

## Outside finds (W40)

- Kramer 2014 has a separate Correction, doi 10.1073/pnas.1412583111, 3 July 2014, affiliation line only (Crossref `updated-by`; PMC4115523). Neither the note nor the case mentions it. No effect on any claim.
- Augustin, Rubtsov and Shin 2023, Management Science 69(11), doi 10.1287/mnsc.2023.4900, abstract open on OpenAlex. After bitcoin futures began in December 2017, cross-exchange prices for bitcoin against the dollar moved more closely together and volatility fell; the authors read futures as a way round short-sale constraints. It supports the frictions half of the Fed letter and says nothing about the peak. The Hale note lists it as unopened.
- Hornuf, Kück and Schwienbacher 2021, Small Business Economics 58(4), doi 10.1007/s11187-021-00471-y, abstract open on OpenAlex. Fraud in token sales was very hard to predict from what was disclosed at issue, and fraudulent sales were larger than average. It bears on rival 1 of the bitcoin case and on its "no fraud rate" absence line. The Howell note lists it as unopened.
- BIS Bulletin 69, p. 2: around 100 million new users in late 2017. The Cornelli note does not record it.
- Select Committee final report, section 6.9: the held note has no QAnon line.
- Jouhki 2016, pp. 83-84: the reference list carries dates the Jouhki note and the case both lack.
