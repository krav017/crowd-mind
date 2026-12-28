---
id: murphree-2015-torches-of-freedom
type: source-note
title: "Edward Bernays's 1929 'Torches of Freedom' March: Myths and Historical Significance"
authors: ["Murphree, Vanessa"]
year: 2015
venue: "American Journalism, 32(3), 258-281"
doi_or_url: 10.1080/08821127.2015.1064681
verified: true
verified_via: https://api.openalex.org/works/doi:10.1080/08821127.2015.1064681
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: critique
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-26
review:
  verdict: pass
  date: 2026-12-13
  checks:
    - "Re-fetched https://api.openalex.org/works/doi:10.1080/08821127.2015.1064681 on 2026-12-13: title, authors, year, venue, volume and pages match; not retracted. The four findings match the abstract; the one quote is two words."
    - "Evidence type critique is honest. The limit (coverage measured, not smoking) is stated."
  fixes:
    - "Topić 2021 line: abstract opened on Crossref; description corrected to what it says."
librarian_fix_p8:
  date: '2026-12-26'
  agent: librarian
  triage: 'work/resign-a-b-fails.md, For the librarian (the Murphree abstract does not say the march concerned women smoking; the Topic abstract does and adds a second reading); phase 8 step 2, R1 follow-up item 5'
  opened:
  - 'https://api.openalex.org/works/doi:10.1080/08821127.2015.1064681 (200): Murphree, abstract read. Staging accurate; press success a myth traced to Bernays; coverage significant but less celebratory; impact likely smaller. Nothing on the subject of the march.'
  - 'https://api.openalex.org/works/doi:10.1108/jhrm-05-2021-0019 (200): Topic 2021, volume 13, issue 3/4, pages 214-230, abstract read. No library note; an outside find.'
  changed:
  - 'Thesis: the clause that women smoked in public as a staged protest is dropped, because this paper''s abstract does not say it; the march is named as the abstract names it.'
  - 'Replication and critique, second bullet: the limit is now worded as coverage against behaviour, without naming smoking, for the same reason.'
  - 'Replication and critique, Topic bullet: marked as an outside find and not support, with the search recorded; now says that this abstract is where the tie to women smoking comes from, and records its reading of the campaign as a response to an existing social issue.'
skeptic_resign_followup_p8: {date: 2026-12-26, agent: skeptic, checked: "git diff 385627e read line by line: Thesis (one clause dropped, one sentence added), the limits bullet and the Topic bullet changed; all substance. Murphree abstract fetched by the skeptic today at OpenAlex (doi 10.1080/08821127.2015.1064681, 200; American Journalism 32(3), 258-281, not retracted): staging accurate, press success a myth traced to Bernays, coverage significant but less celebratory, impact likely smaller; the march is said to advance a cause and the cause is not named. So dropping the women-smoking clause from the Thesis is right, the sentence that the abstract does not say what the march was about holds, and the limits bullet (press coverage measured, not behaviour) claims no more than the abstract. Topic 2021 abstract fetched today at OpenAlex and at Crossref (doi 10.1108/jhrm-05-2021-0019, both 200): volume 13, issue 3/4, pages 214-230; 294 New York Times articles, 1870 to 1929, on women, health and smoking; harm of cigarettes not known in that coverage; women smokers faced oppression that grew stronger in the 1920s; the campaign addressed an existing social issue and did not engineer women into smoking. Each sentence of the bullet matches; 'growing hostility' is the note's gloss and the bullet says the abstract's own word is oppression. Absence claim checked by grep today: no note under library/ carries that DOI, and the author's name appears only here and in bernays-1928-propaganda; the search list matches the claim. The paper is named as an outside find with its DOI and is not used as support. The one quote in the note is two words. No run of six or more words shared with either abstract (own n-gram check); wording_check offline: 0 prose hits, 0 quote-rule hits. Frontmatter parses; required fields kept.", verdict: pass}
---
## Thesis
The 1929 Torches of Freedom march is the stock proof of Bernays's power over the press. The march was staged as described. The story of its sweeping press success is largely Bernays's own. The abstract read for this note does not say what the march was about; see the outside find under Replication and critique.

## Method
Archival history. The author examined how news media covered the event at the time and compared that coverage with later accounts by Bernays and by textbooks. Only the abstract was read; the article is paywalled. The number of outlets examined is not verified.

## Key findings
- The event was carefully staged. That part of the textbook account holds.
- The claim that the press fell for it in a significant way is called a "Bernays-driven myth".
- There was real coverage, but it was less celebratory than Bernays later said.
- The effect of the event was probably smaller and less persuasive than he and later writers suggested.

## Replication and critique
- No retraction; OpenAlex marks the record as not retracted.
- This is a single historian's reading of press archives. It measures press coverage, not behaviour. It cannot say what anyone did because of the march.
- An outside find, not support: Topic (2021, Journal of Historical Research in Marketing, 13(3/4), 214-230, DOI 10.1108/jhrm-05-2021-0019). The library holds no note for it (searched: library/ for the DOI and for the author's name, 2026-12-26). Its abstract was read on Crossref and again at OpenAlex on 2026-12-26; nothing else was read. The study covers 294 New York Times articles from 1870 to 1929 on women, smoking and health. It is this abstract, not Murphree's, that ties the campaign to women smoking. It finds that women who smoked met growing hostility in the 1920s, which it calls oppression, and that the harm of cigarettes was not yet known. It reads the campaign as a response to that existing issue and not as a trick to make women start smoking. That reading concerns what the event meant. It does not test the press effect measured here.
- The finding fits the general pattern in [[mercier-2017-how-gullible]]: famous cases of mass persuasion shrink when checked.

## What it changes in the map
It removes the flagship case from the list of proofs for [[bernays-1928-propaganda]] and [[bernays-1947-engineering-consent]]. The march shows that events can be staged for news. It does not show that staging moves mass behaviour.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[bernays-engineering-consent]]`; other notes: `[[bernays-1928-propaganda]]`, `[[bernays-1947-engineering-consent]]`.

Bernays engineering consent; limits of mass persuasion.
