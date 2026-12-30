---
id: bystander-apathy
type: claim
claim: Bystanders in groups do not help
grade: contested
supporting: [darley-1968-bystander-intervention, latane-1981-group-size-helping, fischer-2011-bystander-meta-analysis, liebst-2019-cctv-bystander]
opposing: [philpot-2020-cctv-intervention, levine-2008-responsive-bystander, manning-2007-kitty-genovese, kassin-2017-killing-kitty-genovese, drury-2009-london-bombings, dezecache-2021-mass-shooting, choi-2025-itaewon-bystander-cpr]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-30
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "noted that the three opposing sources share one author, so their independence is limited"
carryback_p8: {date: 2026-12-27, added: [kassin-2017-killing-kitty-genovese, drury-2009-london-bombings, dezecache-2021-mass-shooting, choi-2025-itaewon-bystander-cpr], thin_lines_changed: 1}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff 81371a7; the 11 notes read, Dezecache abstract opened on OpenAlex. 7 author-linked units by hand (the camera, group-size and Genovese papers form one chain through Levine). Contested right. Fixed: only the Drury note speaks of strangers, so the lead sentence no longer does; the camera line now says what it counts, since the Itaewon study also counts victims helped. Carryback at 3: nothing left that bears.", verdict: minor}
redteam_fix_r2: {date: 2026-12-30, changed: "What would change the grade: the narrow claim is scoped to what its two named sources tested"}
librarian_redteam_r2: {date: 2026-12-30, checked: "Up paragraph against the OpenAlex abstracts of 10.1037/a0023304 (pool from the 1960s to 2010, weaker under danger, non-negative effects in some dangerous emergencies) and 10.1002/ab.21853 (classical effect in violent incidents, no shared author) re-opened. The owner's refusal to call the pool independent of the founding studies is right. The narrow claim fits the rule for solid; grade contested holds for the claim as stated", verdict: pass}
---
## Why this grade

The claim mixes two statements. One is well supported. The other is close to refuted.

Statement 1: each added bystander lowers each person's chance of helping. [[darley-1968-bystander-intervention]] found slower reporting of a staged seizure when people believed others had also heard it. [[latane-1981-group-size-helping]] reviewed ten years of follow-ups and found the effect consistent. Those two share authors. The independent check is [[fischer-2011-bystander-meta-analysis]]: 105 effect sizes, more than 7,700 participants, overall g = -0.35 in a fixed-effects model. [[liebst-2019-cctv-bystander]] coded 764 bystanders in 81 violent incidents on camera in Copenhagen. It found the same individual-level effect in real violence.

Statement 2: so victims in groups get no help. The evidence runs against this. [[philpot-2020-cctv-intervention]] coded 219 public conflicts in three countries. At least one bystander stepped in for 9 of 10. More bystanders went with a higher chance that someone helped. [[levine-2008-responsive-bystander]] found that group size raised helping among friends and people who shared a category with the victim. The meta-analysis also limits the claim. The effect was weaker in dangerous situations, with a perpetrator present, and among non-strangers. [[manning-2007-kitty-genovese]] found no support for the story of 38 passive witnesses that started the field. A second archival study adds that two bystanders brought about the killer's capture ([[kassin-2017-killing-kitty-genovese]]). The authors of the first experiment rejected apathy as the cause.

The two statements fit together. Each person's chance can fall while the chance that someone helps rises.

Other teams report help in dangerous emergencies. In accounts from more than 90 survivors of the 2005 London bombings, mutual help was common and selfish acts were rare ([[drury-2009-london-bombings]]). 32 survivors of the Bataclan attack often reported supportive acts ([[dezecache-2021-mass-shooting]]). In the Itaewon crush, bystanders gave 19 of the 22 resuscitations that began before ambulance crews took over ([[choi-2025-itaewon-bystander-cpr]]). Those 22 were only 18.5% of the 119 registered victims, so most got none in that time. None of the three counts the emergencies in which nobody helped.

Not solid: the claim as stated is statement 2. Not dead: only the camera study counts, event by event, how often somebody helps. It comes from one team, covers only public conflicts on urban cameras, and has no independent replication. One researcher, Mark Levine, is an author of the camera study, the group-size experiments and the Genovese paper, so those three are not independent lines. The Copenhagen study, on the other side, is by the camera team too. The inhibition effect behind the claim is real.

## What would change the grade

Down to dead:
- A second team repeats the camera study on new footage, or on medical emergencies, and again finds help in most events.
- A meta-analysis of field studies that reports the share of events in which nobody helps and finds it small.

Up: not for the claim as stated. Split it instead. A narrow claim, that added bystanders lower each person's chance of helping, would meet the rule for solid. The meta-analysis ([[fischer-2011-bystander-meta-analysis]]) covers studies up to 2010, and the later Copenhagen camera study, by another team, finds the same individual-level effect in real violence ([[liebst-2019-cctv-bystander]]). The claim would have to carry its limit: the meta-analysis found the effect weaker in situations seen as dangerous, and absent or reversed in some dangerous emergencies.

A change of direction would need field data showing that nobody helps in most group emergencies of some defined type.
