# 00_Framework – framework, method and case selection

Version 1.1 · 2026-12-28 · Niels · Data Economy (Prof. Dr. Paul Drews, Leuphana), Group 2: AI and data science in B2C retail

This folder holds the final state of the framework work: the taxonomy, the rules for coding the 20 shortlist cases, the case selection, the method, the course requirements and how the framework came about. Everything is in English. It is meant for three things:

1. **Understand the framework** – what we ask of every case, and why.
2. **Check this folder** – find errors, contradictions and gaps, and note them in `Error_reports.md`.
3. **Code your cases** – with the coding guide, the template and the source PDFs in the repository, and learn about your cases on the way.

## What is in this folder

```
00_Framework/
├── README.md                     this file
├── Open_decisions.md             all open points: before/during coding, after coding, for the report
├── Error_reports.md              where you note errors you find in this folder
├── 1_Taxonomy/
│   ├── Framework_at_a_glance_A3.pdf / .png   the framework on one page
│   ├── Taxonomy_plain_words.md   the framework explained for newcomers
│   ├── Taxonomy.md               the 9 dimensions, the case profile, the grouping variable
│   └── Analysis_plan.md          roles, relations and counting rules for the cross-case comparison
├── 2_Coding/
│   ├── Coding_guide.md           all coding rules, incl. provisional rules for open questions
│   ├── Coding_template.md        the coding sheet, one per case
│   └── Coding_results.csv        one row per case; the basis of the comparison
├── 3_Cases/
│   ├── Final_shortlist.md        the 20 cases, the selection rules as applied, the limits of the selection
│   ├── Shortlist_screening_record.md   screening of all 57 longlist cases (dated record)
│   └── Use_Case_List.xlsx        the longlist workbook (export of 13 Dec 2026)
├── 4_Method_and_course/
│   ├── Method.md                 research design, taxonomy method, classification rules, conventions, link to the report
│   ├── Development_history.md    how the framework came about (dated record)
│   └── Course_information.md     what the lecture slides say about the project work
├── 5_Literature/
│   ├── References.md             all literature cited, in APA 7
│   ├── Reading_notes_top-down.md notes on the twelve top-down papers (dated record)
│   └── Oosthuizen_et_al_2021_AI_in_retail.pdf   the source of the four application areas
└── 6_Prompt_drafts/
    ├── DRAFT_check_this_folder.md   rough draft: let Claude check the folder
    └── DRAFT_code_one_case.md       rough draft: let Claude draft a coding sheet
```

## Where to start

**To understand the framework (about 30 minutes):** the A3 figure → `1_Taxonomy/Taxonomy_plain_words.md` → `1_Taxonomy/Taxonomy.md` → `1_Taxonomy/Analysis_plan.md`.

**To code a case:**

1. `2_Coding/Coding_guide.md`, section 1 (the steps) and section 9 (provisional rules).
2. Your case in `3_Cases/Final_shortlist.md`, especially "Check before coding", and part A of `Open_decisions.md`.
3. `1_Taxonomy/Taxonomy.md` for the dimensions and characteristics.
4. `2_Coding/Coding_template.md` → your sheet `<case ID>_coding.md` in the case folder.
5. Your summary row in `2_Coding/Coding_results.csv`.

**For the presentation and the report:** `4_Method_and_course/Method.md` (section 11 maps the material to the report chapters), `Development_history.md`, `Course_information.md` and `5_Literature/References.md`.

## Which file leads

Several files touch the same topics. If they differ, the leading file applies, and the difference goes into `Error_reports.md`.

| Topic | Leading file |
| --- | --- |
| Dimensions, characteristics, case profile | `1_Taxonomy/Taxonomy.md` |
| Coding rules, flags, provisional rules | `2_Coding/Coding_guide.md` |
| Relations and counting rules for the comparison | `1_Taxonomy/Analysis_plan.md` |
| The 20 cases, selection rules, limits of the selection | `3_Cases/Final_shortlist.md` |
| Open points | `Open_decisions.md` |
| Method and conventions | `4_Method_and_course/Method.md`; repository conventions: this README |

`Shortlist_screening_record.md`, `Development_history.md` and `Reading_notes_top-down.md` are dated records: they show how things stood at the time and are not updated.

## Working with Claude

AI-supported work is allowed in the course (per the group; no slide says so, `Open_decisions.md`, RP4); we disclose how we use it (`Method.md`, §9).

- Give Claude only the files a task needs, not the whole folder at once. To code a case: the files listed in `6_Prompt_drafts/DRAFT_code_one_case.md` and the PDFs of that case folder. To check the folder: all `.md` files and the workbook.
- The two prompt files are rough drafts. Check and adapt them before you use them, or write your own.
- Check every value Claude proposes against the passage in the PDF. Note in the coding sheet what Claude did and when you checked it (`Coding_guide.md`, section 3).
- `Shortlist_screening_record.md` is for looking up screening values, not a source of evidence.

## Repository

The group's repository is https://github.com/Maxderthj/Data-Economy. As of 28 December 2026:

- This folder belongs at the top level: `00_Framework/`.
- The case material is in `Cases/`, one folder per area (`Area 1 Knowledge`, `Area 2`, `Area 3 Operations`, `Area 4`), in it one folder per case. The case folders of Areas 2 and 3 carry the area number (e.g., `Cases/Area 3 Operations/03-REWE`), those of Areas 1 and 4 do not (e.g., `Cases/Area 1 Knowledge/Otto` for case 01-Otto).
- In a case folder: the source PDFs, under any file name, and a file with the URL and the retrieval date of each PDF (e.g., `Source_links`). If the retrieval date is missing, the date the PDF was added to the repository counts.
- For the coding, all sources in the case folder count, also those that are not in the longlist (`2_Coding/Coding_guide.md`, rule P8).
- The case ID (area number + company name, e.g., `04-Ocado`) is used in the documents, the coding sheets and `Coding_results.csv`.
- Add your coding sheet to the case folder as `<case ID>_coding.md` (e.g., `01-REWE_coding.md`), and your summary row to `00_Framework/2_Coding/Coding_results.csv`.

## Facts to know

- **Who codes what:** Area 1 Max, Area 2 Vrundavati, Area 3 Sushanth, Area 4 Gauri (she takes over Niels' Area 4 cases). Niels presents introduction, framework and results; the others are the experts for the cases of their area.
- **Dates** (`Course_information.md`): 2026-12-22 case analysis finalized, cross-case comparison and presentation started; 2027-01-12 our presentation (Group 2, 45 minutes; the session starts at 2:15 pm, "on time!"), by then the cross-case comparison is finalized, the research question answered and the project work reflected; 2027-01-26 final session with further information on the report; 2027-03-31 report.
- **Workbook:** `Use_Case_List.xlsx` is the export of the group's Google Sheet of 13 December 2026: https://docs.google.com/spreadsheets/d/1UuT-QOc713KyQCNpZ8kv7qFXDzliFZDnQbrYmmjirp4/edit. The Sheet is the living version. The "R" numbers (e.g., R43) are the rows of this export. The tab "Codebook" defines the longlist fields, not the taxonomy. The tab "Sources" holds the full references of all case sources. German appears only in source titles and search strings.
- **Bottom-up lists and Max's aggregation:** the group's Google Doc "Data Economy Framework": https://docs.google.com/document/d/1vTbpAK-gXwi3qgqvzXF1DpSInu1HsPRhPdNMcsJXfuQ/edit
- **Not in this folder** (kept by Niels): the prompts used to draft the project documents, the review reports, meeting notes and briefs, the intermediate versions of the taxonomy, the templates of the first iteration and Niels' Area 4 source list (given to Gauri separately).

## Glossary

| Term | Meaning |
| --- | --- |
| Dimension / characteristic | A question asked of every case / a possible answer to it |
| Exclusive / non-exclusive / ordinal | One answer per case / every answer that applies / answers run from less to more |
| Case profile | 12 further fields per case; recorded but not used to classify cases |
| Grouping variable | The application area (Oosthuizen et al., 2021); sorts the cases, not a dimension |
| Not reported / none reported | The sources are silent: a gap, not a finding |
| Not applicable | The dimension does not fit the case in content (open for "no direct work change", rule P3) |
| No direct work change | A finding in C1 under a strict rule (`Coding_guide.md`, section 5) |
| E→C / C→E | Empirical-to-conceptual (bottom-up) / conceptual-to-empirical (top-down); C→E also marks a characteristic from the literature without a case yet |
| Longlist only | A characteristic whose cases are on the longlist but not on the shortlist |
| Live* | In use, scale not stated; counted as live at scale (rule P1) |
| Eligible | A case that met S1 (a) and (b) in the screening |
| Fill case | A case that fills a place under S2 without being eligible (Area 1) |
| S1, S2 | The two case selection criteria (`Final_shortlist.md`) |
| K1–K5 | The five tests every dimension had to pass (`Taxonomy_plain_words.md`) |
| R number | Row in the tab "Longlist" of `Use_Case_List.xlsx` |
| Ac* | Academic source written by company staff or by the developers; not independent |
| x of n | How counts of non-exclusive dimensions read; they can add up to more than n |
| Flag | A mark on a provisional value (`Coding_guide.md`, section 9) |

## Versions

| Version | Date | Changes |
| --- | --- | --- |
| 1.0 | 2026-12-14 | First version, built from the final state of Niels' project documents. Checked before release by two independent reviews: of the folder plan (13 Dec) and of the folder itself (14 Dec). |
| 1.1 | 2026-12-28 | `Course_information.md` updated with the slides TU10 and TU11: new tasks, start time of the presentation, further information on the report announced for the final session. Follow-up changes in `Open_decisions.md`, `Method.md`, `Analysis_plan.md`, `Taxonomy_plain_words.md`, `Coding_guide.md` (one note on AI use), `References.md` and this README; status of the repository and of the draft coding brought up to date. Taxonomy, coding rules and shortlist are unchanged. Checked by an independent review run with Claude (28 Dec). Files that did not change keep v1.0 in their header. |
