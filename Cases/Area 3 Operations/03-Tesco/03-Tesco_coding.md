# Coding sheet: 03-Tesco · Tesco · AI vehicle routing and scheduling for online grocery delivery (with Satalia)

| | |
| --- | --- |
| Case ID | 03-Tesco |
| Row in `Use_Case_List.xlsx` | R51 |
| Company | Tesco |
| Use-case title | AI vehicle routing and scheduling for online grocery delivery (with Satalia) |
| Area | 3 |
| Coded by | Sushanth (first draft by Claude, see section 7) |
| Date | 2026-12-15 |
| Folder version used | 00_Framework v1.0 |
| Coding status | **dropped (proposed 2026-12-15, team to confirm)**: replaced by 03-Zalando |

> **Dropped case.** The main source, Satalia (n.d.), can no longer be opened (the live page fails; no saved copy obtained; the IGD case study is paywalled). Without it, T1, T2, U1, U2, C1, C4 and all impact figures would rest on one sentence in RTIH (2025), which repeats Tesco's results statement. The case would fail the evidence rules (Coding guide, section 4; `Open_decisions.md`, A8). Kept here as documentation of the screening. If someone finds a saved copy of the Satalia page, the case can come back.
>
> **Earlier draft note.** RTIH (2025) is checked against the PDF (pages = PDF pages). **Satalia (n.d.) is not in the folder yet**: all Satalia evidence below is still a paraphrase from a web summary. Save https://satalia.com/clients/tesco as `03-Tesco_Satalia-nd.pdf` and check those values.

## 1 Main application

Coded: **last-mile delivery scheduling and routing** for Tesco's UK online grocery vans, including the slot check that shows customers only feasible delivery slots (Satalia, n.d.).

Not coded (notes, RTIH 2025, p. 2): Adobe personalisation for 13 million customers; semi-automated fresh food distribution centre Aylesford; Whoosh rapid delivery (+59% sales).

## 2 Sources

| No. | Citation key | PDF file name | In workbook | Source type | Independent | Date of the source | Read and checked personally |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Satalia (n.d.) | *missing: 03-Tesco_Satalia-nd.pdf* | yes | V | no | n.d. | – |
| 2 | Retail Technology Innovation Hub (2025) | 03-Tesco_RTIH-2025.pdf | yes | TP (staff writer) | no: repeats Co ("In releasing the results this morning", p. 2) | 2025-10-02 | *(Sushanth)* |

**Source conflicts and how they were settled** *(rule P6)*:

- T2: Satalia says it "co-created" the system with Tesco, built by joint teams with knowledge transfer to Tesco. RTIH (2025), p. 2, reports "improvements to in-house tools which find the most efficient journey for every Tesco lorry and delivery van", repeating Tesco's results statement. No company source; implementation facts follow the source closest to the company: the vendor. Both readings may be true at different times (Satalia: knowledge transfer, Tesco "kept building on the system"). `conflict: co-development / in-house, chosen: co-development because vendor source is closest to implementation (P6)`

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Recommend and optimize | Satalia (n.d.): optimises vehicle schedules; considers vehicle type, capacity, shifts, order weight, breaks, road speeds | | |
| T2 Sourcing | Co-development | Satalia (n.d.): built jointly by Tesco and Satalia teams | conflict (section 2) | |
| U1 Primary user | Front-line staff | Satalia (n.d.): schedules and routes for delivery vehicles | primary not stated | Drivers follow the routes. Second reading: customers (slot check) or no direct user. Customer contact: mediated. |
| U2 Human role and level of automation | AI acts without review | Satalia (n.d.): system shows only feasible slots in under a second | primary not stated | Clear for the slot check; for route plans the sources do not say whether planners review them. |
| U3 Maturity | Live at scale | Satalia (n.d.): rollout across Tesco's estate after a single-catchment pilot; RTIH (2025), p. 2: "removing around 100,000 miles per week" | state as of 2025-10-02 | |
| U4 Value logic | Automation | Satalia (n.d.): system computes schedules and slot availability | U4 inferred | Business targets: cost, carbon, more drops per hour. |
| C1 Level of change | Offering and business model | Satalia (n.d.): enabled same-day delivery | C1 boundary | Rests on one vendor statement (shortlist). Second reading: process level (scheduling and slot logic redesigned). |
| C2 Roles | none reported | – | | |
| C4 Organizational enablers | Cross-functional or partner team | Satalia (n.d.): joint Tesco–Satalia teams, agile; knowledge transfer to Tesco's team | | Owner: not reported. |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Orders (basket size, weight), vehicles, driver shifts and breaks, road speeds; personal data: not reported; origin: own; integrated with slot booking | Satalia (n.d.) | |
| AI details | Technique and GenAI | Optimisation + machine learning; GenAI: no; partner: Satalia | Satalia (n.d.) | |
| Starting point | Segment and country | Grocery (online); GB | Workbook R51 | |
| Starting point | Trigger | Growth of online deliveries; old scheduling system could not be adapted. Type: volume or capacity pressure; technology limitation | Satalia (n.d.) | |
| Starting point | Intended outcome | Cost and efficiency; waste and sustainability | Satalia (n.d.) | |
| Results | Reported impact | Cost and efficiency: −8% fuel per order, 11.2 million miles saved, +5% drops per hour (V, n.d.); ~100,000 miles per week saved (C via TP, 2025) | Satalia (n.d.); RTIH (2025) | Vendor figures, no date |
| Results | Main challenge | None reported | – | |
| Results | Evidence level | Types: V, TP. Independent sources: 0 (RTIH repeats Co). Change evidence: V. Coding status: draft. Main figures vendor only (Fildes et al. flag) | Section 2 | |
| Results | Scale and outlook | All UK online delivery (Tesco estate); start year not stated. Outlook: Tesco keeps building on the system (feedback loops) | Satalia (n.d.) | |
| Results | Customer role | Unchanged or no customer part | – | Customers still choose slots; only feasible ones are shown. |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Not reported | – | +5% drops per hour could mean denser driver work; not stated as such. |

## 5 Comparison with the screening values

*To fill after checking (`3_Cases/Shortlist_screening_record.md`).*

## 6 Questions for the group

- T2: RTIH repeats Tesco's own results statement ("in-house tools"). Read strictly, P6 says implementation facts follow the company source, which would give in-house. Kept co-development because the use-case title names Satalia and Satalia reports a handover to Tesco's team, so the 2025 "in-house tools" may be Tesco's later development. Group to decide.
- Satalia's page cannot be opened (2026-12-15). Try the archived copy: https://web.archive.org/web/2024*/satalia.com/clients/tesco. Paywalled alternative: IGD (2020), "Case study: Tesco and Satalia team up on last mile routing and scheduling". If neither can be saved, Satalia is "not obtained", and T1, T2, U1, U2, C1, C4 and the impact figures rest only on RTIH (2025, one sentence). The case would then be too thin for the shortlist (Open_decisions A8): consider replacing it.
- C1: does "enabled same-day delivery" (vendor) carry offering and business model under P9, or is it process level?
- Change evidence is vendor-only; is the case still strong enough for the shortlist?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude Opus 5.5 (Claude Code) |
| What the AI did | 2026-12-14: first draft from web summaries. 2026-12-15: RTIH values checked against the PDF, page and quotes added; Satalia values still unchecked |
| Own check | *Sushanth: date and what was checked* |

## 8 The case in five sentences

Tesco replaced its delivery scheduling system with one co-created with Satalia that plans van routes and shows customers only feasible slots. It was piloted in one catchment and rolled out across the UK. The vendor says it cut fuel per order by 8% and enabled same-day delivery. Tesco reports about 100,000 miles saved per week in 2025. Almost all evidence comes from the vendor, and nothing is said about drivers' or planners' work.

## 9 Summary row for `Coding_results.csv`

```
03-Tesco,3,Sushanth,Tesco,AI vehicle routing and scheduling for online grocery delivery (with Satalia),R51,Recommend and optimize,Co-development,Front-line staff,AI acts without review,Live at scale,Automation,Offering and business model,none reported,Cross-functional or partner team,own,no,Grocery,GB,volume or capacity pressure; technology limitation,cost and efficiency; waste and sustainability,cost and efficiency,none reported,0,"UK online delivery; not stated",unchanged or no customer part,not reported,not reported,"T2: conflict: co-development / in-house, chosen: co-development (P6); U1: primary not stated; U2: primary not stated; U3: state as of 2025-10-02; U4: U4 inferred; C1: C1 boundary",draft,
```
