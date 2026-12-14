# AI in B2C retail – the taxonomy (9 dimensions)

As of 2026-12-14 · Niels · Folder `00_Framework`, v1.0

This file holds the taxonomy itself: what it describes, its nine dimensions with their characteristics, which dimensions are exclusive, the case profile and the grouping variable. How to code the cases is in `2_Coding/Coding_guide.md`; how the coded cases are compared is in `1_Taxonomy/Analysis_plan.md`. `1_Taxonomy/Taxonomy_plain_words.md` explains the framework for newcomers, and the A3 figure `Framework_at_a_glance_A3` shows it on one page.

## About this taxonomy

The taxonomy describes each AI use case with nine questions in three groups: two on the AI, four on its use and three on how the organization changes. The group chose a version with 11 dimensions over a leaner variant with eight, because sourcing, maturity and value logic may explain why organizations change differently. After the shortlist, workforce effect (C3) and direction of work change (C5) moved to the case profile: the sources leave them "not reported" in 17 and 11 of the 20 shortlist cases, above the threshold of 5 (group decision of 13 December 2026). The other dimensions keep their codes, so C4 follows C2. How the framework came about is in `4_Method_and_course/Development_history.md`.

- **Research question (set by the course):** How do organizations in context X change due to the adoption of AI & data science? Context X = B2C retail (grocery, fashion, beauty, general merchandise and e-commerce).
- **Meta-characteristic:** characteristics of AI and data science use cases in B2C retail that describe (a) how a use case is designed and deployed – AI function, sourcing, users, the interplay of humans and AI, maturity and value logic – and (b) how its adoption changes the organization – processes, roles and skills, jobs, structures and enablers, offerings and business model.
- **Objects:** the taxonomy was developed on the longlist of use cases in four application areas (Oosthuizen et al., 2021), planned with 10 each in areas 1–3 and 20 in area 4; the longlist holds 57 (9 / 10 / 12 / 26). Coding and the cross-case comparison cover the final shortlist: 20 cases, five per area (`3_Cases/Final_shortlist.md`). One case = its main application, as the use-case title names it. Case ID = area number + company name, e.g., 04-Ocado.
- **Reading the tables:** each dimension is a question asked of every case; its characteristics are the possible answers. Exclusive = one answer per case; non-exclusive = every answer that applies; ordinal = the answers run from less to more. "Not reported" marks a gap in the sources. C→E (conceptual-to-empirical) marks a characteristic that comes from the literature and has no case yet; "longlist only" marks one whose cases are not on the shortlist.
- **Sources of the dimensions:** M, G, N, S, V = the bottom-up lists of Max, Gauri, Niels, Sushanth and Vrundavati's case workbook, collected in the group's Google Doc "Data Economy Framework": https://docs.google.com/document/d/1vTbpAK-gXwi3qgqvzXF1DpSInu1HsPRhPdNMcsJXfuQ/edit. Author names = papers of the top-down round (`5_Literature/Reading_notes_top-down.md`).
- **Example cases** are shortlist cases, named by their ID. Those for T2, U3, U4, C1, C2 and C4 come from the screening (`3_Cases/Shortlist_screening_record.md`); those for T1, U1 and U2 are first readings of the longlist descriptions. All are provisional: the coding confirms or replaces them.

## The taxonomy

Nine dimensions with 43 characteristics, plus "not reported" or "none reported" in the six dimensions where the sources can be silent.

| Technology | Characteristics (example cases) |
| --- | --- |
| **T1 AI function** – What does the AI produce? *(exclusive; sources: M, G, N, S, V; Parasuraman et al.; Huang & Rust)* | Recognize (04-Ocado, 02-ShopRite) · Analyze and explain (01-Kroger, 01-Tchibo) · Predict (04-bonprix, 03-Coupang, 02-Shoeby) · Recommend and optimize (03-Tesco, 02-ALDI-SÜD, 02-GUESS) · Generate and converse (04-JD.com, 04-Michaels, 04-Best-Buy) · Act physically (03-JD.com robots, 03-REWE ovens) |
| **T2 Sourcing** – Who built or supplied the AI? *(exclusive; sources: M, N, S, V; Cao)* | In-house (02-ALDI-SÜD, 03-Coupang, 04-Ocado, 04-bonprix) · Acquired (01-Kroger) · Vendor product (02-Shoeby, 01-Rossmann, 04-Michaels) · Co-development (03-Tesco, 03-JD.com) · not reported |

| Use | Characteristics (example cases) |
| --- | --- |
| **U1 Primary user** – Who works with or receives the output? *(exclusive; sources: M, G, N, V; Guha et al.)* | Customers (04-JD.com, 04-bonprix) · Front-line staff (01-Rossmann, 03-REWE, 02-ShopRite) · Specialists and planners (02-Shoeby, 02-Kotsovolos, 04-Michaels) · Suppliers and partners (03-Coupang vendors) · No direct user (03-JD.com robots) |
| **U2 Human role and level of automation** – How far does the AI act on its own? *(exclusive, ordinal; sources: G, N, S, V; Parasuraman et al.; Fildes et al.; Larivière et al.; Winkelhaus et al.)* | AI informs (01-REWE, 01-Kroger, 01-Tchibo; to confirm) · AI drafts or proposes, human decides (02-Kotsovolos) · AI acts, human supervises or overrides (02-Shoeby) · AI acts without review (04-bonprix, 04-Ocado) · not reported |
| **U3 Maturity** – How far has the implementation progressed? *(exclusive; ordinal from pilot to live at scale – "scaled back or stopped" and "not reported" stand outside this order; sources: M, N, S, V)* | Pilot (longlist only: Magnit, Chewy) · Partial rollout (04-bonprix, 02-ShopRite, 02-GUESS) · Live at scale (03-JD.com, 02-Shoeby) · Scaled back or stopped (longlist only: Kroger fulfillment centers) · not reported |
| **U4 Value logic** – What value is the use case meant to create? *(non-exclusive; sources: Cao; Wixom & Ross)* | Automation (04-Ocado, 02-ALDI-SÜD) · Hyper-personalization (04-bonprix, 04-Michaels) · Complementarity of people and AI (04-Best-Buy, 04-Ocado, 01-REWE) · Innovation (04-JD.com) · Selling data (01-Kroger retail media) |

| Organizational change | Characteristics (example cases) |
| --- | --- |
| **C1 Level of change** – How far does the change reach? *(exclusive, ordinal; sources: M, N, S, V; Venkatraman)* | No direct work change (04-bonprix, to confirm under the strict rule in `2_Coding/Coding_guide.md`) · Task level (04-Ocado, 02-ShopRite, 01-Rossmann) · Internal integration (longlist only: Magnit) · Process level (04-Michaels, 02-ALDI-SÜD centralized, 02-GUESS standardized) · Network redesign (03-Coupang vendor slots) · Offering and business model (04-JD.com, 01-Kroger retail media, 03-Tesco) · not reported |
| **C2 Roles** – How do roles change? *(non-exclusive; sources: M, N, S; Larivière et al.; Huang & Rust; Alavi et al.)* | Tasks shift within roles (02-Shoeby, 02-Kotsovolos, 03-REWE) · Redeployment and reskilling (longlist only: IKEA) · New roles (01-Rossmann, 04-JD.com) · none reported |
| **C4 Organizational enablers** – What did the organization set up for it? *(non-exclusive; sources: M, N, S, V; Mikalef & Gupta; Cao; Guha et al.; Alavi et al.; Venkatraman; Fildes et al.; Wixom & Ross)* | Dedicated AI unit (01-Kroger 84.51°, 04-JD.com) · Cross-functional or partner team (04-Ocado, 03-Tesco, 04-Michaels) · Governance rules (03-Coupang) · Training and enablement (01-Tchibo, 01-Rossmann, 04-Best-Buy) · Data and system foundation (02-Shoeby, 02-GUESS, 02-ALDI-SÜD) · Changed performance criteria and incentives (no case yet, C→E) · none reported |

Short definitions of every characteristic and the rules for choosing between them are in `2_Coding/Coding_guide.md`.

## Exclusive and non-exclusive dimensions

Six dimensions are exclusive; U4, C2 and C4 are non-exclusive. Exclusive is the rule, and each exception carries a reason (`4_Method_and_course/Method.md`, §5.1; Kundisch et al., 2022, TDR 18).

- **Why exclusive is the rule:** by the definition of Nickerson et al. (2013), each case has exactly one characteristic per dimension (`Method.md`, §2.4). The classification stays unambiguous: a dimension's counts add up to the number of cases, and two dimensions can be crossed, for example U2 × C1.
- **What the exclusive dimensions ask for:** one position per case – a level (U2, U3, C1) or one main feature (T1 main output, U1 primary user, T2 who built or supplied it). Where several fit, the coding rules decide.
- **When an exception is justified:** several characteristics hold at the same time, and the sources do not rank them. A forced choice would then be arbitrary and would drop what the comparison needs.

| Dimension | Why it is non-exclusive |
| --- | --- |
| U4 Value logic | Goals stack: one use case can aim at automation and hyper-personalization at once. With one goal per case, the relation U4 → C1 would depend on which goal the coder picked. |
| C2 Roles | Role changes happen side by side: tasks can shift within roles while new roles appear. The relation U2 → C2 needs every kind of role change a case shows. |
| C4 Organizational enablers | Companies set up enablers in bundles, such as Tchibo's training and AI team, or Coupang's rules and cross-functional team. The relation enabler vs. effect (C4 → C1, C2) asks which enablers go with which change. |

In a non-exclusive dimension a case counts once for each characteristic that applies. The counts then read as "x of n cases" and can add up to more than n. Well-documented cases collect more characteristics there; the evidence level helps to weigh them. The A3 figure draws the three with a dotted outline.

## Case profile

The profile records what describes a case but is not a dimension. It is coded for every case, allows several values per field and does not count toward 7 ± 2. Its twelve fields come in three blocks: **AI details** add depth to the technology, the **starting point** says where and why the case began, and the **results** say what came of it, how work changed and how sure we are. The rules for filling the fields are in `2_Coding/Coding_guide.md`.

| Block | Field | Values or content |
| --- | --- | --- |
| AI details | Data basis | main and second source; personal data yes/no; data ownership; origin: own · partner · third-party; integration with existing systems |
| AI details | Technique and GenAI | technique family; GenAI yes/no; named model; vendor or partner |
| Starting point | Segment and country | retail segment; main market as ISO code |
| Starting point | Trigger | short text + type: volume or capacity pressure · manual effort · customer experience gap · technology limitation · cost or loss · strategic pressure |
| Starting point | Intended outcome | same values as reported impact; several allowed |
| Results | Reported impact | cost and efficiency · revenue and sales · customer engagement and experience · availability and forecast quality · waste and sustainability · employee productivity; main KPI with value, date and source type |
| Results | Main challenge | data quality and integration · privacy, regulation and trust · accuracy and reliability · employee acceptance and skills · cost, ROI and scalability · vendor dependence · bias and appropriateness · silos and coordination · strain and monitoring of staff · none reported |
| Results | Evidence level | independent · company · vendor · no figures; number of independent sources; source type of the change evidence; coding status; flag forecast gains that rest on vendor figures only (Fildes et al.) |
| Results | Scale and outlook | stores, users or volume with start year; next steps and announced changes with date |
| Results | Customer role | takes over tasks · co-creates or customizes (C→E) · unchanged or no customer part · not reported (Larivière et al.; Huang & Rust) |
| Results | Workforce effect | fewer jobs, hires or working hours (02-ALDI-SÜD fewer hours; 03-JD.com fewer jobs, one site) · kept, staff redeployed · not reported; add "more jobs" if a case shows it (Huang & Rust) |
| Results | Direction of work change | toward judgment, empathy and advice · toward technical and data work · toward narrower, paced or monitored work (C→E; 03-REWE may fill it) · in several directions · not reported (Winkelhaus et al.; Huang & Rust; Larivière et al.) |

Workforce effect and direction of work change were dimensions C3 and C5 until the group set the threshold for "not reported" at 5 of 20; their codes are not reused. Customer role is filled for every case, whatever its area; it returns as a dimension if the coding shows that it separates cases beyond Area 4 (`Open_decisions.md`).

## Application area: the grouping variable

The application area sorts the cases; it is not a dimension. Every case belongs to one of four areas after Oosthuizen et al. (2021): knowledge and insight management, inventory management, operations optimization and customer engagement. The group's case workbook splits them into 23 sub-categories. Where this number comes from is being checked, and the A3 figure, which attributes the 23 sub-categories to Oosthuizen et al., will be corrected (`Open_decisions.md`, D2 and D3). The longlist holds 9, 10, 12 and 26 cases (planned: 10, 10, 10 and 20); the final shortlist has five per area.

- **How we use it:** in the cross-case comparison the areas are the rows and the dimensions the columns. For each area we count how its shortlist cases are coded, for example in C1, C2 and C4 (`1_Taxonomy/Analysis_plan.md`).
- **Why it is not a dimension:** the areas were fixed when we collected the cases, so as a dimension they would only repeat the case selection. They come from the literature, not from the cases. A case gets exactly one area only by a rule: if it fits several, the main area counts (`Method.md`, §5.5).

## Size and characteristics without a shortlist case

- Nine dimensions are the upper end of 7 ± 2 (Nickerson et al., 2013); 43 characteristics are above Mayring's rule of thumb of 10–30 categories (`Method.md`, §3.3).
- Characteristics without a shortlist case stay, because the taxonomy was developed on the longlist: pilot and scaled back or stopped (U3), internal integration (C1), redeployment and reskilling (C2).
- No case yet (C→E): changed performance criteria and incentives (C4), co-creates or customizes (profile, customer role) and narrower work (profile, direction of work change). They may stay empty as long as they stay marked (Kundisch et al., 2022, TDR 19).
- U2 "AI informs" still needs a confirmed Area 1 case.
- Open points on the taxonomy are collected in `Open_decisions.md`.
