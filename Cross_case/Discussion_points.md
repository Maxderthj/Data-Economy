# Discussion points after the first cross-case comparison

As of 2026-12-29 · Sushanth (first draft by Claude; corrections of 0.2 by Claude, Sushanth still has to confirm them) · Folder `Cross_case`, draft 0.2 (Z2 to Z4 corrected after the comparison with the second analysis) · For the group meeting before or after the session of 2026-12-22

These are the new points that came up while comparing the 20 coded cases (`Cross_case/Cross_case_analysis.md`). Points already in `00_Framework/Open_decisions.md` are listed only where the comparison gives them new weight; their number is given. When the group settles a point, the rule goes into the leading file (`00_Framework/README.md`, "Which file leads").

## X Decide now: they change the results

| No. | Point | What the comparison shows | Proposal | Who |
| --- | --- | --- | --- | --- |
| X1 | **C2 Roles above the threshold** (B1) | 6 of 20 "none reported" (01-Kroger, 01-Otto, 03-Coupang, 04-JD.com, 04-bonprix, 04-Michaels); 7 if 01-REWE question 3 is answered "no". By rule 5 C2 moves to the profile, and seven relations become case-by-case. | Before deciding, Max and Gauri re-read their four C2 "none reported" cases once more. If it stays above 5, move C2 to the profile and keep the relation "AI acts → new roles" (4.3) as a case-by-case finding. | Group; Max, Gauri |
| X2 | **Confirm 03-Zalando instead of 03-Tesco** | Zalando is already in the CSV and the counts; `Final_shortlist.md` still lists 03-Tesco and 01-[Max]; the 03-Tesco folder is still in the repository. | Confirm Zalando; update `Final_shortlist.md` (Area 1 Otto, Area 3 Zalando); move the Tesco folder out of `Cases/` or mark it "dropped". | Group; Niels, Sushanth |
| X3 | **Coding sheets for Areas 2 and 4** | 10 of 20 cases exist only as CSV rows. Their evidence cannot be traced, and the analysis plan's step "enabler or consequence" (4.7) cannot be done for them. | One `<ID>_coding.md` per case from `Coding_template.md` before the presentation; at least sections 3, 4 and 8 (evidence, profile, case in five sentences). | Vrundavati, Gauri |
| X4 | **Own check against the PDFs** | All 20 rows are "draft". | Each coder checks their rows and sets the status to "checked" by an agreed date (proposal: 2026-12-30), then `cross_case.py` is run again. | All coders |
| X5 | **"U4 inferred" (A3) and "same passage" (A4)** | Ten U4 values are inferred. Without them, relation 4.6 (goal → change) drops from 17 to 8 cases; P7 removes both business-model cases (Kroger, JD.com JIMI). | Decide P2 and P7 as group rules; in the slides show relation 4.6 with all values and say how many are inferred. | Group |
| X6 | **Live\* (A3)** | 9 of 13 "live at scale" values have no stated scale; 01-REWE was a pilot in about 100 stores in 2024. | Accept P1 as a rule, but present U3 as "in use" vs "partial rollout", not as proven scale. Decide 01-REWE: Live* or out (decision 1, no pilots). | Group, Max |

## Y Check single codes: they look inconsistent across areas

| No. | Case and dimension | Why it stands out | Question |
| --- | --- | --- | --- |
| Y1 | 03-Coupang, C1 network redesign | The only network-level case rests on one engineering blog about a slot-booking prediction. | Is "vendors book with a predicted number of trucks" a change between firms (network) or of Coupang's inbound process (process level)? |
| Y2 | 01-Rossmann, U2 "AI acts without review" | The five-sentence summary says the AI prepares the case and hands it to human service staff. | "AI drafts or proposes" or "AI acts, human supervises" may fit better. |
| Y3 | Area 4, U2 "AI acts without review" in 4 of 5 | Highest share of any area; Area 4 was coded by one person without coding sheets. | Do Best Buy (agents redeployed), Ocado (triage routes emails to staff) and bonprix really have no review? A good candidate for double coding (Y8). |
| Y4 | 03-Sams-Club, customer role "not reported" | Customers are the primary user and now leave without a receipt check. | Is that "unchanged" or "takes over tasks"? Only 2 cases shift tasks to customers. |
| Y5 | 04-bonprix, C1 "not reported" (A8) | The only C1 gap; it was meant as the contrast case for "no direct work change". | Gauri's A8 check decides: "no direct work change" (then the characteristic has a case), or stays "not reported". |
| Y6 | 04-JD.com, trigger "not reported"; GenAI "not reported" in 4 cases | Gaps in the profile weaken 4.1 and 4.9. | Can the sources fill these, or do we name them as gaps? |
| Y7 | Segment values (8 cases) | "E-commerce", "grocery", "fashion", "arts and crafts retail" etc. are not on the workbook list. | Use the workbook values; Sushanth fixes Area 3, Gauri Area 4. Also: 04-bonprix T1 has a leading space in the CSV. |
| Y8 | Double coding (A9) | Area differences may be coder differences (Y3). Time is short. | Minimal version: each coder re-codes only U2 and C1 for one case of another area (four cases) before 2027-01-05; otherwise a limitation in the report. |

## Z New findings to agree on for the presentation

| No. | Point | Proposal |
| --- | --- | --- |
| Z1 | **Five patterns A–E** (Assist the employee, Automate the planning or service process, Automate physical work, Serve the customer directly, Sell the data) as the storyline (`Cross_case_analysis.md`, §8). | Agree the grouping or change it. Each area expert presents the pattern(s) their cases belong to, so the talk is cross-case and not area by area. |
| Z2 | **Five key messages** (§8): processes are redesigned mainly where the AI's output takes effect by default; buying AI does not avoid organizational work; general GenAI assistants (Otto, Tchibo) are rolled out like an office tool; companies promise customer experience and staff upskilling but report efficiency; change is least visible where AI faces the customer. | Pick three to four for the 30-minute talk; keep the rest for the Q&A. |
| Z3 | **Counter-cases** worth a slide: 03-REWE ovens (deskilling, our reading), 02-ALDI-SÜD (fewer working hours in the stores), 01-Kroger (business model). Not 03-JD.com: the source gives no figure for before and does not link the centre with four employees to the parts-to-picker system. | Use them to show that the framework separates cases (test K5). |
| Z4 | **Evidence quality** as its own slide: 12 of 20 cases without an independent source by the rule of the coding guide (9 by the values in the CSV); workforce effect reported in 3 cases. | One slide on limits, also as the bridge to the discussion. |
| Z5 | **Presentation length** | We have 45 minutes: 30 minutes talk, at least 5 minutes per member, plus 15 minutes Q&A (`Course_information.md`, TU09 slide 9). The "20 + 10 minutes" on the new slide is for the three groups on 2027-01-26 only. Plan about 6 minutes per person and decide who covers framework, patterns and limits. |
| Z6 | **Taxonomy update after coding (B5)** | Empty characteristics (no direct work change, internal integration, redeployment and reskilling, pilot, scaled back) stay from the longlist; check the ending conditions of Nickerson et al. (2013) and record the changes (C2?) as the framework's next iteration in `Development_history.md`. |

## Proposed order for the meeting

1. X2, X4 – quick decisions (5 min).
2. X1, X5, X6 – rules that change the counts (15 min).
3. Y1–Y8 – each coder answers for their cases (10 min).
4. Z1–Z6 – storyline and who presents what (15 min).

After the meeting: update the CSV, run `python3 Cross_case/cross_case.py`, and update `Cross_case_analysis.md` to version 0.2.
