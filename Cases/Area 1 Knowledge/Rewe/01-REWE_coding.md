# Coding sheet: 01-REWE · REWE · Analytics and AI for data-driven decisions (HOLMES)

| | |
| --- | --- |
| Case ID | 01-REWE |
| Row in `Use_Case_List.xlsx` | R22 |
| Company | REWE Group (HOLMES runs in PENNY stores) |
| Use-case title | Analytics and AI for data-driven decisions (HOLMES) |
| Area | 1 |
| Coded by | Max (first draft by Claude, see section 7) |
| Date | 2026-12-14 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft |

## 1 Main application

Coded: **HOLMES** (Holistic Management of Exceptional Sales Patterns) – AI that analyses till transaction data in the stores, recognises anomalies in sales and points store staff to items that are missing, hidden on the shelf or in the wrong place. The title bundles REWE's analytics in general with HOLMES; HOLMES is the only application the sources describe in enough detail and the one the screening used. This follows rule P5 by analogy (see question 2).

Not coded (notes only): AI for personalisation and product-range optimisation since 2018, shelf maintenance and space optimisation, product search for customer needs ("reduced-sugar items"), price suggestions transferred into the input masks for price maintenance (Morgenschweis, 2025, pp. 1–3).

## 2 Sources

| No. | Citation key | PDF file name | In workbook (yes/no) | Source type | Independent (yes/no) | Date of the source | Read and checked personally (date) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Morgenschweis (2025) | 01_How AI helps us to analyse data and make better decisions — one.pdf | yes | Co (REWE Group magazine "one"; interview with the Head of Analytics) | no | 2025-07-05 | *(Max)* |
| 2 | Morgenschweis (2024) | 02_How HOLMES finds missing articles — one.pdf | no | Co (REWE Group magazine "one"; text by Judith Morgenschweis, film by Simone Holtzhausen and Laura Lam; "partially auto translated by DeepL") | no | 2024-02-14 | *(Max)* |

Both PDFs were made searchable with OCR (2026-12-14); page numbers are unchanged. The PDF of source 1 also shows a teaser of source 2 (p. 2, "AI in the market"); that teaser is not evidence for source 1.

**Source conflicts and how they were settled** *(Coding guide, rule P6)*:

- U3: not a conflict between sources but two states. In February 2024 HOLMES was in a "pilot phase in around 100 PENNY stores" (Morgenschweis, 2024, p. 1). In July 2025 HOLMES is described as in use, with store employees giving feedback, but without a scale (Morgenschweis, 2025, p. 2). Chosen: the latest state (P8) and, since no limit is named, live at scale under P1 (Live*). Coder's decision (Max, 2026-12-14): not a pilot. See question 1.

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Analyze and explain | Morgenschweis (2025), 01_….pdf, p. 2; AI recognises patterns "which we then use to explain anomalies in sales" | | Insight on own transaction data. Second reading: recognize ("The AI then recognises the missing product", p. 2). GenAI: no (profile). |
| T2 Sourcing | In-house | Morgenschweis (2024), 02_….pdf, p. 1; "Our analytics team is constantly on the lookout" for solutions, HOLMES is "one of our latest projects"; Morgenschweis (2025), 01_….pdf, p. 2; REWE trained the model on "billions of lines of till receipts" | | Product Owner Analytics and IT project manager named (2024, p. 2). No vendor named. |
| U1 Primary user | Front-line staff | Morgenschweis (2024), 02_….pdf, p. 1; "the tool is now supporting our store employees" in finding hidden or sold-out items | | Customer contact: mediated by employees. |
| U2 Human role and level of automation | AI informs | Morgenschweis (2025), 01_….pdf, p. 2; the AI "helps to identify gaps on the shelf" more quickly; staff "provide digital feedback on whether the AI has recognised anomalies" | | HOLMES points to anomalies; what to do (search, refill, move) stays with the staff. Second reading: AI drafts or proposes, human decides (the list of items as proposals to act on). See question 5. |
| U3 Maturity | Live at scale | Morgenschweis (2025), 01_….pdf, p. 2; "This is also supported by the store employees"; "The AI is now continuing to refine these" (present tense, no limit named) | Live* (scale not stated); state as of 2025-07-05 | Earlier state: "during the pilot phase in around 100 PENNY stores" (Morgenschweis, 2024, p. 1). Coder's decision: not a pilot. See question 1. |
| U4 Value logic *(non-exclusive)* | Complementarity of people and AI | Morgenschweis (2025), 01_….pdf, p. 2; "Together with the AI, we can significantly improve" availability; Morgenschweis (2024), 02_….pdf, p. 1; the technology "can support the employees in the stores" | | People and AI each contribute: the AI finds anomalies, staff check them and give feedback that improves the model. Second reading: automation (the AI takes over searching for gaps); not stated in the sources. |
| C1 Level of change | Task level | Morgenschweis (2025), 01_….pdf, p. 2; HOLMES "helps to identify gaps on the shelf" or misplaced items "more quickly" | | A step inside the unchanged shelf-maintenance process. |
| C2 Roles *(non-exclusive)* | Tasks shift within roles | Morgenschweis (2024), 02_….pdf, p. 1; "market employees now support the work on the list" with feedback; Morgenschweis (2025), 01_….pdf, p. 2; feedback "without any additional effort" | | Store staff work with the HOLMES list and give feedback. The 2025 source stresses that this costs no extra effort; see question 3. |
| C4 Organizational enablers *(non-exclusive)* | Cross-functional or partner team | Morgenschweis (2024), 02_….pdf, pp. 1–2; HOLMES is presented by the Head of Analytics, a Product Owner Analytics, a Project Manager IT Projects and PENNY's "Head of Digitalisation, Projects and Processes" (sales) | | Owner: central analytics department. Not coded: the analytics team and the "Analytics Transformation 2021", in which AI was "strategically and organisationally anchored" (Morgenschweis, 2025, p. 1), concern REWE's analytics overall, not this case (question 4). The team rests on named roles only; weak. |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Main: till transaction data ("billions of lines of till receipts"); second: feedback from store staff. Personal data: not reported for HOLMES (REWE analyses customer behaviour "anonymously" in general, 2025, p. 1). Ownership and origin: own. Integration: not reported | Morgenschweis (2025), pp. 1–2; Morgenschweis (2024), p. 1 | |
| AI details | Technique and GenAI | Machine learning: a trained model of item relationships detects anomalies in sales. GenAI: no. Named model: not reported. Vendor: none (in-house) | Morgenschweis (2025), p. 2 | |
| Starting point | Segment and country | Grocery (PENNY discount stores); DE | Workbook R22; Morgenschweis (2024), p. 1 | |
| Starting point | Trigger | Items hidden on the shelf or sold out are not found; the analytics team looks for solutions that make store work easier. Type: customer experience gap; manual effort | Morgenschweis (2024), p. 1 | |
| Starting point | Intended outcome | Availability and forecast quality; employee productivity; customer engagement and experience | Morgenschweis (2025), p. 2; Morgenschweis (2024), pp. 1–2 | |
| Results | Reported impact | Availability and forecast quality: "significantly improve the availability of articles" (C, 2025, claim without figure). No KPI for HOLMES. Less spoilage, more efficient stock management and lower costs are stated for REWE's AI analytics overall (C, 2025, pp. 1–2) | Morgenschweis (2025), pp. 1–2 | |
| Results | Main challenge | Data quality and integration ("One challenge is good data"; integrating analytical suggestions into operational systems) – stated for REWE's AI analytics overall, not for HOLMES | Morgenschweis (2025), pp. 2–3 | |
| Results | Evidence level | Source types Co, Co. Independent sources: 0. Source type of the change evidence: Co. Coding status: draft. No figures for the case; source 2 is partly machine-translated | Section 2 | |
| Results | Scale and outlook | 2024: pilot in about 100 PENNY stores (C, 2024-02-14). 2025: in use, scale not stated. Outlook (REWE overall): AI agents that collect, analyse and communicate information are "the next exciting step" | Morgenschweis (2024), p. 1; Morgenschweis (2025), pp. 2–3 | state as of 2025-07-05 |
| Results | Customer role | Unchanged or no customer part (internal tool; customers benefit from availability) | Morgenschweis (2024), p. 2 | |
| Results | Workforce effect | Not reported. The growing workforce of "well-trained young talents" (2025, p. 2) refers to REWE's data analysis overall, not to HOLMES | Morgenschweis (2025), p. 2 | |
| Results | Direction of work change | Not reported | – | |

## 5 Comparison with the screening values

| Dimension | Screening value | Coded value | Why different |
| --- | --- | --- | --- |
| T2 | In-house | In-house | – |
| U3 | Live* | Live at scale (Live*) | – (the screening did not mention the 2024 pilot; source 2 was not in the longlist) |
| U4 | Compl | Complementarity of people and AI | – |
| C1 | Task | Task level | – |
| C2 | ✓ shift | Tasks shift within roles | – |
| C4 | ✓ unit | Cross-functional or partner team | The analytics team and the Analytics Transformation 2021 concern REWE's analytics overall; the 2024 source names people from analytics, IT and PENNY sales working on HOLMES. |
| former C3 (workforce effect) | NR | Not reported | – |
| former C5 (direction of work) | NR | Not reported | – |

## 6 Questions for the group

1. **Pilot or not (U3).** The 2024 source reports a pilot in about 100 PENNY stores; the 2025 source describes HOLMES as in use but names no scale and no rollout. Coded Live* under P1 and P8 (coder's decision: not a pilot). The shortlist excludes pilots (`Final_shortlist.md`, decision 1), so the group should confirm.
2. **Main application.** The title bundles REWE's analytics in general with HOLMES. Coded HOLMES only. Agreed?
3. **C2:** is feedback that costs "no additional effort" a shift of tasks within roles? If not, C2 becomes "none reported", which raises C2's "not reported" count.
4. **Existing AI units (also 01-Tchibo, 01-Otto):** does a central analytics or AI unit that existed before the case and builds it count as C4 dedicated AI unit for the case? Coded no.
5. **U2:** AI informs (it points to anomalies) or AI drafts or proposes (the list as action proposals)?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude (Claude Code); model: *(Max)* |
| What the AI did | First draft of all values, evidence and notes from the two PDFs in the case folder (OCR text layer). Claude had read the screening values before drafting, so step 5 of the coding guide (code first, compare later) was not blind for this draft. The decision on U3 (not a pilot) is the coder's. |
| Own check | *(Max: which values and passages you checked against the PDFs, and when)* |

## 8 The case in five sentences

REWE Group's analytics team built HOLMES, an AI that analyses till receipts in PENNY stores and spots sales anomalies that point to items missing, hidden or misplaced on the shelf. Store staff use the resulting list to find these items more quickly and give feedback on whether the AI was right, which improves the model. HOLMES started as a pilot in about 100 PENNY stores in 2024 and is described as in use in 2025, without a stated scale. REWE claims a significant improvement in availability but gives no figures. Both sources come from REWE's own magazine, so the evidence is company-only.

## 9 Summary row for `Coding_results.csv`

```
01-REWE,1,Max,REWE,Analytics and AI for data-driven decisions (HOLMES),R22,Analyze and explain,In-house,Front-line staff,AI informs,Live at scale,Complementarity of people and AI,Task level,Tasks shift within roles,Cross-functional or partner team,own,no,Grocery,DE,customer experience gap; manual effort,availability and forecast quality; employee productivity; customer engagement and experience,availability and forecast quality,data quality and integration,0,"not reported; 2024",unchanged or no customer part,not reported,not reported,"main application: HOLMES (others: analytics in general, price suggestions); U3: Live* (scale not stated); U3: state as of 2025-07-05",draft,
```
