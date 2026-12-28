---
id: maertens-2021-long-term-inoculation
type: source-note
title: "Long-term effectiveness of inoculation against misinformation: Three longitudinal experiments"
authors: ["Maertens, Rakoen", "Roozenbeek, Jon", "Basol, Melisa", "van der Linden, Sander"]
year: 2021
venue: "Journal of Experimental Psychology: Applied"
doi_or_url: 10.1037/xap0000315
verified: true
verified_via: https://api.openalex.org/works/doi:10.1037/xap0000315
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: cambridge-inoculation
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "record re-fetched (OpenAlex, Crossref, PubMed, CORE, Semantic Scholar, Open Library or the publisher PDF); metadata, numbers and wording compared with the opened abstract or page"
o3_p8: {date: 2026-12-27, added: [den-elzen-2026-bad-news-youth, maertens-2025-booster-shots], changed: "Replication: a larger outside trial of the same game added, with the statement that it measured on the day of play only and so does not test the long-term result; the same group's later booster study linked for its faster decay of games; an absence line on outside retests of the decay result added with its search"}
skeptic_o3_p8: {date: 2026-12-27, checked: "git diff HEAD, every changed sentence. den Elzen: Crossref record (volume 24, December 2026, 70 references, no relation) and the publisher PDF from the Utrecht repository read today: 2,010 people, sections 2.2 to 3.5 (registration statement, AUC in place of the registered difference score, d = 0.18, AUC 0.75 against 0.76, p = .071, d = 0.22, d = -0.12), the Simchon passage of the Discussion. Post items start from Basol 2020 and this paper, and Tetris is the control as here (sections 2.3.1 and 2.3.2); test straight after play, no follow-up. Maertens 2025 abstract at OpenAlex: text and video hold for one month, games appear to fade faster, memory boosters help. Grep of library for links to this slug, Bad News and Tetris: no outside retest of the Experiment 2 decay is held; Sun Table S9 follow-up rows compare phases. OpenAlex: not retracted. Impact bullets for this file: cured, none over-corrected. Stale no-note, 30,530-base and late-gain wording: none left in the body. wording_check --offline --cross: 0 hits; own 7-word scan against both full texts, the supplement and three abstracts: identifiers and the method's name only.", verdict: pass}
---
## Thesis
How long does the effect of the Bad News inoculation game last? The answer depends on whether people are tested again in between.

## Method
Three longitudinal experiments, two preregistered, with 151, 194 and 170 participants. Participants played Bad News or Tetris as a control, then rated the reliability of headlines that did or did not use a misinformation technique. Record and abstract were read via OpenAlex; volume 27, issue 1, pages 1 to 16 via Crossref.

## Key findings
- After playing, participants rated fake news as less reliable.
- Experiment 1, with repeated testing: the effect held for at least 3 months.
- Experiment 2, without repeated testing: the effect decayed over 2 months and was no longer significant.
- Experiment 3: item memorisation and the ratio of fake to real items did not explain the long-term result.

## Replication and critique
No retraction found. The stable result in Experiment 1 seems to be produced by the repeated tests, which act as boosters. That reading was later confirmed by the same group in [[capewell-2024-decay-without-posttest]]. The group's later work, [[maertens-2025-booster-shots]], reports from its abstract that game-based effects appear to fade faster than text or video ones and that memory boosters strengthen fading effects. Samples are small. [[modirrousta-galian-2023-gamified-inoculation]] re-analysed Bad News data and argues the game makes people rate everything as less reliable, not better at telling true from false. A larger outside test of the same game is now held, [[den-elzen-2026-bad-news-youth]]: a randomised trial, registered by the paper's own statement, with 2,010 Dutch-speaking people aged 16 to 25. Its post items build on this paper's and it uses the same Tetris control. It found a very small drop in reliability ratings of manipulative posts (d = 0.18, 95% CI 0.09 to 0.27) and no discernment gain (adjusted AUC 0.75 against 0.76, p = .071). It measured on the day of play only, so it does not test this paper's long-term result. No outside team's retest of the decay in Experiment 2 is held (grep of `library/` for this slug, Bad News and Tetris, 2026-12-27; the follow-up rows in [[sun-2025-prebunking-ipd-network-meta]] mix time with study and give no clean estimate of decay). The older literature also shows decay, see [[banas-2010-inoculation-meta]].

## What it changes in the map
Often cited for the three-month figure. The fair reading is the opposite: without reminders, the effect was gone within two months.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[inoculation-theory]]`, `[[prebunking]]`; claims: `[[prebunking-durability]]`; frontier: `[[frontier-misinformation-and-correction]]`, `[[review]]`; other notes: `[[banas-2010-inoculation-meta]]`, `[[den-elzen-2026-bad-news-youth]]`, `[[mcguire-1961-belief-defense-immunity]]`.

Prebunking and inoculation. Decay of interventions. Testing effects and boosters.
