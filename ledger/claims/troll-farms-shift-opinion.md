---
id: troll-farms-shift-opinion
type: claim
claim: Foreign troll farms and bot networks measurably shifted voters' opinions
grade: contested
supporting: [ruck-2019-ira-twitter-polls]
opposing: [eady-2023-ira-exposure-2016, bail-2020-ira-twitter-attitudes, gonzalez-bailon-2021-bots-less-central]
status: draft
author_agent: skeptic
reviewer_agent:
last_checked: 2026-12-20
grade_history:
  - {date: 2026-12-13, grade: contested, reason: "seed grade from the build brief"}
skeptic_fix_r7:
  date: 2026-12-20
  trigger: "Red-team round 7 on bail-2020: individual-level absence statements were wider than the search. Dutta, Hanscom, Zhang, Han and others 2021 (Proceedings of the ACM on Human-Computer Interaction, CSCW, doi 10.1145/3449164) reports behaviour change after first IRA contact."
  changes:
    - "Opening paragraph: 'The best direct tests found no shift' narrowed to attitudes and vote, the outcome this claim is about."
    - "Bail bullet: the 6 measures are named as attitudes and behaviour, as the bail-2020 note states."
    - "Absence line: 'no individual-level study that reports a measurable shift' was too wide, because Bail's measures include behaviour and Dutta 2021 reports a behaviour shift. Narrowed to the library and to attitudes or vote, with a (searched: ...) list, and Dutta named as an outside find with its design limits."
  grade_effect: "none. Dutta measures tweet volume, sentiment and candidate mentions, not opinions, in a before-and-after comparison of contacted users with no randomization, read as an abstract only. It is not support for opinion change. contested stands."
  checked: "https://api.openalex.org/works/doi:10.1145/3449164 (200) opened 2026-12-20: title, seven authors, 2021, PACM HCI; abstract rebuilt; is_retracted false. bail-2020-ira-twitter-attitudes note re-read: 6 measures of political attitudes and behaviour. No sentence in this file said that only two individual-level tests exist; 'The two attitude studies' (Eady, Bail) is a count of the library's attitude studies and is kept."
  status_change: "verified to draft; reviewer_agent cleared for librarian countersign"
---
## Why this grade

The seed grade stands, but it sits at the bottom of contested. The best direct tests found no shift in attitudes or vote. The only positive evidence on opinion is one aggregate correlation.

Against the claim:
- [[eady-2023-ira-exposure-2016]] linked survey panels to respondents' own Twitter feeds in 2016. Exposure to Russian accounts was concentrated: 1% of users accounted for 70% of exposures, mostly strong Republicans. Domestic media and politicians swamped it. No meaningful link to change in attitudes, polarization or vote.
- [[bail-2020-ira-twitter-attitudes]] followed 1,239 partisan Twitter users in late 2017. Interaction with troll accounts did not substantially change any of 6 measures of political attitudes and behaviour over one month.
- [[gonzalez-bailon-2021-bots-less-central]] found bots less visible than verified accounts in two protest events. This bounds reach, not persuasion.

The two attitude studies come from different teams with different data and periods. Both are observational.

For the claim:
- [[ruck-2019-ira-twitter-polls]] found that weekly re-tweets of troll content came one week before moves in one candidate's polls. About 25,000 extra re-tweets predicted a one percent rise. This is a time-series correlation on aggregate data. Campaign events could drive both series; the authors note the tweets tracked major political events.

Not evidence of opinion change: [[ferrara-2016-rise-social-bots]] is a review that raises alarm about capability. [[monsted-2017-twitter-bots]] shows bots can spread a hashtag. [[schroeder-2026-ai-swarms]] is a forecast about future AI swarms.

Why not dead. The nulls cover one platform, direct exposure and survey samples that cannot detect very small effects. Facebook and Instagram, indirect routes through news coverage, and elections outside the United States are untested in these sources. Bail and colleagues say their data cannot settle 2016. The general claim is unproven, not refuted. Narrowed to Twitter exposure in 2016, it is close to dead.

No individual-level study in the library reports a measurable shift in attitudes or vote (searched: OpenAlex, 2026-12-13; the notes eady-2023-ira-exposure-2016, bail-2020-ira-twitter-attitudes, gonzalez-bailon-2021-bots-less-central, ruck-2019-ira-twitter-polls). Outside find, not in the library and not support: Dutta, Hanscom, Zhang, Han and colleagues (2021, CSCW, doi 10.1145/3449164; abstract opened on OpenAlex 2026-12-20) compared Twitter users' behaviour in the year before and after first contact from an IRA account. They report significant changes on most measures, such as tweet count, sentiment and mentions of the two 2016 candidates, and larger changes for users who engaged with the IRA. That is behaviour, not opinion, from a before-and-after design without randomization.

## What would change the grade

Up to solid:
- Two independent studies with individual-level exposure data, one preregistered or a replication, that find attitude or vote change tied to troll or bot content.
- A platform experiment that removes foreign coordinated accounts for a random set of users and finds a shift.

Down to dead:
- A third independent null on another platform, such as Facebook or Instagram, or a null from another country's election.
- A reanalysis showing the correlation in Ruck and colleagues disappears once campaign events are controlled.

Needed in the library: any study of troll exposure on Facebook or Instagram; the critique literature on bot-detection error.
