---
id: kuran-1991-now-out-of-never
type: source-note
title: "Now out of Never: The Element of Surprise in the East European Revolution of 1989"
authors: ["Kuran, Timur"]
year: 1991
venue: "World Politics, 44(1), 7-48"
doi_or_url: 10.2307/2010422
verified: true
verified_via: https://api.openalex.org/works/doi:10.2307/2010422
verified_on: 2026-12-13
unverified_reason:
access: paywalled
tier: bench
evidence_type: theory
independence_group: kuran-preference-falsification
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "reworded a finding that tracked the abstract"
redteam_fix_r1: {date: 2026-12-26, changed: "independence_group set, shared with kuran-1995; Method and Key findings cut back to what the abstract states (re-opened today); venue carries volume and pages from the OpenAlex record; carry-back: one sentence for the held meta-analysis blair-2020; deps line lists citing files"}
redteam_refix_r1: {date: 2026-12-27, changed: "Replication and critique: opp-1993 added as contrary survey evidence on fear, with its recall limit; the blair-2020 sentence now says applying the pooled figure to regimes is an extrapolation; Method no longer reports a threshold element from unnamed accounts; map line dates the theory to the 1989 Public Choice article"}
skeptic_redteam_refix_r1: {date: 2026-12-27, checked: "Full diff against ebc3b01, note read whole. Opened today: the World Politics abstract, the Opp and Gern abstract (expected repression did not matter; survey in autumn 1990), and the 1989 Public Choice article on IDEAS and Crossref (April 1989, 61(1), 41-74). independence_group is the same value on kuran-1995.", verdict: pass}
o3_p8: {date: 2026-12-27, added: [tannenberg-2021-autocratic-bias], changed: "Replication and critique: the list of held direct measurements gains the cross-national African study on the supporting side, with its limits (observational, between people, no size in points, silent on cascades) and the contrary study its note records"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD read whole, note read whole. The added sentences compared with the held Tannenberg note and with pages opened today: its OpenAlex abstract and the HAL abstract of Calvo 2019. Design, count with its attribution, three answer families, direction and the four limits (observational, between people, no size in points, silent on cascades) match the note. Grep of library for held measurements of regime support: jiang-2016, tannenberg-2021, shen-2021, frye-2017, blair-2020 and opp-1993, all in the paragraph. Impact bullet cured. wording_check offline cross: 0 hits; own 6- and 7-word check: 0 runs.", verdict: pass}
---
## Thesis
The 1989 revolutions surprised leaders, participants and observers alike. Kuran explains the surprise by separating private preferences from public ones. When people hide their dislike of a regime, the regime looks invincible to everyone, including its opponents.

## Method
A theoretical article with a historical illustration. It builds a model in which each person has a private preference and a public preference. The abstract does not state a personal threshold for joining open opposition, and the full text was not opened. It then reads the East European events of 1989 through that model. It presents no new quantitative data. The evidence is retrospective and qualitative.

## Key findings
- Because East Europeans hid their dislike of the regimes, nobody, the East Europeans themselves included, could see that a revolt might win.
- Public opposition can grow explosively once enough people lose their fear of showing private views.
- Existing theories of revolution explain uprisings well afterwards but not why they were unforeseen.
- The theory predicts that political revolutions will keep taking the world by surprise.
- No numbers on the opened page.

## Replication and critique
OpenAlex lists no retraction. The argument is developed at book length in [[kuran-1995-private-truths]], by the same author, so the two are one source for grading and carry one independence group. The threshold logic comes from [[granovetter-1978-threshold]]. A rival account of the same events is [[lohmann-1994-informational-cascades]], where protests reveal information instead of unmasking fixed hidden preferences. The main weakness is testability: a theory that predicts unpredictability is hard to falsify, and hidden preferences are inferred after the fact. Direct measurement gives mixed results. [[jiang-2016-lying-or-believing]] finds falsification after a purge. [[tannenberg-2021-autocratic-bias]] finds, in surveys from 37 African countries (its abstract's count), that people who believed the government had ordered the survey gave more favourable answers on trust, approval and corruption perceptions where rule was more autocratic, and not where it was more democratic. That study is observational. It compares different people and never sets one person's private view beside the public one. It gives no size in percentage points, and it says nothing about cascades or surprise. That note also records a contrary study with no note of its own: an eight-country comparison on the same survey programme that found no systematic difference by sponsor belief (Calvo, Razafindrakoto and Roubaud 2019, DOI 10.1016/j.worlddev.2019.104609); it carries no weight here. [[shen-2021-self-censorship]] and [[frye-2017-putin-popularity]] find little hidden opposition in survey data. A survey of Leipzig residents taken in autumn 1990 cuts against the role this theory gives to fear: in [[opp-1993-dissident-groups-networks]], how much repression people expected made no difference to whether they had joined the 1989 protests. Those answers were given a year later, after the regime had fallen, so memory may colour them. [[blair-2020-sensitivity-bias]], a meta-analysis of list experiments, puts the typical gap between direct and veiled answers under 10 percentage points. Its abstract does not say how many of the pooled studies come from authoritarian states, so applying that figure to such regimes is an extrapolation.

## What it changes in the map
It applies to the revolutions of 1989 an account that Kuran had already set out in "Sparks and prairie fires" (Public Choice 61(1), 41-74, April 1989 by the Crossref record, DOI 10.1007/bf00116762; abstract opened on 2026-12-27 at https://ideas.repec.org/a/kap/pubcho/v61y1989i1p41-74.html; no note here). So the theory came before the events it is best known for explaining, and this article is its best-known application, not its first statement. It supplies mechanism and a vivid case, not a test.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[political-opportunity]]`, `[[preference-falsification]]`, `[[threshold-models]]`; claims: `[[preference-falsification-and-sudden-cascades]]`; cases: `[[leipzig-monday-demonstrations-1989]]`, `[[tahrir-square-2011]]`; other notes: `[[lohmann-1994-informational-cascades]]`, `[[opp-1993-dissident-groups-networks]]`.
