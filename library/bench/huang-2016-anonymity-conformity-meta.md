---
id: huang-2016-anonymity-conformity-meta
type: source-note
title: "The Effect of Anonymity on Conformity to Group Norms in Online Contexts: A Meta-Analysis"
authors: ["Huang, Guanxiong", "Li, Kang"]
year: 2016
venue: "International Journal of Communication, 10, 398-415"
doi_or_url: https://ijoc.org/index.php/ijoc/article/view/4037
verified: true
verified_via: https://ijoc.org/index.php/ijoc/article/view/4037
verified_on: 2026-12-13
unverified_reason:
access: open
tier: bench
evidence_type: meta-analysis
independence_group: 
status: verified
author_agent: librarian
reviewer_agent: skeptic
skeptic_twin_r6: {date: 2026-12-27, checked: "git diff HEAD read. The new pointer against the chu-2026 abstract, opened at OpenAlex: 80 studies, 57,725 participants, r = .463, on aggression and not on conformity: match. No change to this note's own numbers. Deps line equals a fresh grep. wording_check offline: 0 prose hits.", verdict: pass}
skeptic_twin_r5: {date: 2026-12-27, checked: "git diff HEAD: deps line only; the 11 citing files equal a fresh grep of the nine folders. Absence lines tried by library grep: chu-2026-anonymity-cyber-aggression is a later and larger pool, but of aggression and not of conformity, so the line on later meta-analyses was narrowed to anonymity and conformity. wording_check offline: 0 prose hits.", verdict: minor}
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "venue: 'article 18' changed to the page number the journal record gives"
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'fix-theorist-2-handoffs, For the librarian (note extension from abstract to full text; W30)'
  opened:
  - 'https://ijoc.org/index.php/ijoc/article/download/4037/1544 (200, 473,730 bytes, PDF, 19 pages): full text read; journal pages 398 to 415.'
  - 'https://ijoc.org/index.php/ijoc/article/view/4037 (200): journal page, link to the PDF.'
  changed:
  - 'Method: the open full text is recorded as read, with the effect-size metric, the pooling method and the inclusion rule.'
  - 'Key findings: counts, sample sizes and 95% intervals added from pp. 407-408; the line that the metric is unknown is replaced (it is Pearson r).'
  - 'Replication and critique: "the abstract reports no test for publication bias" replaced by what the full text does and says (p. 412).'
  - 'Frontmatter: venue now gives the printed page range 398-415 read on the PDF.'
skeptic_resign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read by the skeptic; PDF (473,730 bytes, 19 pages, printed 398-415): every added count, N, interval and page (404, 405, 407, 408, 412) found; no funnel, fail-safe, trim or Egger in the text.", verdict: pass, signature: "signature written 2026-12-27 by the orchestrator on the owner's approval, from the skeptic's verdict recorded in commit 4dd8e51; note unchanged since"}
librarian_twin_r5: {date: 2026-12-27, changed: "deps line lists the citing files; body unchanged"}
librarian_twin_r6: {date: 2026-12-27, changed: "Replication and critique: pointer added to the later and larger pool on anonymity and online aggression; deps line re-checked"}
---
## Thesis
Across online experiments, anonymity goes with more conformity to group norms, not less. The size is small and depends on the kind of anonymity.

## Method
Meta-analysis of 13 journal articles on anonymity and conformity to group norms in online settings. Abstract read on OpenAlex (record W2223832088); bibliographic data confirmed on the journal page. The open full text was read on 2026-12-20 (https://ijoc.org/index.php/ijoc/article/download/4037/1544, 19 pages, printed page range 398-415); page numbers below are the journal's. The pool was limited to English-language journal articles that had passed peer review; the earliest is from 1990 (p. 404). The effect size is Pearson's r (p. 405). The pooling follows Hunter and Schmidt and corrects for sampling error only (p. 407). The authors were at Michigan State University, outside the group that built the model under test.

## Key findings
- Overall weighted mean correlation: r = 0.16, 95% interval 0.08 to 0.24, from 23 correlations and 2,042 participants in total. Single correlations ran from -0.41 to 0.76, and the set was heterogeneous (p. 407).
- Visual anonymity: 0.33, which the authors call medium (13 correlations, N = 825, 95% interval 0.18 to 0.48; p. 408).
- Physical anonymity: 0.05 (4 correlations, N = 247, interval -0.19 to 0.29). Anonymity of personal information: 0.04 (6 correlations, N = 970, interval -0.04 to 0.12). Neither differs from zero (p. 408).
- Outgroup present: 0.22 (8 correlations, N = 853, interval 0.04 to 0.40). No outgroup: 0.10 (13 correlations, N = 1,015, interval 0.02 to 0.18) (p. 408).
- The authors read the result as in line with [[reicher-1995-side-model]].

## Replication and critique
No retraction found. Thirteen articles is a small base. The full text runs no test for publication bias (searched the PDF text for funnel, fail-safe, trim and Egger). It names that bias as a limit and says pooled effects may be overstated (p. 412). Unpublished work was left out by design (p. 404). The outcome is conformity to a group norm, not antisocial behaviour as such; the link to the anonymity claim is by inference. The settings are online text groups, not street crowds. Even so, it is the main quantitative check on [[postmes-1998-deindividuation]] by authors who did not create the model, and it points the same way. No listing in OpenAlex of a later, larger meta-analysis of anonymity and conformity was found on 2026-12-13. A later and larger pool on a neighbouring question is [[chu-2026-anonymity-cyber-aggression]], with 80 studies and 57,725 people (abstract re-opened on OpenAlex on 2026-12-27). Its outcome is aggression online, which goes up with anonymity (r = .463). It does not measure conformity to a group norm, so it neither repeats nor contradicts the figures here.

## What it changes in the map
Independent support, in a second domain, for the norm-following account of anonymity. It also sets a limit: the effect is small and not general across anonymity types.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[deindividuation-and-side]]`, `[[le-bon-group-mind]]`, `[[mcphail-critique]]`, `[[pile-ons]]`, `[[self-categorization-theory]]`, `[[social-identity-model-of-crowds]]`, `[[what-died-and-why]]`; claims: `[[anonymity-makes-crowds-antisocial]]`, `[[crowds-follow-shared-identity-and-norms]]`, `[[mass-formation-psychosis]]`, `[[the-group-mind]]`; cases: `[[justine-sacco-2013]]`; other notes: `[[chu-2026-anonymity-cyber-aggression]]`, `[[johnson-1979-valence-of-cues]]`, `[[postmes-1998-deindividuation]]`, `[[reicher-1995-side-model]]`, `[[spears-2016-deindividuation]]`.
