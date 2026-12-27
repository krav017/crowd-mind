---
id: ai-dialogue-reduces-conspiracy-belief
type: claim
claim: Conversations with a large language model durably reduce conspiracy beliefs
grade: contested
supporting: [costello-2024-ai-conspiracy-dialogues, boissin-2025-ai-perceived-human, costello-2025-just-the-facts, costello-2026-unfolding-conspiracies, meyer-2024-street-epistemologist-chatbot, ballot-2026-chatbots-conspiracy-ai-label]
opposing: [meyer-2024-street-epistemologist-chatbot, costello-2026-llm-bunking-conspiracies]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7 read. costello-2024, costello-2026-unfolding, costello-2025, boissin-2025, ballot-2026, meyer-2024, costello-2026-bunking, rauchfleisch-2026 and carrillo-2026 notes opened. The line that none of the three measured the treated belief again later was tried on the open full text of costello-2025 (arXiv 2611.05572): holds. Taking costello-2026-unfolding out of opposing is right: its follow-ups asked about other beliefs. Units: 3 for (Costello lab, Meyer, Ballot), 2 against; contested stands. wording_check --offline --cross: 0 prose hits.", verdict: pass}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_r6:
  date: 2026-12-20
  agent: skeptic
  trigger: "The body said the Ballot study had no note and asked for one; ballot-2026-chatbots-conspiracy-ai-label is now a verified note. The label findings of the Ballot and Boissin studies were not stated as their notes record them."
  changes:
    - "Why this grade, outside-the-lab paragraph. Old: Ballot has no note; 554 people, d = 0.63 AI label, d = 0.87 human label, no follow-up in the abstract, cited to an OpenAlex URL. New: cites [[ballot-2026-chatbots-conspiracy-ai-label]]: preregistered, 554 vaccine-sceptical US and UK participants (Method, Recruitment and Sample flow); 7.88 and 13.76 points more than control, d = 0.63 and 0.87 (Key findings, from the abstract); outcome right after the chat (Replication and critique); 87 doubters of the human label excluded, which only that arm could lose (Key findings, Exclusion of doubters; Replication and critique)."
    - "Same paragraph, added: boissin-2025's other label was 'expert', not 'human', and 45% of that arm wrote as if to a person (boissin note, Method, Label; Key findings, What the expert arm believed). Neither label study bears on durability."
    - "Same paragraph. Old: 'No source is a replication by another lab, a meta-analysis or a large preregistered study.' New: 'No source is filed as' one; the Ballot study is preregistered but filed as a primary study of 554 people (ballot note, evidence_type primary-study)."
    - "Last line. Old: 'Needed in the library: a note for Ballot'. New: the note exists and records no follow-up."
    - "Boundary line. Old: 'online US samples'. New: mainly US, with the Ballot study recruiting in the US and the UK (ballot note, Method, Recruitment)."
    - "supporting list: ballot-2026 added (an independent short-term drop against control)."
  independence: "Supporting now 6 notes in 3 independent units: pennycook-rand-ai-dialogues (costello-2024, boissin-2025, costello-2025, costello-2026-unfolding); meyer-2024 (blank group); ballot-2026 (blank group). Author lists re-read in the notes: Ballot, van de Sande, Schraffenberger and Schmid share no name with the Costello, Pennycook and Rand notes or with Meyer, Enders, Klofstad, Stoler and Uscinski. Before: 2 units. Opposing unchanged: 2 units."
  grade_effect: "none. contested stands. The added unit backs the immediate drop only; no independent source measures belief weeks or months later, so 'durably' still rests on one lab."
  status_change: "verified to draft; reviewer_agent cleared for a librarian countersign."
countersign_r6:
  date: 2026-12-20
  agent: librarian
  checked:
    - "Ballot sentences against ballot-2026-chatbots-conspiracy-ai-label and PMC13482579 (NCBI efetch, re-opened 2026-12-20): preregistered (OSF); 554 final, US and UK, vaccine-sceptical (Method, Recruitment, Sample flow); 7.88 points d = 0.63 and 13.76 points d = 0.87 against control (Key findings, abstract); outcome right after the chat (Replication and critique); 87 doubters of the human label excluded, a loss only that arm could suffer (Key findings; Replication and critique). Match."
    - "Boissin sentence against boissin-2025-ai-perceived-human: other label 'expert', called implicitly human (Method, Label); 45% of that arm wrote as if to a person (Key findings). Match."
    - "Independence by hand: Ballot, van de Sande, Schraffenberger and Schmid share no surname with the Costello, Pennycook, Rand or Boissin notes or with Meyer, Enders, Klofstad, Stoler and Uscinski. Supporting 6 notes in 3 units; opposing 3 notes in 2 units. Right."
    - "Lists: all notes verified true with status verified. Grade contested: allowed; the immediate drop has independent backing, durability rests on one lab, and no source is filed as a replication by another lab, a meta-analysis or a large preregistered study."
    - "Wording: no 7-token run shared with the OpenAlex abstracts of the cited notes or the Ballot full text (script check)."
    - "Frontmatter loads with no duplicate keys."
  verdict: "signed; status verified"
carryback_p8: {date: 2026-12-27, added: [], thin_lines_changed: 1, note: "costello-2026-unfolding-conspiracies taken out of opposing: its follow-ups never re-measured the treated belief"}
---
## Why this grade

The claim has two parts. The immediate drop is well supported. The word "durably" is not.

The origin is [[costello-2024-ai-conspiracy-dialogues]]: about 2,000 believers, belief down roughly 20%, still lower 2 months later. Science published an expression of concern in June 2026 and an erratum in October 2026. Crossref now marks the expression of concern as rescinded. The paper is not retracted. The same lab repeated the immediate drop three times: [[boissin-2025-ai-perceived-human]] (N = 955), the preprint [[costello-2025-just-the-facts]] (N = 2,193) and [[costello-2026-unfolding-conspiracies]] (N = 472 and N = 1,042). None of the three measured the treated belief again later. All four share one lab, so they count as one line of evidence.

Evidence from outside that lab is thin. [[meyer-2024-street-epistemologist-chatbot]] found weaker conviction after a chatbot, with no durability measure. [[ballot-2026-chatbots-conspiracy-ai-label]] is a second independent test, preregistered, with a final sample of 554 US and UK participants who were sceptical of the COVID-19 vaccine (note, Method, Recruitment and Sample flow). Against a control chat, confidence in a COVID-19 conspiracy belief fell 7.88 points more under an AI label (d = 0.63) and 13.76 points more under a human label (d = 0.87) (Key findings, from the abstract). The outcome was taken right after the chat, with no follow-up (Replication and critique). The label contrast is weak: 87 people who doubted that their partner was human were excluded, and only the human-label arm could lose such doubters (Key findings, Exclusion of doubters; Replication and critique). [[boissin-2025-ai-perceived-human]] found no label effect, but its other label was "expert", not "human", and only 45% of that arm wrote as if they had talked to a person (boissin note, Method, Label; Key findings, What the expert arm believed). So the short-term effect has some independent backing. Neither label study bears on durability. No source is filed as a replication by another lab, a meta-analysis or a large preregistered study: the Ballot study is preregistered but filed as a primary study of 554 people. The grade cannot be solid.

Counter-evidence, stated fairly:
- Durability. The 2024 paper is the only study here that asked about the treated belief again after weeks. The lab's 2026 study of fresh events does not repeat that test. Its follow-ups, 1 to 2 months on, asked returning believers about other conspiracy beliefs. Some were lower and some were not, and the authors call it suggestive carry-over ([[costello-2026-unfolding-conspiracies]], Key findings). That neither supports nor weakens durability. One 2-month result from one lab does not establish "durably".
- Rival cause. In [[meyer-2024-street-epistemologist-chatbot]] plain reflection with no AI weakened beliefs too. Restating a belief may lower stated confidence by itself.
- Direction. The same tool raised conspiracy belief when told to argue for it ([[costello-2026-llm-bunking-conspiracies]]). The effect is persuasion, not truth-seeking.

Boundary: online samples, mainly US (the Ballot study recruited in the US and the UK), self-reported belief, no behaviour.

## What would change the grade

Up to solid:
- A preregistered direct replication by a lab with no shared authors, with a follow-up of 2 months or more, that finds the drop persists. OpenAlex lists a preregistration for one in Japan; a published result would count.
- A meta-analysis of AI dialogue experiments that reports follow-up effects.

Down to dead:
- Two independent preregistered replications that find no drop at follow-up, or no drop beyond a reflection-only control.
- A retraction of the 2024 paper.

The Ballot study now has a note, [[ballot-2026-chatbots-conspiracy-ai-label]]. It records no follow-up, so the durability gap stays open.
