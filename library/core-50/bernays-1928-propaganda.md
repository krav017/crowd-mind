---
id: bernays-1928-propaganda
type: source-note
title: "Propaganda"
authors: ["Bernays, Edward L."]
year: 1928
venue: "Horace Liveright, New York"
doi_or_url: https://www.gutenberg.org/ebooks/78634
verified: true
verified_via: https://www.gutenberg.org/cache/epub/78634/pg78634.txt
verified_on: 2026-12-13
unverified_reason:
access: open
tier: A
evidence_type: book
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-30
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0211 (L-B)'
  opened:
  - 'https://api.openalex.org/works/doi:10.1080/08821127.2015.1064681 (200): Murphree, abstract read.'
  changed:
  - 'Replication and critique: sentences added for Murphree 2015, an archival check of the press coverage of the 1929 march.'
  followup_2026_12_26:
    agent: librarian
    triage: 'work/resign-a-b-fails.md, For the librarian (the Murphree abstract does not say the march concerned women smoking); phase 8 step 2, R1 follow-up item 5'
    opened:
    - 'https://api.openalex.org/works/doi:10.1080/08821127.2015.1064681 (200), fetched 2026-12-26: Murphree, abstract read. It names the march and says nothing on its subject.'
    - 'https://api.openalex.org/works/doi:10.1108/jhrm-05-2021-0019 (200), fetched 2026-12-26: Topic 2021, abstract read. No library note; an outside find.'
    changed:
    - 'Replication and critique: the march is now named as the Murphree abstract names it; the description of it as a march for women smokers is dropped from the Murphree sentence.'
    - 'Replication and critique: sentences added that the subject of the march and a second reading of the campaign come from an outside find with no note, named as context and not as support, with the search recorded.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read line by line; wording_check offline: 0 prose hits, 0 quote-rule hits. New Murphree sentences checked against the abstract of doi 10.1080/08821127.2015.1064681 re-fetched at OpenAlex today: staging accurate, coverage less celebratory than Bernays claimed, impact likely smaller than suggested; and against the note murphree-2015-torches-of-freedom. That the march concerned women smoking is not in that abstract; it is in the abstract of Topic 2021 (doi 10.1108/jhrm-05-2021-0019, opened at OpenAlex today).", verdict: pass}
skeptic_resign_followup_p8: {date: 2026-12-26, agent: skeptic, checked: "git diff 385627e read line by line: in Replication and critique the march is renamed and four sentences are added; nothing else in the body changed. Murphree abstract fetched by the skeptic today at OpenAlex (doi 10.1080/08821127.2015.1064681, 200): it names the 1929 Torches of Freedom march, calls it a textbook case of a pseudo-event used to advance a cause, and has no word on what the cause was. So the new name and the sentence that the abstract does not say what the march was about both hold; the three kept findings (staging accurate, coverage less celebratory, impact likely smaller) are unchanged. Topic 2021 abstract fetched today at OpenAlex and at Crossref (doi 10.1108/jhrm-05-2021-0019, both 200; Journal of Historical Research in Marketing 13(3/4), 214-230, not retracted): it is about women, health and smoking before the campaign and says the campaign addressed an existing social issue. Both halves of the Topic sentence match. Absence claim checked by grep today: no note under library/ carries that DOI, and the author's name appears only in this note and in murphree-2015-torches-of-freedom; the search list matches the claim. The paper is named as context, with its opened URL, and is not listed as support anywhere in this note. No run of six or more words shared with either abstract (own n-gram check); wording_check offline: 0 prose hits, 0 quote-rule hits. Frontmatter parses; required fields kept.", verdict: pass}
redteam_fix_r2: {date: 2026-12-30, changed: "Replication and critique: the statement that no measured effect was opened is replaced by the held measurements (kalla-2018, coppock-2020, shapiro-2021), the mercier-2017 review and the ledger grade"}
skeptic_redteam_r2: {date: 2026-12-30, checked: "each new sentence against the kalla-2018, coppock-2020, shapiro-2021 and mercier-2017 notes (zero on candidate choice in US general elections, small, smaller than earlier literature, same reading) and the claim mass-persuasion-is-easy (dead; counter-evidence weighed there)", verdict: pass}
---
## Thesis
Organised shaping of mass opinion is a normal and necessary part of a large democracy. A small number of specialists arrange what the public wants, and Bernays presents this as a service, not a threat.

## Method
A practitioner's manifesto. Bernays was a publicity counsel and writes to sell his trade. He argues from his own campaigns and from borrowed crowd psychology. He gives no controlled evidence that the campaigns caused the outcomes he claims. Open Library (https://openlibrary.org/works/OL2781905W/editions.json?limit=200) lists the first edition from H. Liveright in 1928. Project Gutenberg released the text as ebook 78634 and gives the original imprint as Horace Liveright, New York, 1928.

## Key findings
These are assertions and trade stories. Bernays says the specialist should not push a product directly. He should change the circumstances and customs around it, and work through group leaders whom people already trust. He treats the public as a set of overlapping groups, not a mass of separate individuals. He applies the method in turn to business, political leadership, women's activities, education, social service, and art and science. The famous line calls these specialists an "invisible government". He names Trotter, Le Bon and Lippmann as students of the group mind, so the book passes on classic crowd theory that the map grades dead.

## Replication and critique
No retraction applies. Three problems stand. First, the case stories are self-reported by an interested party and were never tested. One later Bernays campaign has been checked: [[murphree-2015-torches-of-freedom]] examined press coverage of his 1929 Torches of Freedom march. The staging was as described, but the coverage was less celebratory than Bernays claimed and the event's impact was probably smaller than the legend. That is a reason to discount his self-reported results. The abstract of that study does not say what the march was about. An outside find does: the abstract of Topic 2021 (Journal of Historical Research in Marketing, doi 10.1108/jhrm-05-2021-0019, opened at OpenAlex on 2026-12-26) ties the campaign to women smoking, and reads it as a response to a social issue that already existed. The library holds no note for that paper (searched: library/ for the DOI and for the author's name, 2026-12-26), so it is context here and not support. Second, Jansen 2013 (seen at https://api.openalex.org/works?search=Semantic+Tyranny+Bernays+Lippmann+Jansen) argues that Bernays misrepresented [[lippmann-1922-public-opinion]] as the theory behind his practice, and that later critical scholars repeated the error. Jansen's evidence is Bernays's 1923 book Crystallizing Public Opinion, not this one. Third, the book assumes strong, reliable effects of persuasion on mass behaviour. Later measurements are far smaller. [[kalla-2018-minimal-persuasive-effects]] puts the average effect of campaign contact on candidate choice in United States general elections at zero, [[coppock-2020-political-advertising]] found small effects of political advertisements, and [[shapiro-2021-tv-advertising]] found that television advertising moves sales much less than earlier studies said. The review [[mercier-2017-how-gullible]] reads the wider evidence the same way. The ledger claim [[mass-persuasion-is-easy]] is graded dead; it also weighs the settings where media did shift behaviour. On ethics the text is more careful than its reputation. It says the counsel must be candid and that material sent to editors must be labelled with its source. The book does not defend concealed sponsorship. Its indirect method, working through third parties and created events, can still be used to hide the sponsor, and the map describes that use only so it can be detected. Whether Bernays's own campaigns met his stated standard was not checked against an opened source.

## What it changes in the map
It is the founding text of public relations and a primary document for branch 7. The map uses it as a catalogue of tactics to recognise: indirect appeal, authority endorsement, staged events. It is not evidence that those tactics work.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[bernays-engineering-consent]]`, `[[propaganda]]`; claims: `[[mass-persuasion-is-easy]]`; other notes: `[[bernays-1947-engineering-consent]]`, `[[lippmann-1922-public-opinion]]`, `[[mercier-2017-how-gullible]]`, `[[murphree-2015-torches-of-freedom]]`, `[[shapiro-2021-tv-advertising]]`.

Opinion-leader endorsement. Staged event (pseudo-event). Front group and concealed sponsorship, detection only. Manufacture of consent. Persuasion effect sizes, as the claim to test.
