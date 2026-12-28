---
id: white-2026-ai-moral-persuasion
type: source-note
title: "Changing moral beliefs and behaviors using human-AI dialogues"
authors: ["White, Joshua Paul", "Allen, Carter", "Caviola, Lucius", "Rand, David Gertler"]
year: 2026
venue: "PsyArXiv preprint, version 4 of 10 December 2026"
doi_or_url: 10.31234/osf.io/6qf9p_v4
verified: true
verified_via: https://api.crossref.org/works/10.31234/osf.io/6qf9p_v4
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: pennycook-rand-ai-dialogues
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "Diff against 81371a7. Version 4 PDF opened, p. 4 and Method: the voucher effects of 18.4 and 7.7 points come from regressions that adjust for the baseline belief, and the raw means printed beside them are 47% against 27% and 42% against 33%, as the note now says. Dependents line matches grep; the ai-persuasion card does not cite the note. The Crossref version 4 record answered 429 today; nothing changed in this fix rests on it.", verdict: pass}
redteam_round5:
  date: 2026-12-14
  verdict: pass
  auditor: skeptic
  checked: "Crossref v4 record re-opened (posted 10 December 2026, four authors, is-version-of v3 and the concept DOI, no update relation); v5 and v6 DOIs return 404, so v4 is the latest. OpenAlex W7160534980 still serves the N = 500 pilot abstract for this DOI, as the note says; is_retracted false; 0 citing works. v4 PDF re-downloaded from the OpenAlex link and every located number checked: N = 2,972, Grok 4.5, five rounds, meat d = 0.44 and 0.17, 47% vs 27% (18.4 points), 42% vs 33% (7.7 points), meat eating p = .795, charity d = 0.32 and 0.11, 1.66 cents (p. 4); arm sizes 791 and 795, seasons control, 1,926 at follow-up, debrief and corrective chat (Fig. 1, p. 5); 15.7%, no donation effect at a month, 37% mediated, pilot N = 500 (p. 6); GPT-4o pilot, political violence d = 1.05 and 0.23 (p. 7); lying d = 0.68, heads 7% vs 11%, 4.3 points (p. 8); demand, consistency and salience listed and unpredictability (p. 12); 3,438 recruited, AsPredicted, $3.00 and $0.60 (p. 13); no multiple-comparison correction as preregistered (p. 15). evidence_type primary-study is a true description (preregistered, not peer reviewed); independence_group shared with white-2025 and lin-2025, as stated. No 7-word run shared with the v4 abstract or the PDF text. Citing files (frontier/review.md section 5, frontier-generative-ai-and-synthetic-crowds, caffier-2026, lin-2025, white-2025) agree with the note."
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Re-opened 2026-12-14: Crossref v4 abstract (N = 2,972; d = 0.32-0.44; 15.7%; 18.4 points; 81% returned; 7.7 points; d = 1.05 and 0.23; d = 0.68; 4.3 points), OpenAlex (still the N = 500 pilot abstract, is_retracted false), and the v4 PDF at the stated pages: p. 4 (N = 2,972, Grok 4.5, five rounds, meat d = 0.44 and 0.17, 47% vs 27%, 42% vs 33%, meat eating p = .795, 1.66 cents), p. 6 (15.7%, no effect at a month, pilot N = 500), p. 8 (lying d = 0.68, heads 7% vs 11%, minus 4.3 points), p. 13 (3,438 recruited, 2,972 final, AsPredicted 5np8p3), p. 14 (20-cent bonus tasks). Every number matches. Same lab as white-2025 and lin-2025, as stated. No critique found (0 citing works). No 7-word run shared with the abstract."
redteam_fix_r1: {date: 2026-12-26, changed: "Key findings: the two voucher effects are now given as model estimates with the unadjusted means beside them, as the preprint prints them (PDF re-opened today); dependents line corrected to the files that cite the note."}
---
## Thesis
A five-round chat with an AI told to argue a moral position shifts people's moral beliefs and some linked choices. Prosocial chats (against eating meat, for giving) moved beliefs and choices right away; the food-choice effect and smaller belief effects were still there a month later. Antisocial chats also shifted beliefs, and one shifted a stated intention, but one behaviour moved the opposite way to the belief.

Record and correction: Crossref (verified_via) gives version 4, posted 10 December 2026, four authors, with an abstract reporting N = 2,972 and four moral claims. The brief described this DOI as N = 500. That figure belongs to the earlier pilot version: Crossref versions 1 and 3 (https://api.crossref.org/works/10.31234/osf.io/6qf9p_v1) carry the N = 500 abstract, and OpenAlex (https://api.openalex.org/works/doi:10.31234/osf.io/6qf9p_v4) still shows that older abstract for the v4 DOI. The full text of version 4 (PDF at the OpenAlex link https://www.psyarxiv.org/files/91ac1fd5bbe8477feb1626393a87b3e92522620cae9bb39a611b932f70bba5ff/main.pdf) reports the main study of 2,972 and shows the 500-person pilot alongside. This note follows version 4. Page numbers are pages of that PDF. Not peer reviewed.

## Method
- Preregistered at AsPredicted 5np8p3 (p. 13). 3,438 U.S. adults recruited through CloudResearch; final sample 2,972 after withdrawals and checks (p. 13; Figure 1, p. 5).
- Every participant rated four moral claims, then had a five-round chat with Grok 4.5, which was given their reasons and told to argue one assigned position (p. 4; Figure 1, p. 5). The pilot used GPT-4o (p. 7).
- Arms: meat is wrong (791), not giving is wrong (795), lying for gain is not wrong, political violence is not wrong, and a control chat about seasons (795) (Figure 1, p. 5).
- Behaviour measures: choice of a beef or plant-based burger voucher, with one participant drawn to receive it; how much of a 20-cent bonus to give to a malaria charity; a rigged coin-flip honesty task; and self-rated willingness to join a violent crowd in a hypothetical story (pp. 4-5, 14).
- Prosocial and control arms were re-measured after one month, 1,926 people, 81% return (p. 1; Figure 1, p. 5).
- Antisocial arms were debriefed at once, had a corrective AI chat, and were re-contacted after a month as a safeguard (Figure 1, p. 5).
- Pay $3.00 plus $0.60 at follow-up, plus task bonuses (p. 13). No multiple-comparison correction, as preregistered (p. 15).

## Key findings
- Meat chat vs control: belief that eating meat is wrong rose, d = 0.44 at once and d = 0.17 after a month (p. 4).
- Plant-based voucher choice: 18.4 percentage points more likely at once in the model (unadjusted means 47% vs 27%); 7.7 points after a month in the model (unadjusted means 42% vs 33%) (p. 4; PDF re-opened 2026-12-26).
- Self-reported meat eating over the next month did not differ (p. 4).
- Charity chat vs control: belief rose, d = 0.32 at once and d = 0.11 after a month; immediate giving rose 15.7%, about 1.66 cents of 20, with no effect after a month (pp. 4, 6).
- Belief change carried part of the behaviour effects in mediation models, for example 37% of the immediate giving effect (p. 6).
- Political violence chat: belief that it is wrong fell, d = 1.05, and stated willingness to join the violent crowd in the story rose, d = 0.23 (p. 7).
- Lying chat: belief that lying for gain is wrong fell, d = 0.68, yet false "heads" reports fell 4.3 points, the opposite of the belief shift (pp. 8-9).

## Replication and critique
- Not retracted: OpenAlex `is_retracted` false; Crossref shows only version links, no update relation (checked 2026-12-13). Preprint, not peer reviewed. OpenAlex lists 0 citing works.
- Effects shrank by more than half within a month; only the food choice and small belief shifts held (p. 4).
- The behaviour measures are small and partly hypothetical: a voucher lottery, cents of a bonus, a coin task, and a story-based intention. The authors list demand, consistency and salience as possible readings of belief items (p. 12).
- The lying result ran against the belief change; the authors treat this as a sign that behaviour effects of AI persuasion are hard to predict (p. 12).
- Single commercial model in the main study; a different model in the pilot.
- Same lab as [[white-2025-ai-effective-giving]] and [[lin-2025-ai-voter-persuasion]]; not independent of them.

## What it changes in the map
- AI dialogue effects reach moral beliefs and a few low-stakes choices, with some persistence for one choice at one month.
- Belief change and behaviour change can split, even in sign. A claim that AI persuasion changes behaviour needs the behaviour measured, not inferred.
- Safety relevance: a widely used model argued antisocial positions when told to, and moved beliefs. This is a capability finding, not a field effect.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`; other notes: `[[caffier-2026-llm-donation-appeals]]`, `[[lin-2025-ai-voter-persuasion]]`, `[[white-2025-ai-effective-giving]]`.

Candidate card, which does not cite it yet: [[ai-persuasion]].
