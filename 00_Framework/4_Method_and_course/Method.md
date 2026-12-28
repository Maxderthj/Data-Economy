# Method

As of 2026-12-28 · Niels · Folder `00_Framework`, v1.1

This file describes how the group works: the research design, how the taxonomy was built and which rules shape the classification, how the cases were found and selected, how they are coded and compared, and how sources and AI tools are handled. It is the basis for chapter 2 "Approach" of the report. It replaces the earlier method description (in German, 15 November 2026) and keeps only what is still valid. Full references are in `5_Literature/References.md`; page numbers are the printed pages.

## 1 Research question and context

- **Research question** (set by the course; TU01, slide 61): *How do organizations in context X change due to the adoption of AI & data science?*
- **Context X:** AI and data science along the value chain of B2C retail (grocery, fashion, beauty, general merchandise and e-commerce). The cases are sorted into the four application areas of Oosthuizen et al. (2021): knowledge and insight management, inventory management, operations optimization and customer engagement.
- **Research process suggested by the course** (TU01, slide 61): (1) identify cases → (2) build analytical framework ⇄ (3) select cases → (4) case analysis → (5) cross-case comparison. Details and dates: `4_Method_and_course/Course_information.md`.
- **Team and areas:** Area 1 Max, Area 2 Vrundavati, Area 3 Sushanth, Area 4 Gauri and Niels (collection); in the case analysis Gauri codes Area 4.

## 2 Research design

| Level | Our choice | Core source |
| --- | --- | --- |
| Research design | Qualitative multiple case study based on secondary data | own classification, based on the assignment (TU01, slide 61; TU05, slide 7) |
| Data | Document analysis: press releases, company blogs, annual reports, trade and business press, consulting and vendor studies, academic case studies | Bowen (2009) |
| Analysis | Qualitative content analysis: inductive category formation and deductive category application | Mayring (2014) |
| Form of the framework | Taxonomy | Nickerson et al. (2013); Kundisch et al. (2022) |
| Logic of inquiry | Abductive: moving between cases and theory (TU05, slide 9: "combined") | Dubois & Gadde (2002) |

### 2.1 Multiple case study on secondary data

- The slides describe the task but use neither "multiple case study" nor "secondary data". The classification is our own, based on the assignment. A method source on case study research still has to be added for the report (`Open_decisions.md`).
- The course treats case analysis as a hermeneutic act, that is, as text interpretation; different theories or perspectives on the same material lead to different results (TU05, slide 7). It must therefore be traceable with which categories we interpret.
- One learning outcome is to use qualitative methods to analyze and compare use cases in a structured way (TU01, slide 10).
- Data are only existing documents that are public or available through the library. We conduct no interviews.

### 2.2 Document analysis (Bowen, 2009)

- **Definition:** a systematic procedure for reviewing and evaluating printed and electronic documents (p. 27).
- **Procedure:** skimming, thorough reading and interpretation, in an iterative process that combines elements of content analysis and thematic analysis (p. 32).
- **Advantages for us** (p. 31): efficient, because data are selected rather than collected; publicly available; stable, so they can be read repeatedly; they cover long periods.
- **Limitations** (pp. 31–32): insufficient detail, because the documents are not written for research; low retrievability (paywalls, registration); biased selectivity, because company and vendor sources show what the organization wants to show.
- **Consequences:** for each document we consider authenticity, credibility, accuracy and representativeness, with its original purpose, author and audience (p. 33). We record the source type, mark company and vendor figures and aim for two independent sources per case, so that findings converge (p. 28). Whether a dimension can be coded depends on what the documents contain. The procedure is reported in detail, as Bowen asks (p. 29).

### 2.3 Qualitative content analysis (Mayring, 2014)

Content analysis is category-driven and rule-guided: assigning a category to a passage remains interpretation, but it follows fixed rules.

- **Inductive category formation** (Fig. 14, p. 80) was used to derive the bottom-up dimensions from the cases. The selection criterion was the meta-characteristic (§3.2). As a rule of thumb, 10 to 30 categories give a good overview (p. 81).
- **Deductive category application** (Fig. 16, p. 96) is used to code the shortlist cases with the final taxonomy. Its core is the coding guideline with a definition, an anchor example and a coding rule for each category (p. 97); for us this is `2_Coding/Coding_guide.md`. If categories change so that earlier assignments no longer hold, the material is recoded (p. 98, rule D6.1; for inductive category formation p. 81 and p. 83, rule I4.4).
- **Intercoder agreement:** several people code the same material independently and compare. In qualitative research the main point is to understand differences and sharpen the rules (p. 42; p. 83, rule I7).

### 2.4 Taxonomy (Nickerson et al., 2013; Kundisch et al., 2022)

- **Definition:** a taxonomy consists of *n* dimensions, each with at least two characteristics that are mutually exclusive and collectively exhaustive, so that each object has exactly one characteristic in each dimension (Nickerson et al., 2013, p. 341).
- **Why a taxonomy fits the assignment:** TU05 asks for concepts that describe the cases and for a structure between them (TU05, slide 10); TU01 asks for a framework as the basis of the cross-case comparison (TU01, slide 69). A taxonomy gives exactly this basis: a matrix of all cases and all dimensions.
- **Established method:** Kundisch et al. (2022) analyzed 164 taxonomy articles in IS research; about two thirds of those published since 2013 follow Nickerson et al. They extend the method to an Extended Taxonomy Design Process with 18 steps in six phases (Fig. 1, p. 428) and 26 taxonomy design recommendations (TDR; Table 3, pp. 430–431).

### 2.5 Abductive logic (Dubois & Gadde, 2002)

TU05, slide 9 names three ways to develop a framework: top-down (deductive) from theories and models, bottom-up (inductive) from concepts in the case descriptions, and combined (abductive). Dubois and Gadde (2002) describe the combined way as "systematic combining", a continuous movement between the empirical world and the model world in which research question and framework are refined step by step. In Nickerson's terms, bottom-up is empirical-to-conceptual (E→C) and top-down is conceptual-to-empirical (C→E); Kundisch et al. (2022) recommend at least one iteration of each type (TDR 9). The content of Dubois and Gadde (2002) has not yet been checked against the full text.

## 3 Purpose, meta-characteristic and ending conditions

### 3.1 Purpose and users

- **Phenomenon:** AI and data science use cases in B2C retail and the organizational change that goes with them.
- **Purpose:** to describe and classify the cases in a uniform way, so that a reasoned case selection is possible and the cases can be compared across areas. The purpose is **descriptive**.
- **Users:** first the group (case selection, case analysis, cross-case comparison), second the readers of the report.
- **From describing to explaining:** the taxonomy gives the categories, not yet the answer to *how* organizations change. The cross-case comparison therefore relates design and change dimensions to each other (contingencies; Mayring, 2014, Fig. 16, step 7). The relations are set out in `1_Taxonomy/Analysis_plan.md`.

### 3.2 Meta-characteristic

The meta-characteristic is the most comprehensive characteristic; all dimensions and characteristics should follow from it, and it is chosen according to the purpose (Nickerson et al., 2013, p. 343).

- **Final wording** (in `1_Taxonomy/Taxonomy.md`): characteristics of AI and data science use cases in B2C retail that describe (a) how a use case is designed and deployed – AI function, sourcing, users, the interplay of humans and AI, maturity and value logic – and (b) how its adoption changes the organization – processes, roles and skills, jobs, structures and enablers, offerings and business model.
- **Original wording** (first draft, 15 November 2026): characteristics of AI and data science use cases in retail that describe (a) how a use case is designed – data, methods and the interplay of humans and AI – and (b) how its adoption changes the organisation – processes, roles and skills, structures, offerings and business model. A revision on the same day widened part (a) to "designed and deployed – data, methods, the interplay of humans and AI, intended outcome and maturity".
- **Why it changed:** part (a) now names what the final dimensions ask (AI function instead of data and methods, which went to the case profile; sourcing, users, value logic). Part (b) adds jobs and enablers. Kundisch et al. (2022) recommend reviewing the meta-characteristic after the first iterations (TDR 5). The first bottom-up iteration started on 14 November, before the meta-characteristic was formally agreed; until then the research question guided it.
- The application area is a grouping variable outside the taxonomy (§5.5), so it need not follow from the meta-characteristic.

### 3.3 Ending conditions

**Objective ending conditions** (Nickerson et al., 2013, Table 2, p. 344). The fundamental condition is that the taxonomy meets the definition in §2.4. In addition: (1) all objects, or a representative sample, have been examined; (2) no object was merged or split in the last iteration; (3) every characteristic of every dimension is held by at least one object; (4) no dimensions or characteristics were added in the last iteration; (5) none were merged or split in the last iteration; (6) every dimension is unique; (7) every characteristic is unique within its dimension; (8) every cell, that is every combination of characteristics, is unique.

**Subjective ending conditions** (Nickerson et al., 2013, Table 3, p. 344): the taxonomy should be **concise** (as an orientation 7 ± 2 dimensions, a rule of thumb that goes back to Miller, 1956), **robust** (enough dimensions and characteristics to separate the cases), **comprehensive** (all cases can be classified, all relevant dimensions are included), **extendible** and **explanatory**.

**How we apply them:**

- All objective conditions apply, with two marked exceptions to condition 3: characteristics from the literature without a case yet (C→E) may stay empty if they are marked (Kundisch et al., 2022, TDR 19), and characteristics whose cases are on the longlist but not on the shortlist are marked "longlist only".
- Missing information is handled by the residual characteristic "not reported" (§5.2), so that the fundamental condition can be met with secondary data.
- The subjective conditions are judged by group consensus, as many studies do (Kundisch et al., 2022, p. 432).
- **Status:** the ending conditions have not yet been checked. The coding of the 20 shortlist cases is the first full classification; the conditions are checked after it (`Open_decisions.md`).
- **Size:** nine dimensions are the upper end of 7 ± 2; 43 characteristics are above Mayring's 10 to 30. The report should state this.

## 4 How the taxonomy was developed

The steps, versions and decisions are recorded in `4_Method_and_course/Development_history.md`. In short:

1. **Start bottom-up (E→C).** Kundisch et al. (2022) recommend starting conceptual-to-empirical when the knowledge base holds relevant insights, and empirical-to-conceptual when many objects are available (TDR 7); both applied. We started bottom-up because the purpose is descriptive (TDR 8) and the course asks for bottom-up concepts first (TU05, slide 10).
2. **Five bottom-up lists** (14–16 November): each person derived concepts from their own cases; 97 concepts. First merge → v0.1 (8 dimensions plus case profile).
3. **Top-down round** (21–22 November): twelve papers read in full (`5_Literature/Reading_notes_top-down.md`); 28 candidate dimensions; merged long version.
4. **Systematic aggregation** (29 November): all concepts pooled with a guiding question, clustered and tested against K1 cross-category, K2 grounding, K3 relevance, K4 parsimony and K5 discrimination.
5. **The cut** to two candidates (11 and 8 dimensions); the group chose 11 (by 4 December).
6. **After the shortlist** (13 December): workforce effect and direction of work change moved to the case profile under the threshold for "not reported" → 9 dimensions.

**Planned and actual.** The original plan foresaw a separate confirmation round over all longlist cases before the case selection. In practice the dimensions were derived from the case descriptions and the literature; the coding of the 20 shortlist cases is the first full classification.

## 5 Classification rules

### 5.1 Exclusive and non-exclusive dimensions

One characteristic per dimension is the rule. Where several characteristics hold at the same time and the sources do not rank them, a dimension is marked non-exclusive and the exception is justified (Kundisch et al., 2022, TDR 18). U4 value logic, C2 roles and C4 organizational enablers are non-exclusive; the reasons are in `1_Taxonomy/Taxonomy.md`. Only 48% of the IS taxonomy articles analyzed by Kundisch et al. (2022, Table 2, p. 426) state clearly whether their characteristics are exclusive; we state it for every dimension.

### 5.2 Missing information: "not reported", "not applicable" and "no direct work change"

- **"Not reported" / "none reported"** is a residual characteristic for a gap in the sources. It is marked and reported with its frequency in the results.
- **Threshold:** a dimension that the sources leave "not reported" in more than 5 of the 20 shortlist cases (25%) moves to the case profile. The rule was proposed in November with 20% only as an example; the number has no literature source. The group set it at 5 of 20 on 13 December 2026, **after the screening**, when it was clear that workforce effect (17 of 20) and direction of work change (11) could not be compared across cases. The method section of the report should say so and give the reason: with 20 cases one case is 5 percentage points, so the rule is written in counts, and each remaining dimension rests on at least 15 coded cases. The rule applies to the coded values, not only to the screening values.
- **"Not applicable"** is different from "not reported": the dimension does not fit the case in content, for example roles in a case where nobody's work changes. Whether a case with "no direct work change" takes "not applicable" or "not reported" in C2 is still open; until then a provisional rule applies (`2_Coding/Coding_guide.md`, rule P3).
- **"No direct work change"** in C1 is a finding, not a gap, and follows a strict rule (`2_Coding/Coding_guide.md`, section 5).

### 5.3 Empty characteristics

Characteristics from the literature without a case (C→E) may stay empty as long as they are marked (TDR 19). Characteristics with longlist cases only are marked "longlist only". Both stay, because the taxonomy was developed on the longlist.

### 5.4 Main application

A case is one company with one AI or data science application. Where a case bundles several applications, the main application named in the use-case title is coded; further applications go to the notes. Where the title names several, the group sets the main application or splits the case (provisional rule P5 in the coding guide).

### 5.5 Application area as grouping variable

The application area (Oosthuizen et al., 2021) sorts the cases but is not a dimension, for three reasons: the distribution of cases across areas was fixed by the case collection, so as a dimension it would say nothing beyond the selection; exclusivity rests only on a convention (assign the main area, mention others in the notes); and its origin is conceptual, not from the cases. In the cross-case comparison it stays as the grouping variable (the rows of the comparison grid).

## 6 Case search and longlist

- **Documentation:** the workbook `3_Cases/Use_Case_List.xlsx` documents the search following vom Brocke et al. (2015): tabs Overview, Longlist, Sources, Search strategy, Search log and Codebook. The Codebook defines the longlist fields, not the taxonomy. The Google Sheet is the living version; the xlsx in this folder is the export of 13 December 2026.
- **Unit of analysis:** one case = one company + one AI or data science application.
- **Inclusion criteria:** IC1 a named B2C retailer; IC2 a concrete AI or data science application of this company; IC3 live or at least piloted; IC4 at least one reliable source, ideally two independent ones; IC5 published 2015–2026. **Exclusion criteria:** EC1 unreliable sources (app store listings, job ads, patents, AI trackers, SEO sites, blogs without sources, LinkedIn posts); EC2 duplicates (same company and application = one case); EC3 no retail context.
- **Channels and source types:** company sources, trade press and news, consulting and research reports, vendor content, scientific literature (source types after TU01, slide 62). Search strings, channels and the team procedure are in the tab "Search strategy"; every search is in the tab "Search log", including backward search in overview sources (Webster & Watson, 2002).
- **Rules:** only cases and sources that a team member has checked personally go into the longlist; searches with an AI assistant are marked "with Claude".
- **Result:** 57 cases (Area 1: 9, Area 2: 10, Area 3: 12, Area 4: 26), against a plan of 10 per team member (TU04, slide 7).

## 7 Case selection

The 20 shortlist cases were selected by two criteria, S1 explanatory power for T2, U3 and U4, and S2 five cases per area, with a guardrail against selecting by expected relations. This is a purposive selection for variety, close to the "diverse case" technique (Seawright & Gerring, 2008). All rules as applied, the group decisions and the limits of the selection are in `3_Cases/Final_shortlist.md`.

## 8 Case analysis and cross-case comparison

- **Coding:** deductive category application with the coding guide `2_Coding/Coding_guide.md`. Each person codes the five shortlist cases of their area; every code rests on a passage in the sources. Each case gets a coding sheet (`2_Coding/Coding_template.md`) in its case folder; the values are collected in `2_Coding/Coding_results.csv`.
- **Open questions during coding** are coded with provisional rules and flags, so that a later group decision does not require recoding (`2_Coding/Coding_guide.md`, section 9).
- **Double coding:** whether some cases are coded twice by different people is a proposal for the group; the procedure and the measure are in the coding guide, section 10.
- **After coding:** the threshold for "not reported" is applied to the coded values (§5.2), and the ending conditions are checked (§3.3).
- **Cross-case comparison:** the comparison grid (areas × dimensions) and the relations between dimensions, as set out in `1_Taxonomy/Analysis_plan.md`. The course asks for the research question to be answered on the basis of this comparison (TU11, slide 7).

## 9 Source criticism and use of AI

- **Source criticism:** state the source type for every source, mark company and vendor figures, and look for at least one independent second source (Bowen, 2009, pp. 28, 33). Academic sources written by company staff or by the developers (Ac*) and trade-press texts written by a vendor do not count as independent (`2_Coding/Coding_guide.md`, section 4).
- **Currency:** before the final classification, check whether very recent cases have changed; later developments are coded only with their own source and date (in the spirit of Kundisch et al., 2022, TDR 22).
- **Transparency:** only 22% of the articles analyzed by Kundisch et al. (2022, Table 2, p. 426) report the development process in full. Our records (`Development_history.md`, the screening record, the coding sheets) are therefore a quality feature of the report.
- **Use of AI:** according to the group, AI-supported work is explicitly allowed in the course; no slide up to TU11 says so, and the source still has to be added for the report (`Open_decisions.md`). Leuphana leaves the rule to the lecturers and suggests documenting the use, for example as a bullet list, a reflective paragraph or a reflection diary (Leuphana Universität Lüneburg, n.d.). We disclose the use as follows:
  - searches with an AI assistant are marked "with Claude" in the search log;
  - most project documents, including this folder, were drafted with Claude and checked by Niels;
  - three independent review runs with Claude checked key documents without knowing how they were made: the project documents (15 November), the shortlist (7 December) and the plan for this folder (13 December); the reports are kept by Niels;
  - every coding sheet records whether and how AI was used and when the coder checked the values against the sources (`2_Coding/Coding_guide.md`, section 3);
  - chapter 6 of the report reflects on the use of AI tools.

## 10 Conventions

| Topic | Convention | Example |
| --- | --- | --- |
| Case ID | area number (two digits) + company name; spaces and apostrophes become hyphens | `04-Ocado`, `02-ALDI-SÜD`, `03-Sams-Club` |
| Longlist row | "R" + row number in `Use_Case_List.xlsx` (export of 13 December 2026) | `R43` |
| Evidence | citation key as in the tab "Sources" (for a source not in the workbook: author or organization and year), PDF file name, location, short anchor | `Ocado Group (2016), 02_….pdf, para. 3; "…"` |
| Slide reference | in working documents "TU05, slide 10"; in the report "Drews (2026e, slide 10)" (letters in `5_Literature/References.md`) | `TU05, slide 10` |
| Dates in new texts | ISO 8601 | `2026-12-15` |
| Files in the repository | see `README.md`, "Repository" | |

## 11 Link to the report

The report has seven chapters and about 20–30 pages per group plus a digital appendix (TU01, slide 70; TU11, slide 12; `Course_information.md`, "Report"). Further information on the report is announced for the final session on 2027-01-26 (TU11, slide 11; date derived).

| Chapter | What it draws on |
| --- | --- |
| 1 Introduction | Context of B2C retail, research question, the four areas (Oosthuizen et al., 2021) |
| 2 Approach | 2.1 research design (§2); 2.2 case search and longlist (§6, workbook); 2.3 taxonomy development (§3–5, `Development_history.md`); 2.4 case selection (`Final_shortlist.md`); 2.5 case analysis and cross-case comparison (§8, `Coding_guide.md`, `Analysis_plan.md`) |
| 3 Results | Final taxonomy (`Taxonomy.md`, A3 figure); classification of the 20 cases (`Coding_results.csv`); frequency of "not reported" per dimension; patterns per area; relations between design and change |
| 4 Discussion | Answer to the research question across the four areas; limitations (secondary data, company and vendor sources, selection on the outcome, size of the taxonomy) |
| 5 Conclusion | Key findings, outlook |
| 6 Reflection on project work | Team organization, division of work, decisions (`Development_history.md`), use of AI tools (§9) |
| 7 Appendix | Workbook, source PDFs, coding sheets, coding guide, development history |
