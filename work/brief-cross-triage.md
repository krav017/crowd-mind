# Phase 8, step 2, item R5: triage of cross-source wording hits (skeptic)

Read `CLAUDE.md` rule 3 (copyright: own words only; at most one quote per source, under 15 words) and `work/wording-cross-report.md` "How to read this". You do not run git. Use today's date. You change no repo file in this task; you write one triage file.

`work/wording-cross-report.md` (fresh copy made today) lists every run of 7 or more consecutive words that a repo file shares with the cached abstract or open full text of a library source other than the file's own. Your part of the report is given in your task message, as a list of folders.

For each hit in your part, open the file at the line, read the sentence, and class it:
- `generic`: a common phrase, a method or statistical phrase, a list of names, a title, an institution or programme name, a date-and-number string, or a phrase found in 3 or more sources. No action.
- `fact-string`: the run is the only plain way to state a figure with its unit and object (for example "1.4% of web traffic and 6.8% of Facebook engagement"). No action, unless the words around the numbers also follow the source's sentence; then `reword`.
- `quote`: inside quotation marks and attributed. Check the quote rule (one per source per file, under 15 words). Over the limit: `reword`.
- `reword`: prose that restates the source's own sentence. Give the file, the line, the first six words of the sentence, and a replacement sentence in your own words with the same meaning, numbers, units, names and hedges. Open the matched source's note (and abstract when a number is involved) so the replacement is right.
- `frontmatter-record`: the run sits in a stored review or fix record. If it stores source wording, class `reword` with the instruction "replace the stored wording by a pointer". Otherwise `generic`.

Do not use the cached texts for anything but this comparison, and do not copy source text into the triage file: identify a hit by file, line and the first six words of the repo's sentence.

Write `work/cross-triage-<part>.md`: one table per file with columns line, class, action (the replacement sentence for `reword`). Start the file with counts by class and by folder.

Final message under 150 words: hits read, counts by class, the number of files that need a reword by folder, anything you could not judge.
