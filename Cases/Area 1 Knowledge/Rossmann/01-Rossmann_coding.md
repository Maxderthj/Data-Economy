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
| Starting point | Trigger | Not reported. The sources name only aims (relief for service staff, easier work in the stores), not why the project started | Bremmer (2026), pp. 1–2 | |
| Starting point | Intended outcome | Employee productivity (relieve service and store staff, faster processes); customer engagement and experience (more time for customers, expected) | Bremmer (2026), pp. 1, 4 | |
| Results | Reported impact | Employee productivity. Main KPI: hit rate of the system 95 % (C, May 2026), up from 54 % at the start and 94 % after about three weeks of rework; problems reported "in Sekunden statt in Minuten" (C) | Bremmer (2026), pp. 2, 4–5 | |
| Results | Main challenge | Data quality and integration: quality of knowledge articles and service descriptions; ambiguous requests ("Tür kaputt") | Bremmer (2026), p. 5 | |
| Results | Evidence level | Source types Co, TP, TP. Independent sources for the main application: 1 (Bremmer, 2026), whose case statements and figures come from the company (interview at a ServiceNow event). Source type of the change evidence: TP, repeats Co. Coding status: draft. No forecast gains | Section 2 | |
| Results | Scale and outlook | Germany: >2,340 stores, >35,000 people (C, 2026); RSM live since mid-2025 after about nine months of introduction. Outlook: voice agent to Switzerland within four to six weeks, then Spain; ITOM and RSO (task management for store managers) planned for 2026; "hybride Organisation" (hybrid organisation) with bookable and personal agents; learning paths, upskilling, reskilling planned. Earlier state: 2024 chatbot giving store staff access to manuals by text or voice | Bremmer (2026), pp. 2, 4–6; Dirk Rossmann GmbH (2024), p. 2 | state as of 2026-05-26 |
| Results | Customer role | Unchanged or no customer part (internal application) | Bremmer (2026), p. 2 | |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Not reported. More time for customer contact is stated as an expectation ("könnten", p. 4) | Bremmer (2026), p. 4 | |

## 6 Questions for the group

*State of 2026-12-14, restored on 2027-01-01. Question 2 is now on the group's decision list (`Cross_case_joint/4_Decision_list.md`, B6); questions 1, 3, 4 and 5 are not. Max's answers of 2027-01-01 to questions 1, 2 and 3 are in section 10; questions 4 and 5 are still open.*

1. **Knowledge managers: C2 or C4?** The coding guide, section 5, says work on the AI itself goes to C4 (or the profile), while section 6 names "01-Rossmann knowledge managers" as an anchor for C2 new roles. The knowledge managers maintain the content the voice agent uses. Coded as C2 new roles, following the anchor. Which rule applies?
2. **U2:** acts without review (no review of the AI's intake and answers is described; analogy to 04-Ocado) or acts with human supervision (service staff take over every prepared case)?
3. **C1:** process level (phone support replaced by AI-first intake) or task level?
4. **Same application?** The 2024 store chatbot (built by Rossmann) and the 2026 ServiceNow app are treated as two states of one application (rule P8). Agreed?
5. **Independence:** does Bremmer (2026) count as independent, although its statements on the case come from an interview with the company at a vendor event?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude (Claude Code); model: *(Max)* |
| What the AI did | First draft of all values, evidence and notes from the three PDFs in the case folder (OCR text layer of sources 2 and 3). Claude had read the screening values before drafting, so step 5 of the coding guide (code first, compare later) was not blind for this draft. On 2027-01-01 Claude added section 10, restored section 6 from the version of 2026-12-14 and corrected one quote in section 4 ("hybride Organisation"); no coded value was changed. The same day Claude showed Max the passages for seven points, Max decided, and Claude entered the decisions and worded the reasons (section 10); one value changed: trigger. |
| Own check | In progress. 2027-01-01: Max decided U2, U4, C1, C2, C4, trigger and main challenge on the passages in section 10. Still open: T1, T2, U1, U3 and the other ten profile fields. |

## 8 The case in five sentences

Rossmann replaced its telephone-based support for store staff with an agentic mobile app on ServiceNow, supported by a voice agent that answers from a knowledge base. The AI takes the request, finds the matching knowledge article or prepares the case and hands it to human service staff. To get there, Rossmann turned about 3,000 old tickets into AI-written knowledge articles, revised 18,000 service descriptions and created three knowledge-manager roles. The hit rate rose from 54 % to about 95 %, and staff report problems in seconds instead of minutes (company figures). The evidence rests on one trade-press interview with Rossmann's IT and HR director and on a company press release.

## 9 Summary row for `Coding_results.csv`

```
01-Rossmann,1,Max,Rossmann,"AI knowledge base for store support, RossmannGPT and “Chat with your Data”",R27,Generate and converse,Vendor product,Front-line staff,AI acts without review,Partial rollout,Automation,Process level,Tasks shift within roles; New roles,Cross-functional or partner team; Data and system foundation,own,yes,Beauty,DE,not reported,employee productivity; customer engagement and experience,employee productivity,data quality and integration,1,"2340 stores; 2025",unchanged or no customer part,not reported,not reported,"main application: store support (others: RossmannGPT, Chat with your Data); T2: state as of 2026-05-26; U3: state as of 2026-05-26",draft,
```

## 10 Comparison with the second coding

Prepared by Claude on 2027-01-01 for the coder's check; no coded value was changed. "Second coding" is the final coding of analysis 2 (`Cross_Case_Analysis_2/4_Final_coding/01-Rossmann_final.md`). Both codings were drafted with Claude, so the second one is another opinion, not a referee: the passage decides.

For each point, fill in "Decision" (keep, change to …, or ask the group) and "Reason". Changed values then go into section 3 or 4, section 9 and `00_Framework/2_Coding/Coding_results_checked.csv`; `Coding_results.csv` stays as it was before this check. "Decision list" means `Cross_case_joint/4_Decision_list.md`.

**Decided on 2027-01-01.** Claude showed the passages and the possible readings in a chat, Max chose, and Claude worded the reasons from the reading Max chose. One value changed: trigger.

### 10.1 Values that differ (3)

#### U4 Value logic

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | Automation | Bremmer (2026), p. 1: "Um Servicemitarbeiter zu entlasten, übernehmen KI-Agenten" | Automation is named as a goal. More time for customers is only an expectation, so it is not coded. |
| Second coding | Automation; **Complementarity of people and AI** | Bremmer (2026), p. 4: "könnten mehr Zeit für den direkten Kundenkontakt aufbringen" | Staff are meant to gain time for customers, and people handle the prepared cases. A hoped-for effect is enough, because U4 codes goals, not effects. |

**To decide:** Does a hoped-for effect ("könnten") count as a goal named by the source? Yes: add Complementarity. No: keep Automation only.

**Rule:** Coding guide, section 6 (U4: "every logic the sources name as a goal").

- **Decision:** Keep: Automation (Max, 2027-01-01)
- **Reason:** More time for customers is an expectation ("könnten"), not a goal the source names.

#### Trigger (case profile)

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **manual effort**; **volume or capacity pressure** | Bremmer (2026), p. 1: "Um Servicemitarbeiter zu entlasten"; Bremmer (2026), p. 2: "in Sekunden statt in Minuten" | Phone support was slow and tied up service staff. |
| Second coding | **not reported** | Bremmer (2026), p. 2: "den Mitarbeitern vor Ort den Arbeitsalltag zu erleichtern" | The sources name only aims: relief for service staff and easier work in the stores. No source says what started the project. |

**To decide:** Do the sources name a reason why the project started, or only its aim? Reason: keep. Only an aim: "not reported". Use the same standard for the triggers of Rossmann, Otto and REWE.

**Rule:** Coding guide, section 7 (trigger = the reason, intended outcome = the goal) and section 2 (no guessing).

- **Decision:** Change to "not reported" (Max, 2027-01-01)
- **Reason:** The sources name only aims, not why the project started. Only a reason the source itself names counts as trigger; the same standard applies to Otto and REWE.

#### Main challenge (case profile)

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | data quality and integration | Bremmer (2026), p. 5: "musste Rossmann die Datenbasis deutlich verbessern" | Weak knowledge articles and service descriptions, unclear requests. |
| Second coding | data quality and integration; **accuracy and reliability** | Bremmer (2026), p. 4: "zunächst bei etwa 54 Prozent Trefferquote" | The first hit rate of about 54% is a problem of its own. |

**To decide:** Is the low hit rate a second challenge, or only the result of the weak data? Second challenge: add "accuracy and reliability". Only a result: keep one value.

**Rule:** Coding guide, section 7 (main challenge: "what the sources name").

- **Decision:** Keep: data quality and integration (Max, 2027-01-01)
- **Reason:** The low first hit rate was the result of weak knowledge articles and service descriptions (p. 5), not a challenge of its own.

### 10.2 Same value, but uncertain (1)

#### U2 Human role and level of automation

| | |
| --- | --- |
| Value in both codings | AI acts without review |
| Passage | Bremmer (2026), p. 2: "Weiterleitung vollständig aufbereiteter Fälle an menschliche Servicekräfte" (the app, live); Bremmer (2026), p. 3: "automatisch den passenden Wissensartikel finden" (the voice agent, still being rolled out) |
| Why uncertain | Low confidence in the second coding, and disputed in its check. One reading: the AI answers and forwards requests by itself, and no check is described. Other reading: the main application is the knowledge base, so the AI finds the article and the employee acts. |

**To decide:** Does the AI itself answer and forward requests, and does anyone check this before it takes effect? By itself, no check: keep. By itself, with a check: "AI acts, human supervises or overrides". It only finds the article: "AI informs".

**Rule:** Coding guide, section 6 (U2: 04-Ocado's sorting counts as without review); decision list B6; question 2 in section 6.

- **Decision:** Keep: AI acts without review (Max, 2027-01-01)
- **Reason:** The AI answers and forwards requests, and no check is described. Forwarding counts as without review even if people then work on the cases.

### 10.3 Further codes the coder checked (3)

Both codings have the same value here. The three points were checked because much of the joint analysis rests on them (C1, C2) or because the coder had added a value (C4).

| Dimension | Decision (Max, 2027-01-01) | Reason |
| --- | --- | --- |
| C1 Level of change | Keep: Process level | The sequence is new: an app instead of the phone, the AI takes the request and prepares the case, then people take over (Bremmer, 2026, p. 2). Answers question 3 in section 6. |
| C2 Roles | Keep: Tasks shift within roles; New roles | The three knowledge managers (Bremmer, 2026, p. 3) are the example for new roles in section 6 of the coding guide. Answers question 1 in section 6. |
| C4 Organizational enablers | Keep: Cross-functional or partner team; Data and system foundation | Governance rules was added and taken out again on 2027-01-01. The review of the AI-written articles had a time frame of 14 days and is not described as a rule (Bremmer, 2026, p. 5). The statement that people make the final decisions concerns the whole company (Dirk Rossmann GmbH, 2024, p. 2). |
