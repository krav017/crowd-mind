---
id: network-contagion-of-obesity-and-happiness
type: claim
claim: Obesity and happiness spread through friendship networks
grade: contested
supporting: [christakis-2007-spread-obesity, fowler-2008-spread-happiness, vanderweele-2011-sensitivity-contagion]
opposing: [shalizi-2011-homophily-contagion, cohen-cole-2008-obesity-contagious, cohen-cole-2008-implausible-network-effects, lyons-2011-evidence-poor-medicine, aral-2009-influence-homophily]
status: verified
author_agent: skeptic
reviewer_agent: librarian
last_checked: 2026-12-27
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "stated the Datar and Nicosia result in full (odds of obesity; self-selection and built environment not supported as explanations), re-read on OpenAlex"
carryback_p8: {date: 2026-12-27, added: [aral-2017-exercise-contagion, coviello-2014-detecting-emotional-contagion, kramer-2014-facebook-emotional-contagion, parkinson-2009-affecting-others, kross-2019-counting-emotion-words], thin_lines_changed: 2, lists: "supporting and opposing unchanged; the five added studies concern neighbouring outcomes and stand in the body only", r3_fix: {date: 2026-12-27, added: [], changed: "after the librarian fail in work/r3-countersign.md: the line that better designs do not exist for these two outcomes was false; five assignment studies and one community study without notes named, with no weight; the authors' reply read; the no-replication line limited to notes; the next step in What would change the grade rewritten"}}
librarian_carryback_p8: {date: 2026-12-27, checked: "git diff HEAD and 81371a7 read against the fail in work/r3-countersign.md: cured. Abstracts opened: Eisenberg, van Woerden, Frijters, Lim and Meer (OpenAlex), Yakusheva and Trogdon (Europe PMC); reply read at PMC2597062. Fixed in place: the reply also claims that three of five models repeat the original and reports its own positive run on Add Health; the critics' 2008 answer added (abstract at Crossref). Library grep for obesity, happiness and roommate: no held replication or assignment study. Units 2 for, 4 against; contested. wording_check offline cross: 0 prose hits.", verdict: minor}
---
## Why this grade

The clustering is real. The causal step is not established.

Support. [[christakis-2007-spread-obesity]] followed 12,067 people in one cohort for 32 years. A friend becoming obese went with a 57% higher chance of becoming obese (95% CI 6 to 123). [[fowler-2008-spread-happiness]] used 4739 people from the same cohort. A happy friend living within a mile went with a 25% rise (95% CI 1% to 57%). Both papers come from one team and one dataset, so they count as one line of evidence. Both are observational. Every interval has a lower bound near zero. The only independent support held in the library for these two estimates is [[vanderweele-2011-sensitivity-contagion]]. It finds the obesity estimate fairly robust to hidden confounding and the happiness estimate less so. It adds no new data.

Better designs held in the library cover neighbouring outcomes only. They are named here and not listed as support. [[aral-2017-exercise-contagion]] used local weather as an outside push on about 1.1 million runners and found that running spreads between friends; the authors say this may not carry over to other health behaviours. For mood, a Facebook experiment that changed feeds ([[kramer-2014-facebook-emotional-contagion]]) and a rain-based natural experiment ([[coviello-2014-detecting-emotional-contagion]], with Christakis and Fowler among its authors) found that the emotional wording of posts shifts with friends' posts. [[kross-2019-counting-emotion-words]] found that such words do not track how people say they feel. See [[emotional-contagion-through-feeds]] (contested). The one held study of felt emotion between people in contact is a 41-person diary, self-reported and correlational ([[parkinson-2009-affecting-others]]).

Opposition. [[shalizi-2011-homophily-contagion]] shows that observational network data cannot in general separate influence from similar people choosing each other. [[cohen-cole-2008-obesity-contagious]] reran the obesity model on a second dataset. The effect could not be told apart from zero once shared context was controlled. It studied adolescents, not the Framingham adults. The original authors replied (Fowler and Christakis 2008, doi 10.1016/j.jhealeco.2008.07.001, no note, text opened at PMC2597062 on 2026-12-27). They name the second dataset as Add Health, a school survey with an average age of 16 in 1995. They argue that all five models in the rerun have confidence intervals wide enough to contain the Framingham estimates, so the rerun does not refute them. By their account three of the five repeat the original in size and significance, and their own run on the same survey finds the link too. The reply is the same team defending its own result. The critics answered that the original estimates still cannot be read as causal (SSRN paper, 2008, doi 10.2139/ssrn.1262249, abstract only). [[cohen-cole-2008-implausible-network-effects]] used the same method to find "spread" of height and acne. [[lyons-2011-evidence-poor-medicine]] argues that the conclusions do not follow from the models. [[aral-2009-influence-homophily]] found that naive methods overstated peer influence by 300% to 700% in one large network. The original authors concede the limits of their methods in [[christakis-2013-social-contagion-theory]].

Not solid: one cohort, one team, no replication in favour that has a library note, no meta-analysis (searched: library/ on 2026-12-27 for obesity, body-mass, happiness, mood, roommate and peer effect). Outside the library, Trogdon and colleagues (2008, doi 10.1016/j.jhealeco.2008.05.003, abstract opened at Europe PMC) report that friends' mean weight still goes with a teenager's own weight after school fixed effects and instruments. They used Add Health too, so they and the failed rerun read the same data differently. Not dead: the critiques show the method cannot prove spread. They do not show that spread is absent.

Studies that assign people to each other exist for both outcomes. None has a note, so none carries weight here. Their abstracts were opened on 2026-12-27, and they disagree.

- Weight, in favour. At one US university, 104 first-year students were placed with roommates at random, and those with heavier roommates gained more (van Woerden and colleagues 2020, doi 10.1371/journal.pone.0242681). In South Korean middle schools with random classes, pupils with heavier classmates were more likely to be heavy themselves (Lim and Meer 2017, doi 10.3386/w23901).
- Weight, against. Female students at a private US university gained less, not more, when the assigned roommate was heavier (Yakusheva and colleagues 2011, doi 10.1016/j.ehb.2010.12.002). A college in Kolkata showed no significant roommate effect on weight gain (Frijters and colleagues 2019, doi 10.1002/hec.3901).
- Happiness, against. College roommate assignment gave no evidence that happiness spreads, and modest evidence for anxiety and depression (Eisenberg and colleagues 2013, doi 10.1002/hec.2873).

Assigned roommates and classmates are not chosen friends. So these studies remove the main confound, but they test a neighbouring tie.

One more study without a note leans toward support. Datar and Nicosia (2018, doi 10.1001/jamapediatrics.2017.4882, abstract opened at https://api.openalex.org/works/doi:10.1001/jamapediatrics.2017.4882) used routine military postings of 1519 Army families. Postings to counties with more obesity went with higher body-mass index and higher odds of obesity. The authors found no sign that self-selection or the shared built environment explained it. That design tests community exposure, not friendship ties.

## What would change the grade

Up to solid:
- A randomized or natural experiment that assigns friends or roommates and then measures weight or felt happiness, replicated by a second team. For weight two such studies are named above, and two others point the other way.
- A meta-analysis of such designs with a positive pooled effect.

Down to dead:
- Reanalysis of the Framingham data with modern methods for hidden homophily that removes both effects.
- Two or more independent assignment studies that find no peer effect on weight or mood, with intervals narrow enough to rule out the original estimates. For happiness one such study is named above; its intervals were not read.

Next step: source notes for the assignment studies above, then grade again. Split the claim if the two halves diverge, which the abstracts suggest. Obesity is the better supported half. Happiness has a direct null and no assignment study in favour among those found.
