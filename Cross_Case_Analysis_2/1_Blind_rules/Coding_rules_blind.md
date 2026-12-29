# Coding rules (blind version)

As of 2026-12-28 · Derived from `00_Framework/1_Taxonomy/Taxonomy.md` (v1.0) and `00_Framework/2_Coding/Coding_guide.md` (v1.1)

This is the taxonomy and the coding guide of the group in one file. **The wording of the rules is unchanged.** *(Corrected on 2026-12-29: this file used to say that the content is unchanged. That is not fully right, see `README.md`, "Limits": some of the examples taken out also fixed a value.)* Only the shortlist cases that the original files name as examples were taken out, because they would tell the coder the expected values. Where an example is needed to understand a rule, it is described without naming the case, or a case outside the shortlist is used.

## 1 What is coded

One case = one retailer with one AI or data science application (the main application, named in the use-case title). Each case is described with nine dimensions and a case profile.

- **Exclusive** = one answer per case. **Non-exclusive** = every answer that applies. **Ordinal** = the answers run from less to more.
- **Not reported / none reported** = the sources are silent. This is a gap, not a finding, and a useful result.

## 2 The nine dimensions and their allowed values

Use the values exactly as written here.

| Dimension | Type | Allowed values |
| --- | --- | --- |
| **T1 AI function** – What does the AI produce? | exclusive | Recognize · Analyze and explain · Predict · Recommend and optimize · Generate and converse · Act physically |
| **T2 Sourcing** – Who built or supplied the AI? | exclusive | In-house · Acquired · Vendor product · Co-development · not reported |
| **U1 Primary user** – Who works with or receives the output? | exclusive | Customers · Front-line staff · Specialists and planners · Suppliers and partners · No direct user |
| **U2 Human role and level of automation** – How far does the AI act on its own? | exclusive, ordinal | AI informs · AI drafts or proposes, human decides · AI acts, human supervises or overrides · AI acts without review · not reported |
| **U3 Maturity** – How far has the implementation progressed? | exclusive, ordinal from pilot to live at scale | Pilot · Partial rollout · Live at scale · Scaled back or stopped · not reported |
| **U4 Value logic** – What value is the use case meant to create? | non-exclusive | Automation · Hyper-personalization · Complementarity of people and AI · Innovation · Selling data |
| **C1 Level of change** – How far does the change reach? | exclusive, ordinal | No direct work change · Task level · Internal integration · Process level · Network redesign · Offering and business model · not reported |
| **C2 Roles** – How do roles change? | non-exclusive | Tasks shift within roles · Redeployment and reskilling · New roles · none reported |
| **C4 Organizational enablers** – What did the organization set up for it? | non-exclusive | Dedicated AI unit · Cross-functional or partner team · Governance rules · Training and enablement · Data and system foundation · Changed performance criteria and incentives · none reported |

(There is no C3 and no C5; they are profile fields now.)

## 3 Evidence rules

- **Code only what the sources say.** Every code rests on a passage in the sources of the case folder. No prior knowledge, no web search, no guessing.
- **Evidence** = source (author or organization and year), PDF file name, page, and a short verbatim anchor of at most 10 words in the original language of the source, or a paraphrase.
- **Findings in your own words**, short and factual.
- **Mark figures:** company figures with (C), vendor figures with (V), always with the date of the source.
- **Missing information is a result.** Where the sources are silent, code "not reported" or "none reported". Do not fill gaps.

## 4 Source types

Co company · V vendor · TP trade press · NM news media · Cs consulting · Ac academic · Ac* academic, but written or co-written by company staff or by the developers · O other.

**Independent** means: not written by the company or by its vendor or partner. Ac* does not count as independent, nor does a trade-press text written by the vendor. A text that only repeats a press release or a vendor's figures counts as not independent for those statements: give it the type of its author and note "repeats Co" or "repeats V". A vendor's own case study is type V.

## 5 General coding rules

- **Main application:** code the main application of the case, as the use-case title names it; further applications go to the notes. If the title bundles several applications and your task does not name the main one, code the one the title names first and note the others.
- **Exclusive dimensions take one answer;** where several fit, take the one the sources name as primary (if they name none, rule P4 below). **Non-exclusive dimensions** (U4, C2, C4) take every answer the sources show.
- **"Not reported" and "none reported"** mean the sources are silent: "not reported" in T2, U2, U3 and C1; "none reported" in C2 and C4.
- **"No direct work change" (C1) is a finding, not a gap.** Code it only if the sources describe the process in full, no employee appears in it, and the AI does something nobody did before – or if a source says explicitly that staff work does not change. Otherwise code "not reported".
- **Changes in the team that builds or runs the AI** count as work change only if the AI takes over work this team did for the business before. Work on the AI itself (building, retraining, monitoring) goes to C4 (dedicated AI unit, data and system foundation) if the sources describe it as set up for the case, otherwise to the profile (technique and GenAI).
- **Only reported change:** C1, C2 and C4, like the profile fields workforce effect and direction of work change, code change the sources report as having happened; announced change goes to the profile field scale and outlook. U3 shows how far the case had got.
- **Belongs to the case:** change counts only if it belongs to the case's main application, not to the company's AI program or automation in general.
- **Highest level:** C1 codes the highest level evidenced.

## 6 Rules per dimension

- **T1** codes the main output of the main application. Predict = an estimate (demand, slot need, size). Recommend and optimize = a chosen option (offer, content, route, order quantity). Analyze and explain = insight on own data, also via chat. Recognize = the AI detects or classifies (objects, text, mood). Generate and converse = the AI writes content or holds a conversation. Act physically = the AI controls hardware (robots, sorters, ovens); recognition without control is recognize. Code predict when people or fixed rules turn the forecast into a decision (for example a forecast that fixed rules in the ERP turn into stock limits), recommend and optimize when the AI itself computes orders, allocations or markdowns. GenAI use goes to the profile. Note "empathetic" when the AI recognizes or answers emotions.
- **T2:** in-house includes builds on external foundation models or cloud platforms; the model goes to the profile. Acquired = the company bought the developer or its assets. Vendor product = a ready product from a vendor. Co-development = built jointly with a named partner.
- **U1:** Customers = end customers receive the output directly. Front-line staff serve customers or handle goods (service agents, store and warehouse staff). Specialists and planners plan, buy, market or advise as their main task. Suppliers and partners = staff of other organizations work with the output (e.g., vendor portals). No direct user = the output goes straight into machines or systems, and no person acts on it as part of the main application; people who only service the machines do not make it a user case.
- **U2** codes how far the AI acts on its own in the task it performs, not who holds the business decision (that is C1). AI informs = it delivers insight without proposing a decision. AI drafts or proposes = for example it proposes orders that planners review. AI acts, human supervises or overrides = for example it sets values and staff can override them. AI acts without review = the output takes effect without anyone checking it; an AI that sorts or routes items counts here even if people then work on the sorted items. Where people switch automation on or off per category, code the default mode. Where the AI mainly links organizations (vendor portals), U1 suppliers and partners and C1 network redesign record it.
- **U3** codes the state as of the source date. Pilot = a limited test before a decision to roll out. Partial rollout = limited to part of the market, the range or the users. Live at scale = in regular use without such a limit. Scaled back or stopped = reduced or ended after use. Scale goes to the profile. Sources that only say "in use": rule P1.
- **U4** ticks every logic the sources name as a goal. Automation = the AI takes over tasks. Hyper-personalization = offers, content or service tailored to each customer. Complementarity = people and AI each do what they do best. Innovation = a new product, service or business model. Selling data = data or data-based services sold to third parties, such as retail media. The profile's intended outcome records the target effect (cost, revenue, experience). Sources that name only a business target: rule P2.
- **C1** codes the highest level evidenced; the levels describe depth, not stages of development (Venkatraman, 1994). No direct work change: see section 5. Task level = steps inside an unchanged process. Internal integration = functions or systems now share one coupled process or platform, without a redesigned process logic. Process level = sequence or decision logic redesigned, decisions centralized or moved between units or standardized across stores or regions, or customer interfaces redesigned; note which. Network redesign = processes with suppliers or partners redesigned. Offering and business model = new service, channel or revenue stream. The boundary between no direct work change, process level (customer interfaces) and offering follows rule P9.
- **C2** ticks every role change. Tasks shift within roles = same job, different tasks. Redeployment and reskilling = people move to another role, with retraining (longlist example: IKEA). New roles = roles that did not exist before; note the type: enabler, innovator, coordinator, differentiator, monitoring and troubleshooting, AI trainer or explainer. Training for an unchanged role goes to C4. Note whose work changes most when the sources name it.
- **C4** ticks every enabler. Dedicated AI unit = a team whose main job is AI or data science; note whether it sets processes for the business units or advises them. Cross-functional or partner team = people from several functions or from partners working on the use case. Governance rules = rules the company sets for AI and data use in the case: approvals, agreed limits, review boards, checks of AI output, disclosure rules, mandatory human review. Training and enablement = training to work with the AI in an unchanged role. Data and system foundation = data integration, data quality work or system consolidation for the use case. Changed performance criteria and incentives = KPIs, targets, appraisal or rewards changed because of the use case. Standard safeguards (cookie consent, filtering personal data, content filters) go to the profile. Note who owns the use case; who built it is T2.

## 7 Case profile

Several values per field are allowed. Use the listed values; details go to the notes.

| Field (key in the JSON) | Allowed values or content |
| --- | --- |
| data_basis_origin | own · partner · third-party · not reported |
| genai | yes · no · not reported (note the model, technique family, vendor or partner) |
| segment, country | retail segment; main market as ISO code |
| trigger_type | volume or capacity pressure · manual effort · customer experience gap · technology limitation · cost or loss · strategic pressure · not reported |
| intended_outcome | cost and efficiency · revenue and sales · customer engagement and experience · availability and forecast quality · waste and sustainability · employee productivity · not reported |
| reported_impact | same values as intended outcome; the main KPI with value, date and source type goes to the sheet; forecast gains that rest on vendor figures only are flagged |
| main_challenge | data quality and integration · privacy, regulation and trust · accuracy and reliability · employee acceptance and skills · cost, ROI and scalability · vendor dependence · bias and appropriateness · silos and coordination · strain and monitoring of staff · none reported |
| independent_sources | a number (section 4) |
| scale_outlook | number of stores or users and start year; next steps go to the sheet |
| customer_role | takes over tasks · co-creates or customizes · unchanged or no customer part · not reported |
| workforce_effect | fewer jobs, hires or working hours · kept, staff redeployed · more jobs · not reported |
| direction_of_work_change | toward judgment, empathy and advice · toward technical and data work · toward narrower, paced or monitored work · in several directions · not reported |

- **Customer role:** takes over tasks = the customer does what staff did (scanning, checkout, routine questions via a bot). Co-creates or customizes = the customer shapes the product or content with the AI. Unchanged or no customer part = the case has no customer part, or the sources say it does not change. Not reported = the case has a customer part, but the sources do not say whether it changes.
- **Workforce effect** codes the change in jobs, hires or working time the sources attribute to the use case; "kept, staff redeployed" only when the sources say so. A company-wide expectation is not a change of the use case.
- **Direction of work change** codes the dominant direction of the remaining work. Toward judgment, empathy and advice = more customer advice, exceptions, decisions or oversight. Toward technical and data work = maintaining, checking or analyzing AI and data. Toward narrower work = more repetitive, paced or monitored work. In several directions = groups or tasks move differently. Not reported when the sources describe a change without its direction.

## 8 Provisional rules and flags

The group has not decided these questions yet; the rules make sure that every coder treats the same situation in the same way. A value coded under one of them carries the flag.

| No. | Situation | Rule | Flag |
| --- | --- | --- | --- |
| P1 | U3 when the sources only say "in use" | A system in regular use with no limit named counts as live at scale. A named limit ("20 stores", "EMEA only", "beta for <15% of traffic") makes it partial rollout or pilot. | `Live* (scale not stated)` |
| P2 | U4 when the sources name only a business target (cost, stock turns) | U4 follows what the AI does: it takes over a task → automation; it supports people who still decide → complementarity. | `U4 inferred` |
| P3 | C2, workforce effect and direction of a case with "no direct work change" | Code "none reported" / "not reported" and add the flag. | `(n/a?)` |
| P4 | Exclusive dimension, sources name no primary answer | Take the answer named first in the independent source; if there is none, in the company source. Note the other readings. | `primary not stated` |
| P6 | Source conflicts | Facts about the implementation (who built it, since when, where) follow the company source; effects follow the independent source. If no company source is involved, implementation facts follow the source closest to the company (vendor or partner before trade press). Where one source allows two codes, apply the definitions in section 6 to its wording; if still open, use rule P4. Missing information is coded from what is reported, with a note. | `conflict: A / B, chosen: … because …` |
| P7 | One passage supports several dimensions (for example U4 and C1) | Mark it. | `same passage as <dimension>` |
| P8 | Which sources count, and which state | All sources in the case folder count, no others. Where they document different states, code the latest state, name its date, and record the earlier states in scale and outlook. | `state as of <date of source>` |
| P9 | C1: no direct work change, process level (customer interfaces) or offering | C1 records change in the organization's work and structures. A new customer-facing function counts as offering and business model only if the sources present it as a new service, channel or revenue stream of the company (e.g., sold to third parties, a new sales channel). A feature added to an existing channel (product page, newsletter, app) is process level, customer interface, if staff work around it changes, and no direct work change if the strict rule in section 5 holds; otherwise "not reported". | `C1 boundary` |

(P5 of the original guide concerns bundled titles of single shortlist cases; where it applies, the main application is named in the coder's task.)
