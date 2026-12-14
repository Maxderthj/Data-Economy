# Coding sheet: 01-Tchibo · Tchibo · Agentic AI platform "ROAST" with Data Analyst Agent and knowledge assistants

| | |
| --- | --- |
| Case ID | 01-Tchibo |
| Row in `Use_Case_List.xlsx` | R26 |
| Company | Tchibo GmbH |
| Use-case title | Agentic AI platform "ROAST" with Data Analyst Agent and knowledge assistants |
| Area | 1 |
| Coded by | Max (first draft by Claude, see section 7) |
| Date | 2026-12-14 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft |

## 1 Main application

Coded: **the agent platform ROAST** – one chat interface to several LLMs and specialised agents for employees, with the Data Analyst Agent as its core (rule P5: the platform, as the title names first and the screening used). The agents built on the platform (shop agent for missing products in shop-in-shop spaces, agent for store reviews) are coded as uses of the platform.

Not coded (notes only): earlier predictive and generative AI projects (supply chain, GenAI webshop search, "Predictive Returns"; König, 2026, p. 2), personalised theme worlds for customers (test stage, hackathon; Giuri, 2025, p. 2; König, 2026, p. 3).

## 2 Sources

| No. | Citation key | PDF file name | In workbook (yes/no) | Source type | Independent (yes/no) | Date of the source | Read and checked personally (date) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | König (2026) | 01_Agentic AI_ Tchibo zündet mit _ROAST_ den Wachstumsturbo _ CIO DE.pdf | yes (citation key missing in the tab "Sources") | TP | yes; reports a talk by Tchibo's Director IT at the Hamburger IT-Strategietage | 2026-02-18 | *(Max)* |
| 2 | Giuri (2025) | 02_Tchibo investiert in KI-Agenten.pdf | yes (the workbook URL is the Swiss Horizont edition; same article) | TP | yes; reports a talk by Tchibo's Head of Data & AI and Director IT at the Retail-Nxt congress; first published in Lebensmittel Zeitung (p. 3) | 2025-10-10 | *(Max)* |
| 3 | codecentric AG (n.d.) | 03_How Agentic AI is Revolutionizing Collaboration at Tchibo.pdf | yes | V (development partner) | no | n.d. (describes the state after launch) | *(Max)* |

All three PDFs were made searchable with OCR (2026-12-14); page numbers are unchanged.

**Source conflicts and how they were settled** *(Coding guide, rule P6)*:

- **T2:** Giuri (2025, p. 2) quotes Tchibo's Head of Data & AI: nothing on the market fit, "Also haben wir uns entschlossen, die Plattform selbst zu bauen". codecentric (n.d., p. 4): "In close collaboration with Tchibo, an expert team from codecentric" developed the platform; Tchibo's Lead AI Platform & Engineering is quoted on the "partnership with codecentric" (p. 6). Chosen: **co-development**. No company source is involved, so implementation facts follow the source closest to the company, the partner (P6). The two statements are also compatible: "selbst bauen" contrasts building with buying a market product; it does not exclude a development partner.
- **U3:** the dated sources show the platform "im Aufbau" with availability planned for H1 2026 (Giuri, 2025, pp. 1–2) and practical examples in February 2026 (König, 2026, p. 3). The latest state, after launch, is in the undated codecentric page. Chosen: that state (P8), with the date stated as n.d.; see question 1.

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Analyze and explain | codecentric AG (n.d.), 03_….pdf, p. 4; "A core focus of the partnership is the development" of the Data Analyst Agent, which lets employees query and evaluate complex data in natural language | | Insight on own data via chat (Coding guide, section 6). Second reading: generate and converse (chat interface, presentation and image creation, p. 4). GenAI: yes (profile). |
| T2 Sourcing | Co-development | codecentric AG (n.d.), 03_….pdf, p. 4; "In close collaboration with Tchibo, an expert team from codecentric" | conflict: in-house (Giuri) / co-development (codecentric), chosen: co-development because P6 (partner before trade press) | See section 2. |
| U1 Primary user | Specialists and planners | codecentric AG (n.d.), 03_….pdf, p. 5; "Employees from various departments leverage these AI agents"; uses: e-commerce KPIs, product-line performance, campaign sales, replenishment | primary not stated | Mostly head-office staff (Giuri, 2025, p. 2: "Mitarbeiter aller Business-Bereiche"). The shop agent serves field sales (König, 2026, p. 3). Customer contact: none. |
| U2 Human role and level of automation | AI informs | codecentric AG (n.d.), 03_….pdf, p. 4; the Data Analyst Agent "empowers employees to query and evaluate complex data" | | Core output is insight, without a proposed decision. Second reading: AI drafts or proposes, human decides – the shop agent "liefert direkt Handlungsempfehlungen" (König, 2026, p. 3), the review agent "Optimierungsvorschläge" (Giuri, 2025, p. 2). Candidate for U2 "AI informs" in Area 1 (`Open_decisions.md`, B2). |
| U3 Maturity | Live at scale | codecentric AG (n.d.), 03_….pdf, p. 5; "With the launch of the agent platform, Tchibo has" fostered widespread adoption and growing usage across the company | Live* (scale not stated); state as of n.d. (codecentric, after launch) | No limit named. Earlier state: platform "derzeit im Aufbau", to be available to employees "im ersten Halbjahr 2026" (Giuri, 2025, pp. 1–2). See question 1. |
| U4 Value logic *(non-exclusive)* | Automation; Complementarity of people and AI | codecentric AG (n.d.), 03_….pdf, p. 3; recurring evaluations, queries and monthly reports were "consuming significant time and specialized expertise across many teams"; the platform should "simplify everyday work". König (2026), 01_….pdf, p. 3; heading "Ziel ist Wachstum" | U4 inferred | The sources name business targets (time, growth), not a value logic. P2: the AI takes over query writing and report preparation (automation) and supports people who still decide, e.g. "datenbasierte Entscheidungen im Außendienst" (König, 2026, p. 3) (complementarity). See question 4. |
| C1 Level of change | Task level | codecentric AG (n.d.), 03_….pdf, p. 5; employees "streamline daily routines and complete task workloads significantly faster" | | Steps inside unchanged processes (queries, evaluations, reports). "Prozesse und Geschäftsmodelle komplett anders denken" (König, 2026, p. 2) is a vision, not a reported change. |
| C2 Roles *(non-exclusive)* | Tasks shift within roles | codecentric AG (n.d.), 03_….pdf, p. 5; "Each department embeds its own domain logic, configuring the agent"; departments "continuously refine the necessary documentation" | | Business staff take on documentation and configuration and run analyses themselves "without requiring specialized database query expertise" (p. 5). IT teams building agents (König, 2026, p. 3) is work on the AI itself, coded in C4 (Coding guide, section 5). AI Champions: see C4 and question 3. |
| C4 Organizational enablers *(non-exclusive)* | Cross-functional or partner team; Training and enablement; Data and system foundation | Team: codecentric AG (n.d.), 03_….pdf, p. 5; "the tech team works closely with the respective business units"; partner codecentric (p. 4). Training: König (2026), 01_….pdf, p. 3; "Wir haben den gesamten Vorstand geschult", all directors trained, "AI Champions etabliert, die als Multiplikatoren wirken", enablement of IT-team staff; codecentric, p. 5: "training sessions, such as internal hackathons". Data: Giuri (2025), 02_….pdf, p. 3; "alle relevanten Daten zusammengetragen und verfügbar gemacht", 15,000 tables; MCP servers connect data sources (codecentric, p. 4) | | Owner: IT (Director IT; Head of Data & AI). A Data & AI function exists ("Head of Data & AI", "Lead AI Platform & Engineering") but is not described as set up for the case; dedicated AI unit not coded. Board and director training is tied to ROAST and agentic AI in the source but may be programme-wide (question 3). |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Main: internal data in a "Data Foundation" (~15,000 tables, tagged contents); second: documents and tools (OneDrive, SharePoint, Confluence, Jira, BigQuery, DataHub, Censhare) and external sources such as online store reviews. Personal data: not reported. Ownership: own. Origin: own; third-party (reviews). Integration: MCP servers | Giuri (2025), pp. 2–3; codecentric AG (n.d.), p. 4 | |
| AI details | Technique and GenAI | Agentic AI platform with several LLMs and specialised agents; multi-agent scenarios; GenAI: yes. Named model: not reported. Partner: codecentric AG | codecentric AG (n.d.), p. 4; König (2026), pp. 2–3 | |
| Starting point | Segment and country | Other (coffee and non-food retail); DE | Workbook R26; codecentric AG (n.d.), p. 2 | |
| Starting point | Trigger | Evaluations, queries and monthly reports took much time and special skills; no market product fit; growth target. Type: manual effort; strategic pressure | codecentric AG (n.d.), p. 3; Giuri (2025), p. 2; König (2026), pp. 3–4 | |
| Starting point | Intended outcome | Revenue and sales (growth); employee productivity | König (2026), pp. 3–4; codecentric AG (n.d.), p. 3 | |
| Results | Reported impact | Employee productivity: task workloads completed "significantly faster" (V, n.d.); no figure for ROAST. The workbook's "around 800 daily active users" refers to AI use in the workforce in general, not to ROAST (Giuri, 2025, p. 3) | codecentric AG (n.d.), p. 5; Giuri (2025), p. 3 | |
| Results | Main challenge | Accuracy and reliability (hallucinations limited by task-specific agents); data quality and integration (data foundation, context engineering) | Giuri (2025), p. 3; codecentric AG (n.d.), p. 5 | |
| Results | Evidence level | Source types TP, TP, V. Independent sources: 2 (König, 2026; Giuri, 2025), both reporting Tchibo's own conference talks. Source type of the change evidence: V (codecentric). Coding status: draft. No figures for the case | Section 2 | |
| Results | Scale and outlook | Users not stated for ROAST (head office: ~2,000 staff plus ~1,000 external, Giuri, 2025, p. 3). Shop agent covers 20,000+ shop-in-shop spaces (König, 2026, p. 3). Outlook: strong scaling of AI agents; "Jedes IT-Team muss ein AI-Team werden"; personalised theme worlds for customers in test; in-house developments continuously replaced by external solutions where better (codecentric, p. 5). Earlier state: platform under construction (Oct 2025), availability planned for H1 2026 | König (2026), pp. 1, 3; Giuri (2025), pp. 1–3; codecentric AG (n.d.), p. 5 | state as of n.d. (codecentric) |
| Results | Customer role | Unchanged or no customer part (internal platform); theme worlds for customers are at test stage | Giuri (2025), p. 2 | |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Toward technical and data work: departments maintain documentation and configure the agent with their own KPIs | codecentric AG (n.d.), p. 5 | Vendor source only |

## 5 Comparison with the screening values

| Dimension | Screening value | Coded value | Why different |
| --- | --- | --- | --- |
| T2 | Co-dev | Co-development | – |
| U3 | Partial | Live at scale (Live*) | The screening read "available to employees in H1 2026" (Giuri, 2025), an announcement. codecentric reports the launch and use across departments without naming a limit (P1, P8). |
| U4 | Auto | Automation; Complementarity of people and AI | Both inferred under P2; the AI also supports people who still decide (König, 2026, p. 3). |
| C1 | Task | Task level | – |
| C2 | ✓ shift | Tasks shift within roles | – |
| C4 | ✓ training, team | Cross-functional or partner team; Training and enablement; Data and system foundation | Added: data foundation described for the agents (Giuri, 2025, p. 3). |
| former C3 (workforce effect) | NR | Not reported | – |
| former C5 (direction of work) | NR | Toward technical and data work | codecentric (p. 5) describes departments maintaining documentation and configuring the agent; vendor source only. |

## 6 Questions for the group

1. **U3 with an undated latest source.** P8 asks for the latest state and its date, but the source that reports the launch (codecentric) has no date. Coded Live* from codecentric; the dated sources only show the platform under construction (Oct 2025) and first examples (Feb 2026). Is Live* acceptable, or partial rollout?
2. **T2:** co-development (codecentric, P6) or in-house (Giuri's "selbst bauen")? The readings are compatible if "selbst bauen" means build instead of buy.
3. **Champion and ambassador networks:** are Tchibo's AI Champions (and Otto's GenAI ambassadors) new roles (C2) or training and enablement (C4)? Coded C4. Is the board and director training part of the case or of Tchibo's AI programme overall?
4. **U4:** both logics inferred (P2). Keep both, or only automation as in the screening?
5. **Longlist correction (B8):** R26's "around 800 daily active users" is AI use in the workforce in general (Giuri, 2025, p. 3), not ROAST.

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude (Claude Code); model: *(Max)* |
| What the AI did | First draft of all values, evidence and notes from the three PDFs in the case folder (OCR text layer). Claude had read the screening values before drafting, so step 5 of the coding guide (code first, compare later) was not blind for this draft. |
| Own check | *(Max: which values and passages you checked against the PDFs, and when)* |

## 8 The case in five sentences

Tchibo built the agent platform ROAST together with codecentric because no market product fit its needs. Employees reach several LLMs and specialised agents through one chat interface; the core Data Analyst Agent answers questions on KPIs and data in natural language. Departments now configure the agent with their own KPIs and maintain the documentation it needs, supported by a data foundation of about 15,000 tables, training from board level down and AI Champions. According to the vendor, employees complete tasks significantly faster; there are no figures for the platform. The evidence rests on two trade-press reports of Tchibo's own conference talks and on the partner's reference page.

## 9 Summary row for `Coding_results.csv`

```
01-Tchibo,1,Max,Tchibo,Agentic AI platform “ROAST” with Data Analyst Agent and knowledge assistants,R26,Analyze and explain,Co-development,Specialists and planners,AI informs,Live at scale,Automation; Complementarity of people and AI,Task level,Tasks shift within roles,Cross-functional or partner team; Training and enablement; Data and system foundation,own; third-party,yes,Other,DE,manual effort; strategic pressure,revenue and sales; employee productivity,employee productivity,accuracy and reliability; data quality and integration,2,"not reported; 2026",unchanged or no customer part,not reported,toward technical and data work,"main application: ROAST platform; T2: conflict: in-house / co-development, chosen: co-development (P6); U1: primary not stated; U3: Live* (scale not stated); U3: state as of n.d.; U4: U4 inferred",draft,
```
