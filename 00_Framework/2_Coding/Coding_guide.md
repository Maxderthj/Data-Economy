# Coding guide

As of 2026-12-28 · Niels · Folder `00_Framework`, v1.1

This guide says how to code a shortlist case: how to work with the sources, which rules apply to every dimension, how to choose between characteristics, how to fill the case profile, and what to do while some group decisions are still open. It is the leading file for coding rules; other files only summarize them. The dimensions and characteristics themselves are in `1_Taxonomy/Taxonomy.md`.

## 1 The coding step by step

1. **Read** `1_Taxonomy/Taxonomy.md` and this guide. Look up your case in `3_Cases/Final_shortlist.md`: its sources and the column "Check before coding".
2. **Check your sources personally.** Only sources you have read yourself count as evidence (section 4). Save each source as PDF in the case folder of the repository; file names are free (`README.md`, "Repository"). All sources in the case folder count, also those that are not in the longlist (rule P8).
3. **Settle source conflicts** of your case before you code (group decision of 13 December). Record both readings and your choice in the coding sheet (section 9, rule P6).
4. **Copy** `2_Coding/Coding_template.md`, name it `<case ID>_coding.md` (e.g., `04-Ocado_coding.md`) and save it in the case folder.
5. **Code from the sources:** every dimension and every profile field, each with its evidence (section 2). Only then compare your values with the screening values in `3_Cases/Shortlist_screening_record.md` and explain every difference in the notes.
6. **Mark** provisional values with the flags in section 9 and write open questions for the group at the end of the sheet.
7. **Enter** the summary row of your sheet in `2_Coding/Coding_results.csv` (one row per case, already prepared).
8. **Ambiguous cases:** note them in the sheet; the group settles them, and each decision becomes a rule in this guide (Mayring, 2014, p. 83, rule I7).

## 2 Evidence rules

- **Code only what the sources say.** Every code rests on a passage in the sources. No prior knowledge, no search snippets, no source outside the case folder, no guessing.
- **Format of the evidence:** the citation key as in the tab "Sources" of `3_Cases/Use_Case_List.xlsx` (for a source that is not in the workbook: author or organization and year), the PDF file name, the location (page for PDFs, heading or paragraph for web pages, e.g., "para. 4") and a short verbatim anchor of at most 10 words in quotation marks, or a paraphrase. Example: `Ocado Group (2016), 02_….pdf, para. 3; "focus on solving problems"`.
- **The longlist is a starting point, not evidence.** The columns of `Use_Case_List.xlsx` (Description, Reported results, Organizational change) and the screening values are summaries. Some longlist entries are known to be uncorrected (for example the Ocado volume of "around 10,000 customer emails per day", which no checked source supports). Check every value in the PDF.
- **Findings in your own words**, short and factual. Verbatim quotes only as short anchors.
- **Mark figures:** company figures with (C), vendor figures with (V), always with the date of the source.
- **Missing information is a result.** Where the sources are silent, code "not reported" or "none reported" (section 5). Do not fill gaps.

## 3 Working with Claude

AI-supported work is allowed in the course (per the group; no slide says so, `Open_decisions.md`, RP4). To keep it traceable for the report (chapter 6, reflection):

- Give Claude only the PDFs of the case folder as sources, plus the files of this folder listed in `6_Prompt_drafts/DRAFT_code_one_case.md`. Claude must not use web search or its own knowledge as evidence.
- **You check every value Claude proposes against the passage in the PDF.** A value you have not checked does not go into `Coding_results.csv`.
- Note in the sheet: tool and model, what Claude did (e.g., first draft of all values), and the date of your own check.
- A prompt draft is in `6_Prompt_drafts/DRAFT_code_one_case.md`. It is a rough draft: check and adapt it before use.

## 4 Personal source check and source types

- **Personal check:** only cases and sources that a team member has checked personally count (workbook, tab "Search strategy", Rules). Eight shortlist cases carry the note "Found with Claude – sources still to be checked personally" in the longlist: 03-JD.com, 03-Sams-Club, 03-Tesco, 03-Coupang (Sushanth) and 04-Ocado, 04-JD.com, 04-bonprix, 04-Michaels (found by Niels, now coded by Gauri). For these, read every source before coding and note the check in the sheet.
- **Sources you cannot obtain:** list every source of the longlist in section 2 of the sheet. If you cannot obtain one (paywall, library, registration), write "not obtained" with the reason and the date; it is not evidence. If the remaining sources do not support the main application, raise it before coding (`Open_decisions.md`, A8).
- **Source types** (for the profile field evidence level and the source table of the sheet): Co company · V vendor · TP trade press · NM news media · Cs consulting · Ac academic · Ac* academic, but written or co-written by company staff or by the developers · O other.
- **Independent** means: not written by the company or by its vendor or partner. Ac* does not count as independent, nor does a trade-press text written by the vendor. A text that only repeats a press release or a vendor's figures counts as not independent for those statements: give it the type of its author and note "repeats Co" or "repeats V". A vendor's own case study is type V even where the workbook gives another type (e.g., Google Cloud for 04-Best-Buy, "Other" in the workbook); note the difference.

## 5 General coding rules

- **Main application:** code the main application of the case, as the use-case title names it; further applications go to the notes. For titles that bundle several applications, see rule P5 in section 9.
- **Exclusive dimensions take one answer;** where several fit, take the one the sources name as primary (if they name none, rule P4 in section 9). **Non-exclusive dimensions** (U4, C2, C4) take every answer the sources show.
- **"Not reported" and "none reported"** mean the sources are silent: "not reported" in T2, U2, U3 and C1; "none reported" in C2 and C4. They are a gap, not a finding.
- **"No direct work change" (C1) is a finding, not a gap.** Code it only if the sources describe the process in full, no employee appears in it, and the AI does something nobody did before – or if a source says explicitly that staff work does not change. Otherwise code "not reported". Whether C2 and the profile fields workforce effect and direction of work change then take "not applicable" or "not reported" is still open (rule P3).
- **Changes in the team that builds or runs the AI** count as work change only if the AI takes over work this team did for the business before. Work on the AI itself (building, retraining, monitoring) goes to C4 (dedicated AI unit, data and system foundation) if the sources describe it as set up for the case, otherwise to the profile (technique and GenAI).
- **Only reported change:** C1, C2 and C4, like the profile fields workforce effect and direction of work change, code change the sources report as having happened; announced change goes to the profile field scale and outlook. U3 shows how far the case had got.
- **Highest level:** C1 codes the highest level evidenced.
- **Characteristics marked C→E** (conceptual-to-empirical) come from the literature. They may stay empty as long as they stay marked (Kundisch et al., 2022, TDR 19).

## 6 Rules per dimension

- **T1** codes the main output of the main application. Predict = an estimate (demand, slot need, size). Recommend and optimize = a chosen option (offer, content, route, order quantity). Analyze and explain = insight on own data, also via chat. Recognize = the AI detects or classifies (objects, text, mood). Generate and converse = the AI writes content or holds a conversation. Act physically = the AI controls hardware (robots, sorters, ovens); recognition without control is recognize. Code predict when people or fixed rules turn the forecast into a decision (02-Shoeby's ERP stock limits), recommend and optimize when the AI itself computes orders, allocations or markdowns (02-ALDI-SÜD, 02-GUESS, 02-Kotsovolos). GenAI use goes to the profile. Note "empathetic" when the AI recognizes or answers emotions (04-JD.com).
- **T2:** in-house includes builds on external foundation models or cloud platforms; the model goes to the profile. Acquired = the company bought the developer or its assets (01-Kroger: 84.51° was formed with the acquired dunnhumby assets). Vendor product = a ready product from a vendor. Co-development = built jointly with a named partner.
- **U1:** Customers = end customers receive the output directly. Front-line staff serve customers or handle goods (service agents, store and warehouse staff). Specialists and planners plan, buy, market or advise as their main task. Suppliers and partners = staff of other organizations work with the output (e.g., vendor portals). No direct user = the output goes straight into machines or systems, and no person acts on it as part of the main application; people who only service the machines do not make it a user case. Customer contact follows from U1: customers = direct; front-line staff who serve customers = mediated by an employee; all other users = none.
- **U2** codes how far the AI acts on its own in the task it performs, not who holds the business decision (that is C1). AI informs = it delivers insight without proposing a decision. Anchors: 02-Kotsovolos proposes orders that planners review; 02-Shoeby sets stock levels and merchandisers can override; 04-bonprix shows a size without review. 04-Ocado's sorting counts as without review although agents answer the emails. Where people switch automation on or off per category, code the default mode. Informing and proposing support staff; the two "AI acts" levels substitute a task (Larivière et al., 2017). Where the AI mainly links organizations (vendor portals), U1 suppliers and partners and C1 network redesign record it.
- **U3** codes the state as of the source date. Pilot = a limited test before a decision to roll out. Partial rollout = limited to part of the market, the range or the users. Live at scale = in regular use without such a limit. Scaled back or stopped = reduced or ended after use. U3 is ordinal from pilot to live at scale; scaled back or stopped and not reported stand outside this order. Scale goes to the profile. The shortlist holds no pilots (group decision); a shortlist case coded as pilot goes back to the group (02-ShopRite, `Open_decisions.md`). Sources that only say "in use": rule P1.
- **U4** ticks every logic the sources name as a goal. Automation = the AI takes over tasks. Hyper-personalization = offers, content or service tailored to each customer. Complementarity = people and AI each do what they do best. Innovation = a new product, service or business model. Selling data = data or data-based services sold to third parties, such as retail media. The profile's intended outcome records the target effect (cost, revenue, experience). Sources that name only a business target: rule P2.
- **C1** codes the highest level evidenced; the levels describe depth, not stages of development (Venkatraman, 1994). No direct work change: see section 5. Task level = steps inside an unchanged process. Internal integration = functions or systems now share one coupled process or platform, without a redesigned process logic (Magnit, longlist). Process level = sequence or decision logic redesigned, decisions centralized or moved between units (02-ALDI-SÜD) or standardized across stores or regions (02-GUESS), or customer interfaces redesigned; note which. Network redesign = processes with suppliers or partners redesigned (03-Coupang). Offering and business model = new service, channel or revenue stream. The boundary between no direct work change, process level (customer interfaces) and offering follows rule P9.
- **C2** ticks every role change. Tasks shift within roles = same job, different tasks. Redeployment and reskilling = people move to another role, with retraining (IKEA, longlist). New roles = roles that did not exist before (04-JD.com, 01-Rossmann knowledge managers); note the type: enabler, innovator, coordinator, differentiator, monitoring and troubleshooting, AI trainer or explainer. Training for an unchanged role goes to C4. Note whose work changes most when the sources name it: juniors and new hires, experienced specialists or managers (Alavi et al., 2024).
- **C4** ticks every enabler. Dedicated AI unit = a team whose main job is AI or data science; note whether it sets processes for the business units or advises them. Cross-functional or partner team = people from several functions or from partners working on the use case. Governance rules = rules the company sets for AI and data use in the case: approvals, agreed limits (03-Coupang's agreed underprediction rate), review boards, checks of AI output, disclosure rules, mandatory human review. Training and enablement = training to work with the AI in an unchanged role. Data and system foundation = data integration, data quality work or system consolidation for the use case. Changed performance criteria and incentives = KPIs, targets, appraisal or rewards changed because of the use case. Standard safeguards (cookie consent at 04-bonprix, filtering personal data at 04-Ocado, content filters at 04-JD.com) go to the profile. Note who owns the use case: business units, a central AI or data unit, or the IT department; who built it is T2.

## 7 Rules for the case profile

The profile allows several values per field and free text. Its values are listed in `1_Taxonomy/Taxonomy.md`, "Case profile".

- **Data basis, technique and GenAI:** as the sources describe them; name the model and the vendor or partner where given.
- **Segment and country:** retail segment as in the longlist; main market as ISO code.
- **Trigger and intended outcome:** what the sources name as the reason and the goal. Intended outcome uses the same values as reported impact.
- **Reported impact:** the main KPI with value, date and source type; mark company (C) and vendor (V) figures.
- **Main challenge:** what the sources name; otherwise "none reported".
- **Evidence level:** source types of all sources, the number of independent sources (section 4), the source type of the change evidence, the coding status; flag forecast gains that rest on vendor figures only (Fildes et al., 2022).
- **Scale and outlook:** stores, users or volume with start year; next steps and announced changes with date.
- **Customer role:** filled for every case, whatever its area. Takes over tasks = the customer does what staff did (scanning, checkout, routine questions via a bot). Co-creates or customizes = the customer shapes the product or content with the AI. Unchanged or no customer part = the case has no customer part, or the sources say it does not change. Not reported = the case has a customer part, but the sources do not say whether it changes.
- **Workforce effect** codes the change in jobs, hires or working time the sources attribute to the use case; "kept, staff redeployed" only when the sources say so. A company-wide expectation is not a change of the use case (it goes to scale and outlook).
- **Direction of work change** codes the dominant direction of the remaining work. Toward judgment, empathy and advice = more customer advice, exceptions, decisions or oversight. Toward technical and data work = maintaining, checking or analyzing AI and data. Toward narrower work = more repetitive, paced or monitored work. In several directions = groups or tasks move differently. Not reported when the sources describe a change without its direction.

## 8 Ambiguous cases

Note every doubt in the sheet under "Questions for the group": case, dimension, the passage, the readings you see. Do not change a rule yourself. The group settles the question; the decision is then added to this guide with its date.

## 9 Provisional rules until the group decides

Some questions are still open (`Open_decisions.md`), but they arise during coding. So that four people code the same situation in the same way, these provisional rules apply until the group decides. Each provisional value carries a flag, so that it can be changed later without recoding the case.

| No. | Open question | Provisional rule | Flag in the sheet |
| --- | --- | --- | --- |
| P1 | U3 when the sources only say "in use" | A system in regular use with no limit named in the sources counts as live at scale. A named limit ("20 stores", "EMEA only", "beta for <15% of traffic") makes it partial rollout or pilot. | `Live* (scale not stated)` |
| P2 | U4 when the sources name only a business target (cost, stock turns) | U4 follows what the AI does: it takes over a task → automation; it supports people who still decide → complementarity. | `U4 inferred` |
| P3 | C2, workforce effect and direction of work change of a case with "no direct work change" | Code "not reported" / "none reported" and add the flag; the group decides between "not applicable" and "not reported". | `(n/a?)` |
| P4 | Exclusive dimension, sources name no primary answer | Proposal: take the answer named first in the independent source; if there is none, in the company source. Note the other readings. | `primary not stated` |
| P5 | Main application of bundled titles (01-Rossmann: three applications; 01-Kroger: a data unit rather than one application; 01-Tchibo: platform with agent and assistants) | Code the application the screening used and the title names first (01-Rossmann: the knowledge base for store support; 01-Kroger: 84.51° customer data science and retail media; 01-Tchibo: the ROAST platform); record the others in the notes. | `main application: … (others: …)` |
| P6 | Source conflicts | Proposal: facts about the implementation (who built it, since when, where) follow the company source; effects follow the independent source. If no company source is involved, implementation facts follow the source closest to the company (vendor or partner before trade press), and the other reading is noted. A longlist column is never a reading. Where one source allows two codes (04-Best-Buy T2), apply the definitions in section 6 to its wording; if still open, use rule P4. Missing information (02-GUESS: other regions) is coded from what is reported, with a note. Record both readings and your choice. | `conflict: A / B, chosen: … because …` |
| P7 | One passage supports both sides of a relation | Mark it; the relation leaves the case out or reports it separately (`1_Taxonomy/Analysis_plan.md`). | `same passage as <dimension>` |
| P8 | Which sources count, and which state | Set by Niels on 14 December: the sources in the case folder count – all of them, also those not in the longlist; sources outside the case folder are not used (add a source to the folder first). Where the sources in the folder document different states (e.g., 02-ShopRite 2023 and 2024), code the latest state they document, name its date, and record the earlier states in scale and outlook. | `state as of <date of source>` |
| P9 | C1: no direct work change, process level (customer interfaces) or offering | C1 records change in the organization's work and structures. A new customer-facing function counts as offering and business model only if the sources present it as a new service, channel or revenue stream of the company (e.g., sold to third parties, a new sales channel). A feature added to an existing channel (product page, newsletter, app) is process level, customer interface, if staff work around it changes, and no direct work change if the strict rule in section 5 holds. For 04-Michaels, note whether "SMS as a new channel" carries offering. | `C1 boundary` |

## 10 Double coding (if the group decides on it)

Whether some cases are coded twice by different people is open (`Open_decisions.md`). If the group does it:

- **Procedure:** two people code the same case independently, each with this guide and the PDFs of the case folder; then they compare, discuss every difference and note the result. A clarified difference becomes a new or sharper rule in this guide.
- **Measure:** the share of dimensions with the same characteristic in both codings, out of all nine dimensions; in the non-exclusive dimensions (U4, C2, C4) only an identical set counts as agreement. The aim is not a high score but to understand differences and sharpen the rules (Mayring, 2014, pp. 42, 83).
- **Record:**

| Date | Case ID | Coded by (1) | Coded by (2) | Agreement (dimensions with same characteristic / 9) | Differences and how they were settled |
| --- | --- | --- | --- | --- | --- |
| | | | | | |
