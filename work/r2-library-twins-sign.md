# R2: second key on the library twins (skeptic, 2026-12-27)

**Skeptic, second key on the R1 library twins, 2026-12-27.** 13 draft notes reviewed against HEAD: 7 pass, 2 minor, 4 fail. `validate: 0 error(s), 1578 warning(s)`. I edited only the nine signed notes. Each has `status: verified`, `reviewer_agent: skeptic` and one `skeptic_twin_r1` record. The four failed notes are untouched and still `draft`. No git writes, no build_index.

## Passed (7)
- `baumeister-1998-ego-depletion`
- `carter-2015-depletion-meta-analysis`
- `hagger-2016-ego-depletion-rrr`
- `sias-2004-institutional-herding`
- `frey-2021-sequential-wisdom`
- `guess-2020-untrustworthy-websites`
  - The line that moore-2023 gives no concentration figure rests on that signed note. The preprint link returned 403 today.
- `rathje-2025-unfollowing-hyperpartisan-influencers`

## Minor, fixed in place (2)
- `vohs-2021-ego-depletion-multisite`: "both authors of" the 2010 paper is now "two of the four authors of".
- `dim-2025-social-media-analysts-skill`, map line: the 61 and 6 basis points are now called "an abnormal return".

## Failed (4)

### 1. `/home/user/crowd-mind/library/bench/cialdini-1976-basking-reflected-glory.md`
Two changed statements do not hold: "The outside tests found so far used political signs" and the summary built on it. "No test here repeats the football design" leaves the reader thinking no such test exists. One does, and it is the most important missing source.

**Add:**
- **Jensen and colleagues** (2016, Journal of Sport Management 30(2), 149-161, doi 10.1123/jsm.2015-0340) re-created Studies 1 and 2 forty years later. The abstract is at Crossref and OpenAlex.
  - Study 1 was reproduced. People were more than twice as likely to wear school clothing after wins, and 55% less likely after losses.
  - The Study 2 result was not reproduced, though the authors report significantly more first-person plural pronouns.
- **Boen, Vanbeselaere and Feys** (2002, The Journal of Social Psychology 142(6), 769-781, doi 10.1080/00224540209603935; abstract at OpenAlex) gathered 586 valid measurements of visits to the websites of 16 Belgian and 18 Dutch first-division clubs. Visits were higher after wins than after losses. This is the same team as the Flanders political tests, so it is not a new unit.

**Change:**
- Replace the sentence "The outside tests found so far used political signs, and most agree with it" with "Outside tests exist in sport and in politics."
- Delete "No test here repeats the football design".
- Add the 2016 re-creation to the map line: clothing result reproduced, pronoun result not.

The Boen 2002, Boen and Vanbeselaere 2002 and Miller 2009 sentences are right as written.

### 2. `/home/user/crowd-mind/library/bench/guess-2019-fake-news-facebook.md`
The fix over-corrects. Full text: PMC6326755, Results and Table 1.

**What is wrong:**
- "This paper counts who shared at all" is false. The outcome is the number of articles each person shared, and the paper calls those counts highly skewed.
- "It does not measure how concentrated the sharing was" and "supports rarity, not concentration" ignore Table 1.
- The search list missed "skew", "tail" and "distribution".

**Table 1, 1,191 linked people:**

| Articles shared | People |
|---|---|
| 0 | 1,090 |
| 1 | 63 |
| 2 | 12 |
| 3 | 8 |
| 4 | 5 |
| 5-10 | 9 |
| 11-50 | 4 |

My arithmetic: the last 13 people, 1.1% of the sample, made between about 40% (89 of 220) and 69% (290 of 421) of the shares.

**Replacement text, critique:** "This paper counts how many such articles each linked person shared. Few shared any: 101 of 1,191. Among them the counts have a long tail (Table 1): 63 people shared one, 25 shared two to four, nine shared 5 to 10 and four shared 11 to 50. By this note's arithmetic those last 13 people, 1.1% of the sample, made about 40% to 69% of the shares. The paper states no such figure, and 13 people is a small base. So it supports rarity and shows a skew in the same direction, with no figure that can be set beside the Twitter panel's."

**Replacement text, map line, last sentence:** "Its table of counts shows that a handful of people made much of the sharing; it states no concentration figure."

The 8.5% of 1,191 and "most robust" are right.

### 3. `/home/user/crowd-mind/library/frontier-2020s/dang-2021-ego-depletion-multilab.md`
The passage credits both Dang 2025 estimates to 14 samples, partly preregistered. That holds only for d = 0.35. The d = 0.31 contrast has 10 samples (Table 1, p. 5; Figure 1, p. 4), and none of its short-control data were preregistered (pp. 3, 5).

**Insert after "(pp. 3, 5)":** "That applies to the contrast with the long easy task. The contrast with the short one, d = 0.31, and the finding that the two control groups did not differ rest on ten samples, and no short-control data were part of a preregistered plan."

**Optional addition:** a study registration of 10 December 2026 (Boz, doi 10.17605/osf.io/gvbns, DataCite) plans to repeat this 2021 study with a 256-trial and a 768-trial Stroop task. It has no result yet.

Everything else in the note checks out, including reaction time 0.16, errors 0.10 and g = 0.48.

### 4. `/home/user/crowd-mind/library/bench/hagger-2010-ego-depletion-meta-analysis.md`
Same defect, same source. After "the other nine samples were not (pp. 3, 5)", insert: "The d = 0.31 contrast rests on ten samples, and none of its short-control data were preregistered." The rest checks out.

The short form in the other four depletion notes ("0.31 to 0.35 in 14 samples") follows the paper's abstract, so I let it stand.

## Unit counts
Run with validate.py's functions on HEAD's library and the working library, against the current cards and claims.
- Claim `ego-depletion`, opposing: 3 to 2. Supporting stays 3.
- Card `institutional-herding`: 14 to 13. Claim `institutional-herding-is-modest` is unchanged.
- No other card, claim or case changes, and no `solid` grade is touched.
- frey-2021 no longer joins frey-2010 and frey-2014, which only share the surname.

## The librarian's declined items
Not linking dang-2021 to hagger-2016 or vohs-2021 is accepted. No first author is shared, the overlap is stated in the text, and the grade does not turn on it. This is consistent with the krumme-2012 ruling.

## Does `ego-depletion` stay `dead`?
Yes for now, but the claim needs a proper re-grade.
- Dang 2025 has no library note, so it cannot be cited yet. The lower grade stands until it can.
- The claim's first trigger for `contested` looks met. Step 2 of Dang 2025 is preregistered, with four laboratories. Reading Figure 1 by eye, I also get d of about 0.40 (0.19 to 0.60). That is my arithmetic, not the paper's.
- Figure 1's bars look like one standard error, not 95% intervals: the first sample's text interval is 0.31 to 0.93, but its bar spans about 0.46 to 0.78. Do not copy intervals from the figure.
- No study here measures a resource, which is the core of the claim as worded.

## Requests
**Librarian**
- Write source notes for Dang 2025 and Jensen 2016.
- Do not cut `baribi-bartov-2024-supersharers` line 56 to "rarity only". guess-2019 gives partial support for a skew.
- `sigelman-1986-birg-replication`, last critique line: name Jensen 2016. The "no large preregistered direct replication" wording can stay.

**Theorist, once Jensen 2016 has a note**
- `/home/user/crowd-mind/map/7-media-digital-crowds/online-collectives/fandoms.md`, line 56 and the 1976 evidence line.
- `/home/user/crowd-mind/map/8-movements-physical-crowds/ritual-crowds/sport-crowds.md`, lines 49 and 57.
- Both cards miss the 2016 re-creation. Both are `contested`, and I see no reason for that to change.

**Ledger**
- `/home/user/crowd-mind/ledger/claims/ego-depletion.md` needs the three edits the librarian listed, plus the preregistration split above.
