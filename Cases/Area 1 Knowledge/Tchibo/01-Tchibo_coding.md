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
| Coding status | checked against all PDFs |

## 1 Main application

Coded: **the agent platform ROAST** – one chat interface to several LLMs and specialised agents for employees, with the Data Analyst Agent as its core (rule P5: the platform, as the title names first and the screening used). The agents built on the platform (shop agent for missing products in shop-in-shop spaces, agent for store reviews) are coded as uses of the platform.

## 2 Sources

| No. | Citation key | PDF file name | In workbook (yes/no) | Source type | Independent (yes/no) | Date of the source | Read and checked personally (date) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | König (2026) | 01_Agentic AI_ Tchibo zündet mit _ROAST_ den Wachstumsturbo _ CIO DE.pdf | yes (citation key missing in the tab "Sources") | TP | yes; reports a talk by Tchibo's Director IT at the Hamburger IT-Strategietage | 2026-02-18 | 2027-01-02 (Max) |
| 2 | Giuri (2025) | 02_Tchibo investiert in KI-Agenten.pdf | yes (the workbook URL is the Swiss Horizont edition; same article) | TP | yes; reports a talk by Tchibo's Head of Data & AI and Director IT at the Retail-Nxt congress; first published in Lebensmittel Zeitung (p. 3) | 2025-10-10 | 2027-01-02 (Max) |
| 3 | codecentric AG (n.d.) | 03_How Agentic AI is Revolutionizing Collaboration at Tchibo.pdf | yes | V (development partner) | no | n.d. (describes the state after launch) | 2027-01-02 (Max) |

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Before: Analyze and explain, Now: AI drafts or proposes, human decides | codecentric AG (n.d.), 03_….pdf, p. 4; "A core focus of the partnership is the development" of the Data Analyst Agent, which lets employees query and evaluate complex data in natural language; König (2026), 01_….pdf, p. 3; "Ein Shop-Agent analysiert, welche Produkte" are missing most often in the shop-in-shop spaces | | Insight on own data via chat (Coding guide, section 6). Second reading: generate and converse (chat interface, presentation and image creation, p. 4). GenAI: yes (profile). |
| T2 Sourcing | Co-development | codecentric AG (n.d.), 03_….pdf, p. 4; "In close collaboration with Tchibo, an expert team from codecentric" | conflict: in-house (Giuri) / co-development (codecentric), chosen: co-development because P6 (partner before trade press) | Giuri (2025, p. 2) quotes "die Plattform selbst zu bauen"; in context this means building instead of buying a market product and does not exclude a partner. |
| U1 Primary user | Specialists and planners | codecentric AG (n.d.), 03_….pdf, p. 5; "Employees from various departments leverage these AI agents"; uses: e-commerce KPIs, product-line performance, campaign sales, replenishment | primary not stated | Mostly head-office staff (Giuri, 2025, p. 2: "Mitarbeiter aller Business-Bereiche"). The shop agent serves field sales (König, 2026, p. 3). Customer contact: none. |
| U2 Human role and level of automation | AI drafts or proposes, human decides | König (2026), 01_….pdf, p. 3; the shop agent "liefert direkt Handlungsempfehlungen" and enables "datenbasierte Entscheidungen im Außendienst"; Giuri (2025), 02_….pdf, p. 2; for store reviews "lieferte die Lösung live Optimierungsvorschläge" | primary not stated | Coder's decision (Max, 2027-01-02), rule P4: the agents that the two independent sources show first propose actions, and people decide. Second reading: AI informs – the Data Analyst Agent, which codecentric calls "A core focus" (p. 4), "empowers employees to query and evaluate complex data". |
| U3 Maturity | Live at scale | codecentric AG (n.d.), 03_….pdf, p. 5; "With the launch of the agent platform, Tchibo has" fostered widespread adoption and growing usage across the company | Live* (scale not stated); state as of n.d. (codecentric, after launch) | No limit named. Earlier state: platform "derzeit im Aufbau", to be available to employees "im ersten Halbjahr 2026" (Giuri, 2025, pp. 1–2). See question 1. |
| U4 Value logic *(non-exclusive)* | Automation; Complementarity of people and AI | codecentric AG (n.d.), 03_….pdf, p. 3; recurring evaluations, queries and monthly reports were "consuming significant time and specialized expertise across many teams"; the platform should "simplify everyday work". König (2026), 01_….pdf, p. 3; heading "Ziel ist Wachstum" | U4 inferred | The sources name business targets (time, growth), not a value logic. P2: the AI takes over query writing and report preparation (automation) and supports people who still decide, e.g. "datenbasierte Entscheidungen im Außendienst" (König, 2026, p. 3) (complementarity). See question 4. |
| C1 Level of change | Internal integration | codecentric AG (n.d.), 03_….pdf, p. 4; data sources and systems are "connected via MCP (Model Context Protocol) servers"; p. 6; the platform makes "sharing data and analytical insights across the company far simpler" | | Coder's decision (Max, 2027-01-02): departments and systems share one platform; no redesigned process is described. The evidence comes from the vendor only. Second reading: task level (p. 5: employees "complete task workloads significantly faster"). "Prozesse und Geschäftsmodelle komplett anders denken" (König, 2026, p. 2) is a vision, not a reported change. |
| C2 Roles *(non-exclusive)* | Tasks shift within roles | codecentric AG (n.d.), 03_….pdf, p. 5; "Each department embeds its own domain logic, configuring the agent"; departments "continuously refine the necessary documentation" | | Business staff take on documentation and configuration and run analyses themselves "without requiring specialized database query expertise" (p. 5). IT teams building agents (König, 2026, p. 3) is work on the AI itself, coded in C4 (Coding guide, section 5). The AI Champions (König, 2026, p. 3) count as an extra task in an unchanged role, as the ambassadors at 01-Otto do (Max, 2027-01-02); see also C4. |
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
| Results | Evidence level | Source types TP, TP, V. Independent sources: 2 (König, 2026; Giuri, 2025), both reporting Tchibo's own conference talks. Source type of the change evidence: V (codecentric). Coding status: checked against all PDFs. No figures for the case | Section 2 | |
| Results | Scale and outlook | Users not stated for ROAST (head office: ~2,000 staff plus ~1,000 external, Giuri, 2025, p. 3). Shop agent covers 20,000+ shop-in-shop spaces (König, 2026, p. 3). Outlook: strong scaling of AI agents; "Jedes IT-Team muss ein AI-Team werden"; personalised theme worlds for customers in test; in-house developments continuously replaced by external solutions where better (codecentric, p. 5). Earlier state: platform under construction (Oct 2025), availability planned for H1 2026 | König (2026), pp. 1, 3; Giuri (2025), pp. 1–3; codecentric AG (n.d.), p. 5 | state as of n.d. (codecentric) |
| Results | Customer role | Unchanged or no customer part (internal platform); theme worlds for customers are at test stage | Giuri (2025), p. 2 | |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Toward technical and data work: departments maintain documentation and configure the agent with their own KPIs | codecentric AG (n.d.), p. 5 | Vendor source only |

## 6 Questions for the group

*State of 2026-12-14, restored on 2027-01-01. Now on the group's decision list (`Cross_case_joint/4_Decision_list.md`): question 3 (A3) and 5 (C8). Questions 1, 2 and 4 are covered there only by the general rules (B7). Max's answers of 2027-01-02: question 1: Live at scale, with the flag Live*; question 2: co-development; question 3: the champions count as an extra task in an unchanged role (C2) and as training (C4); question 4: both logics stay. Question 5 is still open.*

1. **U3 with an undated latest source.** P8 asks for the latest state and its date, but the source that reports the launch (codecentric) has no date. Coded Live* from codecentric; the dated sources only show the platform under construction (Oct 2025) and first examples (Feb 2026). Is Live* acceptable, or partial rollout?
2. **T2:** co-development (codecentric, P6) or in-house (Giuri's "selbst bauen")? The readings are compatible if "selbst bauen" means build instead of buy.
3. **Champion and ambassador networks:** are Tchibo's AI Champions (and Otto's GenAI ambassadors) new roles (C2) or training and enablement (C4)? Coded C4. Is the board and director training part of the case or of Tchibo's AI programme overall?
4. **U4:** both logics inferred (P2). Keep both, or only automation as in the screening?
5. **Longlist correction (B8):** R26's "around 800 daily active users" is AI use in the workforce in general (Giuri, 2025, p. 3), not ROAST.

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude (Claude Code); model: *(Max)* |
| What the AI did | First draft of all values, evidence and notes from the three PDFs in the case folder (OCR text layer). Claude had read the screening values before drafting, so step 5 of the coding guide (code first, compare later) was not blind for this draft. On 2027-01-01 Claude added section 10, restored section 6 from the version of 2026-12-14 and closed a missing bracket in section 9; no coded value was changed. On 2027-01-02 Claude showed Max the passages for eight points, Max decided, and Claude entered the decisions and worded the reasons (section 10); two values changed: U2 and C1. |
| Own check | 2027-01-02 (Max): all three PDFs read, all nine dimensions and twelve profile fields checked. Two values changed: U2 and C1. For T1, a second passage was added. |

## 8 The case in five sentences

Tchibo built the agent platform ROAST together with codecentric because no market product fit its needs. Employees reach several LLMs and specialised agents through one chat interface; the core Data Analyst Agent answers questions on KPIs and data in natural language. Departments now configure the agent with their own KPIs and maintain the documentation it needs, supported by a data foundation of about 15,000 tables, training from board level down and AI Champions. According to the vendor, employees complete tasks significantly faster; there are no figures for the platform. The evidence rests on two trade-press reports of Tchibo's own conference talks and on the partner's reference page.

## 9 Summary row for `Coding_results.csv`

```
01-Tchibo,1,Max,Tchibo,Agentic AI platform “ROAST” with Data Analyst Agent and knowledge assistants,R26,Analyze and explain,Co-development,Specialists and planners,"AI drafts or proposes, human decides",Live at scale,Automation; Complementarity of people and AI,Internal integration,Tasks shift within roles,Cross-functional or partner team; Training and enablement; Data and system foundation,own; third-party,yes,Other,DE,manual effort; strategic pressure,revenue and sales; employee productivity,employee productivity,accuracy and reliability; data quality and integration,2,"not reported; 2026",unchanged or no customer part,not reported,toward technical and data work,"main application: ROAST platform; T2: conflict: in-house / co-development, chosen: co-development (P6); U1: primary not stated; U2: primary not stated; U3: Live* (scale not stated); U3: state as of n.d.; U4: U4 inferred",checked against all PDFs,
```

## 10 Comparison with the second coding

Prepared by Claude on 2027-01-01 for the coder's check; no coded value was changed. "Second coding" is the final coding of analysis 2 (`Cross_Case_Analysis_2/4_Final_coding/01-Tchibo_final.md`). Both codings were drafted with Claude, so the second one is another opinion, not a referee: the passage decides.

For each point, fill in "Decision" (keep, change to …, or ask the group) and "Reason". Changed values then go into section 3 or 4, section 9 and `00_Framework/2_Coding/Coding_results_checked.csv`; `Coding_results.csv` stays as it was before this check. "Decision list" means `Cross_case_joint/4_Decision_list.md`.

### 10.1 Values that differ (4)

#### U2 Human role and level of automation

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **AI informs** | codecentric AG (n.d.), p. 4: "empowers employees to query and evaluate complex data" | The Data Analyst Agent is the core. It delivers insight without proposing a decision. |
| Second coding | **AI drafts or proposes, human decides** | König (2026), p. 3: "liefert direkt Handlungsempfehlungen"; Giuri (2025), p. 2: "lieferte die Lösung live Optimierungsvorschläge" | The agents that the two independent sources show first propose actions, and people decide (rule P4). |

**To decide:** Which agent stands for the platform? The Data Analyst Agent: keep. The shop and review agents: "AI drafts or proposes, human decides".

**Rule:** Coding guide, section 9 (P4: the answer named first in the independent source; P5: the platform is the main application).

- **Decision:** Change to: AI drafts or proposes, human decides (Max, 2027-01-02)
- **Reason:** Rule P4: the agents that the two independent sources show first propose actions, and people decide.

#### C1 Level of change

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **Task level** | codecentric AG (n.d.), p. 5: "complete task workloads significantly faster" | Queries, evaluations and reports are done faster inside unchanged processes. |
| Second coding | **Internal integration** | codecentric AG (n.d.), p. 4: "connected via MCP (Model Context Protocol) servers"; codecentric AG (n.d.), p. 6: "sharing data and analytical insights across the company far simpler" | Departments and systems now share one platform. No source describes a redesigned process. The evidence comes from the vendor only. |

**To decide:** Do departments and systems now share one coupled platform, or are only single steps faster? Coupled platform: Internal integration. Single steps: keep.

**Rule:** Coding guide, section 6 (C1: "share one coupled process or platform") and section 5 (the highest level counts); decision list B4.

- **Decision:** Change to: Internal integration (Max, 2027-01-02)
- **Reason:** Departments and systems now share one platform with connected data. No source describes a redesigned process.

#### C2 Roles

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | Tasks shift within roles | codecentric AG (n.d.), p. 5: "continuously refine the necessary documentation" | Departments maintain documentation and configure the agent. The AI Champions count as training (C4). |
| Second coding | Tasks shift within roles; **New roles** | König (2026), p. 3: "Ergänzend wurden AI Champions etabliert, die als Multiplikatoren" | The champions were newly set up, and the paragraph is about the platform. The value rests on this one sentence. |

**To decide:** Are the AI Champions a role of their own or an extra duty? Own role: add New roles. Extra duty: keep. Use the same answer for the ambassadors at Otto.

**Rule:** Coding guide, section 6 (C2: "roles that did not exist before"); decision list A3; question 3 in section 6.

**Standard set for 01-Otto (Max, 2027-01-01):** an ambassador or champion network for the coded tool counts as extra tasks in an unchanged role (Tasks shift within roles), not as a new role.

- **Decision:** Keep: Tasks shift within roles (Max, 2027-01-02)
- **Reason:** Same standard as for the ambassadors at 01-Otto: the champions take on an extra task in an unchanged role.

#### Direction of work change (case profile)

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **toward technical and data work** | codecentric AG (n.d.), p. 5: "configuring the agent for the specific data and KPIs" | Departments maintain documentation and configure the agent. |
| Second coding | **not reported** | codecentric AG (n.d.), p. 5: "without requiring specialized database query expertise" | The source names changed tasks but no direction, and it points both ways: less query knowledge is needed. |

**To decide:** Do the new tasks show a clear direction, or would we be inferring it? Clear: keep. Inferred: "not reported".

**Rule:** Coding guide, section 7 ("Not reported when the sources describe a change without its direction").

- **Decision:** Keep: toward technical and data work (Max, 2027-01-02)
- **Reason:** Maintaining the documentation and configuring the agent is technical and data work.

### 10.2 Same value, but uncertain (1)

#### C4 Organizational enablers

| | |
| --- | --- |
| Value in both codings | Cross-functional or partner team; Training and enablement; Data and system foundation |
| Passage | Giuri (2025), p. 2: "Head of Data & AI bei Tchibo"; codecentric AG (n.d.), p. 6: "Lead AI Platform & Engineering, Tchibo GmbH" |
| Why uncertain | Disputed in the second coding: one of its two blind codings also had "Dedicated AI unit". It was dropped because a job title names a person, not a team. |

**To decide:** Do these two titles prove a dedicated AI unit? No: keep. Yes: add "Dedicated AI unit". Apply the same line to the analytics team at REWE.

**Rule:** Coding guide, section 6 (C4: "a team whose main job is AI or data science"); decision list B2.

- **Decision:** Keep: Cross-functional or partner team; Training and enablement; Data and system foundation (Max, 2027-01-02)
- **Reason:** A job title names a person, not a team.
