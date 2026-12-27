# Phase 8, step 5, R1: second key on the round 1 library fixes (skeptic)

The red-team's round 1 audited 238 source notes (`work/redteam-r1-L1.md` to `-L8.md`). Two librarians fixed the failed and minor ones (`work/brief-redteam-fix.md`), and reported what changed, from which source, and which auditor corrections they declined (`work/redteam-fix-r1-LA.md`, `work/redteam-fix-r1-LB.md`). You are the second key. Your group of notes is in `work/r1-resign-groups.md`. Use the date 2026-12-27.

Git: read-only `git diff`, `git show`, `git log` only.

## Per note

1. **Diff base.** File names starting g to k: `git diff ebc3b01 HEAD -- <path>` (these get a full fresh review: an earlier verdict on them no longer counts). All other notes: `git diff 81371a7 HEAD -- <path>`. `kyrychenko-2024`: also check the `shares_authors_with` line against an opened author list.
2. **Every changed or added sentence and frontmatter field** is checked against a source you open today: the Crossref or OpenAlex record, the abstract (`abstract_inverted_index`), the open full text, the registry, or, for a carried-in held study, that held note plus its abstract. Direction, design, sample, comparison group, numbers with units, hedges, dates.
3. **The auditor's finding** for the note (find it with `grep -n "<slug>" work/redteam-r1-L*.md`): is it cured, and not over-corrected in the other direction? If the librarian declined or altered the auditor's correction, decide who is right from the evidence.
4. **Absence lines** left or written in the note ("no replication", "not tested", "not opened", "no journal version", "not peer reviewed"): try them with a grep of `library/` and, for publication status, the record's relations.
5. **Type and independence.** For any changed `evidence_type`, `independence_group` or `shares_authors_with`: confirm from opened author lists and records. Then find every card and claim that uses the note (`grep -rl "<slug>" map ledger`), and say whether any `solid` grade loses its footing.
6. **Wording.** `python3 tools/wording_check.py --offline --notes <slug>`. Where the cache holds no text for the note, compare the changed sentences with the abstract you opened. A real run of 7 or more words shared with the source fails; names, titles, number strings and stock phrases do not.

Never work around a 403, a captcha or a bot check. Where the page you could not open is the only support for a changed line, the line fails. A changed line whose support you did open is never failed for another page being closed.

## Verdict

- **pass**, or **minor** (a wording slip you fix in place, no change of substance; say what). Set `status: verified`, `reviewer_agent: skeptic`, `last_checked: 2026-12-27`, and add one record `skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "<what you compared for this note, and which pages you opened>", verdict: pass|minor}`. Use the Edit tool, one file at a time. Never duplicate a YAML key; keep earlier records.
- **fail**: leave `status: draft` and `reviewer_agent` empty. Give the exact correction with its source. Do not fix substance yourself (two-key rule).

A signature says you did the check. If you run short, leave the rest `draft` and list them as unreviewed: that is fine, and a signature without a check is not.

Touch only the notes in your group. Three other skeptics are signing other groups at the same time. Finish with `python3 tools/validate.py | grep -E "^ERR|error\(s\)"` (0 errors).
