---
id: guess-2021-online-media-diets
type: source-note
title: "(Almost) Everything in Moderation: New Evidence on Americans' Online Media Diets"
authors: ["Guess, Andrew M."]
year: 2021
venue: "American Journal of Political Science, 65(4), 1007-1022"
doi_or_url: 10.1111/ajps.12589
verified: true
verified_via: https://api.openalex.org/works?search=%28Almost%29%20Everything%20in%20Moderation%3A%20New%20Evidence%20on%20Americans%27%20Online%20Media%20Diets&per-page=1
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: frontier
evidence_type: primary-study
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched; metadata, numbers and wording compared with the opened abstract"
librarian_wording_r6:
  date: 2026-12-19
  agent: librarian
  changed:
    - before: "- About a quarter of those diets were mainstream news sites and"
      after: "- Mainstream news sites and portals made up about a quarter of"
    - before: "- A small group of partisans drove a disproportionate amount of traffic"
      after: "- Traffic to ideologically slanted websites came disproportionately from a small group"
review_wording_r6:
  date: 2026-12-19
  agent: skeptic
  verdict: pass
  checked: "Rewording only; meaning, numbers and links unchanged against the diff."
  run_check: "OpenAlex abstract re-fetched by DOI; one shared run of 7 tokens remains in the overlap bullet: two years and a percentage with their connectives (number string). The sentence is built differently from the abstract's."
librarian_wording_r6b:
  date: 2026-12-19
  agent: librarian
  check: "Each pair rewords one sentence that shared a run of 7 or more tokens with the OpenAlex abstract. No number, name, scope or meaning was changed. Abstract re-fetched from OpenAlex on 2026-12-19 and the run check re-run."
  changed:
    - before: "overlapped by nearly 65% in 2015 and roughly 50% in 2016."
      after: "overlapped by nearly 65% in 2015. In 2016 the overlap was roughly 50%."
review_r6sign:
  date: 2026-12-20
  agent: skeptic
  verdict: minor
  opened:
    - "https://api.openalex.org/works?search=%28Almost%29%20Everything%20in%20Moderation%3A%20New%20Evidence%20on%20Americans%27%20Online%20Media%20Diets&per-page=1 (200)"
    - "https://api.openalex.org/works/doi:10.1111/ajps.12589 (200)"
    - "https://api.crossref.org/works/10.1111/ajps.12589 (200)"
  checked:
    - "Record: the verified_via OpenAlex search returns this work first (DOI 10.1111/ajps.12589); OpenAlex by DOI and Crossref match title, single author, AJPS 65(4), 1007-1022, online 19 February 2021; is_retracted false; closed access, so paywalled is right."
    - "Reworded overlap line (r6b): nearly 65% in 2015, roughly 50% in 2016, same as before-line and abstract. Two reworded r6 lines: same meaning."
    - "Held run from review_wording_r6 (7 tokens in the overlap bullet) is broken. 7-word run check of the body (quoted spans removed) against the OpenAlex and Crossref abstracts re-fetched today: no run of 7 or more; longest are two 6-token runs."
    - "evidence_type primary-study: right."
  fixes:
    - "Thesis said the small partisan group generates 'much of' the traffic to slanted sites; the abstract says a disproportionate amount. Changed to 'a disproportionate share of'."
---
## Thesis
Most Americans, left and right, read a fairly centrist mix of online news. Echo chambers exist for a small group of partisans, who generate a disproportionate share of the traffic to slanted sites.

## Method
Behavioural data on Americans' web browsing in 2015 and 2016, validated by the author. He computed a slant score for each person's media diet and used machine classification to pick out political news articles. Record and abstract opened on OpenAlex. Panel sizes are not in the abstract.

## Key findings
- Most people across the political spectrum had relatively moderate media diets.
- Mainstream news sites and portals made up about a quarter of those diets.
- Democrats' and Republicans' diet distributions overlapped by nearly 65% in 2015. In 2016 the overlap was roughly 50%.
- Traffic to ideologically slanted websites came disproportionately from a small group of partisans.

## Replication and critique
No retraction (OpenAlex). The fall in overlap from 2015 to 2016 shows the picture moves with the election cycle. The data are website visits; they miss what people see inside social feeds, where [[gonzalez-bailon-2023-ideological-segregation]] found more segregation. Independent browsing studies agree on the main result: [[flaxman-2016-filter-bubbles]] in the United States and the review in [[ross-arguedas-2022-echo-chambers-review]].

## What it changes in the map
It is the best behavioural source against the claim that most users are enclosed. It also explains why echo chambers look large: the few inside them are loud.

## Cards that depend on it
Echo chambers and selective exposure. Vocal minorities, see also [[bail-2021-social-media-prism]].
