---
id: goel-2012-diffusion-structure
type: source-note
title: "The structure of online diffusion networks"
authors: ["Goel, Sharad", "Watts, Duncan J.", "Goldstein, Daniel G."]
year: 2012
venue: "Proceedings of the ACM Conference on Electronic Commerce (EC 2012), 623-638"
doi_or_url: 10.1145/2229012.2229058
verified: true
verified_via: https://api.openalex.org/works?search=The%20structure%20of%20online%20diffusion%20networks&per-page=2
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: primary-study
independence_group: watts-diffusion-group
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched on OpenAlex and Crossref; metadata, numbers and wording compared with the opened abstract; no retraction or update notice"
    - "shared-author statement checked: Watts is on this paper, goel-2016 and bakshy-2011"
librarian_twin_r8: {date: 2026-12-27, changed: "author rule of 2026-12-27 (DECISIONS.md): independence_group set to the label of goel-2016 and bakshy-2011, which the text already counts with this paper as one line of evidence (Goel and Watts on goel-2016, Watts on bakshy-2011); body unchanged but for the deps line, which lists the citing files; author lists and author IDs opened today at OpenAlex"}
skeptic_twin_r8: {date: 2026-12-27, checked: "Author lists opened at OpenAlex: Goel and Watts on goel-2016, Watts on bakshy-2011; the group label now matches the text. structural-virality falls from 11 to 10 units and its text already counts the three as one line. Dependents list checked by script. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
Disease-style models predict long chains of person-to-person spread. Real online diffusion rarely looks like that. Almost all adoption happens one step from a seed.

## Method
Description of diffusion trees in seven online domains, including communication platforms, networked games and microblogging. Each domain has its own content and way of sharing. The authors classify the shape of every cascade and count how many adoptions each shape accounts for. Record and abstract opened on OpenAlex. The abstract gives no counts.

## Key findings
- The patterns are similar across all seven domains.
- The great majority of cascades are small. A handful of simple tree shapes describe them, and they end within one step of the first adopter.
- Other shapes account for a tiny share of all adoptions. Adoption through chains of referrals is extremely rare.
- Even in the largest cascades, most adoptions often sit within one step of a few dominant individuals.

## Replication and critique
No retraction flag on OpenAlex. The same group later built a formal measure and a much larger Twitter dataset in [[goel-2016-structural-virality]], which confirmed that large broadcast-shaped events dominate and found that multi-step viral events exist but are rare. [[bakshy-2011-everyones-influencer]] shares an author with this paper and is not independent of it. All three count as one line of evidence. Limits: the data are observational, the trees are inferred from referral records, and exposure outside the platform is unseen, so some chains may be missed. Cheng and colleagues, in [[cheng-2014-cascades-predicted]], show that large reshare cascades do form on Facebook, so rarity is not absence.

## What it changes in the map
It is the founding evidence that popular online content is usually broadcast, not passed along in long chains. The word viral misdescribes most large events.

## Cards that depend on it
As of 2026-12-27 these files cite the note (grep of `map`, `ledger`, `cases`, `frontier`, `mind`, `synthesis`, `exams`, `methods`, `applications`): card [[structural-virality]]; claim [[influencers-start-cascades]]; case [[justine-sacco-2013]].
