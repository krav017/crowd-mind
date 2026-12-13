---
id: prollochs-2021-emotions-rumors
type: source-note
title: "Emotions explain differences in the diffusion of true vs. false social media rumors"
authors: ["Pröllochs, Nicolas", "Bär, Dominik", "Feuerriegel, Stefan"]
year: 2021
venue: "Scientific Reports, 11, article 22721"
doi_or_url: 10.1038/s41598-021-01813-2
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41598-021-01813-2
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: twitter-factchecked-cascades-2006-2017
status: draft
author_agent: librarian
reviewer_agent:
last_checked: 2026-12-13
---
## Thesis
On Twitter, the emotional words in a fact-checked rumor help explain how far and how long it spreads, and the pattern differs for false and true rumors. False rumors with more positive wording, or with words tied to trust, anticipation or anger, spread further.

## Method
Record opened at Crossref (https://api.crossref.org/works/10.1038/s41598-021-01813-2): three authors, Scientific Reports volume 11, article 22721, 22 November 2021, no update or retraction notice (Crossref lists an open peer review link). OpenAlex (https://api.openalex.org/works/doi:10.1038/s41598-021-01813-2, W3209046546) agrees, is_retracted false. Abstract read on both. Full text read in PubMed Central, PMC8608927, through NCBI efetch (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8608927) on 2026-12-13.

Design. Observational regression on 126,301 English-language rumor cascades on Twitter from 2006 to 2017, with more than 4.5 million retweets, each matched to a fact-check (abstract). The data are the cascade set of [[vosoughi-2018-true-false-news]], used with Twitter's permission (Materials and methods, Data collection). Tweet text was scored for positive or negative sentiment and for eight basic emotions with a dictionary method. Outcomes were cascade size, lifetime and structural virality.

## Key findings
- Sentiment and emotion words are associated with differences between true and false cascades (abstract).
- Compared with true rumors, one standard deviation more positive sentiment in a false rumor goes with a 61.44% larger cascade, a 37.58% longer lifetime and a 4.81% rise in structural virality (Results, Analysis of sentiment; the first two also in the abstract).
- False rumors spread more when they carry words classed as trust, anticipation or anger (abstract).
- The authors report associations only and make no causal claim (Discussion, limitations paragraph).

## Replication and critique
OpenAlex is_retracted false. No direct replication or critique found (OpenAlex search of citing works, queries "replication" and "emotion", 2026-12-13). A 2022 conference paper on moral emotions and COVID-19 misinformation virality (doi 10.1145/3485447.3512266) cites it; not opened.

Limits. Same data as [[vosoughi-2018-true-false-news]], so it is not independent evidence about how false news spreads; it shares that dataset's dependence on which rumors fact-checkers chose to check, a bias the authors name in their limitations paragraph. Dictionary scoring misses sarcasm and context. The text is inconsistent on the number of fact-checking sites: five in the Introduction, six named in Materials and methods (Fact-checking). The positive-sentiment finding runs against the common claim that negative or outraged content always spreads best, which deserves a check against [[brady-2021-social-learning-outrage]] before any card states a direction.

## What it changes in the map
It adds content-level detail to the true versus false spread gap and shows that the emotional profile linked to spread is not the same for false and true rumors. Because it reuses one dataset, it should not raise the count of independent sources behind [[false-news-spreads-faster-than-true]].

## Cards that depend on it
None yet. Candidates: [[virality-drivers]], [[misinformation-spread]].
