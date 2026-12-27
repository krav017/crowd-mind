---
id: social-media-lowers-protest-coordination-costs
type: claim
claim: Social media penetration increases protest participation
grade: contested
supporting: [enikolopov-2020-social-media-protest, manacorda-2020-liberation-technology, qin-2024-social-media-china, lorenz-spreen-2022-digital-media-democracy, gonzalez-bailon-2011-protest-recruitment, larson-2019-networks-protest, zhuravskaya-2020-political-effects-internet, boulianne-2020-twenty-years-digital-media, kadivar-2024-online-calls-iran, clarke-2018-launching-revolution, tufekci-2012-tahrir-participation, grechanaya-2026-belarus-telegram-leaders]
opposing: [hassanpour-2014-media-disruption, tufekci-2017-twitter-tear-gas, boulianne-2015-social-media-participation, mateo-2022-belarus-pre-existing-networks, shalizi-2011-homophily-contagion]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-27
librarian_countersign_p8: {date: 2026-12-26, checked: "git diff ebc3b01 read; one reworded sentence in the Enikolopov bullet. The old wording is in git history at ebc3b01 and is not repeated here, since it carried the copied run. New: 10% higher penetration made a protest 4.6% more likely and raised the count of protesters by 19%. Same three figures, same direction and same two outcomes as the old sentence, and it matches the enikolopov-2020 note, Key findings (10% more VK penetration, protest 4.6% more likely, turnout at protests up 19%, published figures from the original specification). The corrigendum figures in the same bullet are unchanged. Lists: 9 slugs exist, all verified true (gonzalez-bailon-2011 reads draft pending the g-k signatures). Units: supporting 6, opposing 2. Grade contested unchanged; history rows through 2026-12-14 present. wording_check offline cross: one 7-token run shared with the Enikolopov full text in the first sentence of the same bullet (the phrase on VK penetration, cities and the year), which predates phase 8. Fixed in place: reworded, same variable, place and year. Re-run after the fix: 0 prose hits.", verdict: minor}
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
  - {date: 2026-12-14, grade: contested, reason: "re-judged after the critique scan read the enikolopov-2020 corrigendum: weak first stage with corrected straight-line distances, strong again with the authors' road-distance fix (F 14.41; protest 0.466 to 0.430, Putin vote 0.152 to 0.100, both significant). Direction holds; fragility noted. Grade unchanged."}
review:
  note: "Text changed by the skeptic on 2026-12-14 to match the corrected enikolopov-2020 note. Returned to draft for a non-skeptic countersign; the librarian signed the earlier text."
  skeptic_fix:
    date: 2026-12-14
    checked: "Corrigendum PDF re-downloaded from the Econometric Society (24 pages): 58 of 625 cities; effective F 10.97 to 0.698 with corrected spherical distances; road-distance fix F 14.41 (Table VIII, col. 1); protest 0.466 to 0.430 (Table VIII); Putin vote 0.152 to 0.100 (Table IX); both called still significant (Section 2). Independence groups re-checked: enikolopov-2020 and zhuravskaya-2020 share enikolopov-petrova; manacorda-2020, qin-2024, gonzalez-bailon-2011, larson-2019, hassanpour-2014 and tufekci-2017 carry no group and have distinct first authors; lorenz-spreen-2022 is a review."
    grade: "contested kept. The corrigendum leaves the direction in place under the authors' fix but shows the instrument is sensitive to controls, which argues against any upgrade."
  countersign:
    date: 2026-12-14
    agent: librarian
    verdict: signed; status verified
    opened:
      - "Corrigendum PDF downloaded from the Econometric Society address recorded in the enikolopov-2020 note (24 pages, pdfinfo). Read: 58 of 625 cities with wrong coordinates (Section 1); first stage 0.1323 to 0.0287 and effective F 10.97 to about 0.698 with corrected coordinates; driving distances give first stage 0.1415 and effective F 14.41 (Table VIII, col. 1); protest 0.466 to 0.430 and Putin vote 0.152 to 0.100, both still significant (Section 2)."
      - "All nine cited notes re-read: enikolopov-2020, manacorda-2020, qin-2024, lorenz-spreen-2022, gonzalez-bailon-2011, larson-2019, zhuravskaya-2020, hassanpour-2014, tufekci-2017."
    confirmed:
      - "Every statement matches its note: 4.6% and 19% from the original specification; Africa 1998 to 2012 with an effect only in downturns; spread between Chinese cities through news of events elsewhere; 496 articles with no pooled effect; recruitment through ties without a net platform effect; Cairo dispersion after the 2011 shutdown; fast but fragile mobilisation."
      - "Lists right. Groups right: enikolopov-2020 and zhuravskaya-2020 share enikolopov-petrova and the text says the review is not independent; the other seven carry no group and have distinct first authors. Contested is justified: no replication, meta-analysis or large preregistered study, and the main instrument is sensitive to one control choice. Grade not touched."
skeptic_fix_p8:
  date: 2026-12-26
  agent: skeptic
  triage:
  - 'work/cross-triage-rest.md, item R5: line 36, second row, class reword. The first row for that line (instrument sentence) is classed generic and is left.'
  opened:
  - 'library/frontier-2020s/enikolopov-2020-social-media-protest.md, Method and Key findings read as they stood on 2026-12-26 (verified: true): 10%, 4.6% and 19% from the original specification.'
  changes:
  - 'Why this grade, Enikolopov bullet, second sentence: a 15-token run shared with the source abstract reworded from the note. The three percentages and the words "published specification" are unchanged.'
  grade_effect: 'none; contested stands. No changelog row.'
  status_change: 'verified to draft; reviewer_agent cleared; needs the librarian countersign.'
carryback_p8: {date: 2026-12-27, added: [boulianne-2020-twenty-years-digital-media, boulianne-2015-social-media-participation, kadivar-2024-online-calls-iran, clarke-2018-launching-revolution, tufekci-2012-tahrir-participation, grechanaya-2026-belarus-telegram-leaders, mateo-2022-belarus-pre-existing-networks, cheng-2022-total-mobilization-from-below, shalizi-2011-homophily-contagion], thin_lines_changed: 3, note: "cheng-2022 in the body only: it reports revived networks, not a platform effect on turnout"}
---
## Why this grade

Three causal studies by separate teams agree on direction. Each measures something different, and none replicates another.

- [[enikolopov-2020-social-media-protest]] uses an instrument for how widely VK was used in each Russian city in 2011. In the published specification, 10% higher penetration made a protest 4.6% more likely and raised the count of protesters by 19%. One instrument, one country, one wave. The authors' 2023 corrigendum, now read in full, found wrong coordinates for 58 of 625 cities, which broke two distance controls. With corrected straight-line distances the instrument goes weak: effective F about 0.7, against 10.97 before. Their preferred fix uses road distances instead. That gives an effective F of 14.41, and the protest coefficient moves from 0.466 to 0.430 and the 2012 Putin-vote coefficient from 0.152 to 0.100, both still significant (corrigendum, Section 2, Tables VIII and IX). The direction survives, but the estimate now depends on a control choice made by the authors after the error, and no outside team has re-run it.
- [[manacorda-2020-liberation-technology]] studies mobile phone coverage in Africa from 1998 to 2012. Coverage raised protest only in economic downturns. This is phones, mostly before social media.
- [[qin-2024-social-media-china]] finds that microblogs spread protests and strikes between Chinese cities. The channel is news of events elsewhere, not explicit organising.

[[lorenz-spreen-2022-digital-media-democracy]] reviews 496 articles and finds digital media use goes with more political participation. It pools no effect size; an outside team rebuilt its figures and added 110 newer papers, and the direction held (recorded in that note). Two meta-analyses by one author cover the same wide ground. [[boulianne-2020-twenty-years-digital-media]] finds a positive link between digital media use and participation that grew over 20 years of surveys in 50 countries. [[boulianne-2015-social-media-participation]] finds that over 80% of coefficients were positive, that only half reached significance, and that panel studies showed the link less often. Both count broad civic and political acts, not street protest, and neither shows cause. [[gonzalez-bailon-2011-protest-recruitment]] and [[larson-2019-networks-protest]] show how recruitment runs through network ties. They do not show that the platform added protesters. [[zhuravskaya-2020-political-effects-internet]] shares authors with the Russian study and is not independent.

Four studies of single uprisings lean the same way without a causal design. In Iran in the winter of 2017 to 2018, an Instagram call that named a district and a day went with larger protest there, by about 31 people ([[kadivar-2024-online-calls-iran]]). In Egypt, platforms helped to recruit for and run the opening protest of 25 January 2011 ([[clarke-2018-launching-revolution]]), and among people who went to Tahrir, social media users were likelier to have come on the first day ([[tufekci-2012-tahrir-participation]]). Those two rest on similar survey evidence and are not fully independent. In Belarus, posts by the big Telegram channels came before rises in protest, while ordinary chats mostly followed them ([[grechanaya-2026-belarus-telegram-leaders]], abstract only).

Against, or limiting:

- [[hassanpour-2014-media-disruption]] argues that a sudden blackout can help a revolt spread. It finds that Egypt's 2011 shutdown dispersed protest across Cairo, away from Tahrir Square. Connectivity is not needed to sustain a revolt, and full connectivity may hold one back. One shutdown, in an uprising already under way; the measure is dispersion, not total turnout.
- [[tufekci-2017-twitter-tear-gas]] argues that fast digital mobilisation produces large but fragile movements.
- [[mateo-2022-belarus-pre-existing-networks]] finds that Belarusian towns which rose first already had active opposition networks. Hong Kong in 2019 shows the same pattern: networks left from 2014 were revived by a threat ([[cheng-2022-total-mobilization-from-below]]). Platform activity may then mark readiness, not create it.
- [[shalizi-2011-homophily-contagion]] shows that observational network data cannot, without strong assumptions, tell influence from the likeness of connected people. That limits the recruitment studies above.
- The Russian study also found more pro-government support. The African study found an effect only in downturns. The effect needs existing grievance.

Why not solid: no replication, meta-analysis or preregistered study of protest turnout. The Boulianne meta-analyses pool survey correlations on a wider outcome, so they do not fill that gap. The three causal studies cover different technologies and outcomes, and the strongest of them turns out to be fragile to one control choice. Why not dead: the direction is consistent across independent designs, and the Russian estimate holds under its authors' corrected specification.

## What would change the grade

Up to solid: a replication of the Russian instrument design in another country and protest wave, or a meta-analysis of the natural-experiment studies with a pooled effect and a bias test.

Down: an outside re-analysis of the Russian data finds that the road-distance fix is not defensible and the instrument stays weak under reasonable controls. Or new causal studies in several countries find no effect on turnout once grievance is controlled.

Narrowing: if later work keeps finding spread between places but not higher turnout per place, the claim should be restated as diffusion, not participation.
