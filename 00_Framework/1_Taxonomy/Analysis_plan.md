# Analysis plan for the cross-case comparison

As of 2026-12-28 · Niels · Folder `00_Framework`, v1.1

This file says how the coded cases are compared: which role each part of the framework plays, which relations the comparison asks about, and how the counts are made. The taxonomy itself is in `1_Taxonomy/Taxonomy.md`, the coding rules in `2_Coding/Coding_guide.md`. The coded values are collected in `2_Coding/Coding_results.csv`. The comparison is the basis for the answer to the research question (TU11, slide 7).

## Roles in the analysis

Every dimension and profile field has one role in the explanation we are after. Design and use are expected to shape the change, the enablers are what the organization set up for it, and the effects are what we want to explain. Three effects are recorded in the profile: customer role, the one effect outside the organization, and workforce effect and direction of work change, which the sources rarely report. The A3 figure marks each role with a color.

| Role | Question | Dimensions | Profile fields |
| --- | --- | --- | --- |
| Context | Where and why? | – | Segment and country, trigger, intended outcome |
| Design · explanatory | Which AI, used how? | T1, T2, U1–U4 | Data basis, technique and GenAI |
| Enabler · mediating | What was set up for it? | C4 | – |
| Effect · to be explained | How does the organization change? | C1, C2 | Customer role, workforce effect, direction of work change |
| Outcome | What came out of it? | – | Reported impact, main challenge |
| Evidence | How sure are we? | – | Evidence level, scale and outlook |

The application area has no role: it groups the cases. The comparison can show what occurs together, not prove causes.

## The comparison grid

- **Rows and columns:** the four application areas are the rows, the nine dimensions the columns (the grid at the bottom of the A3 figure). Each case counts in one row, its area, and in every column.
- **Cells:** for each area and dimension, how many of its five cases take each characteristic, for example "Area 3, C1: task level 2 of 5".
- **Source of the counts:** the counts are computed from `2_Coding/Coding_results.csv`, not by hand.

## How the counts are made

1. **Base n = all 20 cases** (5 per area). "Not reported", "none reported" and "not applicable" are counted and shown as values of their own; they are not dropped from the base. A table may add a second line with the cases that have a value, if it says so.
2. **Exclusive dimensions:** the counts of a dimension add up to n.
3. **Non-exclusive dimensions (U4, C2, C4):** a case counts once for each characteristic that applies. The counts read as "x of n cases" and can add up to more than n.
4. **Ordinal dimensions:** U2 and C1 are ordinal; U3 is ordinal from pilot to partial rollout to live at scale ("scaled back or stopped" and "not reported" stand outside this order). Ordinal dimensions may be summarized by their order, for example "C1 reaches process level or above in x of n cases". In U2, U3 and C1, "not reported" stands outside the order and is shown separately.
5. **Threshold on the coded values:** the rule of at most 5 of 20 "not reported" per dimension applies to the coded values, not only to the screening. If a dimension exceeds it after coding, it moves to the case profile, as C3 and C5 did. This is most likely for C2, which sits exactly at 5 in the screening (`Open_decisions.md`).
6. **If C2 moves to the profile:** the relations that involve C2 are no longer counted across the 20 cases. They are described case by case, like the relations with workforce effect and direction of work change. That concerns seven of the 13 relations in the first table below, including "Areas compared" for C2.
7. **Flags:** values marked as provisional in the coding (for example "U4 inferred", "Live*", "same passage as …") are counted, and each table says how many of its values carry such a flag (`2_Coding/Coding_guide.md`, section "Provisional rules"). **Proposal, not decided:** relations that involve U4 are shown once with and once without the values flagged "U4 inferred", because rule P2 derives such values partly from what the AI does, which is close to U2.

## Relations for the cross-case comparison

The taxonomy describes the cases; the comparison asks how the dimensions go together. Each relation is one question for the cross-case comparison. Relations between dimensions are compared across the 20 cases; relations with workforce effect or direction of work change are described case by case, because most sources are silent on them. The A3 figure draws the main ones: design and use are expected to shape the change, the enablers enable the effects, and the change can reach customers.

| Relation | Links | Question for the comparison |
| --- | --- | --- |
| Technology shapes change | T1, GenAI flag → C1, C2, C4 | Do GenAI assistants change organizations differently than analytics, prediction or robotics? |
| Who is affected | U1 → C1, C2 | Does customer-facing AI change processes, and employee-facing AI the content of tasks? |
| Division of labor shapes roles | U2 → C2 | Does "AI proposes" go with tasks shifting within roles, and "AI acts" with oversight roles or redeployment? |
| Make or buy | T2 → C4 | Do in-house builds come with dedicated AI teams and vendor products without them? |
| Maturity and depth | U3 → C1 | Do cases live at scale show deeper change than partial rollouts? The shortlist holds no pilot and no scaled-back case. |
| Goal and change | U4 → C1 | Do innovation goals go with new offerings, and automation goals with change at task or process level? |
| Enabler vs. effect | C4 → C1, C2 | Which changes were prerequisites (teams, governance, training) and which consequences (new roles, self-service)? |
| Change reaches customers | C1, C2 → customer role | Does change inside the organization shift tasks to customers, for example self-service or bots? |
| Before vs. after | trigger → C1, C2, C4 | What actually changed compared to the starting point? |
| Expected vs. achieved | intended outcome ↔ reported impact | Were the stated goals met, exceeded or missed? |
| Benefits vs. downsides | reported impact ↔ main challenge | Do sources report both sides or only successes? |
| Trust in results | evidence level → outcome fields | How much weight does a reported outcome get? |
| Areas compared | application area × all dimensions | Do the four areas differ, for example in how deep the change goes (C1) or whose work changes (C2)? |

**Described case by case.** These relations involve the profile fields workforce effect and direction of work change. Where the sources report them, the analysis describes them per case; it does not count them across cases.

| Relation | Links | Question, where the sources report it |
| --- | --- | --- |
| Automation and jobs | U2 → workforce effect | Does "AI acts" go with fewer jobs, hires or working hours? |
| Goal and jobs | U4 → workforce effect | Do automation goals go with fewer jobs? |
| Roles vs. numbers | C2 → workforce effect | Do new roles and redeployment go with fewer jobs or with kept headcount? |
| Automation and quality of work | U2 → direction of work change | Does a more autonomous AI enrich the remaining work or narrow it? |
| Enablers and work | C4 → workforce effect, direction of work change | Do training and new teams go with kept staff and richer work? |

**One passage, one side.** Where the same passage supports both sides of a relation (for example 01-Kroger: T2, U4, C1 and C4 from the same two statements; 04-JD.com: U4 innovation and C1 offering), the coding marks it, and the relation leaves that case out or reports it separately. This is a proposed rule (`2_Coding/Coding_guide.md`, "Provisional rules"; `Open_decisions.md`).

## What the counts can and cannot show

The shortlist was selected for variety and for documented change (`3_Cases/Final_shortlist.md`, "Limitations"). The counts therefore describe the 20 cases, not how common something is in retail. The comparison evaluates how the dimensions go together within the cases; it cannot show whether sourcing, maturity or value logic cause change, nor how often AI leaves work unchanged.
