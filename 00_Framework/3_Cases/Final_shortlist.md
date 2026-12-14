# Final shortlist: 20 use cases for the case analysis

As of 2026-12-14 · Niels · Folder `00_Framework`, v1.0 · Decided by the group on 13 December 2026 · One place in Area 1 is left for Max

This file is the leading file for the case selection: the 20 cases, the group decisions, the selection rules as they were applied, and the limits of the selection. All values here are screening values, not codes; the coding replaces them. The screening of all 57 longlist cases is recorded in `3_Cases/Shortlist_screening_record.md`. Open points are collected in `Open_decisions.md`.

## Group decisions of 13 December 2026

1. **No pilot cases.** Magnit and Chewy (both pilots) leave the list; Kotsovolos and JD.com (JIMI) come in. MediaMarktSaturn is a pilot too and can no longer fill Area 1. ShopRite stays as partial rollout (testing in 20+ stores completed, rollout started).
2. **Area 1, fifth place:** Max has checked Otto ogGPT; his result is still to be entered here and in `2_Coding/Coding_results.csv` (see "Area 1: place for Max").
3. **"No direct work change" (C1).** Only if the sources describe the process in full, no employee appears in it, and the AI does something nobody did before – or a source says explicitly that staff work does not change. Otherwise "not reported". Changes in the team that builds or runs the AI count only if the AI takes over work this team did for the business before; work on the AI itself (building, retraining, monitoring) goes to C4 or the case profile. So Digitec Galaxus stays out and Michaels stays in.
4. **Threshold for "not reported": at most 5 of 20 (25%).** C3 workforce effect (17 of 20 not reported) and C5 direction of work change (11) exceed it and move to the case profile: they are still recorded per case, but not compared across cases as dimensions. C2 roles stays, exactly at the limit (5).
5. **Source conflicts:** each person settles those of their own cases before coding. "Own cases" = the cases a person codes.
6. **Case ID = area number + company name,** e.g., 04-Ocado. Spaces and apostrophes become hyphens (02-ALDI-SÜD, 03-Sams-Club).

## The 20 cases

Columns: **Row** = row of the case in `3_Cases/Use_Case_List.xlsx`, the same "R" number used in the screening record; Area 4 also gives the earlier case ID. **Sources** = the sources the longlist lists; full references are in the tab "Sources" of the workbook. For the coding, all sources in the case folder count, also those not listed here (`2_Coding/Coding_guide.md`, rule P8). **Check before coding** = known doubts from the screening, the review of 7 December and the longlist notes. "Found with Claude" = the longlist notes that the sources are still to be checked personally (`2_Coding/Coding_guide.md`, section 4).

**Area 1 – Knowledge and insight management · coded by Max**

| ID | Row | Use case | Sources listed in the longlist | Check before coding |
|---|---|---|---|---|
| 01-REWE | R22 | Analytics and AI for data-driven decisions (HOLMES) | Morgenschweis (2025) | Scale not stated (Live*). U4: complementarity or automation? Candidate for U2 "AI informs". The case folder also holds a second REWE article on HOLMES; it counts as a source (rule P8). |
| 01-Tchibo | R26 | Agentic AI platform "ROAST" with Data Analyst Agent and knowledge assistants | König (2026); Giuri (2025); codecentric AG (n.d.) | T2: built in-house (Giuri) or with codecentric (codecentric's own page)? U4: automation or complementarity? Main application: the platform (rule P5). |
| 01-Rossmann | R27 | AI knowledge base for store support, RossmannGPT and "Chat with your Data" | Dirk Rossmann GmbH (2024); Bremmer (2026); Retail-News (2026) | The title names three applications; the screening used the knowledge base for store support (rule P5). C1: task or process level both defensible. C4: the evidence concerns the AI team in general; learning paths are only planned. |
| 01-Kroger | R2 | 84.51° – customer data science and retail media | 84.51° (n.d.); Marketing Dive (n.d.) | A data unit rather than one application (rule P5). T2, U4, C1 and C4 rest on the same passages (rule P7). Marketing Dive has an author and a date (Peter Adams, 2021-11-08); the workbook lists "(n.d.)". |
| 01-[Max] | R16 (candidate) | Open – see "Area 1: place for Max" | | |

**Area 2 – Inventory management · coded by Vrundavati**

| ID | Row | Use case | Sources listed in the longlist | Check before coding |
|---|---|---|---|---|
| 02-ALDI-SÜD | R19 | Data-driven inventory management for special-buy products | Tschan et al. (2025); Tschan (2024) | Academic source written by ALDI SÜD staff (Ac*); no independent source. The screening read only the abstract and the author list; "fewer hours" (workforce effect) is still to be checked in the full text. |
| 02-Shoeby | R25 | AI-based demand forecasting and automated inventory replenishment | WAIR (2023) | Vendor source only. |
| 02-ShopRite | R23 | AI-powered shelf monitoring and inventory management using autonomous robots | Swedberg (2023); Simbe Robotics (2023); Levy (2023) | The article contradicts itself ("most" stores). If coded as pilot, ShopRite leaves: Otto (Blue Yonder) or Galeria would replace it, and C2 would rise to 6 (`Open_decisions.md`, A8). The case folder also holds Swedberg (2024) and a further Simbe text; the latest state they document counts (rule P8). |
| 02-GUESS | R20 | AI-based inventory forecasting and automated replenishment | Thomson & Almanza Turrado (2025); Nextail (n.d.); Nextail (2025) | U3: EMEA only, or later other regions too? The Gartner case note was not reachable in the screening (sign-up); it is now in the repository. |
| 02-Kotsovolos | R29 | AI-driven inventory forecasting and replenishment | ToolsGroup (n.d.) | Its only source was not reachable in the screening, so the screening values rest on the longlist; the ToolsGroup case study is now in the repository. Check first. Scale not stated (Live*); no independent source. |

**Area 3 – Operations optimization · coded by Sushanth**

| ID | Row | Use case | Sources listed in the longlist | Check before coding |
|---|---|---|---|---|
| 03-JD.com | R57 | Robot-based 'parts-to-picker' fulfilment with operations-research algorithms (Asia No. 1 warehouses) | Maiello (2021); Qin et al. (2021); Axios (2018) | "Fewer jobs" rests on one site, robot type not stated (profile). In the same Axios text JD.com says warehouse staff will move to other jobs (workforce effect). Qin et al. and the Chicago Booth Review piece involve the developers (Ac*); only Axios is independent. Found with Claude. |
| 03-REWE | R7 | Assisted baking – AI-controlled bake-off ovens | Klopsch (2024) | T2: vendor product (source) or developed with Precitaste (longlist)? Direction of work: "narrower" rests on a "may" in the source. Found by Max, coded by Sushanth. |
| 03-Sams-Club | R56 | AI exit technology – computer-vision receipt verification | Silverstein (2024); Chain Store Age (n.d.-b) | The sources say the technology frees exit staff to help shoppers, but nothing on headcount (workforce effect: not reported). Found with Claude. |
| 03-Tesco | R51 | AI vehicle routing and scheduling for online grocery delivery (with Satalia) | Satalia (n.d.); Retail Technology Innovation Hub (2025) | Impact figures are vendor claims; C1 offering rests on a vendor statement. T2: according to the longlist, Retail Technology Innovation Hub (2025) reports in-house tools; check it against Satalia's co-development (rule P6). Found with Claude. |
| 03-Coupang | R58 | ML prediction of truck slots for inbound deliveries to fulfilment centres | Yang & Cho (2023) | Scale not stated (Live*); company source only. Found with Claude. |

**Area 4 – Customer engagement · coded by Gauri**

| ID | Row (earlier ID) | Use case | Sources listed in the longlist | Check before coding |
|---|---|---|---|---|
| 04-Best-Buy | R32 | AI-powered customer service and automated troubleshooting | Google Cloud (n.d.) | T2: built by Best Buy's internal teams, with Google Cloud Consulting, or a Google product (Gemini Enterprise for Customer Experience)? Vendor source only. |
| 04-Ocado | R43 (4-N05) | ML triage of customer emails with sentiment detection | Ocado Group (2016); Voica (2016); Donnelly (2016); The Economist (2018) | U3: live (Ocado Group) or still learning (Donnelly)? The longlist's "around 10,000 customer emails per day" rests only on The Economist (2018), which was not read; for 2016 Clarke (2016, The Register) reports about 2,000 a day and describes the system as live; it is not yet in the workbook or the case folder – add it to the case folder if you want to use it (rule P8). Found with Claude. |
| 04-JD.com | R42 (4-N04) | Emotion-aware AI customer service (chatbot JIMI and successors) | Kidron (2021); Coresight Research (2018); Zhu (2019) | Sources not re-read in the screening. Kidron (2021) does not name JIMI; Zhu (2019, via the library) and Coresight (2018, free sign-up) were not read. Whether the roles are new (C2) is not evidenced. U4 innovation and C1 offering rest on the same passage (rule P7). If the readable sources do not describe JIMI, the case may fail S1 (`Open_decisions.md`, A8). Found with Claude. |
| 04-bonprix | R46 (4-N08) | AI size recommendation 'Size Advice' | bonprix (2026); Lehmann (2026); Onlinemarktplatz.de (2026) | Decision 3: is Size Advice a new function, or did staff advise on sizes before? If the latter, bonprix is "not reported", the list loses its contrast case and must be recomputed. The longlist notes that bonprix earlier used the external Fit Finder (Fit Analytics); check whether Size Advice replaced it (T2 and decision 3). The team that set it up also built it (boundary T2 / C4). Onlinemarktplatz.de (2026) has a named author: Weyermann (2026). Found with Claude. |
| 04-Michaels | R47 (4-N09) | GenAI-written, personalised marketing messages (email, SMS, Facebook) | Harkness et al. (2023); Persado (2022) | Change evidence from vendor and consulting sources. Found with Claude. |

## Area 1: place for Max

The fifth place goes to the case with the fewest gaps over the eight screened dimensions (T2, U3, U4, C1–C5). After decision 1 the candidate is Otto ogGPT (R16; Müller-Wünsch et al., 2025; the article is now in the repository); the result of Max's check decides:

- **U4 and C1 for ogGPT are in the article:** Otto is eligible and takes the place as a full case (01-Otto).
- **Not, but the new roles (C2) and enablers (C4) belong to ogGPT itself:** Otto stays as fill case with four gaps (01-Otto). Nothing else changes.
- **C2 and C4 belong to Otto's AI program overall:** Otto has six gaps and ties with Nike (data and AI acquisitions, 2019; no current use reported). With either, C2 rises to 6 of 20 and would leave the dimensions too, unless bonprix's C2 counts as "not applicable" (then 5). The group decides.

## What the list covers (19 fixed cases, Otto as fill)

- **T2 (eligible cases):** in-house 8 · vendor product 7 · co-development 3 · acquired 1.
- **U3:** live 11 (three of them Live*, scale not stated: 01-REWE, 02-Kotsovolos, 03-Coupang) · partial rollout 8. Without pilots only these two exist; no eligible case is scaled back.
- **U4:** automation 15 · complementarity 3 · hyper-personalization 2 · selling data 1 · innovation 1.
- **C1:** task 8 · process 6 · offering 3 · network 1 · no direct work change 1 (bonprix).
- **"Not reported" (dimensions):** C1 1 · C2 5 · C4 3, all within 5 of 20. **Profile:** workforce effect (former C3) 17 · direction of work change (former C5) 11.
- **Check:** of 715 selections that meet the variety rules without pilots, this is the only one with the fewest change gaps (37); it is also among the 20 best if only C1, C2 and C4 are counted.

## Selection criteria as applied

The course asks for criteria to select cases from the longlist (TU07, slides 7–8; `4_Method_and_course/Course_information.md`); the number 20 was given orally in class. The group selected by two criteria. The rules below are those that were applied, updated by the group decisions of 13 December; they can go into the report's method section.

**Screening, not coding.** For each longlist case we noted preliminary values for T2 sourcing, U3 maturity and U4 value logic. For C1 to C5 we noted whether the sources document a change, or "not reported". The coding rules applied: main application only; reported change, not announced change; "not reported" where the sources are silent; C1 = the highest level the sources show. Change counted only if it belongs to the case's main application (example: Amazon's new maintenance roles concern its robotics overall, not DeepFleet). Every value names its basis: a longlist column or a source we read.

**Screening conventions** (not yet adopted as group rules; they apply as provisional rules P1 and P2 in `2_Coding/Coding_guide.md`):

- U3: a system in regular use with no limit named in the sources counts as live at scale, marked "Live*" (scale not stated).
- U4: taken from the goals the sources name. Where a source names only a business target (cost, stock turns), the value logic follows what the AI does: taking over a task counts as automation; supporting people who still decide counts as complementarity.

**S1 Explanatory power for T2, U3 and U4.** The shortlist should make it testable whether sourcing, maturity and value logic explain the change.

- (a) Per case: the sources report T2, U3 and U4.
- (b) Per case: the sources document C1 and at least one of C2 to C5. A case that meets (a) and (b) is **eligible**.
- (c) Minimum variety across the 20: in T2, U3 and U4, at least three characteristics with at least two cases each, as far as the longlist has eligible cases for them. In T2 and U3, no characteristic covers more than 14 of 20. Beyond that, shares are not balanced. Only eligible cases count toward these minimums. Without pilots (decision 1), U3 has only two characteristics left.
- (d) C1 shows at least three levels. One contrast case with little or no work change is included if the longlist has one (04-bonprix).
- (e) For each change dimension, at most 5 of 20 cases "not reported" (25%). The screening first used at most 4 of 20 (a 20% rule proposed as an example in November); the group set 5 of 20 on 13 December, after the screening (decision 4).
- **Guardrail.** Cases are chosen by minimum variety and evidence, never because they confirm an expected relation, such as "in-house goes with an own AI team".

**S2 Even distribution.** Five cases per area. If an area has fewer than five eligible cases, the rest come from its other cases with the fewest gaps across the eight screened dimensions (T2, U3, U4, C1 to C5); the reason is stated.

**Order of decisions.**

1. Within each area, rank eligible cases by their gaps in C1 to C5 (fewer first).
2. Take first the cases that S1 (c) and (d) need, even if they have more gaps.
3. Check the whole list against S1 (c) to (e). Swap a case where a target is missed and a swap can fix it.
4. Break ties in this order: (i) pairs in the same area that differ mainly in T2, U3 or U4; (ii) cases that could fill a characteristic without a case (U2 "AI informs" in Area 1, C4 "changed performance criteria and incentives", narrower work); (iii) cases with independent sources. If still tied: the case whose sources could be checked and say more.

**Link to the course.** S1 takes up several of the potential criteria on TU07, slide 7: richness of description (S1 a, b, e), match with framework (every case can be coded on the dimensions), stage of implementation (variety in U3, now only partial rollout and live at scale) and scientific validation (tie-breaker iii, independent sources).

**Name in the literature.** This is a purposive selection for variety, close to the "diverse case" technique, one of the case selection techniques that Seawright and Gerring (2008) describe: chosen cases should vary on the dimensions that matter for the question. Our version sets only minimums of variety, on T2, U3 and U4, and adds evidence filters (S1 a, b and e).

**Why S1 is worded this way.**

- **The three dimensions need it.** The leaner variant of the taxonomy would have moved T2, U3 and U4 to the profile. The group kept them because they may explain why organizations change differently (relations make or buy, maturity and depth, goal and change). They stay dimensions only if the coded cases carry them: the sources must report them, the cases must differ in them (test K5, `1_Taxonomy/Taxonomy_plain_words.md`), and the change they should explain must be documented.
- **Minimum variety, not equal shares.** If all 20 cases gave the same answer, the dimension would separate no cases and explain nothing. Equal shares would force weakly documented cases in; unequal counts such as 10 / 6 / 4 are fine.
- **Guardrail.** The group selects by variety and documentation, never by whether a case confirms an expected relation. Otherwise the selection would produce the finding.

## Limitations

- **The counts are partly set by the selection.** The numbers of T2, U3 and U4 characteristics and of cases per area describe the shortlist, not how common something is in retail. S2 fixes five per area, and S1 (c) fixes minimums. The analysis evaluates relations within the cases, such as whether in-house cases set up different enablers than vendor cases.
- **Selection on the outcome.** S1 (b) admits only cases whose sources document change, plus one contrast case; the one scaled-back case (Kroger's fulfillment centers) fails it. The shortlist therefore shows how change looks and what goes with it, not whether sourcing, maturity or value logic cause change, nor how often adoption leaves work unchanged. The evidence filter also favors well-documented cases, often success stories published by the company or its vendor.
- **Preliminary values.** All values come from a screening, not from coding. Several rest on one sentence of a longlist column. Levels of C1 are first readings.
- **Source situation.** Many cases rest mainly on company or vendor sources, and trade press often repeats press releases. Seven of the 20 have no independent source: 01-REWE, 01-[Max] (candidate Otto ogGPT), 02-ALDI-SÜD, 02-Shoeby, 02-Kotsovolos, 03-Coupang and 04-Best-Buy (six of the 19 fixed cases). Two academic sources are by company staff or the developers (02-ALDI-SÜD, 03-JD.com; marked Ac*). 04-Best-Buy's change evidence comes from the vendor's case study. Eight cases were found with Claude, and their sources are still to be checked personally. The independence of the sources will be counted again from the coded values, under the rule in `2_Coding/Coding_guide.md`, section 4.
- **Source checks in the screening.** Pages were read through a reader tool that returns summaries with short quotes, not the full text. Not reachable then: ToolsGroup (02-Kotsovolos), Gartner (02-GUESS; sign-up) and the Otto article (MIS Quarterly Executive); all three are now in the repository. The RFID Journal article on ShopRite contradicts itself on how many stores use the system.
- **Screening conventions.** "Live*" and the U4 rule turn silent sources into a value in some cases. Without "Live*", 01-REWE, 02-Kotsovolos and 03-Coupang would miss U3 and fail S1 (a). The group has not yet adopted the conventions.
- **Fill case.** Otto ogGPT is a candidate for the fifth place in Area 1 although it did not meet S1 (a) or (b) in the screening, because Area 1 has only four eligible cases and S2 asks for five.

## Repository

The source PDFs of each case are stored in the repository, one folder per area and one per case. The current folders and naming conventions are described in `README.md`, section "Repository".
