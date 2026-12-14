# Coding sheet: 03-Coupang · Coupang · ML prediction of truck slots for inbound deliveries to fulfilment centres

| | |
| --- | --- |
| Case ID | 03-Coupang |
| Row in `Use_Case_List.xlsx` | R58 |
| Company | Coupang |
| Use-case title | ML prediction of truck slots for inbound deliveries to fulfilment centres |
| Area | 3 |
| Coded by | Sushanth (first draft by Claude, see section 7) |
| Date | 2026-12-14 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft (not yet checked against PDF) |

> **Draft note.** Claude read the blog post through a reader tool that returns summaries only. Evidence is paraphrase without location. Save the PDF, check every value, add the section heading and a verbatim anchor of at most 10 words.

## 1 Main application

Coded: a **LightGBM model that predicts how many trucks (dock slots) a vendor's inbound delivery needs**, built into the reservation system so vendors see the suggested truck count when they book (Yang & Cho, 2023).

## 2 Sources

| No. | Citation key | PDF file name | In workbook | Source type | Independent | Date of the source | Read and checked personally |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Yang & Cho (2023) | *to add: 03-Coupang_Yang-Cho-2023.pdf* | yes | Co (Coupang Engineering blog) | no | 2023 (no date shown on page) | *(Sushanth)* |

**Source conflicts and how they were settled** *(rule P6)*:

- None (single source).

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Predict | Yang & Cho (2023), "Training a model…": predicts how many trucks an inbound needs | | |
| T2 Sourcing | In-house | Yang & Cho (2023): Coupang team trained LightGBM, deployed on SageMaker | | Cloud platform counts as in-house (guide, section 6). |
| U1 Primary user | Suppliers and partners | Yang & Cho (2023), "Reservation system integration": vendors see the predicted truck count when requesting a slot | | Customer contact: none. |
| U2 Human role and level of automation | AI drafts or proposes, human decides | Yang & Cho (2023): system shows the "suggested" truck count | | Check: if the count is binding, code "AI acts without review". |
| U3 Maturity | Live at scale | Yang & Cho (2023): model deployed in the reservation system, retrained monthly | Live* (scale not stated); state as of 2023 | |
| U4 Value logic | Automation | Yang & Cho (2023): model replaces vendors' own truck estimates | U4 inferred | |
| C1 Level of change | Network redesign | Yang & Cho (2023): inbound booking with vendors now uses the model's slot allocation | | Taxonomy example for network redesign. |
| C2 Roles | none reported | – | | |
| C4 Organizational enablers | Governance rules; Cross-functional or partner team | Governance: "Underprediction vs. overprediction": acceptable underprediction level agreed after discussions with relevant departments. Team: features chosen with interviews of logistics managers | | Owner: not reported (engineering team built it). |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | ~800,000 inbound requests over 2+ years plus logistics data; personal data: no; origin: own; integrated into reservation system | Yang & Cho (2023) | |
| AI details | Technique and GenAI | LightGBM, Bayesian hyperparameter optimisation, monthly retraining, AWS SageMaker; GenAI: no | Yang & Cho (2023) | |
| Starting point | Segment and country | E-commerce; KR | Workbook R58 | |
| Starting point | Trigger | Limited dock slots; too few slots delay inbound, too many waste capacity. Type: volume or capacity pressure; cost or loss | Yang & Cho (2023) | |
| Starting point | Intended outcome | Cost and efficiency; availability and forecast quality | Yang & Cho (2023) | |
| Results | Reported impact | Availability and forecast quality: underprediction 8.71% → 2.53%, overprediction 44.45% → 5.04% vs vendor estimates; delivery-date changes due to slot shortage −67.9% (C, 2023) | Yang & Cho (2023), "Results" | |
| Results | Main challenge | Accuracy and reliability (trade-off between under- and overprediction) | Yang & Cho (2023) | |
| Results | Evidence level | Types: Co. Independent sources: 0. Change evidence: Co. Coding status: draft. Company figures only | Section 2 | |
| Results | Scale and outlook | Coupang fulfilment centres; number not stated. Outlook: new product types and appliance-only centres, more features and data | Yang & Cho (2023), "Future plan" | |
| Results | Customer role | Unchanged or no customer part | – | |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Not reported | – | |

## 5 Comparison with the screening values

*To fill after checking (`3_Cases/Shortlist_screening_record.md`).*

## 6 Questions for the group

- Only one company source and no change inside Coupang's own staff work. Is network redesign (vendor booking) enough organizational change to keep the case?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude Opus 5.5 (Claude Code) |
| What the AI did | First draft of all values from a reader-tool summary of the blog post (no full text, no PDF); 2026-12-14 |
| Own check | *Sushanth: date and what was checked* |

## 8 The case in five sentences

Coupang built a machine-learning model that predicts how many trucks a vendor's delivery to a fulfilment centre needs. Vendors see the suggestion when they book a dock slot, instead of guessing themselves. The acceptable level of underprediction was agreed with the departments involved. Coupang reports far fewer wrong estimates and 68% fewer rescheduled deliveries. The only source is Coupang's own engineering blog.

## 9 Summary row for `Coding_results.csv`

```
03-Coupang,3,Sushanth,Coupang,ML prediction of truck slots for inbound deliveries to fulfilment centres,R58,Predict,In-house,Suppliers and partners,"AI drafts or proposes, human decides",Live at scale,Automation,Network redesign,none reported,Governance rules; Cross-functional or partner team,own,no,E-commerce,KR,volume or capacity pressure; cost or loss,cost and efficiency; availability and forecast quality,availability and forecast quality,accuracy and reliability,0,"not stated; 2023",unchanged or no customer part,not reported,not reported,"U3: Live* (scale not stated); U3: state as of 2023; U4: U4 inferred",draft,
```
