# Coding sheet: 01-Rossmann · Rossmann · AI knowledge base for store support, RossmannGPT and "Chat with your Data"

| | |
| --- | --- |
| Case ID | 01-Rossmann |
| Row in `Use_Case_List.xlsx` | R27 |
| Company | Dirk Rossmann GmbH |
| Use-case title | AI knowledge base for store support, RossmannGPT and "Chat with your Data" |
| Area | 1 |
| Coded by | Max (first draft by Claude, see section 7) |
| Date | 2026-12-14 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft |

## 1 Main application

Coded: **AI-supported store support** – the knowledge base and AI agents that answer and handle requests from store staff. In 2024 this was a chatbot that made manuals available by text or voice (Dirk Rossmann GmbH, 2024); by May 2026 it is an agentic mobile app on ServiceNow Retail Service Management (Now Assist) with a voice agent (Bremmer, 2026). Both are treated as successive states of the same application; the latest state counts (rule P8). This is the application the screening used and the title names first (rule P5).

Not coded (notes only): RossmannGPT (internal ChatGPT-based assistant; Dirk Rossmann GmbH, 2024), "Chat with your Data" (Databricks-based query platform, live in logistics; Retail-News, 2026), the ServiceNow modules ITSM, HR and employee portal, and further AI projects (self-checkout model, live translation, route planning, analysis of store photos; Dirk Rossmann GmbH, 2024).

## 2 Sources

| No. | Citation key | PDF file name | In workbook (yes/no) | Source type | Independent (yes/no) | Date of the source | Read and checked personally (date) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dirk Rossmann GmbH (2024) | 01_ki-bei-rossmann.pdf | yes | Co | no | 2024-08-15 | *(Max)* |
| 2 | Bremmer (2026) | 02_Rossmann skaliert KI-Agenten im Filial-Support _ CIO DE.pdf | yes | TP | yes, but its statements on the case come from an interview with Rossmann's managing director IT and HR at a ServiceNow customer event; figures are company figures | 2026-05-26 | *(Max)* |
| 3 | Retail-News (2026) | 03_ROSSMANN erleichtert Datenanalysen mit KI-gestützter Abfrageplattform.pdf | yes | TP | yes by type; built on quotes of three Rossmann managers; concerns another application ("Chat with your Data") | 2026-10-15 | *(Max)* |

The PDFs of sources 2 and 3 were made searchable with OCR (2026-12-14); page numbers are unchanged.

**Source conflicts and how they were settled** *(Coding guide, rule P6)*:

- T2: not a conflict between sources but two states. In 2024 Rossmann "programmed" a chatbot for the stores itself (Dirk Rossmann GmbH, 2024, p. 2); in 2026 the telephone-based store support was replaced by an app based on ServiceNow RSM (Bremmer, 2026, p. 2). Chosen: the latest state (rule P8), vendor product.

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Generate and converse | Bremmer (2026), 02_….pdf, p. 4; "führe auf dieser Basis eine natürliche Konversation". p. 3: the voice agent should recognise the request and "automatisch den passenden Wissensartikel finden" | | Main output is the conversational answer from knowledge articles. Second reading: recognize (classifying the request, image scans and product recognition, p. 2). GenAI: yes (profile). |
| T2 Sourcing | Vendor product | Bremmer (2026), 02_….pdf, p. 2; "KI-gestützte Mobile-App auf Basis von ServiceNow Retail Service Management"; "RSM-Modul von Now Assist" | state as of 2026-05-26 | Earlier state: store chatbot programmed by Rossmann (Dirk Rossmann GmbH, 2024, p. 2; "Chatbot für die Filialen hat ROSSMANN bereits programmiert"). Rossmann's own work (knowledge articles, service descriptions) is configuration and data work, see C4. |
| U1 Primary user | Front-line staff | Bremmer (2026), 02_….pdf, p. 2; "Filialmitarbeiter melden Probleme jetzt in Sekunden statt in Minuten" | | Store staff use the app; service staff of the store support receive the prepared cases (p. 2). Customer contact: mediated by employees. |
| U2 Human role and level of automation | AI acts without review | Bremmer (2026), 02_….pdf, p. 2; from image scans and product recognition to forwarding "vollständig aufbereiteter Fälle an menschliche Servicekräfte" the system works end to end | | No review of the AI's intake and answers is described; humans take over the prepared cases. By analogy with the anchor 04-Ocado (sorting without review although agents answer). Second reading: AI acts, human supervises or overrides. See question 2. |
| U3 Maturity | Partial rollout | Bremmer (2026), 02_….pdf, p. 4; "Nachdem der Rollout zunächst in Deutschland erfolgt ist", Switzerland within four to six weeks, then Spain. p. 2: RSM module live since mid-2025; p. 3: voice agent "gerade im Rollout" | state as of 2026-05-26 | Limited to Germany at the source date. |
| U4 Value logic *(non-exclusive)* | Automation | Bremmer (2026), 02_….pdf, p. 1; "Um Servicemitarbeiter zu entlasten, übernehmen KI-Agenten" the store support | | Named as a goal, not inferred. Possible second logic, complementarity: store staff are relieved and "could" spend more time with customers (p. 4); stated as an expectation, not coded. |
| C1 Level of change | Process level | Bremmer (2026), 02_….pdf, p. 2; Rossmann "hat den telefonbasierten Filial-Support durch eine agentische" AI-based mobile app replaced | | Which: the sequence of the internal support process is redesigned (phone intake replaced by AI-first intake and handover of prepared cases). Second reading: task level (steps inside the support process). See question 3. |
| C2 Roles *(non-exclusive)* | Tasks shift within roles; New roles | Tasks: Bremmer (2026), 02_….pdf, p. 2; service staff receive "vollständig aufbereiteter Fälle" instead of phone calls; p. 5; AI-written knowledge articles "von den Mitarbeitern im Filial-Support überprüft und gezielt optimiert". New roles: p. 3; "drei sogenannte Wissensmanager, die sich ausschließlich darum kümmern" | | New roles, type: AI trainer (they create and optimise the content the voice agent uses). Context engineers were "eingesetzt" for about two weeks to revise ~18,000 service descriptions (p. 5); not coded as a new role, because the source does not say the role is new or lasting. See question 1. |
| C4 Organizational enablers *(non-exclusive)* | Cross-functional or partner team; Data and system foundation | Data: Bremmer (2026), 02_….pdf, p. 5; "Zum einen musste Rossmann die Datenbasis deutlich verbessern"; ~3,000 tickets from the old system turned into knowledge articles; ~18,000 service descriptions revised. Team: p. 5; "Metzner und sein Team analysierten rund 3.000 Tickets", then store-support staff reviewed the articles | | Owner: IT (managing director IT and HR). Not coded for the case: the interdisciplinary AI team (HR, IT, communications) and prompt trainings of 2024 concern Rossmann's AI programme overall (Dirk Rossmann GmbH, 2024, pp. 1–2); learning paths, upskilling and reskilling are planned (Bremmer, 2026, p. 6) and go to scale and outlook. The cross-functional team rests on one passage (IT team plus store-support staff); weak. |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Main: knowledge articles generated with AI from ~3,000 tickets of the old support system; second: service descriptions of ~18,000 products; earlier: manuals and instructions (2024). Personal data: not reported. Ownership and origin: own. Integration: ServiceNow RSM, followed by ITSM, HR and an employee portal | Bremmer (2026), pp. 2, 5; Dirk Rossmann GmbH (2024), p. 2 | |
| AI details | Technique and GenAI | Agentic system of several agents behind a voice agent; natural-language conversation; image scans and product recognition. GenAI: yes. Named model: not reported. Vendor: ServiceNow (Now Assist, Retail Service Management) | Bremmer (2026), pp. 2, 4 | |
| Starting point | Segment and country | Beauty (drugstore); DE | Workbook R27; Bremmer (2026), p. 2 | |
| Starting point | Trigger | Telephone-based store support was slow and tied up service staff. Type: manual effort; volume or capacity pressure | Bremmer (2026), pp. 1–2 | |
| Starting point | Intended outcome | Employee productivity (relieve service and store staff, faster processes); customer engagement and experience (more time for customers, expected) | Bremmer (2026), pp. 1, 4 | |
| Results | Reported impact | Employee productivity. Main KPI: hit rate of the system 95 % (C, May 2026), up from 54 % at the start and 94 % after about three weeks of rework; problems reported "in Sekunden statt in Minuten" (C) | Bremmer (2026), pp. 2, 4–5 | |
| Results | Main challenge | Data quality and integration: quality of knowledge articles and service descriptions; ambiguous requests ("Tür kaputt") | Bremmer (2026), p. 5 | |
| Results | Evidence level | Source types Co, TP, TP. Independent sources for the main application: 1 (Bremmer, 2026), whose case statements and figures come from the company (interview at a ServiceNow event). Source type of the change evidence: TP, repeats Co. Coding status: draft. No forecast gains | Section 2 | |
| Results | Scale and outlook | Germany: >2,340 stores, >35,000 people (C, 2026); RSM live since mid-2025 after about nine months of introduction. Outlook: voice agent to Switzerland within four to six weeks, then Spain; ITOM and RSO (task management for store managers) planned for 2026; "hybrid organisation" with bookable and personal agents; learning paths, upskilling, reskilling planned. Earlier state: 2024 chatbot giving store staff access to manuals by text or voice | Bremmer (2026), pp. 2, 4–6; Dirk Rossmann GmbH (2024), p. 2 | state as of 2026-05-26 |
| Results | Customer role | Unchanged or no customer part (internal application) | Bremmer (2026), p. 2 | |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Not reported. More time for customer contact is stated as an expectation ("könnten", p. 4) | Bremmer (2026), p. 4 | |

## 5 Comparison with the screening values

| Dimension | Screening value | Coded value | Why different |
| --- | --- | --- | --- |
| T2 | Vendor | Vendor product | – |
| U3 | Partial | Partial rollout | – |
| U4 | Auto | Automation | – |
| C1 | Task (task or process defensible) | Process level | The source says the phone-based support was replaced; the sequence of the support process changed, not only single steps. Task level remains a defensible reading (question 3). |
| C2 | ✓ new roles | Tasks shift within roles; New roles | Added: service staff receive prepared cases, store-support staff reviewed the AI-written articles (Bremmer, 2026, pp. 2, 5). |
| C4 | ✓ team, training | Cross-functional or partner team; Data and system foundation | The AI team and the trainings in the sources concern Rossmann's AI programme overall (2024) or are planned (2026); the data work is described for this case. |
| former C3 (workforce effect) | NR | Not reported | – |
| former C5 (direction of work) | NR | Not reported | – |

## 6 Questions for the group

1. **Knowledge managers: C2 or C4?** The coding guide, section 5, says work on the AI itself goes to C4 (or the profile), while section 6 names "01-Rossmann knowledge managers" as an anchor for C2 new roles. The knowledge managers maintain the content the voice agent uses. Coded as C2 new roles, following the anchor. Which rule applies?
2. **U2:** acts without review (no review of the AI's intake and answers is described; analogy to 04-Ocado) or acts with human supervision (service staff take over every prepared case)?
3. **C1:** process level (phone support replaced by AI-first intake) or task level?
4. **Same application?** The 2024 store chatbot (built by Rossmann) and the 2026 ServiceNow app are treated as two states of one application (rule P8). Agreed?
5. **Independence:** does Bremmer (2026) count as independent, although its statements on the case come from an interview with the company at a vendor event?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude (Claude Code); model: *(Max)* |
| What the AI did | First draft of all values, evidence and notes from the three PDFs in the case folder (OCR text layer of sources 2 and 3). Claude had read the screening values before drafting, so step 5 of the coding guide (code first, compare later) was not blind for this draft. |
| Own check | *(Max: which values and passages you checked against the PDFs, and when)* |

## 8 The case in five sentences

Rossmann replaced its telephone-based support for store staff with an agentic mobile app on ServiceNow, supported by a voice agent that answers from a knowledge base. The AI takes the request, finds the matching knowledge article or prepares the case and hands it to human service staff. To get there, Rossmann turned about 3,000 old tickets into AI-written knowledge articles, revised 18,000 service descriptions and created three knowledge-manager roles. The hit rate rose from 54 % to about 95 %, and staff report problems in seconds instead of minutes (company figures). The evidence rests on one trade-press interview with Rossmann's IT and HR director and on a company press release.

## 9 Summary row for `Coding_results.csv`

```
01-Rossmann,1,Max,Rossmann,"AI knowledge base for store support, RossmannGPT and “Chat with your Data”",R27,Generate and converse,Vendor product,Front-line staff,AI acts without review,Partial rollout,Automation,Process level,Tasks shift within roles; New roles,Cross-functional or partner team; Data and system foundation,own,yes,Beauty,DE,manual effort; volume or capacity pressure,employee productivity; customer engagement and experience,employee productivity,data quality and integration,1,"2340 stores; 2025",unchanged or no customer part,not reported,not reported,"main application: store support (others: RossmannGPT, Chat with your Data); T2: state as of 2026-05-26; U3: state as of 2026-05-26",draft,
```
