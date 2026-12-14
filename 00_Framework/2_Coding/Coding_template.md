# Coding sheet: [case ID] · [company] · [use-case title]

Template · Folder `00_Framework`, v1.0 · Copy this file, name it `<case ID>_coding.md` (e.g., `04-Ocado_coding.md`) and save it in the case folder of the repository. The rules are in `2_Coding/Coding_guide.md`; the dimensions and characteristics in `1_Taxonomy/Taxonomy.md`. Delete the hints in *italics* when you fill in the sheet.

| | |
| --- | --- |
| Case ID | *as in `3_Cases/Final_shortlist.md`, e.g., 04-Ocado* |
| Row in `Use_Case_List.xlsx` | *e.g., R43* |
| Company | |
| Use-case title | *as in `2_Coding/Coding_results.csv`* |
| Area | *1 / 2 / 3 / 4* |
| Coded by | |
| Date | |
| Folder version used | *e.g., 00_Framework v1.0* |
| Coding status | *draft / checked against all PDFs / final* |

## 1 Main application

*Which application is coded? Name further applications that are not coded (Coding guide, rule P5).*

## 2 Sources

*One row per source in the case folder; all of them count (Coding guide, rule P8). Citation key as in the tab "Sources" of the workbook; for a source that is not in the workbook, author or organization and year, and "no" under "In workbook". A longlist source you could not obtain gets a row with "not obtained", the reason and the date (Coding guide, section 4). Source types and "independent": Coding guide, section 4.*

| No. | Citation key | PDF file name | In workbook (yes/no) | Source type | Independent (yes/no) | Date of the source | Read and checked personally (date) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |

**Source conflicts and how they were settled** *(Coding guide, rule P6)*:

-

## 3 Taxonomy

*One value per exclusive dimension; every value that applies in U4, C2 and C4. Evidence: citation key, PDF file name, location; "anchor of at most 10 words" or paraphrase (Coding guide, section 2). Flags: Coding guide, section 9.*

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | | | | |
| T2 Sourcing | | | | |
| U1 Primary user | | | | |
| U2 Human role and level of automation | | | | |
| U3 Maturity | | | | |
| U4 Value logic *(non-exclusive)* | | | | |
| C1 Level of change | | | | |
| C2 Roles *(non-exclusive)* | | | | |
| C4 Organizational enablers *(non-exclusive)* | | | | |

## 4 Case profile

*Several values and free text allowed. Mark company figures (C) and vendor figures (V), always with date.*

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | | | |
| AI details | Technique and GenAI | | | |
| Starting point | Segment and country | | | |
| Starting point | Trigger | | | |
| Starting point | Intended outcome | | | |
| Results | Reported impact | | | |
| Results | Main challenge | | | |
| Results | Evidence level | | | |
| Results | Scale and outlook | | | |
| Results | Customer role | | | |
| Results | Workforce effect | | | |
| Results | Direction of work change | | | |

## 5 Comparison with the screening values

*Only after coding: compare your values with the row of this case in `3_Cases/Shortlist_screening_record.md` (T2, U3, U4, C1, C2, C4 and the former C3, C5). Explain every difference.*

| Dimension | Screening value | Coded value | Why different |
| --- | --- | --- | --- |
| | | | |

## 6 Questions for the group

*Ambiguous cases, rules that did not fit, values you are unsure of (Coding guide, section 8).*

-

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | *e.g., Claude Opus 5.5* |
| What the AI did | *e.g., first draft of all values from the PDFs* |
| Own check | *what you checked against the PDFs, and when* |

## 8 The case in five sentences *(optional, for the presentation)*

*What the company did, what the AI does, what changed in the organization, what came out of it, how sure we are.*

## 9 Summary row for `Coding_results.csv`

*One line in the column order of `2_Coding/Coding_results.csv` (31 fields). Copy it into your row of the CSV, or fill the row in a spreadsheet program and save it as CSV.*

- *Values exactly as in `Taxonomy.md`; several values separated by "; ".*
- *Put every field that contains a comma or a semicolon in double quotes, e.g., `"AI drafts or proposes, human decides"`. Many characteristics contain commas; without quotes all later columns shift.*
- *Profile fields only with their type values; details stay in this sheet. `scale_outlook`: number of stores or users and start year only (e.g., `"650 stores; 2024"`). `independent_sources`: a number.*
- *`flags`: `<dimension>: <flag>`, several separated by "; " (e.g., `"U3: Live* (scale not stated); U4: U4 inferred"`).*
- *`coding_status`: not started / draft / checked against all PDFs / final. `double_coded_by`: name, or empty.*
- *Check afterwards that your row still has 31 fields.*

```
case_id,area,coder,company,use_case,xlsx_row,T1,T2,U1,U2,U3,U4,C1,C2,C4,data_basis_origin,genai,segment,country,trigger_type,intended_outcome,reported_impact,main_challenge,independent_sources,scale_outlook,customer_role,workforce_effect,direction_of_work_change,flags,coding_status,double_coded_by
```
