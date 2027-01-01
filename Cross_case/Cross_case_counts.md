# Cross-case comparison – counts from `Coding_results.csv`

Generated 2027-01-01 by `Cross_case/cross_case.py` from `00_Framework/2_Coding/Coding_results.csv`. Do not edit by hand: change the CSV and run the script again. Counting rules: `00_Framework/1_Taxonomy/Analysis_plan.md`.

The counts describe the shortlist, not how common something is in retail (`3_Cases/Final_shortlist.md`, "Limitations").

## 1 Data checks

- Cases: 20 · per area: Area 1: 5, Area 2: 5, Area 3: 5, Area 4: 5
- Coding status: draft 20
- **All counts below are provisional** as long as values are not checked by their coder against the PDFs (`2_Coding/Coding_guide.md`, section 3).
- Values that do not match `1_Taxonomy/Taxonomy.md` or the profile value lists: **8**

| Case | Field | Value | Problem |
| --- | --- | --- | --- |
| 03-JD.com | segment | E-commerce | not a listed value |
| 03-Sams-Club | segment | General merchandise | not a listed value |
| 03-Coupang | segment | E-commerce | not a listed value |
| 04-Best-Buy | segment | Consumer electronics | not a listed value |
| 04-Ocado | segment | grocery | not a listed value (write "Grocery") |
| 04-JD.com | segment | e-commerce | not a listed value |
| 04-bonprix | segment | fashion | not a listed value |
| 04-Michaels | segment | arts and crafts retail | not a listed value |

Segment values are checked against the workbook list (`Use_Case_List.xlsx`, tab "Codebook"), as the coding guide asks for the segment "as in the longlist".

## 2 "Not reported" per dimension (threshold: at most 5 of 20)

Analysis plan, rule 5: the threshold applies to the coded values. A dimension above it moves to the case profile, as C3 and C5 did; its relations are then described case by case (rule 6).

| Dimension | Not / none reported | Threshold | Cases |
| --- | --- | --- | --- |
| T1 AI function | – (no gap value) |  |  |
| T2 Sourcing | 0 of 20 | within |  |
| U1 Primary user | – (no gap value) |  |  |
| U2 Human role and level of automation | 1 of 20 | within | 04-Michaels |
| U3 Maturity | 0 of 20 | within |  |
| U4 Value logic | – (no gap value) |  |  |
| C1 Level of change | 1 of 20 | within | 04-bonprix |
| C2 Roles | 6 of 20 | **exceeds** | 01-Kroger, 01-Otto, 03-Coupang, 04-JD.com, 04-bonprix, 04-Michaels |
| C4 Organizational enablers | 1 of 20 | within | 03-Sams-Club |

**C2 exceeds the threshold.** The group decides (`Open_decisions.md`, B1). Until then, the tables below still show C2, marked as affected.

## 3 Comparison grid: areas × dimensions

Each case counts in one row (its area) and in every dimension. Cells: number of the area's cases with this characteristic. Non-exclusive dimensions (U4, C2, C4) count a case once per characteristic, so their columns can add up to more than n. **Flagged** = cases whose value in this dimension carries a provisional flag of rules P1–P9 (`Coding_guide.md`, section 9); other notes in the flags column are not counted.

### T1 AI function (exclusive)

| Characteristic | Area 1 | Area 2 | Area 3 | Area 4 | All | Cases |
| --- | --- | --- | --- | --- | --- | --- |
| Recognize | – | 1 of 5 | 1 of 5 | 1 of 5 | 3 of 20 | 02-ShopRite, 03-Sams-Club, 04-Ocado |
| Analyze and explain | 3 of 5 | – | – | – | 3 of 20 | 01-REWE, 01-Tchibo, 01-Kroger |
| Predict | – | 1 of 5 | 1 of 5 | 1 of 5 | 3 of 20 | 02-Shoeby, 03-Coupang, 04-bonprix |
| Recommend and optimize | – | 3 of 5 | – | – | 3 of 20 | 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos |
| Generate and converse | 2 of 5 | – | – | 3 of 5 | 5 of 20 | 01-Rossmann, 01-Otto, 04-Best-Buy, 04-JD.com, 04-Michaels |
| Act physically | – | – | 3 of 5 | – | 3 of 20 | 03-JD.com, 03-REWE, 03-Zalando |

Flagged values: 1 of 20 (01-Kroger)

### T2 Sourcing (exclusive)

| Characteristic | Area 1 | Area 2 | Area 3 | Area 4 | All | Cases |
| --- | --- | --- | --- | --- | --- | --- |
| In-house | 2 of 5 | 1 of 5 | 2 of 5 | 4 of 5 | 9 of 20 | 01-REWE, 01-Otto, 02-ALDI-SÜD, 03-Sams-Club, 03-Coupang, 04-Best-Buy, 04-Ocado, 04-JD.com, 04-bonprix |
| Acquired | 1 of 5 | – | – | – | 1 of 20 | 01-Kroger |
| Vendor product | 1 of 5 | 4 of 5 | 2 of 5 | 1 of 5 | 8 of 20 | 01-Rossmann, 02-Shoeby, 02-ShopRite, 02-GUESS, 02-Kotsovolos, 03-REWE, 03-Zalando, 04-Michaels |
| Co-development | 1 of 5 | – | 1 of 5 | – | 2 of 20 | 01-Tchibo, 03-JD.com |
| not reported | – | – | – | – | – |  |

Flagged values: 5 of 20 (01-Tchibo, 01-Rossmann, 03-REWE, 04-Best-Buy, 04-Michaels)

### U1 Primary user (exclusive)

| Characteristic | Area 1 | Area 2 | Area 3 | Area 4 | All | Cases |
| --- | --- | --- | --- | --- | --- | --- |
| Customers | – | – | 1 of 5 | 3 of 5 | 4 of 20 | 03-Sams-Club, 04-Best-Buy, 04-JD.com, 04-bonprix |
| Front-line staff | 2 of 5 | 2 of 5 | 1 of 5 | 1 of 5 | 6 of 20 | 01-REWE, 01-Rossmann, 02-ALDI-SÜD, 02-ShopRite, 03-REWE, 04-Ocado |
| Specialists and planners | 2 of 5 | 3 of 5 | – | 1 of 5 | 6 of 20 | 01-Tchibo, 01-Otto, 02-Shoeby, 02-GUESS, 02-Kotsovolos, 04-Michaels |
| Suppliers and partners | 1 of 5 | – | 1 of 5 | – | 2 of 20 | 01-Kroger, 03-Coupang |
| No direct user | – | – | 2 of 5 | – | 2 of 20 | 03-JD.com, 03-Zalando |

Flagged values: 7 of 20 (01-Tchibo, 01-Kroger, 01-Otto, 02-ALDI-SÜD, 02-GUESS, 03-Sams-Club, 04-Michaels)

### U2 Human role and level of automation (exclusive)

| Characteristic | Area 1 | Area 2 | Area 3 | Area 4 | All | Cases |
| --- | --- | --- | --- | --- | --- | --- |
| AI informs | 3 of 5 | – | – | – | 3 of 20 | 01-REWE, 01-Tchibo, 01-Kroger |
| AI drafts or proposes, human decides | 1 of 5 | 2 of 5 | 1 of 5 | – | 4 of 20 | 01-Otto, 02-ShopRite, 02-Kotsovolos, 03-Coupang |
| AI acts, human supervises or overrides | – | 2 of 5 | 3 of 5 | – | 5 of 20 | 02-ALDI-SÜD, 02-Shoeby, 03-JD.com, 03-REWE, 03-Sams-Club |
| AI acts without review | 1 of 5 | 1 of 5 | 1 of 5 | 4 of 5 | 7 of 20 | 01-Rossmann, 02-GUESS, 03-Zalando, 04-Best-Buy, 04-Ocado, 04-JD.com, 04-bonprix |
| not reported | – | – | – | 1 of 5 | 1 of 20 | 04-Michaels |

Flagged values: 5 of 20 (01-Kroger, 02-ALDI-SÜD, 02-ShopRite, 02-Kotsovolos, 03-Zalando)

### U3 Maturity (exclusive)

| Characteristic | Area 1 | Area 2 | Area 3 | Area 4 | All | Cases |
| --- | --- | --- | --- | --- | --- | --- |
| Pilot | – | – | – | – | – |  |
| Partial rollout | 1 of 5 | 2 of 5 | 3 of 5 | 1 of 5 | 7 of 20 | 01-Rossmann, 02-ShopRite, 02-GUESS, 03-REWE, 03-Sams-Club, 03-Zalando, 04-bonprix |
| Live at scale | 4 of 5 | 3 of 5 | 2 of 5 | 4 of 5 | 13 of 20 | 01-REWE, 01-Tchibo, 01-Kroger, 01-Otto, 02-ALDI-SÜD, 02-Shoeby, 02-Kotsovolos, 03-JD.com, 03-Coupang, 04-Best-Buy, 04-Ocado, 04-JD.com, 04-Michaels |
| Scaled back or stopped | – | – | – | – | – |  |
| not reported | – | – | – | – | – |  |

Flagged values: 20 of 20 (01-REWE, 01-Tchibo, 01-Rossmann, 01-Kroger, 01-Otto, 02-ALDI-SÜD, 02-Shoeby, 02-ShopRite, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Sams-Club, 03-Zalando, 03-Coupang, 04-Best-Buy, 04-Ocado, 04-JD.com, 04-bonprix, 04-Michaels)

### U4 Value logic (non-exclusive, x of n)

| Characteristic | Area 1 | Area 2 | Area 3 | Area 4 | All | Cases |
| --- | --- | --- | --- | --- | --- | --- |
| Automation | 2 of 5 | 5 of 5 | 5 of 5 | 3 of 5 | 15 of 20 | 01-Tchibo, 01-Rossmann, 02-ALDI-SÜD, 02-Shoeby, 02-ShopRite, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Sams-Club, 03-Zalando, 03-Coupang, 04-Best-Buy, 04-Ocado, 04-JD.com |
| Hyper-personalization | 1 of 5 | – | – | 3 of 5 | 4 of 20 | 01-Kroger, 04-Best-Buy, 04-bonprix, 04-Michaels |
| Complementarity of people and AI | 3 of 5 | 3 of 5 | 1 of 5 | 3 of 5 | 10 of 20 | 01-REWE, 01-Tchibo, 01-Otto, 02-ALDI-SÜD, 02-ShopRite, 02-Kotsovolos, 03-Zalando, 04-Best-Buy, 04-Ocado, 04-JD.com |
| Innovation | – | – | – | 1 of 5 | 1 of 20 | 04-JD.com |
| Selling data | 1 of 5 | – | – | – | 1 of 20 | 01-Kroger |

Flagged values: 10 of 20 (01-Tchibo, 01-Otto, 02-ALDI-SÜD, 02-Shoeby, 02-GUESS, 02-Kotsovolos, 03-REWE, 03-Sams-Club, 03-Coupang, 04-JD.com)

### C1 Level of change (exclusive)

| Characteristic | Area 1 | Area 2 | Area 3 | Area 4 | All | Cases |
| --- | --- | --- | --- | --- | --- | --- |
| No direct work change | – | – | – | – | – |  |
| Task level | 3 of 5 | 1 of 5 | 1 of 5 | 1 of 5 | 6 of 20 | 01-REWE, 01-Tchibo, 01-Otto, 02-ShopRite, 03-Zalando, 04-Ocado |
| Internal integration | – | – | – | – | – |  |
| Process level | 1 of 5 | 4 of 5 | 3 of 5 | 2 of 5 | 10 of 20 | 01-Rossmann, 02-ALDI-SÜD, 02-Shoeby, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Sams-Club, 04-Best-Buy, 04-Michaels |
| Network redesign | – | – | 1 of 5 | – | 1 of 20 | 03-Coupang |
| Offering and business model | 1 of 5 | – | – | 1 of 5 | 2 of 20 | 01-Kroger, 04-JD.com |
| not reported | – | – | – | 1 of 5 | 1 of 20 | 04-bonprix |

Flagged values: 6 of 20 (01-Kroger, 03-Sams-Club, 04-Best-Buy, 04-JD.com, 04-bonprix, 04-Michaels)

### C2 Roles (non-exclusive, x of n) · **above the threshold**

| Characteristic | Area 1 | Area 2 | Area 3 | Area 4 | All | Cases |
| --- | --- | --- | --- | --- | --- | --- |
| Tasks shift within roles | 3 of 5 | 5 of 5 | 4 of 5 | 2 of 5 | 14 of 20 | 01-REWE, 01-Tchibo, 01-Rossmann, 02-ALDI-SÜD, 02-Shoeby, 02-ShopRite, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Sams-Club, 03-Zalando, 04-Best-Buy, 04-Ocado |
| Redeployment and reskilling | – | – | – | – | – |  |
| New roles | 1 of 5 | 1 of 5 | 1 of 5 | – | 3 of 20 | 01-Rossmann, 02-GUESS, 03-JD.com |
| none reported | 2 of 5 | – | 1 of 5 | 3 of 5 | 6 of 20 | 01-Kroger, 01-Otto, 03-Coupang, 04-JD.com, 04-bonprix, 04-Michaels |

Flagged values: 1 of 20 (04-Best-Buy)

### C4 Organizational enablers (non-exclusive, x of n)

| Characteristic | Area 1 | Area 2 | Area 3 | Area 4 | All | Cases |
| --- | --- | --- | --- | --- | --- | --- |
| Dedicated AI unit | 1 of 5 | – | – | 2 of 5 | 3 of 20 | 01-Kroger, 04-JD.com, 04-bonprix |
| Cross-functional or partner team | 4 of 5 | 2 of 5 | 4 of 5 | 3 of 5 | 13 of 20 | 01-REWE, 01-Tchibo, 01-Rossmann, 01-Kroger, 02-ShopRite, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Zalando, 03-Coupang, 04-Best-Buy, 04-Ocado, 04-Michaels |
| Governance rules | 1 of 5 | – | 1 of 5 | – | 2 of 20 | 01-Otto, 03-Coupang |
| Training and enablement | 2 of 5 | 1 of 5 | – | 1 of 5 | 4 of 20 | 01-Tchibo, 01-Otto, 02-ShopRite, 04-Best-Buy |
| Data and system foundation | 3 of 5 | 5 of 5 | 2 of 5 | 2 of 5 | 12 of 20 | 01-Tchibo, 01-Rossmann, 01-Kroger, 02-ALDI-SÜD, 02-Shoeby, 02-ShopRite, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 04-Best-Buy, 04-Ocado |
| Changed performance criteria and incentives | – | 1 of 5 | – | – | 1 of 20 | 02-ALDI-SÜD |
| none reported | – | – | 1 of 5 | – | 1 of 20 | 03-Sams-Club |

Flagged values: 2 of 20 (01-Kroger, 02-ShopRite)

## 4 Ordinal summaries

Analysis plan, rule 4. "Not reported" stands outside the order and is shown separately. Supports / substitutes follows Larivière et al. (2017) as in the coding guide, section 6.

| Summary | Area 1 | Area 2 | Area 3 | Area 4 | All |
| --- | --- | --- | --- | --- | --- |
| U2: AI informs or proposes (supports staff) | 4 of 5 | 2 of 5 | 1 of 5 | – | 7 of 20 |
| U2: AI acts, with or without review (substitutes a task) | 1 of 5 | 3 of 5 | 4 of 5 | 4 of 5 | 12 of 20 |
| U2: not reported | – | – | – | 1 of 5 | 1 of 20 |
| U3: live at scale | 4 of 5 | 3 of 5 | 2 of 5 | 4 of 5 | 13 of 20 |
| U3: live at scale with Live* flag (scale not stated) | 2 of 5 | 2 of 5 | 2 of 5 | 3 of 5 | 9 of 20 |
| U3: partial rollout | 1 of 5 | 2 of 5 | 3 of 5 | 1 of 5 | 7 of 20 |
| C1: task level or below (incl. no direct work change) | 3 of 5 | 1 of 5 | 1 of 5 | 1 of 5 | 6 of 20 |
| C1: process level or above | 2 of 5 | 4 of 5 | 4 of 5 | 3 of 5 | 13 of 20 |
| C1: not reported | – | – | – | 1 of 5 | 1 of 20 |

## 5 Relations between dimensions

Relations from `1_Taxonomy/Analysis_plan.md`. Rows: the explaining side; cells: how many of the row's cases show the column's characteristic ("x of n", n = cases in the row). Non-exclusive dimensions count a case in every row and column that applies. The tables show what occurs together, not causes.

### 5.1 Technology shapes change (T1 → C1)

| T1 | Task level | Process level | Network redesign | Offering and business model | not reported |
| --- | --- | --- | --- | --- | --- |
| Recognize (n=3) | 2 of 3 | 1 of 3 | – | – | – |
| Analyze and explain (n=3) | 2 of 3 | – | – | 1 of 3 | – |
| Predict (n=3) | – | 1 of 3 | 1 of 3 | – | 1 of 3 |
| Recommend and optimize (n=3) | – | 3 of 3 | – | – | – |
| Generate and converse (n=5) | 1 of 5 | 3 of 5 | – | 1 of 5 | – |
| Act physically (n=3) | 1 of 3 | 2 of 3 | – | – | – |

Cases in this table: 20 · flagged values among them: 6 (01-Kroger, 03-Sams-Club, 04-Best-Buy, 04-JD.com, 04-Michaels, 04-bonprix).

<details><summary>Cases per cell</summary>

- Recognize → Task level: 02-ShopRite, 04-Ocado
- Recognize → Process level: 03-Sams-Club
- Analyze and explain → Task level: 01-REWE, 01-Tchibo
- Analyze and explain → Offering and business model: 01-Kroger
- Predict → Process level: 02-Shoeby
- Predict → Network redesign: 03-Coupang
- Predict → not reported: 04-bonprix
- Recommend and optimize → Process level: 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos
- Generate and converse → Task level: 01-Otto
- Generate and converse → Process level: 01-Rossmann, 04-Best-Buy, 04-Michaels
- Generate and converse → Offering and business model: 04-JD.com
- Act physically → Task level: 03-Zalando
- Act physically → Process level: 03-JD.com, 03-REWE

</details>

### 5.2 Technology shapes change (T1 → C2)

| T1 | Tasks shift within roles | New roles | none reported |
| --- | --- | --- | --- |
| Recognize (n=3) | 3 of 3 | – | – |
| Analyze and explain (n=3) | 2 of 3 | – | 1 of 3 |
| Predict (n=3) | 1 of 3 | – | 2 of 3 |
| Recommend and optimize (n=3) | 3 of 3 | 1 of 3 | – |
| Generate and converse (n=5) | 2 of 5 | 1 of 5 | 3 of 5 |
| Act physically (n=3) | 3 of 3 | 1 of 3 | – |

Cases in this table: 20 · flagged values among them: 2 (01-Kroger, 04-Best-Buy) · **C2 is above the threshold**: if it moves to the profile, describe this relation case by case instead (Analysis plan, rule 6).

<details><summary>Cases per cell</summary>

- Recognize → Tasks shift within roles: 02-ShopRite, 03-Sams-Club, 04-Ocado
- Analyze and explain → Tasks shift within roles: 01-REWE, 01-Tchibo
- Analyze and explain → none reported: 01-Kroger
- Predict → Tasks shift within roles: 02-Shoeby
- Predict → none reported: 03-Coupang, 04-bonprix
- Recommend and optimize → Tasks shift within roles: 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos
- Recommend and optimize → New roles: 02-GUESS
- Generate and converse → Tasks shift within roles: 01-Rossmann, 04-Best-Buy
- Generate and converse → New roles: 01-Rossmann
- Generate and converse → none reported: 01-Otto, 04-JD.com, 04-Michaels
- Act physically → Tasks shift within roles: 03-JD.com, 03-REWE, 03-Zalando
- Act physically → New roles: 03-JD.com

</details>

### 5.3 Technology shapes change (T1 → C4)

| T1 | Dedicated AI unit | Cross-functional or partner team | Governance rules | Training and enablement | Data and system foundation | Changed performance criteria and incentives | none reported |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Recognize (n=3) | – | 2 of 3 | – | 1 of 3 | 2 of 3 | – | 1 of 3 |
| Analyze and explain (n=3) | 1 of 3 | 3 of 3 | – | 1 of 3 | 2 of 3 | – | – |
| Predict (n=3) | 1 of 3 | 1 of 3 | 1 of 3 | – | 1 of 3 | – | – |
| Recommend and optimize (n=3) | – | 1 of 3 | – | – | 3 of 3 | 1 of 3 | – |
| Generate and converse (n=5) | 1 of 5 | 3 of 5 | 1 of 5 | 2 of 5 | 2 of 5 | – | – |
| Act physically (n=3) | – | 3 of 3 | – | – | 2 of 3 | – | – |

Cases in this table: 20 · flagged values among them: 2 (01-Kroger, 02-ShopRite).

<details><summary>Cases per cell</summary>

- Recognize → Cross-functional or partner team: 02-ShopRite, 04-Ocado
- Recognize → Training and enablement: 02-ShopRite
- Recognize → Data and system foundation: 02-ShopRite, 04-Ocado
- Recognize → none reported: 03-Sams-Club
- Analyze and explain → Dedicated AI unit: 01-Kroger
- Analyze and explain → Cross-functional or partner team: 01-REWE, 01-Tchibo, 01-Kroger
- Analyze and explain → Training and enablement: 01-Tchibo
- Analyze and explain → Data and system foundation: 01-Tchibo, 01-Kroger
- Predict → Dedicated AI unit: 04-bonprix
- Predict → Cross-functional or partner team: 03-Coupang
- Predict → Governance rules: 03-Coupang
- Predict → Data and system foundation: 02-Shoeby
- Recommend and optimize → Cross-functional or partner team: 02-Kotsovolos
- Recommend and optimize → Data and system foundation: 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos
- Recommend and optimize → Changed performance criteria and incentives: 02-ALDI-SÜD
- Generate and converse → Dedicated AI unit: 04-JD.com
- Generate and converse → Cross-functional or partner team: 01-Rossmann, 04-Best-Buy, 04-Michaels
- Generate and converse → Governance rules: 01-Otto
- Generate and converse → Training and enablement: 01-Otto, 04-Best-Buy
- Generate and converse → Data and system foundation: 01-Rossmann, 04-Best-Buy
- Act physically → Cross-functional or partner team: 03-JD.com, 03-REWE, 03-Zalando
- Act physically → Data and system foundation: 03-JD.com, 03-REWE

</details>

### 5.4 GenAI → C1

| GenAI | Task level | Process level | Network redesign | Offering and business model | not reported |
| --- | --- | --- | --- | --- | --- |
| yes (n=5) | 2 of 5 | 3 of 5 | – | – | – |
| no (n=11) | 3 of 11 | 7 of 11 | 1 of 11 | – | – |
| not reported (n=4) | 1 of 4 | – | – | 2 of 4 | 1 of 4 |

Cases in this table: 20 · flagged values among them: 6 (01-Kroger, 03-Sams-Club, 04-Best-Buy, 04-JD.com, 04-Michaels, 04-bonprix).

<details><summary>Cases per cell</summary>

- yes → Task level: 01-Tchibo, 01-Otto
- yes → Process level: 01-Rossmann, 04-Best-Buy, 04-Michaels
- no → Task level: 01-REWE, 02-ShopRite, 03-Zalando
- no → Process level: 02-ALDI-SÜD, 02-Shoeby, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Sams-Club
- no → Network redesign: 03-Coupang
- not reported → Task level: 04-Ocado
- not reported → Offering and business model: 01-Kroger, 04-JD.com
- not reported → not reported: 04-bonprix

</details>

### 5.5 GenAI → C2

| GenAI | Tasks shift within roles | New roles | none reported |
| --- | --- | --- | --- |
| yes (n=5) | 3 of 5 | 1 of 5 | 2 of 5 |
| no (n=11) | 10 of 11 | 2 of 11 | 1 of 11 |
| not reported (n=4) | 1 of 4 | – | 3 of 4 |

Cases in this table: 20 · flagged values among them: 1 (04-Best-Buy) · **C2 is above the threshold**: if it moves to the profile, describe this relation case by case instead (Analysis plan, rule 6).

<details><summary>Cases per cell</summary>

- yes → Tasks shift within roles: 01-Tchibo, 01-Rossmann, 04-Best-Buy
- yes → New roles: 01-Rossmann
- yes → none reported: 01-Otto, 04-Michaels
- no → Tasks shift within roles: 01-REWE, 02-ALDI-SÜD, 02-Shoeby, 02-ShopRite, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Sams-Club, 03-Zalando
- no → New roles: 02-GUESS, 03-JD.com
- no → none reported: 03-Coupang
- not reported → Tasks shift within roles: 04-Ocado
- not reported → none reported: 01-Kroger, 04-JD.com, 04-bonprix

</details>

### 5.6 GenAI → C4

| GenAI | Dedicated AI unit | Cross-functional or partner team | Governance rules | Training and enablement | Data and system foundation | Changed performance criteria and incentives | none reported |
| --- | --- | --- | --- | --- | --- | --- | --- |
| yes (n=5) | – | 4 of 5 | 1 of 5 | 3 of 5 | 3 of 5 | – | – |
| no (n=11) | – | 7 of 11 | 1 of 11 | 1 of 11 | 7 of 11 | 1 of 11 | 1 of 11 |
| not reported (n=4) | 3 of 4 | 2 of 4 | – | – | 2 of 4 | – | – |

Cases in this table: 20 · flagged values among them: 2 (01-Kroger, 02-ShopRite).

<details><summary>Cases per cell</summary>

- yes → Cross-functional or partner team: 01-Tchibo, 01-Rossmann, 04-Best-Buy, 04-Michaels
- yes → Governance rules: 01-Otto
- yes → Training and enablement: 01-Tchibo, 01-Otto, 04-Best-Buy
- yes → Data and system foundation: 01-Tchibo, 01-Rossmann, 04-Best-Buy
- no → Cross-functional or partner team: 01-REWE, 02-ShopRite, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Zalando, 03-Coupang
- no → Governance rules: 03-Coupang
- no → Training and enablement: 02-ShopRite
- no → Data and system foundation: 02-ALDI-SÜD, 02-Shoeby, 02-ShopRite, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE
- no → Changed performance criteria and incentives: 02-ALDI-SÜD
- no → none reported: 03-Sams-Club
- not reported → Dedicated AI unit: 01-Kroger, 04-JD.com, 04-bonprix
- not reported → Cross-functional or partner team: 01-Kroger, 04-Ocado
- not reported → Data and system foundation: 01-Kroger, 04-Ocado

</details>

### 5.7 Who is affected (U1 → C1)

| U1 | Task level | Process level | Network redesign | Offering and business model | not reported |
| --- | --- | --- | --- | --- | --- |
| Customers (n=4) | – | 2 of 4 | – | 1 of 4 | 1 of 4 |
| Front-line staff (n=6) | 3 of 6 | 3 of 6 | – | – | – |
| Specialists and planners (n=6) | 2 of 6 | 4 of 6 | – | – | – |
| Suppliers and partners (n=2) | – | – | 1 of 2 | 1 of 2 | – |
| No direct user (n=2) | 1 of 2 | 1 of 2 | – | – | – |

Cases in this table: 20 · flagged values among them: 10 (01-Kroger, 01-Otto, 01-Tchibo, 02-ALDI-SÜD, 02-GUESS, 03-Sams-Club, 04-Best-Buy, 04-JD.com, 04-Michaels, 04-bonprix).

<details><summary>Cases per cell</summary>

- Customers → Process level: 03-Sams-Club, 04-Best-Buy
- Customers → Offering and business model: 04-JD.com
- Customers → not reported: 04-bonprix
- Front-line staff → Task level: 01-REWE, 02-ShopRite, 04-Ocado
- Front-line staff → Process level: 01-Rossmann, 02-ALDI-SÜD, 03-REWE
- Specialists and planners → Task level: 01-Tchibo, 01-Otto
- Specialists and planners → Process level: 02-Shoeby, 02-GUESS, 02-Kotsovolos, 04-Michaels
- Suppliers and partners → Network redesign: 03-Coupang
- Suppliers and partners → Offering and business model: 01-Kroger
- No direct user → Task level: 03-Zalando
- No direct user → Process level: 03-JD.com

</details>

### 5.8 Who is affected (U1 → C2)

| U1 | Tasks shift within roles | New roles | none reported |
| --- | --- | --- | --- |
| Customers (n=4) | 2 of 4 | – | 2 of 4 |
| Front-line staff (n=6) | 6 of 6 | 1 of 6 | – |
| Specialists and planners (n=6) | 4 of 6 | 1 of 6 | 2 of 6 |
| Suppliers and partners (n=2) | – | – | 2 of 2 |
| No direct user (n=2) | 2 of 2 | 1 of 2 | – |

Cases in this table: 20 · flagged values among them: 8 (01-Kroger, 01-Otto, 01-Tchibo, 02-ALDI-SÜD, 02-GUESS, 03-Sams-Club, 04-Best-Buy, 04-Michaels) · **C2 is above the threshold**: if it moves to the profile, describe this relation case by case instead (Analysis plan, rule 6).

<details><summary>Cases per cell</summary>

- Customers → Tasks shift within roles: 03-Sams-Club, 04-Best-Buy
- Customers → none reported: 04-JD.com, 04-bonprix
- Front-line staff → Tasks shift within roles: 01-REWE, 01-Rossmann, 02-ALDI-SÜD, 02-ShopRite, 03-REWE, 04-Ocado
- Front-line staff → New roles: 01-Rossmann
- Specialists and planners → Tasks shift within roles: 01-Tchibo, 02-Shoeby, 02-GUESS, 02-Kotsovolos
- Specialists and planners → New roles: 02-GUESS
- Specialists and planners → none reported: 01-Otto, 04-Michaels
- Suppliers and partners → none reported: 01-Kroger, 03-Coupang
- No direct user → Tasks shift within roles: 03-JD.com, 03-Zalando
- No direct user → New roles: 03-JD.com

</details>

### 5.9 Division of labor shapes roles (U2 → C2)

| U2 | Tasks shift within roles | New roles | none reported |
| --- | --- | --- | --- |
| AI informs (n=3) | 2 of 3 | – | 1 of 3 |
| AI drafts or proposes, human decides (n=4) | 2 of 4 | – | 2 of 4 |
| AI acts, human supervises or overrides (n=5) | 5 of 5 | 1 of 5 | – |
| AI acts without review (n=7) | 5 of 7 | 2 of 7 | 2 of 7 |
| not reported (n=1) | – | – | 1 of 1 |

Cases in this table: 20 · flagged values among them: 6 (01-Kroger, 02-ALDI-SÜD, 02-Kotsovolos, 02-ShopRite, 03-Zalando, 04-Best-Buy) · **C2 is above the threshold**: if it moves to the profile, describe this relation case by case instead (Analysis plan, rule 6).

<details><summary>Cases per cell</summary>

- AI informs → Tasks shift within roles: 01-REWE, 01-Tchibo
- AI informs → none reported: 01-Kroger
- AI drafts or proposes, human decides → Tasks shift within roles: 02-ShopRite, 02-Kotsovolos
- AI drafts or proposes, human decides → none reported: 01-Otto, 03-Coupang
- AI acts, human supervises or overrides → Tasks shift within roles: 02-ALDI-SÜD, 02-Shoeby, 03-JD.com, 03-REWE, 03-Sams-Club
- AI acts, human supervises or overrides → New roles: 03-JD.com
- AI acts without review → Tasks shift within roles: 01-Rossmann, 02-GUESS, 03-Zalando, 04-Best-Buy, 04-Ocado
- AI acts without review → New roles: 01-Rossmann, 02-GUESS
- AI acts without review → none reported: 04-JD.com, 04-bonprix
- not reported → none reported: 04-Michaels

</details>

### 5.10 Make or buy (T2 → C4)

| T2 | Dedicated AI unit | Cross-functional or partner team | Governance rules | Training and enablement | Data and system foundation | Changed performance criteria and incentives | none reported |
| --- | --- | --- | --- | --- | --- | --- | --- |
| In-house (n=9) | 2 of 9 | 4 of 9 | 2 of 9 | 2 of 9 | 3 of 9 | 1 of 9 | 1 of 9 |
| Vendor product (n=8) | – | 6 of 8 | – | 1 of 8 | 6 of 8 | – | – |
| Co-development (n=2) | – | 2 of 2 | – | 1 of 2 | 2 of 2 | – | – |

Cases in this table: 19 · left out under rule P7 (same passage supports T2 and C4): 01-Kroger · flagged values among them: 6 (01-Rossmann, 01-Tchibo, 02-ShopRite, 03-REWE, 04-Best-Buy, 04-Michaels).

<details><summary>Cases per cell</summary>

- In-house → Dedicated AI unit: 04-JD.com, 04-bonprix
- In-house → Cross-functional or partner team: 01-REWE, 03-Coupang, 04-Best-Buy, 04-Ocado
- In-house → Governance rules: 01-Otto, 03-Coupang
- In-house → Training and enablement: 01-Otto, 04-Best-Buy
- In-house → Data and system foundation: 02-ALDI-SÜD, 04-Best-Buy, 04-Ocado
- In-house → Changed performance criteria and incentives: 02-ALDI-SÜD
- In-house → none reported: 03-Sams-Club
- Vendor product → Cross-functional or partner team: 01-Rossmann, 02-ShopRite, 02-Kotsovolos, 03-REWE, 03-Zalando, 04-Michaels
- Vendor product → Training and enablement: 02-ShopRite
- Vendor product → Data and system foundation: 01-Rossmann, 02-Shoeby, 02-ShopRite, 02-GUESS, 02-Kotsovolos, 03-REWE
- Co-development → Cross-functional or partner team: 01-Tchibo, 03-JD.com
- Co-development → Training and enablement: 01-Tchibo
- Co-development → Data and system foundation: 01-Tchibo, 03-JD.com

</details>

### 5.11 Maturity and depth (U3 → C1)

| U3 | Task level | Process level | Network redesign | Offering and business model | not reported |
| --- | --- | --- | --- | --- | --- |
| Partial rollout (n=7) | 2 of 7 | 4 of 7 | – | – | 1 of 7 |
| Live at scale (n=13) | 4 of 13 | 6 of 13 | 1 of 13 | 2 of 13 | – |

Cases in this table: 20 · flagged values among them: 20 (01-Kroger, 01-Otto, 01-REWE, 01-Rossmann, 01-Tchibo, 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos, 02-Shoeby, 02-ShopRite, 03-Coupang, 03-JD.com, 03-REWE, 03-Sams-Club, 03-Zalando, 04-Best-Buy, 04-JD.com, 04-Michaels, 04-Ocado, 04-bonprix).

<details><summary>Cases per cell</summary>

- Partial rollout → Task level: 02-ShopRite, 03-Zalando
- Partial rollout → Process level: 01-Rossmann, 02-GUESS, 03-REWE, 03-Sams-Club
- Partial rollout → not reported: 04-bonprix
- Live at scale → Task level: 01-REWE, 01-Tchibo, 01-Otto, 04-Ocado
- Live at scale → Process level: 02-ALDI-SÜD, 02-Shoeby, 02-Kotsovolos, 03-JD.com, 04-Best-Buy, 04-Michaels
- Live at scale → Network redesign: 03-Coupang
- Live at scale → Offering and business model: 01-Kroger, 04-JD.com

</details>

### 5.12 Goal and change (U4 → C1), all values

| U4 | Task level | Process level | Network redesign | not reported |
| --- | --- | --- | --- | --- |
| Automation (n=13) | 4 of 13 | 8 of 13 | 1 of 13 | – |
| Hyper-personalization (n=2) | – | 1 of 2 | – | 1 of 2 |
| Complementarity of people and AI (n=8) | 6 of 8 | 2 of 8 | – | – |

Cases in this table: 17 · left out under rule P7 (same passage supports U4 and C1): 01-Kroger, 04-Best-Buy, 04-JD.com · flagged values among them: 11 (01-Otto, 01-Tchibo, 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos, 02-Shoeby, 03-Coupang, 03-REWE, 03-Sams-Club, 04-Michaels, 04-bonprix).

<details><summary>Cases per cell</summary>

- Automation → Task level: 01-Tchibo, 02-ShopRite, 03-Zalando, 04-Ocado
- Automation → Process level: 01-Rossmann, 02-ALDI-SÜD, 02-Shoeby, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Sams-Club
- Automation → Network redesign: 03-Coupang
- Hyper-personalization → Process level: 04-Michaels
- Hyper-personalization → not reported: 04-bonprix
- Complementarity of people and AI → Task level: 01-REWE, 01-Tchibo, 01-Otto, 02-ShopRite, 03-Zalando, 04-Ocado
- Complementarity of people and AI → Process level: 02-ALDI-SÜD, 02-Kotsovolos

</details>

### 5.13 Goal and change (U4 → C1), without "U4 inferred"

| U4 | Task level | Process level | not reported |
| --- | --- | --- | --- |
| Automation (n=5) | 3 of 5 | 2 of 5 | – |
| Hyper-personalization (n=2) | – | 1 of 2 | 1 of 2 |
| Complementarity of people and AI (n=4) | 4 of 4 | – | – |

Cases in this table: 8 · left out under rule P7 (same passage supports U4 and C1): 01-Kroger, 04-Best-Buy, 04-JD.com · left out because U4 is inferred (P2): 01-Tchibo, 01-Otto, 02-ALDI-SÜD, 02-Shoeby, 02-GUESS, 02-Kotsovolos, 03-REWE, 03-Sams-Club, 03-Coupang · flagged values among them: 2 (04-Michaels, 04-bonprix).

<details><summary>Cases per cell</summary>

- Automation → Task level: 02-ShopRite, 03-Zalando, 04-Ocado
- Automation → Process level: 01-Rossmann, 03-JD.com
- Hyper-personalization → Process level: 04-Michaels
- Hyper-personalization → not reported: 04-bonprix
- Complementarity of people and AI → Task level: 01-REWE, 02-ShopRite, 03-Zalando, 04-Ocado

</details>

### 5.14 Enabler vs. effect (C4 → C1)

| C4 | Task level | Process level | Network redesign | Offering and business model | not reported |
| --- | --- | --- | --- | --- | --- |
| Dedicated AI unit (n=3) | – | – | – | 2 of 3 | 1 of 3 |
| Cross-functional or partner team (n=13) | 5 of 13 | 6 of 13 | 1 of 13 | 1 of 13 | – |
| Governance rules (n=2) | 1 of 2 | – | 1 of 2 | – | – |
| Training and enablement (n=4) | 3 of 4 | 1 of 4 | – | – | – |
| Data and system foundation (n=12) | 3 of 12 | 8 of 12 | – | 1 of 12 | – |
| Changed performance criteria and incentives (n=1) | – | 1 of 1 | – | – | – |
| none reported (n=1) | – | 1 of 1 | – | – | – |

Cases in this table: 20 · flagged values among them: 7 (01-Kroger, 02-ShopRite, 03-Sams-Club, 04-Best-Buy, 04-JD.com, 04-Michaels, 04-bonprix).

<details><summary>Cases per cell</summary>

- Dedicated AI unit → Offering and business model: 01-Kroger, 04-JD.com
- Dedicated AI unit → not reported: 04-bonprix
- Cross-functional or partner team → Task level: 01-REWE, 01-Tchibo, 02-ShopRite, 03-Zalando, 04-Ocado
- Cross-functional or partner team → Process level: 01-Rossmann, 02-Kotsovolos, 03-JD.com, 03-REWE, 04-Best-Buy, 04-Michaels
- Cross-functional or partner team → Network redesign: 03-Coupang
- Cross-functional or partner team → Offering and business model: 01-Kroger
- Governance rules → Task level: 01-Otto
- Governance rules → Network redesign: 03-Coupang
- Training and enablement → Task level: 01-Tchibo, 01-Otto, 02-ShopRite
- Training and enablement → Process level: 04-Best-Buy
- Data and system foundation → Task level: 01-Tchibo, 02-ShopRite, 04-Ocado
- Data and system foundation → Process level: 01-Rossmann, 02-ALDI-SÜD, 02-Shoeby, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 04-Best-Buy
- Data and system foundation → Offering and business model: 01-Kroger
- Changed performance criteria and incentives → Process level: 02-ALDI-SÜD
- none reported → Process level: 03-Sams-Club

</details>

### 5.15 Enabler vs. effect (C4 → C2)

| C4 | Tasks shift within roles | New roles | none reported |
| --- | --- | --- | --- |
| Dedicated AI unit (n=3) | – | – | 3 of 3 |
| Cross-functional or partner team (n=13) | 10 of 13 | 2 of 13 | 3 of 13 |
| Governance rules (n=2) | – | – | 2 of 2 |
| Training and enablement (n=4) | 3 of 4 | – | 1 of 4 |
| Data and system foundation (n=12) | 11 of 12 | 3 of 12 | 1 of 12 |
| Changed performance criteria and incentives (n=1) | 1 of 1 | – | – |
| none reported (n=1) | 1 of 1 | – | – |

Cases in this table: 20 · flagged values among them: 3 (01-Kroger, 02-ShopRite, 04-Best-Buy) · **C2 is above the threshold**: if it moves to the profile, describe this relation case by case instead (Analysis plan, rule 6).

<details><summary>Cases per cell</summary>

- Dedicated AI unit → none reported: 01-Kroger, 04-JD.com, 04-bonprix
- Cross-functional or partner team → Tasks shift within roles: 01-REWE, 01-Tchibo, 01-Rossmann, 02-ShopRite, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Zalando, 04-Best-Buy, 04-Ocado
- Cross-functional or partner team → New roles: 01-Rossmann, 03-JD.com
- Cross-functional or partner team → none reported: 01-Kroger, 03-Coupang, 04-Michaels
- Governance rules → none reported: 01-Otto, 03-Coupang
- Training and enablement → Tasks shift within roles: 01-Tchibo, 02-ShopRite, 04-Best-Buy
- Training and enablement → none reported: 01-Otto
- Data and system foundation → Tasks shift within roles: 01-Tchibo, 01-Rossmann, 02-ALDI-SÜD, 02-Shoeby, 02-ShopRite, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 04-Best-Buy, 04-Ocado
- Data and system foundation → New roles: 01-Rossmann, 02-GUESS, 03-JD.com
- Data and system foundation → none reported: 01-Kroger
- Changed performance criteria and incentives → Tasks shift within roles: 02-ALDI-SÜD
- none reported → Tasks shift within roles: 03-Sams-Club

</details>

### 5.16 Change reaches customers (C1 → customer role)

| C1 | takes over tasks | unchanged or no customer part | not reported |
| --- | --- | --- | --- |
| Task level (n=6) | – | 6 of 6 | – |
| Process level (n=10) | 1 of 10 | 7 of 10 | 2 of 10 |
| Network redesign (n=1) | – | 1 of 1 | – |
| Offering and business model (n=2) | 1 of 2 | – | 1 of 2 |
| not reported (n=1) | – | 1 of 1 | – |

Cases in this table: 20 · flagged values among them: 6 (01-Kroger, 03-Sams-Club, 04-Best-Buy, 04-JD.com, 04-Michaels, 04-bonprix).

<details><summary>Cases per cell</summary>

- Task level → unchanged or no customer part: 01-REWE, 01-Tchibo, 01-Otto, 02-ShopRite, 03-Zalando, 04-Ocado
- Process level → takes over tasks: 04-Best-Buy
- Process level → unchanged or no customer part: 01-Rossmann, 02-ALDI-SÜD, 02-Shoeby, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE
- Process level → not reported: 03-Sams-Club, 04-Michaels
- Network redesign → unchanged or no customer part: 03-Coupang
- Offering and business model → takes over tasks: 04-JD.com
- Offering and business model → not reported: 01-Kroger
- not reported → unchanged or no customer part: 04-bonprix

</details>

### 5.17 Change reaches customers (C2 → customer role)

| C2 | takes over tasks | unchanged or no customer part | not reported |
| --- | --- | --- | --- |
| Tasks shift within roles (n=14) | 1 of 14 | 12 of 14 | 1 of 14 |
| New roles (n=3) | – | 3 of 3 | – |
| none reported (n=6) | 1 of 6 | 3 of 6 | 2 of 6 |

Cases in this table: 20 · flagged values among them: 1 (04-Best-Buy) · **C2 is above the threshold**: if it moves to the profile, describe this relation case by case instead (Analysis plan, rule 6).

<details><summary>Cases per cell</summary>

- Tasks shift within roles → takes over tasks: 04-Best-Buy
- Tasks shift within roles → unchanged or no customer part: 01-REWE, 01-Tchibo, 01-Rossmann, 02-ALDI-SÜD, 02-Shoeby, 02-ShopRite, 02-GUESS, 02-Kotsovolos, 03-JD.com, 03-REWE, 03-Zalando, 04-Ocado
- Tasks shift within roles → not reported: 03-Sams-Club
- New roles → unchanged or no customer part: 01-Rossmann, 02-GUESS, 03-JD.com
- none reported → takes over tasks: 04-JD.com
- none reported → unchanged or no customer part: 01-Otto, 03-Coupang, 04-bonprix
- none reported → not reported: 01-Kroger, 04-Michaels

</details>

### 5.18 Before vs. after (trigger → C1)

| Trigger type | Task level | Process level | Network redesign | Offering and business model | not reported |
| --- | --- | --- | --- | --- | --- |
| volume or capacity pressure (n=8) | 3 of 8 | 4 of 8 | 1 of 8 | – | – |
| manual effort (n=7) | 4 of 7 | 3 of 7 | – | – | – |
| customer experience gap (n=6) | 1 of 6 | 4 of 6 | – | – | 1 of 6 |
| technology limitation (n=8) | 1 of 8 | 6 of 8 | – | 1 of 8 | – |
| cost or loss (n=4) | – | 3 of 4 | 1 of 4 | – | – |
| strategic pressure (n=5) | 2 of 5 | 2 of 5 | – | 1 of 5 | – |
| not reported (n=2) | – | 1 of 2 | – | 1 of 2 | – |

Cases in this table: 20 · flagged values among them: 6 (01-Kroger, 03-Sams-Club, 04-Best-Buy, 04-JD.com, 04-Michaels, 04-bonprix).

<details><summary>Cases per cell</summary>

- volume or capacity pressure → Task level: 02-ShopRite, 03-Zalando, 04-Ocado
- volume or capacity pressure → Process level: 02-Shoeby, 02-Kotsovolos, 03-JD.com, 04-Michaels
- volume or capacity pressure → Network redesign: 03-Coupang
- manual effort → Task level: 01-REWE, 01-Tchibo, 02-ShopRite, 04-Ocado
- manual effort → Process level: 02-Shoeby, 02-GUESS, 02-Kotsovolos
- customer experience gap → Task level: 01-REWE
- customer experience gap → Process level: 03-REWE, 03-Sams-Club, 04-Best-Buy, 04-Michaels
- customer experience gap → not reported: 04-bonprix
- technology limitation → Task level: 03-Zalando
- technology limitation → Process level: 02-ALDI-SÜD, 02-Shoeby, 02-GUESS, 02-Kotsovolos, 03-JD.com, 04-Best-Buy
- technology limitation → Offering and business model: 01-Kroger
- cost or loss → Process level: 02-ALDI-SÜD, 02-GUESS, 03-REWE
- cost or loss → Network redesign: 03-Coupang
- strategic pressure → Task level: 01-Tchibo, 01-Otto
- strategic pressure → Process level: 02-ALDI-SÜD, 03-REWE
- strategic pressure → Offering and business model: 01-Kroger
- not reported → Process level: 01-Rossmann
- not reported → Offering and business model: 04-JD.com

</details>

## 6 Relations with profile fields

### 6.1 Expected vs. achieved (intended outcome ↔ reported impact)

Compares the types only; whether a goal was met needs the KPI in the coding sheet.

some intended types reported: 13, all intended types reported: 5, no impact reported: 2

<details><summary>Per case</summary>

| Case | Intended outcome | Reported impact | Types |
| --- | --- | --- | --- |
| 01-REWE | availability and forecast quality; customer engagement and experience; employee productivity | availability and forecast quality | some intended types reported |
| 01-Tchibo | employee productivity; revenue and sales | employee productivity | some intended types reported |
| 01-Rossmann | customer engagement and experience; employee productivity | employee productivity | some intended types reported |
| 01-Kroger | customer engagement and experience; revenue and sales | employee productivity; revenue and sales | some intended types reported |
| 01-Otto | employee productivity | – | no impact reported |
| 02-ALDI-SÜD | cost and efficiency; employee productivity | cost and efficiency; employee productivity | all intended types reported |
| 02-Shoeby | cost and efficiency; employee productivity; revenue and sales; waste and sustainability | availability and forecast quality; cost and efficiency; revenue and sales | some intended types reported |
| 02-ShopRite | availability and forecast quality; customer engagement and experience; employee productivity | availability and forecast quality; employee productivity | some intended types reported |
| 02-GUESS | availability and forecast quality; cost and efficiency; revenue and sales | availability and forecast quality; cost and efficiency; revenue and sales | all intended types reported |
| 02-Kotsovolos | availability and forecast quality; employee productivity | availability and forecast quality; cost and efficiency; employee productivity | all intended types reported |
| 03-JD.com | cost and efficiency; employee productivity | cost and efficiency | some intended types reported |
| 03-REWE | cost and efficiency; customer engagement and experience; waste and sustainability | employee productivity; revenue and sales; waste and sustainability | some intended types reported |
| 03-Sams-Club | customer engagement and experience | customer engagement and experience | all intended types reported |
| 03-Zalando | cost and efficiency; employee productivity | cost and efficiency | some intended types reported |
| 03-Coupang | availability and forecast quality; cost and efficiency | availability and forecast quality | some intended types reported |
| 04-Best-Buy | customer engagement and experience; employee productivity | cost and efficiency; customer engagement and experience; employee productivity | all intended types reported |
| 04-Ocado | customer engagement and experience; employee productivity | – | no impact reported |
| 04-JD.com | cost and efficiency; customer engagement and experience | cost and efficiency | some intended types reported |
| 04-bonprix | cost and efficiency; customer engagement and experience; waste and sustainability | cost and efficiency | some intended types reported |
| 04-Michaels | customer engagement and experience; revenue and sales | customer engagement and experience | some intended types reported |

</details>

### 6.2 Benefits vs. downsides (reported impact ↔ main challenge)

| Sources report | Cases | Which |
| --- | --- | --- |
| impact and a challenge | 13 | 01-REWE, 01-Tchibo, 01-Rossmann, 01-Kroger, 02-ALDI-SÜD, 02-ShopRite, 02-GUESS, 03-JD.com, 03-REWE, 03-Zalando, 03-Coupang, 04-JD.com, 04-bonprix |
| impact, no challenge | 5 | 02-Shoeby, 02-Kotsovolos, 03-Sams-Club, 04-Best-Buy, 04-Michaels |
| no impact | 2 | 01-Otto, 04-Ocado |

### 6.3 Trust in results (independent sources)

Number of independent sources per case (`Coding_guide.md`, section 4). Outcomes of cases with 0 rest on company, vendor or Ac* sources only.

| Independent sources | Cases | Which |
| --- | --- | --- |
| 0 | 9 | 01-REWE, 01-Otto, 02-ALDI-SÜD, 02-Shoeby, 02-Kotsovolos, 03-Sams-Club, 03-Zalando, 03-Coupang, 04-Best-Buy |
| 1 | 6 | 01-Rossmann, 02-GUESS, 03-JD.com, 03-REWE, 04-JD.com, 04-Michaels |
| 2 | 5 | 01-Tchibo, 01-Kroger, 02-ShopRite, 04-Ocado, 04-bonprix |

### 6.4 Described case by case: workforce effect and direction of work change

Analysis plan: these relations are not counted across cases. Only cases where the sources report one of the two fields are listed, with the dimensions the relations name (U2, U4, C2, C4).

| Case | Workforce effect | Direction of work change | U2 | U4 | C2 | C4 |
| --- | --- | --- | --- | --- | --- | --- |
| 01-Tchibo | not reported | toward technical and data work | AI informs | Automation; Complementarity of people and AI | Tasks shift within roles | Cross-functional or partner team; Training and enablement; Data and system foundation |
| 02-ALDI-SÜD | fewer jobs, hires or working hours | toward judgment, empathy and advice | AI acts, human supervises or overrides | Automation; Complementarity of people and AI | Tasks shift within roles | Data and system foundation; Changed performance criteria and incentives |
| 02-Shoeby | not reported | toward judgment, empathy and advice | AI acts, human supervises or overrides | Automation | Tasks shift within roles | Data and system foundation |
| 02-ShopRite | not reported | toward judgment, empathy and advice | AI drafts or proposes, human decides | Automation; Complementarity of people and AI | Tasks shift within roles | Cross-functional or partner team; Training and enablement; Data and system foundation |
| 02-Kotsovolos | not reported | toward judgment, empathy and advice | AI drafts or proposes, human decides | Automation; Complementarity of people and AI | Tasks shift within roles | Cross-functional or partner team; Data and system foundation |
| 03-JD.com | fewer jobs, hires or working hours | toward technical and data work | AI acts, human supervises or overrides | Automation | Tasks shift within roles; New roles | Cross-functional or partner team; Data and system foundation |
| 03-REWE | not reported | toward narrower, paced or monitored work | AI acts, human supervises or overrides | Automation | Tasks shift within roles | Cross-functional or partner team; Data and system foundation |
| 03-Sams-Club | not reported | toward judgment, empathy and advice | AI acts, human supervises or overrides | Automation | Tasks shift within roles | none reported |
| 04-Best-Buy | kept, staff redeployed | toward judgment, empathy and advice | AI acts without review | Automation; Hyper-personalization; Complementarity of people and AI | Tasks shift within roles | Cross-functional or partner team; Training and enablement; Data and system foundation |
| 04-Ocado | not reported | toward judgment, empathy and advice | AI acts without review | Automation; Complementarity of people and AI | Tasks shift within roles | Cross-functional or partner team; Data and system foundation |

## 7 Flags (provisional rules P1–P9)

Cases carrying each flag somewhere in their row. A group decision on a rule changes only these values (`Coding_guide.md`, section 9).

| Rule | Flag | Cases | Which |
| --- | --- | --- | --- |
| P1 | Live* (scale not stated) | 9 | 01-REWE, 01-Tchibo, 02-Kotsovolos, 02-Shoeby, 03-Coupang, 03-JD.com, 04-Best-Buy, 04-JD.com, 04-Ocado |
| P2 | U4 inferred | 10 | 01-Otto, 01-Tchibo, 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos, 02-Shoeby, 03-Coupang, 03-REWE, 03-Sams-Club, 04-JD.com |
| P3 | (n/a?) | 0 |  |
| P4 | primary not stated | 9 | 01-Kroger, 01-Otto, 01-Tchibo, 02-ALDI-SÜD, 02-GUESS, 02-ShopRite, 03-Sams-Club, 03-Zalando, 04-Michaels |
| P5 | main application | 9 | 01-Kroger, 01-REWE, 01-Rossmann, 01-Tchibo, 02-ALDI-SÜD, 02-GUESS, 02-Shoeby, 02-ShopRite, 04-Best-Buy |
| P6 | conflict | 12 | 01-Tchibo, 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos, 02-Shoeby, 02-ShopRite, 03-JD.com, 03-REWE, 03-Zalando, 04-Best-Buy, 04-Michaels, 04-Ocado |
| P7 | same passage as | 3 | 01-Kroger, 04-Best-Buy, 04-JD.com |
| P8 | state as of | 19 | 01-Kroger, 01-Otto, 01-REWE, 01-Rossmann, 01-Tchibo, 02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos, 02-Shoeby, 02-ShopRite, 03-Coupang, 03-JD.com, 03-REWE, 03-Sams-Club, 03-Zalando, 04-JD.com, 04-Michaels, 04-Ocado, 04-bonprix |
| P9 | C1 boundary | 5 | 03-Sams-Club, 04-Best-Buy, 04-JD.com, 04-Michaels, 04-bonprix |
