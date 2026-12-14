# How our framework came about

As of 2026-12-13 · Niels · Folder `00_Framework`, v1.0 · Data Economy project group: AI and data science in B2C retail

This document traces how our framework developed, from the five bottom-up lists to the final taxonomy with nine dimensions. It records each step, the decisions taken and the reasons for them. It is a dated record; the current framework is in `1_Taxonomy/Taxonomy.md`, and `1_Taxonomy/Taxonomy_plain_words.md` explains it for newcomers. Intermediate versions, review reports and meeting notes are not in this folder; Niels keeps them.

## The result in brief

The framework has three parts:

- **Taxonomy:** 9 dimensions with 43 characteristics in three groups. Technology: T1 AI function, T2 Sourcing. Use: U1 Primary user, U2 Human role and level of automation, U3 Maturity, U4 Value logic. Organizational change: C1 Level of change, C2 Roles, C4 Organizational enablers.
- **Case profile:** 12 fields in three blocks (AI details, starting point, results). They are recorded for every case but not used to classify cases.
- **Grouping variable:** the application area, after Oosthuizen et al. (2021). It sorts the cases but is not a dimension.

The A3 figure "Framework at a glance" shows all three parts on one page.

## Timeline

| When | Step | Result |
| --- | --- | --- |
| 14 Nov | Team meeting: each person derives dimensions from their own cases | – |
| 14–16 Nov | Five bottom-up lists | 97 concepts |
| 17 Nov | First merged draft, a proposal for the group | v0.1: 8 dimensions plus case profile |
| 21–22 Nov | Literature search and full reading of 12 papers | 28 top-down candidate dimensions |
| 22 Nov | Draft revised | v0.2: 9 dimensions |
| 22–29 Nov | Draft merged with the top-down candidates | v0.3: 20 dimensions |
| 29 Nov | Max's systematic aggregation of the five lists adopted | v0.4: 9 dimensions, bottom-up only |
| 29 Nov | Long version rebuilt, then cut | v0.5: 20 → v0.6: 11 → v0.7: 8 dimensions |
| end of Nov | Two final candidates and a plain-words overview | Version A (11) and version B (8) |
| by 4 Dec | Group chooses version A; taxonomy, plain-words overview and A3 figure finished | Final version, 11 dimensions |
| 4–8 Dec | Shortlist criteria, screening of all longlist cases, independent review | Provisional shortlist |
| 13 Dec | Group decisions on the shortlist | Final shortlist; C3 and C5 move to the profile → 9 dimensions |

All intermediate versions (v0.1–v0.7) and the lists of bottom-up and top-down dimensions are kept in a working document by Niels; the PDFs of versions A and B from late November are kept unchanged as a record. Neither is in this folder.

## 1 Setting and method

- **Research question (set by the course):** How do organizations in context X change due to the adoption of AI & data science? Our context X is B2C retail.
- **Cases:** a longlist in the four application areas of Oosthuizen et al. (2021). It was planned with 10 cases each in knowledge and insight management (Max), inventory management (Vrundavati) and operations optimization (Sushanth), and 20 in customer engagement (Gauri, Niels). The longlist now holds 57 cases.
- **Method:** taxonomy development after Nickerson et al. (2013), extended by Kundisch et al. (2022) (`4_Method_and_course/Method.md`). We started bottom-up (empirical-to-conceptual), because the purpose is descriptive and the course asks for a bottom-up start (TU05). At least one top-down round (conceptual-to-empirical) was to follow.
- **Meta-characteristic:** the first draft (15 Nov) named two parts: (a) how a use case is designed, and (b) how its adoption changes the organization. A revision the same day widened part (a) to "designed and deployed". `1_Taxonomy/Taxonomy.md` holds the wording that fits the final taxonomy; `Method.md`, §3.2, holds the original wording.
- **Ending conditions:** Nickerson's objective and subjective conditions. "Concise" is oriented on 7 ± 2 dimensions. The number goes back to Miller (1956) and reached us through Nickerson et al.; it is a rule of thumb, not a hard limit.
- **Proposals for the group:** the application area as a grouping variable rather than a dimension, and a rule for "not reported" (20 % was first suggested as an example value). Both were settled later.

The original plan foresaw a top-down iteration and a confirmation round over all 50 cases by 24 November. In practice the dimensions were derived from the case descriptions and the literature. The coding of the 20 shortlist cases is the first full classification, and the ending conditions are checked after it.

## 2 Bottom-up: five lists (14–16 Nov)

On 14 November the team agreed that each person derives dimensions from the cases of their own area. This produced five lists with 97 concepts. All use the same format (dimension, concept, what it captures, with case examples).

| Person | Area | Concepts | Particular focus |
| --- | --- | --- | --- |
| Max | 1 Knowledge and insight management | 18 | Context chain (initial situation, trigger, expectations); relations between concepts, such as the main chain, expected vs. achieved, enabler vs. effect |
| Gauri | 4 Customer engagement | 21 | The customer side: pain points, personalization, proactiveness, journey stage, privacy and trust; few concepts on organizational change |
| Niels | 4 Customer engagement | 14 | Human role, tasks, roles, structure, governance, offering and business model |
| Sushanth | 3 Operations optimization | 20 | Operational process and setting, physical vs. software layer, expected vs. achieved |
| Vrundavati | 2 Inventory management | 24 | Decision supported, planning granularity, centralization and standardization, decision rights, data and system consolidation |

Four of the five lists group their concepts as context, technology, use and organizational change; three add outcome. Besides the lists, the group's case workbook (built by Vrundavati) holds a coding scheme with value lists, among them the 23 sub-categories of the application areas. It served as a source for answer lists.

## 3 First merge: v0.1 and v0.2 (from 17 Nov)

**v0.1** merged the inputs in three steps: (1) hierarchy: concepts with the same meaning form one family; (2) priority for the research question; (3) does the family separate cases we want to compare? The result was 8 dimensions in two perspectives:

- Design and deployment: D1 AI function, D2 Primary user, D3 Human–AI division of labor, D4 Sourcing, D5 Maturity
- Organizational change: C1 Level of change, C2 Roles and jobs, C3 Organizational enablers

Four choices from v0.1 lasted to the end:

- **D1 asks what the AI produces, not which technique it uses.** Techniques overlap within one case; the function is closer to the work that changes. Technique and GenAI go to the profile.
- **C1 is ordinal.** It codes the depth of change at the highest level evidenced; offering and business model is its top level.
- **Context and outcome go to a case profile.** Trigger, objective, data basis, reported impact, challenges, evidence and segment and country are recorded for every case but are not dimensions. Max's relations, such as expected vs. achieved, still work with profile fields.
- **The application area is a grouping variable.**

v0.1 listed open decisions for the group: data basis and intended outcome in the taxonomy or the profile; the rule for "not reported" in the change dimensions; offering inside C1 or separate; splitting employees in D2; and 33 characteristics, above Mayring's rule of thumb of 10–30.

**v0.2** (9 dimensions, 39 characteristics) came from a closer look at the inventory-management concepts in Vrundavati's list:

- Centralization became a new dimension C4 "Decision locus" (decision in drafting).
- Decision rights were assigned once: between human and AI to D3, between teams to C4. C3 kept only the rules for AI use.
- C3 now separated a dedicated AI unit from a cross-functional team and gained "data and system foundation".
- C2 counted fewer working hours, not only fewer jobs. D2 separated front-line staff from specialists and planners.

## 4 Top-down: twelve papers (21–22 Nov)

The literature search followed three approaches: papers that fit the draft framework, papers per area based on our cases, and papers for all areas together. Each approach was capped at three to five papers, with quality before quantity. Twelve papers were chosen and read in full; the reading notes are in `5_Literature/Reading_notes_top-down.md`.

| Role | Paper | What it contributes |
| --- | --- | --- |
| Core | Venkatraman (1994) | Five levels of IT-enabled transformation; adds internal integration and network redesign to C1; levels describe depth, not stages |
| Core | Cao (2021) | Value creation logics (automation, hyper-personalization, complementarity, innovation) and data strategies (e.g., acquisition); method close to ours (54 retailers, secondary data) |
| Core | Huang & Rust (2018) | AI replaces tasks before whole jobs; grounds the grading of role change |
| Moved up | Winkelhaus et al. (2021) | Supporting and replacing as separate axes; work can become richer or narrower |
| Complement | Larivière et al. (2017) | Technology augments, substitutes or networks; new employee and customer roles |
| Complement | Parasuraman et al. (2000) | Confirms AI function and level of automation |
| Complement | Guha et al. (2021) | Degree of customer contact; ethical concerns |
| Context | Fildes et al. (2022) | Reality check for Area 2: planners still adjust forecasts; evidence for ML gains is often weak |
| Context | Wixom & Ross (2017) | Improving, wrapping and selling data |
| Context | Alavi et al. (2024) | GenAI and knowledge processes; risk that junior staff are bypassed |
| Back | Hübner et al. (2013) | Planning matrix for grocery retail; area-specific |
| Back | Mikalef & Gupta (2021) | AI capability of the whole firm; hard to code per use case |

The papers yielded 28 candidate dimensions in three groups: design and deployment (12), value and strategy (5) and organizational change (11). Four further features were meant for the profile from the start. The most promising new candidates were the role of technology toward employees, value logic, direction of work change, customer role and the extended level of change.

**v0.3** combined v0.2 with the top-down candidates: 20 dimensions (11 on design, 9 on change) with 80 characteristics. Four rules decided where a candidate went:

- Same question as a bottom-up dimension: the dimension stays and the literature adds characteristics, e.g., "acquired" in sourcing.
- New question: a new dimension.
- Feature of the firm, not of the use case: the profile (e.g., cost vs. quality leadership, business model type, channel).
- Characteristic from the literature without a case yet: marked C→E (conceptual-to-empirical).

The long versions were allowed to exceed 7 ± 2, because the cut came afterwards.

## 5 Max's aggregation and the bottom-up rebuild: v0.4 (29 Nov)

Max proposed a systematic aggregation of the five lists (group Google Doc "Data Economy Framework"):

1. Pool all 97 concepts with an ID (M, G, N, S, V plus number).
2. Write a guiding question for each concept; split concepts that ask several questions. This gave 106 units.
3. Cluster units with the same guiding question.
4. Check each cluster against four criteria: K1 cross-category, K2 grounding (in at least two lists or required by the research question), K3 relevance (describes or explains change), K4 parsimony.
5. Order the concepts in dimensions.

The result was 17 concepts in five groups: context, technology, use, organizational change and outcome. In content it largely matched v0.2. The differences lay in what belongs in the taxonomy, how finely change is split and where decision rights sit.

**Adopted from Max:**

- His procedure and mapping table as the documented derivation, plus a fifth test, K5 discrimination: does the dimension separate the cases we want to compare?
- Workforce effect as a dimension of its own. Roles (C2) became non-exclusive, and the old "dominant effect" rule was dropped.
- His guiding question for automation ("How far does the AI act on its own?") and his anchor cases. "AI informs" stayed for the analytics cases of Area 1.
- Sourcing: the two in-house values merged; "acquired" a characteristic of its own.
- Standardization belongs to process change (C1), not to the decision locus.
- The group headings technology, use and organizational change.

**Kept from our draft:** context and outcome in the profile; AI function instead of technique; training as an enabler rather than part of roles (Max's own relation "enabler vs. effect" supports this); offering and business model as the top level of C1; data and system work as an enabler; for privacy, rules the company sets for the use case count as governance, standard safeguards go to the profile.

**Decision locus merged into C1** (decision in drafting). For a separate dimension: organization theory treats centralization as its own structural axis. Against it: only ALDI SÜD and Croma showed a shift, it came from one list, and Venkatraman places centralization in process redesign. Centralization and standardization are now coded at C1 process level, with a note on which applies.

**v0.4:** 9 dimensions with 37 characteristics. Technology: T1 AI function, T2 Sourcing. Use: U1 Primary user, U2 Human role and level of automation, U3 Maturity. Organizational change: C1 Level of change, C2 Roles, C3 Workforce effect, C4 Organizational enablers.

## 6 The cut: v0.5 to versions A and B (29 Nov – end of Nov)

**v0.5** rebuilt the long version on v0.4: 20 dimensions with 77 characteristics. Value logic became U4 under Use rather than a group of its own: under Max's rule a group needs at least two dimensions, and a context group would have held only value logic.

The cut aimed at 9 and at most 12 dimensions (agreed on 29 Nov), using K1–K5. Nothing was deleted: what failed moved to the profile or became a coding note.

**v0.6** (11 dimensions, 47 characteristics):

- Overlaps became coding notes: type of intelligence (at T1), role of technology (at U2), customer contact (at U1), affected experience level (at C2), ownership (at C4).
- Decision horizon and value logic moved to the profile; type of service went to the customer-engagement notes.
- Direction of work and skill shift merged into C5 "Direction of work change"; customer role became C6.

**v0.7** (8 dimensions, 36 characteristics, 29 Nov) removed three clear candidates:

- T2 Sourcing and U3 Maturity fail K3: they may explain change but are not change themselves.
- C6 Customer role fails K5: outside areas 3 and 4 almost every case would read "unchanged".

Sourcing and maturity went to the profile, customer role to the notes for the customer-engagement area. Since maturity was no longer a dimension, a new rule said that C1–C5 code only change that has already happened.

**The key question for the group:** should the taxonomy only describe change, or also what may explain it, as Max's K3 allows? The answer decides T2, U3 and U4 together. Customer role does not depend on it; the coding decides whether it separates cases.

**Two final candidates** followed, each as its own document, together with an overview in plain words:

- Version A, 11 dimensions: T1, T2, U1–U4, C1–C5 (49 characteristics)
- Version B, 8 dimensions: sourcing, maturity and value logic in the profile

Max asked what difference it makes whether something is a dimension or a profile field. The answer went into the overview: both are recorded for every case. Only dimensions have fixed answers with coding rules, count toward 7 ± 2 and are used to classify and compare cases; profile fields describe and give background.

The profile was then slimmed to 11 fields: ten core fields, including the application area, plus customer role. Strategic emphasis, business model type, channel, decision horizon and the area-specific notes were dropped, because no comparison needs them. Customer role became a profile field of its own, so that it can return as a dimension if the coding shows that it separates cases. In the final figure the application area stands apart as the grouping variable, which leaves ten profile fields; workforce effect and direction of work change made it twelve on 13 December.

**Group decision: version A.** The group kept sourcing, maturity and value logic, because they may help explain why organizations change differently, e.g., whether in-house builds come with their own AI teams. The price is more coding effort and more than 7 ± 2 dimensions.

## 7 Finishing the framework (late Nov – early Dec)

- **Roles in the analysis.** All dimensions describe, but they play different roles. Design and use (T, U) are expected to explain the change; the enablers (C4) mediate; the effects (then C1–C3 and C5) are what we want to explain. The profile adds context, outcome and evidence. The comparison can show what occurs together, not prove causes.
- **A3 figure "Framework at a glance".** Developed over several rounds: each of the six roles has a color; the profile is split into AI details, starting point and results; technology and use share one frame with the arrow "expected to shape" toward organizational change; enablers point to the effects.
- **Application area in the figure.** A comparison grid (areas as rows, dimensions as columns) shows why the area is a grouping variable: it was fixed when we collected the cases, so as a dimension it would only repeat the case selection.
- **Exclusive and non-exclusive dimensions.** Exclusive (one answer per case) is the rule after Nickerson et al. U4, C2 and C4 are non-exclusive: several answers hold at once and the sources do not rank them. Their counts read as "x of n cases". The figure marks them with a dotted outline.
- **How the comparison table is filled.** Each case counts in one row (its area) and in every column; the counts are computed from the coding table.
- **A gap in the rules.** What C2 and the other change fields take when C1 is "no direct work change" was noted as open.
- **The taxonomy document and the plain-words overview** were brought to this state on 4 December.

The group reported both stages in the course forum: the bottom-up and top-down derivation, and then the final framework with the case selection.

## 8 Shortlist and the final nine dimensions (4–13 Dec)

The course asks for criteria to select cases from the longlist (TU07, slides 7–8); 20 cases were named in class. The group used two criteria:

- **S1 Explanatory power for T2, U3 and U4.** The sources must report these three and the organizational change. The 20 cases need minimum variety in them: at least three characteristics with at least two cases each, where the longlist has them. Without pilots (decision of 13 December), U3 has only two characteristics left. C1 must show at least three levels, and the change dimensions may not have too many "not reported".
- **S2 Even distribution:** five cases per area.
- **Guardrails:** minimum variety, not equal shares; no case is picked because it confirms an expected relation. Frequencies in the shortlist therefore do not show how common something is in retail (diverse-case selection, Seawright & Gerring, 2008).

All 57 longlist cases were screened (`3_Cases/Shortlist_screening_record.md`), and an independent review checked the result (18 findings; report kept by Niels). A brief prepared the group meeting.

**Group decisions of 13 December** (`3_Cases/Final_shortlist.md`):

- No pilot cases: Magnit and Chewy left the list, Kotsovolos and JD.com (JIMI) came in.
- Threshold for "not reported": at most 5 of 20 cases (25 %). C3 workforce effect (17 of 20) and C5 direction of work change (11 of 20) exceed it and moved to the profile. C2 stays, exactly at the limit (5).
- "No direct work change" follows a strict rule; changes in the team that builds or runs the AI count only if the AI takes over work this team did for the business before.
- Each person settles the source conflicts of their own cases before coding. Case IDs combine area number and company name, e.g., 04-Ocado.

**Consequences for the framework:**

- 9 dimensions with 43 characteristics; the codes stay, so C4 follows C2.
- The profile has 12 fields; relations with workforce effect or direction of work change are described case by case.
- Anchor examples now use shortlist cases. Characteristics without a shortlist case are marked "longlist only": pilot and scaled back (U3), internal integration (C1), redeployment and reskilling (C2).

## Decision log

| When | Decision | By | Reason |
| --- | --- | --- | --- |
| 14 Nov | Each person derives dimensions from their own cases | Group | Bottom-up start, as the course suggests |
| 17 Nov | AI function instead of technique; C1 as ordinal depth; context and outcome in a profile; area as grouping variable | Drafting | Function is closer to the changing work; keeps the taxonomy focused on design and change |
| 22 Nov | Decision locus as its own dimension (C4) | Drafting | Centralization is change in where decisions are taken |
| ~22 Nov | Merged versions may exceed 7 ± 2 before the cut | Drafting | 7 ± 2 is an orientation, not a limit |
| 29 Nov | Max's procedure, K1–K4, plus K5 | Drafting | Traceable derivation of every unit |
| 29 Nov | Workforce effect as its own dimension; roles non-exclusive | Drafting | Role change and job numbers occur independently |
| 29 Nov | Decision locus merged into C1 process level | Drafting | Thin evidence, one list; Venkatraman places it in process redesign |
| 29 Nov | Cut to 9–12 dimensions; then sourcing, maturity, customer role removed | Drafting | K3 and K5; result: version B with 8 |
| end of Nov | Profile slimmed; customer role a profile field of its own | Drafting | No comparison needs the dropped fields |
| by 4 Dec | Version A with 11 dimensions | Group | Sourcing, maturity and value logic may explain change |
| 4–5 Dec | Shortlist criteria S1 and S2 | Drafting, then group | The three explanatory dimensions need variety in the cases |
| 13 Dec | No pilots; threshold 5 of 20; C3 and C5 to profile; strict rule for "no direct work change"; new case IDs | Group | Too many gaps in C3 and C5; clear coding |

"Drafting" means decisions Niels took while drafting the versions with Claude; the group confirmed the result by choosing version A and by the decisions of 13 December.

## Still open (as of 13 Dec)

The current list of open points, with who decides and by when, is in `Open_decisions.md`.

Next steps as of 13 December: Max, Vrundavati, Sushanth and Gauri code the five shortlist cases of their area, Gauri taking over Niels's Area 4 cases; case analysis on 15 December, cross-case comparison on 22 December, presentations in January (Niels presents introduction, framework and results), report on 31 March 2027.

## Sources

- `4_Method_and_course/Method.md`: method (Nickerson et al., 2013; Kundisch et al., 2022)
- `5_Literature/Reading_notes_top-down.md`: reading notes on the twelve papers
- `1_Taxonomy/Taxonomy.md`: final taxonomy (9 dimensions)
- `1_Taxonomy/Taxonomy_plain_words.md`: overview in plain words
- `3_Cases/Shortlist_screening_record.md` and `3_Cases/Final_shortlist.md`: shortlist screening and final shortlist
- Group Google Doc "Data Economy Framework" (lists and Max's aggregation): https://docs.google.com/document/d/1vTbpAK-gXwi3qgqvzXF1DpSInu1HsPRhPdNMcsJXfuQ/edit
- Course forum posts: summary of the framework development (late November) and of the final framework and case selection (early December)
- Not in this folder, kept by Niels: the working document with v0.1–v0.7 and the bottom-up and top-down lists; the PDFs of versions A and B; the iteration plan, the minutes of 14 November and the agenda draft for 16 November; the independent review reports of 15 November and 7 December; the meeting brief of 7 December
