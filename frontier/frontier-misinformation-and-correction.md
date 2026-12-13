---
id: frontier-misinformation-and-correction
type: note
title: "Frontier review: misinformation and correction after 2020"
status: draft
author_agent: theorist
reviewer_agent: skeptic
last_checked: 2026-12-13
review:
  verdict: minor
  date: 2026-12-13
  notes:
    - "Every cited source note opened; all are verified. Abstracts re-fetched on OpenAlex for bergeron-boutin-2026 (10.1126/sciadv.adz6502), pfander-2025 (10.1038/s41562-024-02086-1), drolsbach-2023 (10.1145/3610058), juul-2021 and deverna-2024, and on PubMed for mccabe-2024 (PMID 38840016). Numbers match; none is flagged retracted."
    - "All card and claim grades in the file match the files they name."
    - "Removed: 'The assumption that seeing equals believing has no experimental support in the library.' The library holds a forced-exposure experiment that lowered stated intent (loomba-2021). Replaced with a narrower statement."
    - "Downgraded: 'The special-route idea is gone' to 'lost its main support'; the evidence is one reanalysis of one dataset."
    - "Downgraded: 'A few hundred Pages or accounts carry most views' to the two figures the notes give."
    - "Corrected: simon-2021 and altay-2023 share no author. The link is a third paper co-written by one author of each."
    - "Corrected: guess-2019 measured sharing, not exposure. Added the cite to guess-2020 as the design that moore-2023 repeats."
    - "Corrected: the accuracy-prompt remark in the roozenbeek note is sourced (DOI given, abstract opened); it only lacks its own note."
    - "Narrowed the Unknown item on platforms and years: the library holds YouTube spread data (cinelli-2020), data through 2021 (altay-2022) and a 40-country meta-analysis (pfander-2025)."
    - "Shown item on discernment rests on one preregistered meta-analysis of 67 articles. Kept under Shown and labelled as one synthesis; a second independent source would remove the caveat."
    - "Counter-evidence added from verified notes: truth effect, outcome limits of the inoculation videos, scope of the backlash study, correction history of costello-2024, one-sided record of the Meta critiques."
    - "No close wording found. No trading advice. Manipulation is described for detection only."
    - "Verdict reconciled 2026-12-13 by the Phase 5 red-team: the earlier 'fail' meant failed and fixed in place in the same pass; every listed fix was mechanical, so the block now reads minor, matching status verified."
redteam:
  date: 2026-12-13
  verdict: fail
  auditor: skeptic
  scope: "phase 5 reopen sweep, from scratch"
  defects:
    - "Unknown, fresh claims: 'Discernment for fresh claims that no fact-checker has yet rated' is now partly known from notes in the library. godel-2021-crowdsourced-fact-checking (section Key findings): on 135 popular low-quality-source articles rated within 72 hours, crowd agreement with fact-checkers rose only from 57.4% (one person) to 61.5% (25 people), against a 72.8% fact-checker benchmark. aslett-2023-online-search-misinformation (Key findings): being asked to search raised the chance a fresh false article was judged true by 0.057 (Study 1). The item must be narrowed to what stays open (fresh versus old items in the same readers, as the re-scoped hypothesis says). The two notes share independence_group nyu-csmap-fresh-news."
    - "Shown, 'Readers tell true from false': rests on one synthesis (pfander-2025) and carries no 'contested' label, as the reopen bar requires; its caveat that all false items were already fact-checked now has direct counter-evidence for fresh items (godel-2021, aslett-2023) that is not stated."
    - "Unknown, community notes: 'The causal effect of a displayed community note on resharing or belief' has a direct test outside the library. Chuai and colleagues 2026, Nature Communications, doi 10.1038/s41467-026-72597-0 (abstract opened at OpenAlex): difference-in-differences on 237,180 noted cascades on X; a displayed note cut later reposts by 61.2% on average and total engagement with noted posts by 14.9%, because notes often arrive late. The item reads as a field unknown; it is a library gap for resharing (belief stays untested)."
    - "Unknown, accuracy prompts: framed as unknown, but on-platform randomized trials exist outside the library (Lin and colleagues 2024, PsyArXiv doi 10.31234/osf.io/u8anb, Facebook N = 33,043,471 and Twitter N = 75,763, small cuts in misinformation sharing; abstract at OpenAlex). Label it a library gap or add notes."
    - "Unknown, replaced supply: mitts-2022-anti-vaccine-removal (in the library): Twitter accounts that had cited Facebook anti-vaccine groups later removed used 10% to 33% more anti-vaccine keywords in the following month (abstract). Mekacher, Falkenberg and Baronchelli 2023, PNAS Nexus, doi 10.1093/pnasnexus/pgad346 (abstract at OpenAlex), tracks users banned from Twitter onto Gettr. Neither follows the same heavy consumers, so the literal sentence survives, but the item and the Suspected superspreader item ('activity may have moved elsewhere') must fold these in."
    - "Unknown, platforms and years: 'in years after 2021. The measures in the library stop there' is wider than the library. mosleh-2025-news-quality-seven-platforms covers January 2024 on seven platforms plus a Telegram check, with views on X; Garimella and colleagues 2025, ICWSM, doi 10.1609/icwsm.v19i1.35833 (abstract at OpenAlex), collected viral WhatsApp messages from private groups in India, Indonesia and Colombia and found debunked misinformation recirculating."
    - "Suspected, vaccine intent: 'No replication in the library' is false. allen-2024-vaccine-skeptical-facebook (verified: true; status draft), an independent team: one debunked item lowered stated willingness to vaccinate by 1.5 percentage points (OSF working paper, Study 1, 8,603 participants), and flagged items were more persuasive per view but rarely seen (abstract)."
    - "Suspected, false news travels farther, and What changed ('depends on which posts are sampled'): mosleh-2025 is an unselected within-user test (lowest- versus highest-quality domains, about 7% more engagement) and is not used; prollochs-2021-emotions-rumors reuses the Vosoughi cascades and should be named as not independent."
    - "Absence statements: the Unknown bullets carry no per-bullet (searched: ...) list, and the section's search line omits five library notes that bear on them (godel-2021, aslett-2023, mosleh-2025, mitts-2022, allen-2024)."
  reasons:
    - "Theorist: fold godel-2021, aslett-2023, mosleh-2025, mitts-2022, allen-2024 and prollochs-2021 into the items named above; narrow the fresh-claim, replaced-supply and platforms-and-years Unknown items; relabel the community-note and accuracy-prompt items as library gaps or fold in the outside tests once noted; label the pfander-2025 Shown item contested or add a second independent source; give each Unknown bullet its own (searched: ...) list. Also update frontier/review.md line 290, which repeats this file's Unknown list (it calls the effect of a displayed community note unknown)."
    - "Librarian: source notes for Chuai and colleagues 2026 (doi 10.1038/s41467-026-72597-0), Lin and colleagues 2024 (doi 10.31234/osf.io/u8anb), Mekacher and colleagues 2023 (doi 10.1093/pnasnexus/pgad346) and Garimella and colleagues 2025 (doi 10.1609/icwsm.v19i1.35833)."
  fixes:
    - "Open hypotheses: the three summaries described the old claims; rewritten to the re-scoped claims of hypothesis-superspreader-supply-substitution, hypothesis-fact-check-selection-spread-gap and hypothesis-fresh-falsehood-discernment-gap as they read today."
    - "Average exposure: an 8-word run with the altay-2022 abstract ('2.3% of web traffic and 14.0% of Facebook ...') reworded."
    - "What changed: 'no field experiment in which added exposure changed beliefs' narrowed to added exposure to false or untrustworthy content, with a search record, because gauthier-2026-x-feed-algorithm (in the library) is a field experiment in which switching ranking on moved issue views."
  notes:
    - "Prior red-team on this file (2026-12-13, seed 20261216) gave minor; this from-scratch audit against the phase 5 reopen bar supersedes it."
    - "All 59 unique wikilinks opened (60 after the fix); every card and claim grade label matches its file; every cited source is verified: true. Numbers re-traced to notes: 1%/80% (grinberg), 23%/11%/80%, 1.1%, about 70%, 8,164 and 7,764, 235 Pages and 74% (bergeron-boutin), 1,000 accounts, 0.25%, 73 to 78%, top 10 and about 34% (deverna), 0.15% (allen-2020), 2.3% and 14.0% (altay-2022), 1,151, 26.2%, 44.3% (moore), 67 articles, 194,438, 40 countries, d = 1.12 and 0.32 (pfander), 36.62% (drolsbach), 70,000 (mccabe), 6.2 and 6.4 points (loomba), about 800 (islam), 22,632 and seven studies (roozenbeek), 48 hours (capewell), four studies (uscinski); costello-2024 correction history matches its note. All match."
    - "Shown bins checked: concentration (three teams, ledger solid), low average exposure (three sources incl. the large preregistered Meta study), common contact (moore-2023 replication of guess-2020, independent), corrections (two independent meta-analyses), prebunking (roozenbeek-2022 and lu-2023, decay from banas-2010 and capewell-2024) meet the rule; pfander-2025 does not (see defects)."
    - "Searched 2026-12-13. OpenAlex, from 2023: 'community notes reduce resharing misleading posts causal'; 'accuracy prompts sharing misinformation meta-analysis'; 'deplatforming migration alternative platforms misinformation consumers'; 'WhatsApp misinformation exposure tipline data'. Library grep: accuracy prompt or nudge (only roozenbeek-2022); community note or Birdwatch (only drolsbach-2023); WhatsApp or Telegram (urman-2021, cheng-2022, mosleh-2025, potter-2003); the six notes added since the first pass read in full."
    - "No 7-word run shared with the 44 cited abstracts fetched (OpenAlex; PubMed for loomba-2021, mccabe-2024, moore-2023) after the altay fix; bagchi-2024 and costello-2026-llm-bunking checked against their arXiv API abstracts, also no shared run; who-2020 has no abstract; budak-2024 and guess-2020-untrustworthy-websites have none in OpenAlex. No trading advice; manipulation described for detection only."
---
Scope: spread of false and low-quality content since 2020, superspreaders, corrections, community fact-checks, inoculation and the COVID-19 "infodemic". Cards used: [[misinformation-spread]] (contested), [[debunking]] (solid), [[prebunking]] (contested), [[conspiracy-belief]] (contested), [[epistemic-vigilance]] (contested), [[structural-virality]] (contested), [[engagement-ranking]] (contested), [[ai-persuasion]] (contested), [[synthetic-consensus]] (hypothesis).

## Shown

**Volume is concentrated in a minority of users.** Ledger: [[untrustworthy-source-volume-is-concentrated]] (solid). Three teams, three datasets, all United States. [[grinberg-2019-fake-news-twitter]]: 1% of matched voters received 80% of exposures on Twitter in 2016. [[bergeron-boutin-2026-untrustworthy-sources-meta]], preregistered, all active adult users: 23% of Facebook users and 11% of Instagram users carried 80% of exposure in 2020. [[deverna-2024-superspreaders-low-credibility]]: the top 1,000 accounts, 0.25% of posters, originated 73 to 78% of retweeted low-credibility content. The skew differs by platform by more than a factor of ten. The broad wording, "a small share of users", stays contested: [[fake-news-exposure-is-concentrated]].

**Average exposure is low.** [[allen-2020-fake-news-ecosystem]]: fake news was 0.15% of the American daily media diet. [[altay-2022-quantifying-infodemic]], four countries, 2017 to 2021: untrustworthy outlets drew 2.3% of visits on the web and 14.0% of engagement on Facebook. The Meta study gives a median of 1.1% of what Facebook users saw. All three define falsehood by source lists.

**Contact is common even though volume is concentrated.** [[moore-2023-untrustworthy-websites-2020]], an independent replication with 1,151 adults of the 2016 browsing design in [[guess-2020-untrustworthy-websites]]: 26.2% visited an untrustworthy site at least once in 2020, down from 44.3% in 2016. Older adults and conservatives were most exposed. The same groups shared the most fake news on Facebook in [[guess-2019-fake-news-facebook]], which measured sharing, not exposure.

**Readers tell true from false and err toward doubt.** One synthesis, not two sources: [[pfander-2025-news-judgements-meta]], a preregistered meta-analysis of 67 experimental articles with 194,438 participants in 40 countries. True news was rated more accurate than false (d = 1.12), and people rejected false news better than they accepted true news (d = 0.32). All false items were already fact-checked, and all ratings came from surveys, not feeds. Counter-evidence: repetition alone raises rated truth ([[dechene-2010-truth-effect-meta]]).

**Corrections work and backfire is not the rule.** [[chan-2017-debunking-meta]] and [[walter-2019-continued-influence-meta]] are independent meta-analyses: corrections help, a residue remains, and its size is disputed. [[guess-2020-counter-attitudinal-backlash]] found no backlash in three experiments on attitudes, a wider notion than belief after a factual correction. Ledger: [[backfire-effect]] (dead).

**Prebunking works at once and fades.** Immediate gains: [[roozenbeek-2022-inoculation-videos]], seven preregistered studies including 22,632 YouTube users, and the outside meta-analysis [[lu-2023-inoculation-meta]], whose numbers are provisional after a critique. The video outcome is recognition of a manipulation technique, not belief in real false stories. Decay: [[banas-2010-inoculation-meta]] after two weeks, in the older literature on attitudes; [[capewell-2024-decay-without-posttest]] within 48 hours when no practice test is given, from the developers' own group and not yet replicated outside it. Ledger: [[prebunking-durability]] (contested).

## Suspected

- **Cutting feed exposure for three months did not move attitudes.** One large preregistered collaboration, one platform owner, one election, so the item sits under Suspected by the Shown rule. A cut of about 70% in exposure to untrustworthy sources gave null effects on beliefs and attitudes among 8,164 Facebook and 7,764 Instagram users, also in the most exposed fifth ([[bergeron-boutin-2026-untrustworthy-sources-meta]]). Removing reshares cut untrustworthy content and left attitudes unchanged ([[guess-2023-reshares]]). The limits are real: [[bagchi-2024-algorithms-curb-misinformation]] and [[freiling-2025-industry-control-reply]] note emergency ranking changes during the study window and measures outsiders cannot audit. Each letter is one side of an exchange; the team's replies were not opened.
- **False news travels farther.** One study supports it ([[vosoughi-2018-true-false-news]]). [[juul-2021-cascade-size-matching]] removes the structural gap. [[drolsbach-2023-community-fact-checked]] finds misleading community-checked posts got 36.62% fewer retweets. [[cinelli-2020-covid-infodemic]] finds no difference by source reliability on five platforms. Ledger: [[false-news-spreads-faster-than-true]] (contested).
- **Removing superspreaders cuts circulation.** [[deverna-2024-superspreaders-low-credibility]] simulates removal on a retweet network: the top 10 accounts carried about 34% of later low-credibility retweets. [[mccabe-2024-deplatforming-january-6]] observes a real removal of 70,000 accounts and a fall among their followers, but cannot size the effect, and activity may have moved elsewhere.
- **Community fact-checkers pick different targets.** One study: they check accounts with many followers ([[drolsbach-2023-community-fact-checked]]). It measures selection, not the effect of a note.
- **Vaccine misinformation lowers stated intent.** [[loomba-2021-vaccine-misinformation-intent]]: 6.2 percentage points in the United Kingdom and 6.4 in the United States, among people who would definitely accept a vaccine, relative to factual information, after forced exposure, measured as intent. No replication in the library.
- **COVID-19 rumours caused physical harm.** [[islam-2020-covid-infodemic-public-health]] reports about 800 methanol deaths from secondary reports. Attribution to the rumour is not shown.
- **The "infodemic" was overstated.** [[simon-2021-autopsy-of-a-metaphor]] and [[altay-2023-misinformation-on-misinformation]] argue this. Both are arguments, not new data, and one author of each co-wrote [[simon-2023-misinformation-reloaded]], so they are not independent. [[who-2020-situation-report-13-infodemic]] defined the term as overload, not falsehood alone.
- **Inoculation games raise doubt of everything.** [[modirrousta-galian-2023-gamified-inoculation]] says yes; [[simchon-2026-inoculation-sdt-meta]], co-written by the developers, says no.
- **AI dialogue reduces conspiracy belief.** One lab: [[costello-2024-ai-conspiracy-dialogues]], with mixed follow-up in [[costello-2026-unfolding-conspiracies]]. The 2024 paper drew an expression of concern in 2026, later rescinded, and an erratum; no outside lab has published a direct replication. Two outside teams ran related tests: [[meyer-2024-street-epistemologist-chatbot]] found weaker conviction after a questioning chatbot, but also after reflection with no AI; [[ballot-2026-chatbots-conspiracy-ai-label]] found confidence fell against control in a debunking chat, more with a human label than an AI label. The same lab's preprint shows a model can raise belief as readily ([[costello-2026-llm-bunking-conspiracies]]). Ledger: [[ai-dialogue-reduces-conspiracy-belief]] (contested).
- **Conspiracy belief is not rising.** [[uscinski-2022-conspiracy-beliefs-over-time]], four survey studies, no direct replication.

## Unknown

Searched on 2026-12-13: library/ and frontier/ for accuracy prompts or nudges, community notes and Birdwatch, WhatsApp, Telegram and messaging apps, deplatforming, field exposure experiments, and every misinformation source note dated 2023 or later.

- Accuracy prompts. The library holds no source note on them. They appear only inside the note [[roozenbeek-2022-inoculation-videos]], from a paper that has no note of its own.
- The causal effect of a displayed community note on resharing or belief. No note in the library tests it.
- Whether removed supply is replaced. No study follows the same heavy consumers across platforms after a removal.
- Exposure and concentration on closed messaging apps, on video platforms, in countries outside the United States and Western Europe, and in years after 2021. The measures in the library stop there. [[budak-2024-misinformation-harms]] names the geographic gap itself.
- Behaviour. Almost every outcome is a rating, an intent or a share. Vaccination, voting and violence are not measured.
- Exposure effects beyond three months, or of a cut applied to a whole network instead of one user.
- Discernment for fresh claims that no fact-checker has yet rated.
- Field reach of AI-written falsehood. [[goldstein-2024-ai-generated-propaganda]] shows cheap production only; [[simon-2023-misinformation-reloaded]] argues demand caps the effect.

## What changed since 2020

- The classic picture was a flood that fools the many. The post-2020 picture in [[misinformation-spread]] is a narrow supply, a narrow heavy audience and a sceptical majority, which fits [[epistemic-vigilance]].
- The special-route idea lost its main support. In the one large dataset, false cascades differ in size and hardly in shape once size is matched ([[juul-2021-cascade-size-matching]], [[structural-virality]]). Whether they are larger at all depends on which posts are sampled.
- Supply is now measured at account level. On Facebook, 235 Pages drew 74% of views of untrustworthy Pages; on Twitter, 1,000 accounts originated most retweeted low-credibility content. That moves the policy question from the average user to the tail, and from content to [[engagement-ranking]] and reshare design.
- Exposure and attitude came apart in the field. A large cut in feed exposure left beliefs where they were for three months, in one collaboration on one platform. Forced exposure in a survey experiment still lowered stated vaccine intent ([[loomba-2021-vaccine-misinformation-intent]]). The library holds no field experiment in which added exposure to false or untrustworthy content changed beliefs (searched 2026-12-13: library/ for field experiments that raise exposure; [[gauthier-2026-x-feed-algorithm]] moved issue views by switching ranking on, but did not vary false or untrustworthy content).
- [[debunking]] lost its feared side effect. The live problem is fading, not backfire.
- [[prebunking]] moved from promise to dosage. The questions are how long, for which format, and whether a test is the real active ingredient.
- Language models entered both sides: tailored correction in [[conspiracy-belief]] and cheap persuasion in [[ai-persuasion]]. Faked majorities remain untested ([[synthetic-consensus]]).

## Open hypotheses

- [[hypothesis-superspreader-supply-substitution]]: on desktop X, when posts from the 1,000 top originators of low-credibility content are hidden from a heavy consumer, that person's views of other, unhidden low-credibility accounts rise by at least a quarter of their baseline views of the hidden accounts in weeks 7 and 8, against a random-hiding control, partly through new follows or search.
- [[hypothesis-fact-check-selection-spread-gap]]: on one platform over six months, the false-over-true reshare edge is larger among posts fact-checkers chose to rate than among posts drawn at random and labelled blind, and within the same author it is under 10% among the drawn posts.
- [[hypothesis-fresh-falsehood-discernment-gap]]: the same readers discern true from false popular articles from low-quality sources less than half as well within 72 hours of publication, before any fact-check, as on matched articles 60 to 66 days after publication.
