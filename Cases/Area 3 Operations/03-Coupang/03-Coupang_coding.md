# Coding sheet: 03-Coupang · Coupang · ML prediction of truck slots for inbound deliveries to fulfilment centres

| | |
| --- | --- |
| Case ID | 03-Coupang |
| Row in `Use_Case_List.xlsx` | R58 |
| Company | Coupang |
| Use-case title | ML prediction of truck slots for inbound deliveries to fulfilment centres |
| Area | 3 |
| Coded by | Sushanth (draft by Claude, see section 7) |
| Date | 2026-12-15 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft (checked by Claude against the PDF; Sushanth's own check pending) |

Page numbers = page of `03-Coupang_Yang-Cho-2023.pdf` (browser print of the Medium post).

## 1 Main application

Coded: a **LightGBM model that predicts the number of trucks (dock slots)** an inbound delivery needs. It is integrated into the reservation system, which "informs the vendor of the appropriate number of trucks" (Yang & Cho, 2023, p. 6).

## 2 Sources

| No. | Citation key | PDF file name | In workbook | Source type | Independent | Date of the source | Read and checked personally |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Yang & Cho (2023) | 03-Coupang_Yang-Cho-2023.pdf | yes | Co (Coupang Engineering blog) | no | 2023-03-09 | *(Sushanth)* |

**Source conflicts and how they were settled** *(rule P6)*:

- None (single source).

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Predict | Yang & Cho (2023), p. 4; "Trained a machine learning model to predict an adequate number of trucks" | | |
| T2 Sourcing | In-house | Yang & Cho (2023), p. 4–6; own team trained LightGBM; "The model is deployed on SageMaker" | | Cloud platform counts as in-house. |
| U1 Primary user | Suppliers and partners | Yang & Cho (2023), p. 4; number of trucks "displayed on the system right away when vendors make a request for inbound" | | Customer contact: none. |
| U2 Human role and level of automation | AI drafts or proposes, human decides | Yang & Cho (2023), p. 6; the system "informs the vendor of the appropriate number of trucks" | | Second reading: AI acts without review. p. 6 speaks of slots "allocated to them", and p. 7 of vendors who before "predicted ... by themselves". The source does not say whether vendors can change the number. |
| U3 Maturity | Live at scale | Yang & Cho (2023), p. 4; "By adding this new automated prediction to the inbound reservation system"; p. 6: retrained "on a monthly basis" | Live* (scale not stated); state as of 2023-03-09 | |
| U4 Value logic | Automation | Yang & Cho (2023), p. 7; replaces estimates made "when vendors had predicted the appropriate number of trucks by themselves" | U4 inferred | Goal named: "efficiency in our slot operations" (p. 4). |
| C1 Level of change | Network redesign | Yang & Cho (2023), p. 4, 7; inbound booking between Coupang and "thousands of vendors" (p. 3) now runs on the model's numbers | | |
| C2 Roles | none reported | – | | |
| C4 Organizational enablers | Governance rules; Cross-functional or partner team | Governance: p. 6; "After discussing with relevant departments, we agreed" to keep underprediction "at an appropriate level". Team: p. 4; "a series of interviews with the Coupang logistics managers" | | Owner: not reported (engineering team built it). |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | ~800,000 inbound requests from over two years + logistics data; personal data: no; origin: own; integrated into the reservation system | Yang & Cho (2023), pp. 4, 6 | |
| AI details | Technique and GenAI | LightGBM; Bayesian hyperparameter optimisation; monthly retraining; AWS SageMaker; GenAI: no | Yang & Cho (2023), pp. 4–6 | |
| Starting point | Segment and country | E-commerce; KR | Workbook R58 | |
| Starting point | Trigger | Fixed dock capacity: too few slots delay inbound, too many waste "our limited resource". Type: volume or capacity pressure; cost or loss | Yang & Cho (2023), p. 3 | |
| Starting point | Intended outcome | Cost and efficiency; availability and forecast quality | Yang & Cho (2023), pp. 3–4 | |
| Results | Reported impact | Availability and forecast quality: underprediction 8.71% → 2.53%, overprediction 44.45% → 5.04%; vendor date changes due to slot shortage −67.9% (C, 2023) | Yang & Cho (2023), p. 7 | |
| Results | Main challenge | Accuracy and reliability (trade-off: too few slots would cause "unintended inconvenience" for vendors) | Yang & Cho (2023), p. 6 | |
| Results | Evidence level | Type: Co. Independent sources: 0. Change evidence: Co. Coding status: draft. Company figures only; the post adds that it "does not necessarily indicate our actual investment plans" (p. 7) | Section 2 | |
| Results | Scale and outlook | Coupang fulfilment centres, number not stated; start year not stated (post 2023). Outlook: new appliance-only centres, more features and data | Yang & Cho (2023), p. 7 | |
| Results | Customer role | Unchanged or no customer part | – | |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Not reported | – | |

## 5 Comparison with the screening values

*Sushanth: compare with the 03-Coupang row in `3_Cases/Shortlist_screening_record.md`.*

## 6 Questions for the group

- U2: "informs the vendor" vs slots "allocated": proposes or acts without review?
- One company source and no change in Coupang's own staff work. Is network redesign (vendor booking) enough to keep the case?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude Opus 5.5 (Claude Code) |
| What the AI did | 2026-12-14: first draft from a web summary. 2026-12-15: all values checked against the PDF, pages and quotes added; date set to 2023-03-09 |
| Own check | *Sushanth: date and what was checked* |

## 8 The case in five sentences

Coupang built a machine-learning model that predicts how many trucks a vendor's delivery to a fulfilment centre needs. The reservation system shows vendors this number when they book a dock slot, instead of vendors guessing. The acceptable level of underprediction was agreed with the departments involved. Coupang reports far fewer wrong estimates and 68% fewer rescheduled deliveries. The only source is Coupang's own engineering blog.

## 9 Summary row for `Coding_results.csv`

```
03-Coupang,3,Sushanth,Coupang,ML prediction of truck slots for inbound deliveries to fulfilment centres,R58,Predict,In-house,Suppliers and partners,"AI drafts or proposes, human decides",Live at scale,Automation,Network redesign,none reported,Governance rules; Cross-functional or partner team,own,no,E-commerce,KR,volume or capacity pressure; cost or loss,cost and efficiency; availability and forecast quality,availability and forecast quality,accuracy and reliability,0,"not stated; 2023",unchanged or no customer part,not reported,not reported,"U3: Live* (scale not stated); U3: state as of 2023-03-09; U4: U4 inferred",draft,
```
