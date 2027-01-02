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
| Coding status | checked against all PDFs |

## 1 Main application

Coded: **HOLMES** (Holistic Management of Exceptional Sales Patterns) – AI that analyses till transaction data in the stores, recognises anomalies in sales and points store staff to items that are missing, hidden on the shelf or in the wrong place. The title bundles REWE's analytics in general with HOLMES; HOLMES is the only application the sources describe in enough detail and the one the screening used. This follows rule P5 by analogy (see question 2).

Not coded (notes only): AI for personalisation and product-range optimisation since 2018, shelf maintenance and space optimisation, product search for customer needs ("reduced-sugar items"), price suggestions transferred into the input masks for price maintenance (Morgenschweis, 2025, pp. 1–3).

## 2 Sources

| No. | Citation key | PDF file name | In workbook (yes/no) | Source type | Independent (yes/no) | Date of the source | Read and checked personally (date) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Morgenschweis (2025) | 01_How AI helps us to analyse data and make better decisions — one.pdf | yes | Co (REWE Group magazine "one"; interview with the Head of Analytics) | no | 2025-05-07 (printed as 05-07-2025; the teaser in source 2, p. 2, gives 07 May 2025) | 2027-01-02 (Max) |
| 2 | Morgenschweis (2024) | 02_How HOLMES finds missing articles — one.pdf | no | Co (REWE Group magazine "one"; text by Judith Morgenschweis, film by Simone Holtzhausen and Laura Lam; "partially auto translated by DeepL") | no | 2024-02-14 | 2027-01-02 (Max) |

Both PDFs were made searchable with OCR (2026-12-14); page numbers are unchanged. The PDF of source 1 also shows a teaser of source 2 (p. 2, "AI in the market"); that teaser is not evidence for source 1.

**Source conflicts and how they were settled** *(Coding guide, rule P6)*:

- U3: not a conflict between sources but two states. In February 2024 HOLMES was in a "pilot phase in around 100 PENNY stores" (Morgenschweis, 2024, p. 1). In May 2025 HOLMES is described as in use, with store employees giving feedback, but without a scale (Morgenschweis, 2025, p. 2). Chosen: the latest state (P8) and, since no limit is named, live at scale under P1 (Live*). Coder's decision (Max, 2026-12-14): not a pilot. See question 1.

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Analyze and explain | Morgenschweis (2025), 01_….pdf, p. 2; AI recognises patterns "which we then use to explain anomalies in sales" | | Insight on own transaction data. Second reading: recognize ("The AI then recognises the missing product", p. 2). GenAI: no (profile). |
| T2 Sourcing | In-house | Morgenschweis (2024), 02_….pdf, p. 1; "Our analytics team is constantly on the lookout" for solutions, HOLMES is "one of our latest projects"; Morgenschweis (2025), 01_….pdf, p. 2; REWE trained the model on "billions of lines of till receipts" | | Product Owner Analytics and IT project manager named (2024, p. 2). No vendor named. |
| U1 Primary user | Front-line staff | Morgenschweis (2024), 02_….pdf, p. 1; "the tool is now supporting our store employees" in finding hidden or sold-out items | | Customer contact: mediated by employees. |
| U2 Human role and level of automation | AI informs | Morgenschweis (2025), 01_….pdf, p. 2; the AI "helps to identify gaps on the shelf" more quickly; staff "provide digital feedback on whether the AI has recognised anomalies" | | HOLMES points to anomalies; what to do (search, refill, move) stays with the staff. Second reading: AI drafts or proposes, human decides (the list of items as proposals to act on). See question 5. |
| U3 Maturity | Live at scale | Morgenschweis (2025), 01_….pdf, p. 2; "This is also supported by the store employees"; "The AI is now continuing to refine these" (present tense, no limit named) | Live* (scale not stated); state as of 2025-05-07 | Earlier state: "during the pilot phase in around 100 PENNY stores" (Morgenschweis, 2024, p. 1). Coder's decision: not a pilot. See question 1. |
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
| Results | Evidence level | Source types Co, Co. Independent sources: 0. Source type of the change evidence: Co. Coding status: checked against all PDFs. No figures for the case; source 2 is partly machine-translated | Section 2 | |
| Results | Scale and outlook | 2024: pilot in about 100 PENNY stores (C, 2024-02-14). 2025: in use, scale not stated. Outlook (REWE overall): AI agents that collect, analyse and communicate information are "the next exciting step" | Morgenschweis (2024), p. 1; Morgenschweis (2025), pp. 2–3 | state as of 2025-05-07 |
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

*Max's answers of 2027-01-02: question 1: not a pilot, Live* stays; question 3: yes, C2 stays "Tasks shift within roles"; question 4: no; question 5: AI informs. Questions 1 and 4 still need the group (`Cross_case_joint/4_Decision_list.md`, A7 and B2); question 2 is still open.*

1. **Pilot or not (U3).** The 2024 source reports a pilot in about 100 PENNY stores; the 2025 source describes HOLMES as in use but names no scale and no rollout. Coded Live* under P1 and P8 (coder's decision: not a pilot). The shortlist excludes pilots (`Final_shortlist.md`, decision 1), so the group should confirm.
2. **Main application.** The title bundles REWE's analytics in general with HOLMES. Coded HOLMES only. Agreed?
3. **C2:** is feedback "without any additional effort" a shift of tasks within roles? If not, C2 becomes "none reported", which raises C2's "not reported" count.
4. **Existing AI units (also 01-Tchibo, 01-Otto):** does a central analytics or AI unit that existed before the case and builds it count as C4 dedicated AI unit for the case? Coded no.
5. **U2:** AI informs (it points to anomalies) or AI drafts or proposes (the list as action proposals)?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude (Claude Code); model: *(Max)* |
| What the AI did | First draft of all values, evidence and notes from the two PDFs in the case folder (OCR text layer). Claude had read the screening values before drafting, so step 5 of the coding guide (code first, compare later) was not blind for this draft. The decision on U3 (not a pilot) is the coder's. On 2027-01-01 Claude added section 10 and corrected the date of source 1 and one quote in section 6; no coded value was changed. On 2027-01-02 Claude showed Max the passages for eight points, Max decided, and Claude entered the decisions and worded the reasons (section 10); no value changed. |
| Own check | 2027-01-02 (Max): both PDFs read, all nine dimensions and twelve profile fields checked. No value changed. |

## 8 The case in five sentences

REWE Group's analytics team built HOLMES, an AI that analyses till receipts in PENNY stores and spots sales anomalies that point to items missing, hidden or misplaced on the shelf. Store staff use the resulting list to find these items more quickly and give feedback on whether the AI was right, which improves the model. HOLMES started as a pilot in about 100 PENNY stores in 2024 and is described as in use in 2025, without a stated scale. REWE claims a significant improvement in availability but gives no figures. Both sources come from REWE's own magazine, so the evidence is company-only.

## 9 Summary row for `Coding_results.csv`

```
01-REWE,1,Max,REWE,Analytics and AI for data-driven decisions (HOLMES),R22,Analyze and explain,In-house,Front-line staff,AI informs,Live at scale,Complementarity of people and AI,Task level,Tasks shift within roles,Cross-functional or partner team,own,no,Grocery,DE,customer experience gap; manual effort,availability and forecast quality; employee productivity; customer engagement and experience,availability and forecast quality,data quality and integration,0,"not reported; 2024",unchanged or no customer part,not reported,not reported,"main application: HOLMES (others: analytics in general, price suggestions); U3: Live* (scale not stated); U3: state as of 2025-05-07",checked against all PDFs,
```

## 10 Comparison with the second coding

Prepared by Claude on 2027-01-01 for the coder's check; no coded value was changed. "Second coding" is the final coding of analysis 2 (`Cross_Case_Analysis_2/4_Final_coding/01-REWE_final.md`). Both codings were drafted with Claude, so the second one is another opinion, not a referee: the passage decides.

For each point, fill in "Decision" (keep, change to …, or ask the group) and "Reason". Changed values then go into section 3 or 4, section 9 and `00_Framework/2_Coding/Coding_results_checked.csv`; `Coding_results.csv` stays as it was before this check. "Decision list" means `Cross_case_joint/4_Decision_list.md`.

### 10.1 Values that differ (6)

#### T1 AI function

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **Analyze and explain** | Morgenschweis (2025), p. 2: "which we then use to explain anomalies in sales" | Insight on the company's own sales data. |
| Second coding | **Recognize** | Morgenschweis (2025), p. 2: "The AI then recognises the missing product" | Store staff get flagged items, not an analysis. The ones who explain the anomalies are the analytics team ("we"). |

**To decide:** What is the main output: insight into sales data, or the detection of a missing item? Insight: keep. Detection: Recognize.

**Rule:** Coding guide, section 6 (T1; the examples for Recognize are objects, text and mood, not sales data).

- **Decision:** Keep: Analyze and explain (Max, 2027-01-02)
- **Reason:** HOLMES evaluates the company's own sales data and explains anomalies.

#### U3 Maturity

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **Live at scale** | Morgenschweis (2025), p. 2: "This is also supported by the store employees" | In 2025 HOLMES is described as in use, and no limit is named (rule P1). Coder's decision of 2026-12-14: not a pilot. |
| Second coding | **Pilot** | Morgenschweis (2024), p. 1: "during the pilot phase in around 100 PENNY stores"; Morgenschweis (2025), p. 2: "A good example is the HOLMES project" | The only stage any source names is the pilot of 2024. The 2025 article still says "project" and reports neither a rollout nor an end of the pilot. |

**To decide:** Does the 2025 article show that the pilot had ended? Yes: keep. No: Pilot. The group decides, because the shortlist excludes pilots; give your view here.

**Rule:** Coding guide, section 9 (P1, P8); decision list A7; question 1 in section 6.

- **Decision:** Keep: Live at scale, with the flag Live* (Max, 2027-01-02)
- **Reason:** In 2025 HOLMES is described as in normal use, without a limit (rules P1 and P8). The group has the final word (decision list A7).

#### C4 Organizational enablers

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | Cross-functional or partner team | Morgenschweis (2024), p. 2: "Head of Digitalisation, Projects and Processes" | People from analytics, IT and PENNY's sales department present HOLMES. The analytics team belongs to REWE as a whole. |
| Second coding | Cross-functional or partner team; **Dedicated AI unit** | Morgenschweis (2024), p. 1: "Our analytics team is constantly on the lookout" | The analytics team presents HOLMES as its own project. It does not have to be set up for this case. |

**To decide:** Does a standing analytics team count if the application is its project? Yes: add Dedicated AI unit. No, it must be set up for the case: keep. The group decides this for all cases; give your view here.

**Rule:** Coding guide, section 5 and section 6 (C4); decision list B2; question 4 in section 6.

- **Decision:** Keep: Cross-functional or partner team (Max, 2027-01-02)
- **Reason:** The analytics team belongs to REWE as a whole and was not set up for HOLMES (Max's view on decision list B2).

#### Trigger (case profile)

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **customer experience gap**; **manual effort** | Morgenschweis (2024), p. 1: "hidden on the shelf or currently sold out" | Hidden or sold-out items are not found, and store work should become easier. |
| Second coding | **not reported** | Morgenschweis (2024), p. 1: "make work easier for employees in the stores" | The sources name aims, but no problem or event that started the project. |

**To decide:** Do the sources name a reason why the project started, or only its aim? Reason: keep. Only an aim: "not reported". Use the same standard for the triggers of Rossmann, Otto and REWE.

**Rule:** Coding guide, section 7 (trigger = the reason, intended outcome = the goal) and section 2 (no guessing).

**Standard set for 01-Rossmann (Max, 2027-01-01):** only a reason the source itself names counts as trigger, an aim does not.

- **Decision:** Keep: customer experience gap; manual effort (Max, 2027-01-02)
- **Reason:** The source names the problem HOLMES is meant to solve: items that are hidden on the shelf or sold out.

#### Reported impact (case profile)

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **availability and forecast quality** | Morgenschweis (2025), p. 2: "we can significantly improve the availability of articles" | The Head of Analytics claims better availability, without a figure (C, 2025). |
| Second coding | **not reported** | Morgenschweis (2025), p. 2: "we can significantly improve the availability of articles" | "Can" describes what is possible. No source states an effect that was reached. |

**To decide:** Does "can significantly improve" count as a reported effect? Yes: keep. No: "not reported".

**Rule:** Coding guide, section 7; decision list A8 (benefit without a figure).

- **Decision:** Keep: availability and forecast quality (Max, 2027-01-02)
- **Reason:** REWE claims the effect, and a claim counts without a figure as well (Max's view on decision list A8).

#### Main challenge (case profile)

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **data quality and integration** | Morgenschweis (2025), p. 2: "One challenge is good data" | Named in the interview, but for REWE's AI in general, as section 4 of this sheet notes. |
| Second coding | **none reported** | Morgenschweis (2025), p. 2: "recommendations of articles, a different level of accuracy" | The examples in this passage are other applications, not HOLMES. |

**To decide:** Does a challenge named for REWE's AI in general count for HOLMES? Yes: keep. No: "none reported".

**Rule:** Coding guide, section 5 (main application).

- **Decision:** Keep: data quality and integration (Max, 2027-01-02)
- **Reason:** The interview uses HOLMES as an example, so the statement on AI at REWE applies to it as well.

### 10.2 Same value, but uncertain (1)

#### C2 Roles

| | |
| --- | --- |
| Value in both codings | Tasks shift within roles |
| Passage | Morgenschweis (2024), p. 1: "market employees now support the work on the list"; Morgenschweis (2025), p. 2: "without any additional effort" |
| Why uncertain | Low confidence in the second coding. The value rests on one small feedback task, and the company says it takes no additional effort. |

**To decide:** Is this feedback a changed task? Yes: keep. No: "none reported".

**Rule:** Coding guide, section 6 (C2: "same job, different tasks"); decision list A2; question 3 in section 6.

- **Decision:** Keep: Tasks shift within roles (Max, 2027-01-02)
- **Reason:** Working with the list and giving feedback is a new task in the same job, even if it is small.
