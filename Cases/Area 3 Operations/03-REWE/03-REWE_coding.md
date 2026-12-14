# Coding sheet: 03-REWE · REWE · Assisted baking – AI-controlled bake-off ovens

| | |
| --- | --- |
| Case ID | 03-REWE |
| Row in `Use_Case_List.xlsx` | R7 |
| Company | REWE |
| Use-case title | Assisted baking – AI-controlled bake-off ovens |
| Area | 3 |
| Coded by | Sushanth (draft by Claude, see section 7) |
| Date | 2026-12-15 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft (checked by Claude against the PDF; Sushanth's own check pending) |

Page numbers = page of `03-REWE_Klopsch-2024.pdf` (browser print, 11 pages).

## 1 Main application

Coded: **"Assistiertes Backen"**: camera-based AI in the store bake-off ovens that recognises what is loaded, starts the right baking program and blocks baking when loading is wrong; ovens are networked centrally (Klopsch, 2024, pp. 2–3, 6).

Not coded (notes): digital bake plan (planned 2025, p. 5); AI for the hot counter, "Wir sind im Testmodus" (p. 5); remote control of power and water use and oven maintenance (p. 3).

## 2 Sources

| No. | Citation key | PDF file name | In workbook | Source type | Independent | Date of the source | Read and checked personally |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Klopsch (2024) | 03-REWE_Klopsch-2024.pdf | yes | TP (Lebensmittel Praxis; built on interview with REWE project lead Thomas Weidhaas) | yes for the text; all figures are REWE's ("repeats Co") | 2024-10-10 | *(Sushanth)* |

**Source conflicts and how they were settled** *(rule P6)*:

- T2: the source calls Precitaste a "Software-Schmiede" whose employee presented "ein durch KI gestütztes Backprogramm" in 2015; ovens were "mit der Precitaste-Software nachgerüstet" (p. 2). The longlist says "developed with Precitaste"; the longlist is not a reading. Inside the source a second reading exists: the AI was trained on REWE's top sellers, about 300 bakes per product (p. 3), and REWE tested it for years. `conflict: vendor product / co-development, chosen: vendor product because the source presents the software as Precitaste's existing product`

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Act physically | Klopsch (2024), p. 6; "Das Gerät startet automatisch das richtige Backprogramm"; p. 3: "startete der Ofen keinen Backvorgang" if loading wrong | | Recognition + oven control. |
| T2 Sourcing | Vendor product | Klopsch (2024), p. 2; "mit der Precitaste-Software nachgerüstet"; p. 3: Welbilt/Convotherm from 2018; p. 5: Debag testing new software | conflict (section 2) | |
| U1 Primary user | Front-line staff | Klopsch (2024), p. 2; "So können auch ungeübte Mitarbeiter den Ladenbackofen bedienen" | | Customer contact: none. |
| U2 Human role and level of automation | AI acts, human supervises or overrides | Klopsch (2024), p. 5; if it does not fit, "hat der Mitarbeiter vor Ort die Möglichkeit, den Ofen manuell zu bedienen" | | Confirmed by the full text. |
| U3 Maturity | Partial rollout | Klopsch (2024), p. 2; "In 650 Märkten 1.800 Backkammern"; p. 3: since end 2020 in all refits and new devices; p. 4: goal ≥90% networked by 2028 | state as of 2024-10-10 | |
| U4 Value logic | Automation | Klopsch (2024), p. 6; "Der Mitarbeiter muss kein Programm mehr auswählen" | U4 inferred | Business goals: "Effizienz sowohl bei den Prozessen als auch beim Wareneinsatz", constant quality, "Differenzierung vom Discount" (p. 2). |
| C1 Level of change | Process level | Klopsch (2024), p. 2; strategic decision to put store baking "auf neue Beine": "technisch zentral vernetzt, gesteuert mithilfe künstlicher Intelligenz"; p. 3: before, "die Qualität hat im Endeffekt der Mitarbeiter vor Ort bestimmt"; p. 5: "zentrale Steuerung der Backkammern" | | **Changed from task level.** The baking decision moves from store staff to a centrally networked system (decisions centralized, guide section 6). Second reading: task level. |
| C2 Roles | Tasks shift within roles | Klopsch (2024), p. 6; staff no longer choose programs, need "keine Vorkenntnisse"; p. 5: "Das spart uns Zeit" | | |
| C4 Organizational enablers | Cross-functional or partner team; Data and system foundation | Partner team: Precitaste, Welbilt/Convotherm, Debag (pp. 2–5); "weitere technische Partner mit an Bord" (p. 5). Foundation: p. 3; data "zentral bei der Rewe digital in Köln gespeichert"; field staff access via Bake-IT cloud; p. 5: all devices must "eine Sprache" speak | | Owner: REWE sales coordination / category buying (Weidhaas, p. 2). Blurred camera image (GDPR, p. 5) = standard safeguard → profile. Field staff ("Außendienst") can see data per store (p. 3): monitoring, see question. |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Camera images of each tray going in and out; power and water use; personal data: people blurred; stored centrally in Cologne; origin: own + vendor cloud (Precitaste Bake-IT) | Klopsch (2024), pp. 2–5 | |
| AI details | Technique and GenAI | Computer vision + oven control, trained with ~300 bakes per product; GenAI: no; vendors Precitaste, Welbilt/Convotherm, Debag | Klopsch (2024), pp. 2–3 | |
| Starting point | Segment and country | Grocery; DE | Workbook R7 | |
| Starting point | Trigger | First camera results 2016: staff loading errors "Die Fehlerquote lag aber bei 65 Prozent"; quality depended on store staff. Type: cost or loss; customer experience gap; strategic pressure (differentiation from discounters) | Klopsch (2024), pp. 2–3 | |
| Starting point | Intended outcome | Cost and efficiency; waste and sustainability; customer engagement and experience (constant quality) | Klopsch (2024), p. 2 | |
| Results | Reported impact | Waste and sustainability: "im ersten Monat ... Fehlerrate um insgesamt 20 Prozent" reduced (C, 2016); revenue and sales: 2019 test, sales rose more than in reference stores (C); employee productivity: "Das spart uns Zeit" (C) | Klopsch (2024), pp. 3, 5 | |
| Results | Main challenge | Data quality and integration (all ovens must work in one network, "Die Netzwerkanbindung muss funktionieren"); accuracy and reliability (steep learning curve) | Klopsch (2024), pp. 2, 5 | |
| Results | Evidence level | Type: TP. Independent sources: 1 (figures repeat Co). Change evidence: TP quoting Co. Coding status: draft | Section 2 | |
| Results | Scale and outlook | ~650 stores, ~1,800 chambers; project start 2015/16, rollout since end 2020. Outlook: ~700 stores end 2024; ≥90% networked by 2028; digital bake plan 2025; hot counter AI "im nächsten Jahr" | Klopsch (2024), pp. 2–6 | |
| Results | Customer role | Unchanged or no customer part | p. 6: customers praise quality only | |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Toward narrower, paced or monitored work | Klopsch (2024), p. 6; no prior knowledge needed; oven blocks wrong loading; "die Türen lassen sich im laufenden Programm nicht mehr öffnen"; p. 3: field staff see store data | The full text has no "may": the shortlist concern is resolved. Still an interpretation (deskilling + control); confirm in the group. |

## 5 Comparison with the screening values

*Sushanth: compare with the 03-REWE row in `3_Cases/Shortlist_screening_record.md`. Expect differences in C1 (task → process level).*

## 6 Questions for the group

- C1: does moving the baking decision from store staff to a central AI system count as process level (centralization), or is it task level?
- T2: vendor product or co-development when the vendor's AI was trained on the retailer's products in years of joint trials?
- Direction: do "keine Vorkenntnisse", locked doors and central data access count as narrower, monitored work? This would be the first case for that C→E characteristic.

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude Opus 5.5 (Claude Code) |
| What the AI did | 2026-12-14: first draft from a web summary. 2026-12-15: all values checked against the PDF, pages and German quotes added; C1 changed to process level, U2 confirmed |
| Own check | *Sushanth: date and what was checked* |

## 8 The case in five sentences

REWE networked its store bake-off ovens and added camera-based AI from Precitaste: the oven recognises the load, starts the right program and refuses wrong loading. Before, baking quality depended on store staff, with a 65% error rate in loading. The decision now sits in a central system, and staff need no baking knowledge. REWE reports 20% fewer errors in the first month, higher sales in a test and time saved, in about 650 stores. Evidence is one trade-press article quoting REWE's project lead.

## 9 Summary row for `Coding_results.csv`

```
03-REWE,3,Sushanth,REWE,Assisted baking – AI-controlled bake-off ovens,R7,Act physically,Vendor product,Front-line staff,"AI acts, human supervises or overrides",Partial rollout,Automation,Process level,Tasks shift within roles,Cross-functional or partner team; Data and system foundation,own; third-party,no,Grocery,DE,cost or loss; customer experience gap; strategic pressure,cost and efficiency; waste and sustainability; customer engagement and experience,waste and sustainability; revenue and sales; employee productivity,data quality and integration; accuracy and reliability,1,"650 stores; 2016",unchanged or no customer part,not reported,"toward narrower, paced or monitored work","T2: conflict: vendor product / co-development, chosen: vendor product (P6); U3: state as of 2024-10-10; U4: U4 inferred",draft,
```
