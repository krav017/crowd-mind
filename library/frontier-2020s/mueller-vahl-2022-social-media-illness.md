---
id: mueller-vahl-2022-social-media-illness
type: source-note
title: "Stop that! It's not Tourette's but a new type of mass sociogenic illness"
authors: ["Müller-Vahl, Kirsten R.", "Pisarenko, Anna", "Jakubovski, Ewgeni", "Fremer, Carolin"]
year: 2022
venue: "Brain, 145(2), 476-480"
doi_or_url: 10.1093/brain/awab316
verified: true
verified_via: https://api.crossref.org/works/10.1093/brain/awab316
verified_on: 2026-12-13
unverified_reason:
access: open
tier: frontier
evidence_type: primary-study
independence_group: hannover-tourette-clinic
shares_authors_with: [martino-2022-functional-tic-registry]
status: verified
author_agent: librarian
reviewer_agent: skeptic
last_checked: 2026-12-27
review:
  verdict: pass
  date: 2026-12-13
  fixes:
    - "red-team 2026-12-13: the Conelea critique was described from its title only; its two concrete objections, readable on the OpenAlex record, are now stated. Registry and follow-up numbers re-confirmed"
redteam_r7:
  date: 2026-12-20
  verdict: pass
  auditor: skeptic
  opened:
    - "https://api.crossref.org/works/10.1093/brain/awab316 (four authors; Brain 145(2), 476-480; online 23 August 2021; CC BY-NC; no update-to)."
    - "Crossref for the Conelea letter 10.1093/brain/awac028 (nine authors, Brain 145(4), e18-e20) and the reply 10.1093/brain/awac029 (e21-e23). Martino 10.1111/ene.15611 (Müller-Vahl and Fremer among authors, as the note says) and Hartung 10.1002/mdc3.70384 abstracts re-read; figures match."
    - "OpenAlex: not retracted; 145 citing works screened by title; only the known exchange and critiques."
    - "Open full texts read, which the note did not use: the article (PMC9014744) and the reply (PMC9129092). Neither contradicts a sentence in the note. The article gives no patient count, so the note's 'no patient count is given here' stands."
  checked:
    - "evidence_type primary-study, access open, independence_group hannover-tourette-clinic fit. 7-word shingle check against the abstract and the full text: no shared run."
  fixes: []
  librarian_request: "Read both open texts and add, with locators: the channel launched 21 February 2019 and the first clinic patient came about 3 months later, in May 2019; all patients said they watched the videos before or during symptom onset; the authors rule out pandemic worsening of pre-existing Tourette syndrome and call lockdown social media use a possible reinforcing factor. From the reply: 32 patients analysed, with about equal numbers of each sex, against the roughly 9 to 1 female share reported elsewhere; an added Tourette diagnosis in 47% (unpublished data); maintaining factors in 97%."
librarian_fix_p8:
  date: '2026-12-20'
  agent: librarian
  triage: 'absence-triage-T1 X0243 (L-B, link only); Appendix A'
  opened:
  - 'library notes conelea-2022-call-for-caution, martino-2022-functional-tic-registry and hartung-2025-msmi-tic-followup (DOIs and figures compared with this note: 294 patients, 87% female, close to 60%; 30 patients, about 26 months).'
  changed:
  - 'Replication and critique: the letter, the registry study and the follow-up named by DOI are now links to their notes. No fact changed.'
skeptic_resign_p8: {date: 2026-12-20, checked: "git diff ebc3b01 read line by line. Links that replace a DOI or record address: doi_or_url of each linked note matches the DOI removed; the sentences about those studies are otherwise unchanged. Checked: 10.1093/brain/awac028, 10.1111/ene.15611 and 10.1002/mdc3.70384; 294, 87%, almost 60%, 30 patients and about 26 months unchanged. wording_check offline: 0 prose hits, 0 quote-rule hits", verdict: pass}
redteam_fix_r1: {date: 2026-12-26, changed: "Open article and the authors' reply read at Europe PMC today: launch and first-patient dates, prior viewing by all patients, co-occurring Tourette syndrome, the sex split, the article's own statement on the pandemic, and the reply's four unpublished figures added with their limits; shared authors with the registry note recorded in shares_authors_with; dependents line regenerated."}
skeptic_redteam_fix_r1: {date: 2026-12-27, checked: "git diff 81371a7 read line by line. The article (PMC9014744) and the authors' reply (PMC9129092) read in full at Europe PMC: channel launch and first patient, prior viewing by all patients, co-occurring Tourette syndrome, half male against about 9 to 1, the six clinical grounds, the pandemic passages, and the reply's 32 patients, equal split, 47% and 97%, all marked unpublished. Müller-Vahl and Fremer confirmed on both Crossref records behind shares_authors_with. Dependents line compared with grep. Two wording fixes in place: the line that gave the pandemic 'a supporting role only' is now a pointer to Key findings, because the article's last section heading names the pandemic among the triggers; one 7-word run shared with the reply was reworded.", verdict: minor}
librarian_twin_r7: {date: 2026-12-27, changed: "Key findings: size of the creator's channel and the patient groups' objection of 4 June 2019 added from the full text; Replication: the letter is now described from its whole text and the reply is dated 25 February 2022; deps line regenerated"}
skeptic_twin_r7: {date: 2026-12-27, checked: "Full text PMC9014744 opened: 2.20 million, 336 videos, 315,826,001 views, one million in under three months and 4 June 2019 match. wording_check offline: 0 prose hits", verdict: pass}
---
## Thesis
A wave of tic-like behaviour among German teenagers was not Tourette syndrome. The authors call it the first mass sociogenic illness spread only through social media, with no shared physical place. They propose the name "mass social media-induced illness".

## Method
A clinical report from a specialist Tourette outpatient clinic in Germany. It describes patients seen in the outbreak and compares their symptoms with classic tics. The record was opened at Crossref and the abstract was read at OpenAlex (https://api.openalex.org/works/doi:10.1093/brain/awab316). The article went online in August 2021 and was printed in the 2022 volume. The full text was opened on 2026-12-26 at Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9014744/fullTextXML). It is a short viewpoint from the Hannover clinic, not a case series. It gives no patient count, no table and no comparison group, and it says a clinical description was being prepared for publication elsewhere. It dates the launch of the creator's channel to 21 February 2019 and the first such patient at the clinic to May 2019.

## Key findings
- The outbreak traces to an online index case: a very popular German YouTube creator who shows tic-like behaviour.
- Reach of that channel, from the full text (re-opened 2026-12-27 through NCBI, PMC9014744): on 2 January 2022 it had 2.20 million subscribers, 336 videos and 315,826,001 views. It had passed one million subscribers within three months of its launch. Two German patient groups publicly distanced themselves from it as early as 4 June 2019, because they found it misleading and disrespectful.
- Affected teenagers showed similar or identical movements and phrases, which the clinicians could tell apart from Tourette tics.
- The authors see it as the modern form of the motor type of mass sociogenic illness, and as a stress reaction shaped by a culture that rewards being exceptional.
- They report that similar cases were appearing in several countries.
- From the full text: every patient said they had watched the creator's videos before the symptoms began or, in some cases, while they developed. The patients had no direct contact with the creator or with each other; the authors describe the tie as strong identification with him.
- From the full text: some patients also had mild Tourette syndrome. The authors say the new symptoms were still not tics, on six clinical grounds, among them abrupt onset, steady worsening in place of waxing and waning, and mostly complex movements of the arms and body.
- From the full text: about half of the Hannover patients were male. The authors set this against a Canadian clinic's report of roughly nine female patients for each male one, and suggest the sex of the main creator in each country as a possible reason.
- From the full text, on the pandemic: the authors rule out a pandemic-driven worsening of existing Tourette syndrome in their patients. They name heavier social media use during lockdown as a possible reinforcing factor, and in their last section they suppose that eco-anxiety and the pandemic helped trigger the outbreak. The first patient, in May 2019, came before the pandemic.

## Replication and critique
No retraction or correction is listed in the records opened. A published critique exists and the paper drew a formal exchange in the same journal. Conelea and eight co-authors answered with a letter that calls for caution and says the dismissive framing can harm patients and research ([[conelea-2022-call-for-caution]]; Brain, 145(4), e18-e20; PubMed record opened). The letter makes two main scientific objections: key claims rest on commentary and newspaper interviews instead of data, and telling functional tics from Tourette tics is error-prone because the two often occur in the same patient. It adds that the paper gives no data for the pandemic and eco-anxiety as triggers, reads too much into the share of female patients, and names and diagnoses people from videos (whole letter read at OpenAlex, 2026-12-27). The Hannover authors replied on 25 February 2022 (doi 10.1093/brain/awac029; full text opened on 2026-12-26 at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9129092/fullTextXML). The reply gives the first figures from the clinic, all marked as unpublished data: 32 patients analysed so far; an equal split between the sexes, which the authors contrast with the ratio of about 9 to 1 reported elsewhere; Tourette syndrome also diagnosed in 47% of these patients; and maintaining factors, such as extra attention at home, at school or online, in 97%. The 47% bears on the second objection in the letter: by the authors' own count, nearly half of the patients had both conditions. The authors answer that co-occurrence does not remove the distinction, and compare it with epilepsy and non-epileptic seizures. They agree that telling the two apart can be hard for clinicians without experience of tics. They defend diagnosis of movement disorders from video and say they never called the symptoms voluntary or faked. The reply's data statement says it reports no new data, so the four figures cannot be checked. Clinics elsewhere described the same rise in functional tic-like behaviour. An international registry of 10 specialist centres collected 294 patients seen between late 2019 and June 2022; 87% were female and almost 60% said they had seen tic-related social media content ([[martino-2022-functional-tic-registry]], online 2022, abstract read at Crossref). Two of this paper's authors, Müller-Vahl and Fremer, are also on the registry paper, so it is not fully independent; the frontmatter now links the two notes for that reason. The registry's 87% female share differs from the equal split at Hannover. The phenomenon is corroborated; that exposure figure also means about 40% reported no such exposure. The explanation is less settled. What the article itself says about the pandemic is under Key findings. Titles of citing papers show other authors weighing the COVID-19 pandemic and a "Munchausen by internet" model alongside social contagion; those papers were not opened (as of 2026-12-26). A later follow-up from the same clinic ([[hartung-2025-msmi-tic-followup]]) tracked 30 patients for about 26 months; most improved or remitted, and change in daily social media time did not predict outcome. That finding sits awkwardly with a pure exposure account.

## What it changes in the map
It extends behavioural contagion of symptoms from classrooms and factories to audiences of one creator. Physical proximity is no longer a required condition.

## Cards that depend on it
Cited by (generated by tools/dependents.py from the repo's links): cards: `[[parasocial-bonds]]`, `[[social-media-induced-illness]]`; claims: `[[mass-social-media-induced-illness]]`; cases: `[[tiktok-tics-2021]]`; frontier: `[[frontier-pandemic-collective-behaviour]]`, `[[hypothesis-tic-wave-recedes-with-restrictions]]`, `[[review]]`; other notes: `[[bartholomew-2012-mpi-social-network]]`, `[[conelea-2022-call-for-caution]]`, `[[hartung-2025-msmi-tic-followup]]`, `[[hull-2021-tics-tiktok]]`, `[[martino-2022-functional-tic-registry]]`, `[[pringsheim-2021-functional-tic-like-behaviors]]`, `[[radhakrishnan-2022-pediatric-ed-mental-health]]`.
