---
id: beknazar-yuzbashev-2025-toxic-content-engagement
type: source-note
title: "Toxic Content and User Engagement on Social Media: Evidence from a Field Experiment"
authors: ["Beknazar-Yuzbashev, George", "Jiménez-Durán, Rafael", "McCrosky, Jesse", "Stalinski, Mateusz"]
year: 2025
venue: "SSRN working paper; also Warwick Economics Research Papers No. 1543 (January 2025); forthcoming in the American Economic Review"
doi_or_url: 10.2139/ssrn.5130929
verified: true
verified_via: https://api.openalex.org/works/doi:10.2139/ssrn.5130929
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: beknazar-stalinski-toxicity-extension
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: minor
  date: 2026-12-13
  checks:
    - "Record re-fetched at OpenAlex for doi 10.2139/ssrn.5130929 (W4313300628: same 4 authors, merges SSRN 4307346, Warwick and CESifo copies; is_retracted false; no abstract served). Crossref still has no record for this SSRN DOI."
    - "Full text re-opened (Warwick Economics Research Paper 1543, draft of 19 January 2025, first draft 29 December 2022). Checked at location: AEARCTR-0009628 and AEARCTR-0010138 (title-page note); 742 users mostly via Twitter ads, Detoxify, 0.3 threshold, two-week baseline, six weeks (Introduction); 73% (0.9 s.d.), 7% hidden; 1.3 minutes and 9.2%; 2.3 and 0.5 ad impressions, 27% and 6%; 1.8 minutes and 22% on 38 sites, mainly Reddit; own-post toxicity down 30% and 25%; attrition 10.6%; 4,120 Prolific participants; mobile substitution checked on Twitter only."
    - "Retraction and comment search: 99 citing works in OpenAlex screened by title; none is a comment, reply or replication. Working paper, not peer reviewed."
    - "Independence: overlap with stray-2026-prosocial-ranking-challenge confirmed at the arXiv record (Beknazar-Yuzbashev and Stalinski are authors there); the group with the 2026 paper is correct."
    - "Close wording: no 7-word run shared with the full text."
  fixes:
    - "Wrong label on a number: 0.054 s.d. is the authors' preferred index, which adds outcomes they did not preregister (section 3.1.5). The preregistered original index fell by 0.032 s.d., significant at 5% (Table 6). The note called 0.054 preregistered; corrected and the preregistered figure added."
librarian_twin_r7: {date: 2026-12-27, changed: "deps line lists the citing files; Key findings says that the note holds no YouTube result for users' own posts; the Warwick copy did not answer today"}
skeptic_twin_r7: {date: 2026-12-27, checked: "The new line is true of the note: it gives figures for users own posts on Facebook and Twitter and none on YouTube. The Warwick copy was not re-opened. Dependents list equals a fresh grep. wording_check offline: 0 prose hits", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "the paper is listed as forthcoming in the American Economic Review; the figures here stay tied to the working paper"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "AEA page for 10.1257/aer.20250068 opened: same title, listed under Forthcoming Articles of the American Economic Review; figures stay tied to the working paper; wording_check --offline --cross: 0 prose hits", verdict: pass}
---
## Thesis
Hiding toxic posts and comments from users for six weeks made them engage less with social media and post less toxic content themselves. Platforms that curb toxicity may give up some engagement.

## Method
Preregistered browser-extension field experiment (AEA registry AEARCTR-0009628 and AEARCTR-0010138, title-page note). 742 social media users, recruited mostly through Twitter ads, installed a desktop extension that logged activity on Facebook, Twitter and YouTube. After a two-week baseline, the extension silently hid, for the treatment group, any text item scoring above 0.3 on the Detoxify toxicity classifier, for six weeks. Control users saw everything. Analysis is a preregistered difference-in-differences. A separate survey experiment with 4,120 Prolific participants probed mechanisms and welfare (Introduction).

Sources opened on 2026-12-13. Record: OpenAlex (verified_via), which lists this SSRN DOI together with the earlier SSRN posting 10.2139/ssrn.4307346, a Warwick working paper and CESifo copies; is_retracted false; OpenAlex dates the work 2022, the year of the first draft. Crossref returned no record for this SSRN DOI, and the SSRN page returned 403, so the SSRN posting date was not read; the year 2025 is taken from the Warwick version. Abstract and full text: the Warwick working paper (draft of 19 January 2025, first draft 29 December 2022), https://wrap.warwick.ac.uk/id/eprint/186943/1/WRAP-twerp-1543-Stalinski-25.pdf. OpenAlex serves no abstract for the SSRN record.

## Key findings
From the abstract and the Introduction of the Warwick version.
- The treatment lowered the average toxicity of displayed text by 73% (0.9 s.d.) and hid 7% of the posts, comments and replies users saw in the browser (Introduction).
- The authors' preferred engagement index fell by 0.054 s.d. across the three platforms, most on Facebook. This index adds outcomes not in the preregistration, such as ads and post clicks; the narrower preregistered index fell by 0.032 s.d. (p < 0.05) (Introduction; section 3.1.5; section 3.2.6, Table 6). Facebook time fell 1.3 minutes a day, 9.2% of the mean (Introduction).
- Ad impressions fell by 2.3 a day on Facebook (27%) and 0.5 a day on Twitter (6%) (Introduction).
- Users spent 1.8 more minutes a day (22%) on 38 untreated related sites, mainly other social media such as Reddit (Introduction).
- The toxicity of users' own posts and comments fell by 30% on Facebook and 25% on Twitter, although none of their own content was hidden (Introduction). This note holds no YouTube result for that outcome; the Warwick copy could not be reached on 2026-12-27 to check section 3.2.7.
- Attrition after baseline was 10.6%, not different by arm (Introduction).
- The survey experiment suggests toxic posts spark curiosity, and that what raises engagement need not raise welfare (abstract).

## Replication and critique
Forthcoming in the American Economic Review (journal page for doi 10.1257/aer.20250068, https://www.aeaweb.org/articles?id=10.1257/aer.20250068, opened 2026-12-30). The accepted text was not opened, so every figure here is from the working paper of January 2025. No retraction. Among 99 citing works in OpenAlex, none has a title marking it as a comment, reply or replication (searched 2026-12-13).

Limits. Desktop browser only, while much use is on phones; the authors check mobile substitution only on Twitter. Recruits are heavy desktop users who chose to install an extension. Toxicity is defined by one classifier at one threshold. Outcomes are engagement and posting, not political attitudes; the paper reports no polarization outcome in the parts read.

Independence: Beknazar-Yuzbashev and Stalinski also lead [[beknazar-yuzbashev-2026-toxicity-mental-health]] with the same kind of extension, and both are authors on [[stray-2026-prosocial-ranking-challenge]]. Count the two Beknazar-Yuzbashev papers as one group (beknazar-stalinski-toxicity-extension); their overlap with the Challenge should be stated wherever they are counted beside it.

## What it changes in the map
It is causal evidence that toxic content raises engagement, measured by cutting exposure in real feeds. That supports the premise that engagement-optimized ranking has a reason to keep toxic posts. It also shows behavioural contagion of toxicity. It does not test effects on out-party feeling, so it bears on why ranking might favour hostile content, not on whether that content polarizes.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[digital-emotion-contagion]]`, `[[engagement-ranking]]`; claims: `[[emotional-contagion-through-feeds]]`, `[[outrage-is-socially-reinforced-online]]`; cases: `[[facebook-emotional-contagion-2014]]`; frontier: `[[frontier-feeds-and-polarization]]`, `[[frontier-misinformation-and-correction]]`, `[[hypothesis-hostile-content-dose]]`, `[[hypothesis-hostility-edge-from-ranking]]`, `[[hypothesis-network-level-feed-effects]]`, `[[hypothesis-superspreader-supply-substitution]]`, `[[review]]`; methods: `[[computational-social-science]]`; other notes: `[[beknazar-yuzbashev-2026-toxicity-mental-health]]`, `[[gruning-2026-nextdoor-filtering]]`, `[[stray-2026-prosocial-ranking-challenge]]`.
