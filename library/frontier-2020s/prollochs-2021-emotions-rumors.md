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
review:
  verdict: fail
  date: 2026-12-13
  reasons:
    - "Method misdescribed. The note said the tweet text of each rumor was scored. The paper scores the replies to each cascade's root tweet (Introduction; Materials and methods, Calculation of scores for sentiment and emotions: each reply to the root tweet is tokenised and matched to the NRC lexicon; Sentiment: the score measures polarity in replies). The Thesis and the map section read the result as a property of rumor wording, which the study did not measure."
    - "The reviewer has corrected the factual description in place (Thesis, Method, Limits, map section) so that readers of this draft are not misled. Because the correction changes what the note claims, it is substantive content written by the reviewer and cannot be verified by the same reviewer. The librarian must re-check the corrected Thesis, Method and 'What it changes in the map' against PMC8608927 and resubmit."
    - "Owner to reconsider: the Limits line comparing with brady-2021-social-learning-outrage should say that this study measures emotion in replies, while outrage studies usually score the post; the two are not direct tests of the same thing."
  checks:
    - "Record re-fetched at Crossref (3 authors, Scientific Reports 11, article 22721, 22 November 2021, CC BY, has-review relation, no update notice) and OpenAlex (W3209046546, is_retracted false)."
    - "Full text re-opened at PMC8608927. Numbers check out at location: 126,301 cascades, 2,448 rumors, over 4.5 million retweets, Twitter permission (Data collection); 61.44%, 37.58% and 4.81% for one s.d. more positive sentiment (Results, Analysis of sentiment); trust, anticipation, anger (abstract); associations only and fact-checker selection bias (Discussion, limitations paragraph); five organisations in the Introduction, six named in Materials and methods (Fact-checking). The data are the Vosoughi cascades (reference 17)."
    - "Retraction and comment search: 108 citing works in OpenAlex screened by title; no comment, reply or replication."
    - "Close wording: no 7-word run shared with the abstract or the full text."
    - "independence_group twitter-factchecked-cascades-2006-2017 is correct; the same value is now set on vosoughi-2018-true-false-news."
  fixes:
    - "Thesis, Method, Limits and map section corrected to say that replies, not rumor text, were scored, with locators; a limit added on reverse timing (replies accumulate during spread). Pending librarian re-check, see reasons."
librarian_update:
  - date: 2026-12-13
    by: librarian
    checks:
      - "Full text re-opened through NCBI efetch (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8608927). Reviewer's correction confirmed at location: Introduction (sentiment and emotions extracted from replies to rumor cascades); Calculation of scores for sentiment and emotions (every reply to a cascade's root tweet is cleaned, split into words and looked up in the NRC lexicon); Sentiment (score measures polarity in replies); Bipolar emotion pairs (fractions of words in the reply tweets)."
      - "Numbers re-read at location and kept: 126,301 cascades, 2,448 rumors, more than 4.5 million retweets, about 3 million users (Data collection); 61.44%, 37.58% and 4.81% relative to true rumors (Results, Analysis of sentiment; the abstract gives the first two without the 'compared to true rumors' frame); five organisations (Introduction) versus six named (Fact-checking); associations only (Discussion, limitations)."
      - "Reverse-timing limit added by the skeptic is supported: the Discussion cites an argument that the tweet comes before the cascade, which applies to a root tweet, not to replies."
    changes:
      - "Thesis: direction stated relative to true rumors; added that the paper's abstract and Discussion speak of language in the rumors while the Methods score replies."
      - "Key findings: the trust, anticipation and anger bullet now says reply words; added the opposite, smaller pattern for surprise, fear and disgust and the null for joy versus sadness (Results, Analysis of emotions); noted that emotions enter as four bipolar pairs."
      - "Replication and critique: Brady comparison rewritten. brady-2017-moral-contagion scores the wording of the shared post; brady-2021-social-learning-outrage scores outrage in users' own posts and studies learning, not spread. Neither measures reply tone, so this paper is not a test of the same thing. Comparison with vosoughi-2018-true-false-news added, which also scored replies."
      - "Resubmitted for skeptic re-sign. Status left at draft: the validator rejects status reviewed with an empty reviewer_agent, and the librarian does not fill the reviewer field. The skeptic sets status and reviewer_agent on re-sign."
---
## Thesis
On Twitter, the emotional words in the replies to a fact-checked rumor are associated with how far and how long the rumor spreads, and the pattern differs for false and true rumors. Compared with true rumors, false rumors whose replies use more positive words, or words tied to trust, anticipation or anger, spread further. The scores describe the replies, not the wording of the rumor itself. The paper's abstract and Discussion talk about the language "embedded" in rumors, but the Methods score replies, so the Methods govern how the result is read here.

## Method
Record opened at Crossref (https://api.crossref.org/works/10.1038/s41598-021-01813-2): three authors, Scientific Reports volume 11, article 22721, 22 November 2021, no update or retraction notice (Crossref lists an open peer review link). OpenAlex (https://api.openalex.org/works/doi:10.1038/s41598-021-01813-2, W3209046546) agrees, is_retracted false. Abstract read on both. Full text read in PubMed Central, PMC8608927, through NCBI efetch (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8608927) on 2026-12-13.

Design. Observational regression on 126,301 English-language rumor cascades on Twitter from 2006 to 2017, with more than 4.5 million retweets, each matched to a fact-check (abstract). The data are the cascade set of [[vosoughi-2018-true-false-news]], used with Twitter's permission (Materials and methods, Data collection). The replies to each cascade's root tweet, not the root tweet itself, were scored for positive or negative sentiment and for eight basic emotions with the NRC emotion lexicon, a dictionary method (Introduction; Materials and methods, Calculation of scores for sentiment and emotions, and Sentiment). The eight emotions entered the models as four opposed pairs, because the eight shares are linearly dependent (Results, Analysis of emotions; Materials and methods, Bipolar emotion pairs). Outcomes were cascade size, lifetime and structural virality.

## Key findings
- Sentiment and emotion words are associated with differences between true and false cascades (abstract).
- Compared with true rumors, one standard deviation more positive sentiment in the replies to a false rumor goes with a 61.44% larger cascade, a 37.58% longer lifetime and a 4.81% rise in structural virality (Results, Analysis of sentiment; the first two also in the abstract).
- Relative to true rumors, false rumors spread more when the replies contain more words classed as trust, anticipation or anger (abstract; Results, Analysis of emotions). Words tied to surprise, fear and disgust went with the opposite pattern, with smaller effects, and the joy versus sadness pair was not significant (Results, Analysis of emotions). The coefficients sit in Supplementary Table S2, which was not opened.
- The authors report associations only and make no causal claim (Discussion, limitations paragraph).

## Replication and critique
OpenAlex is_retracted false. No direct replication or critique found (OpenAlex search of citing works, queries "replication" and "emotion", 2026-12-13). A 2022 conference paper on moral emotions and COVID-19 misinformation virality (doi 10.1145/3485447.3512266) cites it; not opened.

Limits. Same data as [[vosoughi-2018-true-false-news]], so it is not independent evidence about how false news spreads; it shares that dataset's dependence on which rumors fact-checkers chose to check, a bias the authors name in their limitations paragraph. Dictionary scoring misses sarcasm and context. Because the scores come from replies, they measure how people reacted, and replies accumulate as the rumor spreads; the design cannot show that the emotional tone came before the spread or drove it. The text is inconsistent on the number of fact-checking sites: five in the Introduction, six named in Materials and methods (Fact-checking). The Discussion cites an argument that the tweet comes before the cascade, which would support a causal reading; that argument fits a root tweet, not replies written during the spread.

Comparison with outrage studies. This study measures the tone of the audience's replies. The outrage studies in the library measure something else. [[brady-2017-moral-contagion]] counts moral-emotional words in the shared message itself and relates them to retweets. [[brady-2021-social-learning-outrage]] scores outrage in users' own posts and asks whether likes and network norms train later outrage; it is about learning to express, not about how far a post spreads. So a positive tone in replies to false rumors does not contradict the finding that outraged wording in a post is shared more: the two measure different texts. Any card on which emotions drive spread should keep post wording and reply tone as separate variables. The closer comparison is [[vosoughi-2018-true-false-news]], which also coded emotions in replies on the same cascades; the two share both data and measure, so they are not independent checks of each other.

## What it changes in the map
It adds reply-level detail to the true versus false spread gap and shows that the emotional profile linked to spread is not the same for false and true rumors. It describes how audiences reacted, not how a message was worded, so it cannot guide message design on its own. Because it reuses one dataset, it should not raise the count of independent sources behind [[false-news-spreads-faster-than-true]].

## Cards that depend on it
None yet. Candidates: [[virality-drivers]], [[misinformation-spread]].
