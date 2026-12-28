---
id: groh-2024-political-deepfake-detection
type: source-note
title: "Human detection of political speech deepfakes across transcripts, audio, and video"
authors: ["Groh, Matthew", "Sankaranarayanan, Aruna", "Singh, Nikhil", "Kim, Dong Young", "Lippman, Andrew", "Picard, Rosalind"]
year: 2024
venue: "Nature Communications, 15, article 7629"
doi_or_url: 10.1038/s41467-024-51998-z
verified: true
verified_via: https://api.crossref.org/works/10.1038/s41467-024-51998-z
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group:
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-20
review:
  verdict: pass
  date: 2026-12-14
  notes:
    - "Re-opened 2026-12-14: Crossref (Nature Communications 15, 7629, 2 September 2024, six authors, no update relation), OpenAlex abstract (five preregistered experiments, N = 2,215, is_retracted false) and the publisher full text: 57%, 64%, 69%, 81%, 85% and 86% by format; 86%, 83% and 72% in Experiment 2; 2,215 recruited and 41,313 unrecruited; base-rate effects 7.2 and 5.8 points; 27.2 points on fakes in Experiment 3. Diel 2024 abstract re-opened at OpenAlex (56 papers, pooled detection not significantly above chance). Critique search: none. No 7-word run shared with the abstract."
redteam_r7:
  date: 2026-12-20
  verdict: pass
  auditor: skeptic
  opened:
    - "https://api.crossref.org/works/10.1038/s41467-024-51998-z (six authors; Nature Communications 15, 7629; 2 September 2024; no update-to or correction record)."
    - "https://api.openalex.org/works/doi:10.1038/s41467-024-51998-z (not retracted; citing works screened by title; no reply or critique found; later independent work points the same way)."
    - "PMC11368926 full text (NCBI efetch): 2,215 participants, 41,313 responses; group sizes 501, 302, 1,006, 206, 200; accuracy 57%, 64%, 69%, 81%, 85%, 86%; 86%, 83% and 72% in Experiment 2; 7.2 and 5.8; 27.2 for fabricated video with audio; AsPredicted preregistration; Prolific. All match the note."
  checked:
    - "evidence_type, access open and independence_group fit. 7-word shingle check against the full text: no shared run. The pointer at frontier/review.md:632 to the Diel 2024 text figure, 52.00% (37.42 to 65.88), matches that abstract, re-opened."
  fixes: []
---
## Thesis
People are better at telling a real political speech from a fake one when they can hear and see it than when they only read the words. Detection rests more on how a speech sounds and looks than on what it says. Fakes voiced by a strong text-to-speech system are harder to catch than the same fakes voiced by a human actor. Changing the share of fakes, without telling people, did not change overall accuracy.

Record: Crossref (verified_via) and OpenAlex (https://api.openalex.org/works/doi:10.1038/s41467-024-51998-z) agree on title, six authors, journal, volume 15, article 7629, published 2 September 2024. Abstract read in both. Full text read on the publisher page (https://www.nature.com/articles/s41467-024-51998-z, CC BY 4.0). The article has no page numbers; locations below are section names.

## Method
- Five preregistered randomized online experiments with 2,215 recruited participants from Prolific, preregistered at AsPredicted (Results, opening paragraphs; Abstract).
- One more arm, Experiment 1b, had 41,313 unrecruited visitors who found the site through search or news; it was not preregistered and is a robustness check only (Results, Experiment 1b).
- Stimuli: real and fabricated speeches by Joe Biden and Donald Trump (the Presidential Deepfakes Dataset), made with lip-sync deepfake tools; fake audio came either from a voice actor or a text-to-speech model (Results; Discussion).
- Formats crossed: transcript, silent video with or without subtitles, audio, video with audio (Results, Experiment 1a).
- Experiment 3 randomized the share of fakes at 20% or 80% without telling participants (Results, Experiment 3; Discussion).
- Experiment 5 did not ask about authenticity; it asked what came to mind and coded free text for suspicion (Results, Experiment 5).
- Group sizes read: Experiment 1a 501; Experiment 2 302; Experiment 3 1,006; Experiment 4 206; Experiment 5 200 (Results, section headers).

## Key findings
- Accuracy rose with richer formats in Experiment 1a: about 57% for transcripts, 64% for silent video, 69% for silent video with subtitles, 81% for audio, 85-86% for video with audio. Chance is 50% (Results, Experiment 1a).
- In Experiment 2, real videos were judged correctly 86% of the time, voice-actor fakes 83%, and text-to-speech fakes 72% (Results, Experiment 1a and 2 accuracy paragraph).
- Base rate: a high share of fakes raised accuracy on real items by 7.2 percentage points and cut it on fakes by 5.8 points, so people called fewer items fake overall; overall accuracy did not differ significantly (Results, Experiment 3; Discussion).
- In Experiment 3, adding audio and video to the words raised accuracy on fakes by up to 27.2 percentage points (Results, Experiment 3).
- Experiment 4: pairing real video with an actor's voice made people more likely to accept the fake audio as real (Results, Experiment 4).
- Experiment 5: unprompted suspicion of fakes also rose with richer formats, so the pattern held when people were not asked to judge authenticity (Results, Experiment 5; Discussion).

## Replication and critique
- Not retracted: OpenAlex `is_retracted` false; Crossref shows no correction or update relation (both checked 2026-12-13).
- Scope set by the authors: one genre (forward-facing political speeches), two lip-sync tools, two well-known speakers. Face swaps, moving speakers and current-event fakes were not tested (Discussion).
- The task asks people to judge authenticity. The authors note that this is not the same as belief or sharing on a social feed, where attention is not on accuracy (Discussion).
- Tools have improved since the 2023 stimuli; the text-to-speech result suggests the audio cue that helps most may be the first to fail.
- A broader synthesis exists: Diel and colleagues 2024, Computers in Human Behavior Reports, doi 10.1016/j.chbr.2024.100538 (abstract opened at https://api.openalex.org/works/doi:10.1016/j.chbr.2024.100538) pooled 56 papers and found overall human deepfake detection not reliably above chance, with wide intervals by medium. That review has no note here yet. Groh's higher accuracy for video with audio sits at the upper end of that range and uses well-known speakers.

## What it changes in the map
- Deepfakes: people are not helpless against video fakes of famous speakers when audio and video are present, but text-to-speech fakes push accuracy toward chance and text-only fakes are near chance.
- The weak point is the cheapest format: a fabricated quote in plain text is the hardest to catch.
- Detection is not the same as effect on attitudes; this paper does not test persuasion.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): frontier: `[[frontier-generative-ai-and-synthetic-crowds]]`, `[[review]]`.

- [[misinformation-spread]]
- [[epistemic-vigilance]]
- Frontier file that may cite it after review: [[frontier-generative-ai-and-synthetic-crowds]].
