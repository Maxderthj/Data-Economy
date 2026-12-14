# Coding sheet: 03-REWE · REWE · Assisted baking – AI-controlled bake-off ovens

| | |
| --- | --- |
| Case ID | 03-REWE |
| Row in `Use_Case_List.xlsx` | R7 |
| Company | REWE |
| Use-case title | Assisted baking – AI-controlled bake-off ovens |
| Area | 3 |
| Coded by | Sushanth (first draft by Claude, see section 7) |
| Date | 2026-12-14 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft (not yet checked against PDF) |

> **Draft note.** Claude read the article through a reader tool that returns summaries only. Evidence is paraphrase without location. Save the PDF, check every value, add paragraph and a German verbatim anchor of at most 10 words.

## 1 Main application

Coded: **AI-assisted baking chambers** in REWE stores: a camera recognises the loaded goods, the oven picks the baking program and blocks baking if loading is wrong (Klopsch, 2024).

Not coded (notes): digital bake plan (planned 2025); AI for the hot counter ("Heiße Theke") in test.

## 2 Sources

| No. | Citation key | PDF file name | In workbook | Source type | Independent | Date of the source | Read and checked personally |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Klopsch (2024) | *to add: 03-REWE_Klopsch-2024.pdf* | yes | TP (Lebensmittel Praxis; interview-based, quotes REWE project lead Thomas Weidhaas) | yes for the text; figures repeat Co | 2024-10-10 | *(Sushanth)* |

**Source conflicts and how they were settled** *(rule P6)*:

- T2: the source says Precitaste supplies the software and the Bake-IT cloud (vendor product); the longlist says "developed with Precitaste". The longlist is not a reading (P6). A second reading inside the source: REWE ran camera trials with Precitaste from 2016 under its own project lead, which could support co-development. `conflict: vendor product / co-development, chosen: vendor product because the source names Precitaste as supplier of the software`

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Act physically | Klopsch (2024): the oven picks the program and blocks baking if loading is wrong | | Recognition (camera) plus control of the oven → act physically. |
| T2 Sourcing | Vendor product | Klopsch (2024): Precitaste supplies software and Bake-IT cloud; ovens from Welbilt/Convotherm (since 2018), Debag testing new software (2024) | conflict (section 2) | |
| U1 Primary user | Front-line staff | Klopsch (2024): store staff load the oven and need no baking knowledge | | Customer contact: none. |
| U2 Human role and level of automation | AI acts, human supervises or overrides | Klopsch (2024): oven chooses the program itself; staff load and unload | | Check whether staff can override the program. |
| U3 Maturity | Partial rollout | Klopsch (2024): about 1,800 chambers in about 650 stores; about 2,000 in 700 by year end; goal ≥90% of ovens networked by 2028 | state as of 2024-10-10 | Limited to part of the stores. |
| U4 Value logic | Automation | Klopsch (2024): the oven takes over the choice of program; staff need no baking knowledge | U4 inferred | Business targets named: less waste, time saved. |
| C1 Level of change | Task level | Klopsch (2024): baking step inside an unchanged bake-off process | | |
| C2 Roles | Tasks shift within roles | Klopsch (2024): staff no longer choose baking programs; feedback that it saves time | | |
| C4 Organizational enablers | Cross-functional or partner team; Data and system foundation | Partner team: Precitaste, Welbilt/Convotherm, Debag with REWE project lead. Foundation: networked ovens, data stored centrally in Cologne, Bake-IT cloud | | Owner: not reported (REWE project lead named). Camera blurs people (GDPR) = standard safeguard → profile. |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Camera images of oven loads; personal data: blurred (GDPR); stored centrally in Cologne; origin: own + vendor cloud | Klopsch (2024) | |
| AI details | Technique and GenAI | Computer vision + oven control; GenAI: no; vendor Precitaste (software, Bake-IT cloud), Welbilt/Convotherm and Debag (ovens) | Klopsch (2024) | |
| Starting point | Segment and country | Grocery; DE | Workbook R7 | |
| Starting point | Trigger | Precitaste pitched the idea in 2015; early camera data showed a 65% error rate ("Fehlerquote") in baking. Type: cost or loss; manual effort | Klopsch (2024) | Check what the 65% refers to. |
| Starting point | Intended outcome | Waste and sustainability; employee productivity | Klopsch (2024) | |
| Results | Reported impact | Waste and sustainability: error rate down 20% in the first month (C via TP, date of measurement not stated); employee productivity: stores report time saved (C, qualitative) | Klopsch (2024) | |
| Results | Main challenge | Accuracy and reliability (initial error rate; years of trials since 2016) | Klopsch (2024) | thin |
| Results | Evidence level | Types: TP. Independent sources: 1 (figures repeat Co). Change evidence: TP quoting Co. Coding status: draft | Section 2 | |
| Results | Scale and outlook | ~650 stores, ~1,800 chambers; start 2015/2016 (trials). Outlook: ~700 stores by end 2024; ≥90% networked by 2028; digital bake plan 2025; hot counter AI in test | Klopsch (2024) | |
| Results | Customer role | Unchanged or no customer part | – | |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Toward narrower, paced or monitored work | Klopsch (2024): staff need no baking knowledge; oven blocks wrong loading | Check wording: shortlist says this rests on a "may". If only a "may", code not reported. |

## 5 Comparison with the screening values

*To fill after checking (`3_Cases/Shortlist_screening_record.md`).*

## 6 Questions for the group

- T2: vendor product or co-development when the vendor's product was developed in years of joint trials with the retailer?
- Direction of work change: does "no baking knowledge needed" count as narrower work (deskilling), or only if the source says so outright?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude Opus 5.5 (Claude Code) |
| What the AI did | First draft of all values from a reader-tool summary of the article (no full text, no PDF); 2026-12-14 |
| Own check | *Sushanth: date and what was checked* |

## 8 The case in five sentences

REWE put camera-based AI into bake-off ovens in about 650 stores, with software from Precitaste. The oven recognises what is loaded, picks the program and blocks wrong loading. Staff no longer need baking knowledge, so the task gets simpler and the skill moves into the system. REWE reports a 20% lower error rate after one month and time savings. Evidence is one trade-press article quoting REWE.

## 9 Summary row for `Coding_results.csv`

```
03-REWE,3,Sushanth,REWE,Assisted baking – AI-controlled bake-off ovens,R7,Act physically,Vendor product,Front-line staff,"AI acts, human supervises or overrides",Partial rollout,Automation,Task level,Tasks shift within roles,Cross-functional or partner team; Data and system foundation,own; third-party,no,Grocery,DE,cost or loss; manual effort,waste and sustainability; employee productivity,waste and sustainability,accuracy and reliability,1,"650 stores; 2016",unchanged or no customer part,not reported,"toward narrower, paced or monitored work","T2: conflict: vendor product / co-development, chosen: vendor product (P6); U3: state as of 2024-10-10; U4: U4 inferred",draft,
```
