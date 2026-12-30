---
id: haslam-2014-meta-milgram
type: source-note
title: "Meta-Milgram: An Empirical Synthesis of the Obedience Experiments"
authors: ["Haslam, Nick", "Loughnan, Steve", "Perry, Gina"]
year: 2014
venue: "PLoS ONE, 9(4), e93927"
doi_or_url: 10.1371/journal.pone.0093927
verified: true
verified_via: https://api.openalex.org/works/doi:10.1371/journal.pone.0093927
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: primary-study
independence_group: milgram-yale-data
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "re-fetched the OpenAlex record: 23 and 21 conditions, N = 740, 43.6%, 14 coded properties and eight factors all match the abstract"
    - "added that the abstract gives no direction or size for the eight factors"
    - "red-team 2026-12-13: evidence_type changed from meta-analysis to primary-study. The paper pools conditions from one laboratory's own series, not independent studies, so it must not count as the strong source a solid grade requires (same ruling as packer-2008-systematic-disobedience)"
    - "red-team 2026-12-13: the sentence on perry-2019 said belief varied by condition, which that note does not report; reworded to what it reports. Added that Gina Perry is an author of both papers"
redteam_fix_r2: {date: 2026-12-30, changed: "written from the open full text: direction and coefficient of each of the eight predictors, the unexpected and unstable legitimacy result, the count behind the pooled rate, and the authors' own limits; map section states the list with its directions"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "full text PMC3976349 re-opened by NCBI efetch: 323 of 740, Tables 4 and 5 (all eight coefficients and signs, R-squared 0.30, illegitimacy p = .004 and .420), the code definitions, the caveat on that result and the belief limit in the Discussion; all match", verdict: pass}
---
## Thesis
Milgram ran many small conditions, and the rate of going to the end differs sharply between them. Pooling the conditions shows which features of the situation move that rate. Obedience in this paradigm is conditional, not constant.

## Method
A quantitative synthesis of Milgram's own conditions. It is a pooled reanalysis of one laboratory's series, not a meta-analysis of independent studies. The series held 23 conditions. The authors kept the 21 in which obedience meant reaching the maximum voltage (N = 740). Each condition was coded on 14 properties of the learner, the teacher, the experimenter, their relations and the setting. Logistic regression tested which properties predicted continuing to 450 volts. The first author is Nick Haslam, not S. Alexander Haslam of the engaged followership group. Full text read on 2026-12-30 (PMC3976349, https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3976349&rettype=xml).

## Key findings
- Across the 21 conditions, 43.6% of participants (323 of 740) went to the maximum.
- Eight of the 14 coded properties predicted going to 450 volts (Table 5; Nagelkerke R-squared 0.30). A negative B means less obedience.
- Obedience was lower with a non-directive experimenter (B = -2.79), with inconsistent experimenters (-2.01), under group pressure to disobey (-2.49) and when the experimenter left during the session (-1.14).
- It was also lower when teacher and learner were friends or relatives (-2.03) and when they were physically closer (linear term -1.14). It was higher when the teacher only read the words and someone else gave the shock (2.22).
- Legitimacy ran against expectation. Obedience was higher where a peer held the authority role (illegitimacy B = 1.37, p = .004). The simple comparison shows no difference (0.38 against 0.44, p = .42, Table 4). The authors call the result surprising, suspect overlap among the predictors and say it may be unreliable.
- The prestige of the setting (Yale or a plain office in Bridgeport) did not predict obedience.

## Replication and critique
No retraction is listed. The synthesis reuses one laboratory's records, so it is not independent of [[milgram-1974-obedience]] as data. Conditions were not randomly assigned across the whole series, and each is small, so the coded factors are confounded with one another. [[perry-2019-credibility-incredulity]], which shares the author Gina Perry with this paper, reports that participants who fully believed the learner was in pain gave lower shocks in most variations. The pooled rate takes no account of belief, and the authors name this as a limit of their own analysis (Discussion). [[packer-2008-systematic-disobedience]] is an earlier pooled analysis of eight conditions with a compatible result.

## What it changes in the map
It replaces the 65% headline with a pooled rate below one half. It gives the obedience card its boundary conditions as a list of coded predictors with their directions. The legitimacy result is unstable: do not cite this paper for the idea that legitimacy raises obedience. It comes from outside the Haslam and Reicher team.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[engaged-followership]]`, `[[obedience-to-authority]]`; claims: `[[automatic-obedience]]`; other notes: `[[milgram-1963-behavioral-study]]`, `[[reicher-2012-working-toward-experimenter]]`.

Obedience to authority (Milgram). Engaged followership.
