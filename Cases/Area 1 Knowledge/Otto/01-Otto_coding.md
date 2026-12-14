# Coding sheet: 01-Otto · Otto · Internal GenAI assistant "ogGPT" for employees

| | |
| --- | --- |
| Case ID | 01-Otto (fifth place in Area 1; still listed as 01-[Max] in `Coding_results.csv`) |
| Row in `Use_Case_List.xlsx` | R16 |
| Company | OTTO (Otto Group) |
| Use-case title | Internal GenAI assistant "ogGPT" for employees |
| Area | 1 |
| Coded by | Max (first draft by Claude, see section 7) |
| Date | 2026-12-14 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft |

## 1 Main application

Coded: **ogGPT**, the Otto Group's internal ChatGPT-like assistant for all employees, running in the company's own infrastructure (Müller-Wünsch et al., 2025, pp. 288–289).

Not coded (notes only): OTTO's other AI applications named in the same interview – sales and returns forecasts, image recognition for content compliance, GenAI product texts, semantic search and personalisation, shopping assistant and chatbot "Clara", review insights, GenAI tools for software development (pp. 288–289) – and the organisation of AI at OTTO overall (AI strategy, chief AI officer, hub-and-spoke, "Pushing AI" team; pp. 288, 290). The longlist cell of R16 also holds a pasted second line ("AI-based image recognition for content compliance"), which belongs to another application (`Open_decisions.md`, B8).

## 2 Sources

| No. | Citation key | PDF file name | In workbook (yes/no) | Source type | Independent (yes/no) | Date of the source | Read and checked personally (date) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Müller-Wünsch et al. (2025) | 01_(Gen)AI First_ at OTTO Germany_s Largest Online Store (MIS Quarterly).pdf | yes | Ac* (interview with OTTO's CIO, who is the first author; MIS Quarterly Executive 24(3), 287–291) | no | 2025-09 | *(Max)* |

Pages cited are the printed journal pages; PDF page = printed page − 285 (p. 287 = PDF p. 2). The PDF has a text layer; no OCR was needed.

**Source conflicts and how they were settled** *(Coding guide, rule P6)*:

- None (single source).

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Generate and converse | Müller-Wünsch et al. (2025), 01_….pdf, p. 289; ogGPT "responds to text-based prompts for text and image creation"; "Employees can ask ogGPT questions and receive answers" | | GenAI: yes (profile). |
| T2 Sourcing | In-house | Müller-Wünsch et al. (2025), 01_….pdf, p. 288; an internal GenAI solution "based on an existing large language model but runs within our own infrastructure"; p. 289: "ogGPT is based on the OpenAI model" | | In-house includes builds on external foundation models (Coding guide, section 6); the model goes to the profile. |
| U1 Primary user | Specialists and planners | Müller-Wünsch et al. (2025), 01_….pdf, p. 289; ogGPT "is available to all employees" | primary not stated | The source names no user group. U1 has neither a value for "all employees" nor "not reported" (question 1). OTTO is an online retailer with about 5,300 employees in Germany (p. 287). Customer contact: none. |
| U2 Human role and level of automation | AI drafts or proposes, human decides | Müller-Wünsch et al. (2025), 01_….pdf, p. 289; ogGPT "supports our employees in their everyday work"; employees ask and "receive answers" | | Employees decide what to do with the generated text, images and answers. |
| U3 Maturity | Live at scale | Müller-Wünsch et al. (2025), 01_….pdf, p. 289; "available to all employees"; "The AI processes over 3,000 queries every day" | state as of 2025-09 | No limit named. |
| U4 Value logic *(non-exclusive)* | Complementarity of people and AI | Müller-Wünsch et al. (2025), 01_….pdf, p. 289; ogGPT "supports our employees in their everyday work"; p. 288: it "enabled our employees to use GenAI securely"; p. 291: "Our goal is to familiarize employees with the use of ogGPT" | U4 inferred | The source names no value logic for ogGPT. P2: the AI supports people who still decide → complementarity. "Scaling processes without having to scale our workforce" (p. 291) refers to AI and GenAI at OTTO overall, not to ogGPT. |
| C1 Level of change | Task level | Müller-Wünsch et al. (2025), 01_….pdf, p. 288; "For many, this was the start of a new way of working"; p. 291: use went from at least weekly to an expected everyday use | | Thin: no task or process is named. Second reading: not reported. See question 2. |
| C2 Roles *(non-exclusive)* | none reported | – | | Not coded, because they concern OTTO's AI programme overall: the chief AI officer, whose task is a "comprehensive AI strategy" (p. 288); the chief tech transformation officer, who "drives the GenAI transformation" (p. 290); the "Pushing AI" team (p. 290). The GenAI ambassadors are coded as C4 (question 4). Consequence for the threshold: question 3. |
| C4 Organizational enablers *(non-exclusive)* | Governance rules; Training and enablement | Governance: Müller-Wünsch et al. (2025), 01_….pdf, p. 290; IT provides "a secure infrastructure (such as our internal GenAI solution “ogGPT”)", "clear governance guidelines and a data protection-compliant framework for the use of generative AI". Training: p. 290; "offering prompt training"; "Over 80 colleagues from different departments" in the "company-wide GenAI ambassador program", a "train-the-trainer approach" for GenAI use | | The governance guidelines and the ambassador programme cover GenAI use in general, with ogGPT named as the GenAI tool for employees. Not coded: mandatory AI training for managers and the hub-and-spoke AI organisation with "more than 100 AI experts" (pp. 288, 290), which concern AI at OTTO overall (question 5). Owner: IT, which provides ogGPT as infrastructure for the business units (p. 290). |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Main: employees' prompts; second: a "secure database" and connectors to the Otto Group's apps. Personal data: not reported. Ownership: own. Origin: own; third-party model (OpenAI). Integration: connectors to Otto Group apps; runs in OTTO's own infrastructure | Müller-Wünsch et al. (2025), pp. 288–289 | |
| AI details | Technique and GenAI | LLM-based assistant for text and image creation; "can use different models too". GenAI: yes. Named model: OpenAI model. Vendor: OpenAI (model) | Müller-Wünsch et al. (2025), p. 289 | |
| Starting point | Segment and country | General merchandise / e-commerce; DE | Workbook R16; Müller-Wünsch et al. (2025), p. 287 | |
| Starting point | Trigger | The spread of GenAI since the end of 2022 made AI "tangible" for many; OTTO wanted employees to use GenAI securely and in line with data protection. Type: strategic pressure | Müller-Wünsch et al. (2025), p. 288 | |
| Starting point | Intended outcome | Employee productivity (support in everyday work; individual productivity, stated for GenAI training in general) | Müller-Wünsch et al. (2025), pp. 289–290 | |
| Results | Reported impact | Not reported: "It is still too early" for productivity or cost figures. Usage: over 3,000 queries and up to 1,700 images per day (C, Sept 2025) | Müller-Wünsch et al. (2025), pp. 289, 291 | |
| Results | Main challenge | None reported for ogGPT | – | |
| Results | Evidence level | Source type Ac*. Independent sources: 0. Source type of the change evidence: Ac* (statements of the CIO). Coding status: draft. Usage figures only | Section 2 | |
| Results | Scale and outlook | All employees of the Otto Group (36,300 worldwide; OTTO about 5,300 in Germany); over 3,000 queries and up to 1,700 images per day (C, 2025); start year not stated. Outlook: from use "at least once a week" to everyday use | Müller-Wünsch et al. (2025), pp. 287, 289, 291 | |
| Results | Customer role | Unchanged or no customer part (internal tool) | Müller-Wünsch et al. (2025), p. 289 | |
| Results | Workforce effect | Not reported for ogGPT | – | |
| Results | Direction of work change | Not reported | – | |

## 5 Comparison with the screening values

| Dimension | Screening value | Coded value | Why different |
| --- | --- | --- | --- |
| T2 | In-house | In-house | – |
| U3 | Live | Live at scale | – |
| U4 | NR | Complementarity of people and AI | Full text read (the screening had the abstract only); value inferred under P2. |
| C1 | NR | Task level | Full text read; the evidence is thin (question 2). |
| C2 | ✓ new roles (programme-wide?) | none reported | The new roles concern OTTO's AI programme overall (pp. 288, 290). |
| C4 | ✓ unit, rules, training (programme-wide?) | Governance rules; Training and enablement | The guidelines and the GenAI ambassador programme cover GenAI use including ogGPT; the AI unit (hub and spoke) concerns AI at OTTO overall. |
| former C3 (workforce effect) | NR | Not reported | – |
| former C5 (direction of work) | NR | Not reported | – |

**Result of the check for the fifth place** (`Final_shortlist.md`, "Area 1: place for Max"; `Open_decisions.md`, A1 and D1): U4 and C1 can be coded from the article, but only with an inferred U4 and a thin C1; C2 and C4 evidence is partly programme-wide. Under S1 (a) and (b) Otto is eligible if the group accepts these two values (S1 (b) is met through C4). C2 is "none reported", which raises C2's count of "not reported" (question 3).

## 6 Questions for the group

1. **U1 for tools used by "all employees".** The source names no user group, and U1 has neither a value for all employees nor "not reported". Coded specialists and planners with a flag. Add a value, add "not reported", or keep the flag?
2. **C1:** is "the start of a new way of working" (p. 288) enough for task level, or is C1 not reported? If not reported, Otto fails S1 (b) and stays a fill case.
3. **C2 threshold (A1, B1).** With C2 "none reported" for Otto, C2 is "not reported" in 6 of 20 cases on the screening values (01-Kroger, 01-Otto, 03-Tesco, 03-Coupang, 04-bonprix, 04-Michaels), above the limit of 5; 01-REWE may add one more (see its sheet). Unless bonprix counts as "not applicable" (A2), C2 would move to the profile.
4. **Ambassador and champion networks** (also 01-Tchibo): new roles (C2) or training and enablement (C4)? Coded C4. If C2 new roles, Otto's C2 would be documented.
5. **Existing AI units** (also 01-REWE, 01-Tchibo): does OTTO's hub-and-spoke AI organisation count as C4 dedicated AI unit for ogGPT? Coded no.
6. **Evidence:** a single Ac* source (the CIO's own account); the longlist note asks for an independent second source.

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude (Claude Code); model: *(Max)* |
| What the AI did | First draft of all values, evidence and notes from the PDF in the case folder. Claude had read the screening values before drafting, so step 5 of the coding guide (code first, compare later) was not blind for this draft. The decision that Otto takes the fifth place is the coder's. |
| Own check | *(Max: which values and passages you checked against the PDF, and when)* |

## 8 The case in five sentences

After the spread of ChatGPT, OTTO built ogGPT, an internal assistant on an OpenAI model that runs in its own infrastructure and is available to all Otto Group employees. Employees use it to ask questions, write texts and create images; it handles over 3,000 queries and up to 1,700 images a day. OTTO's IT provides it together with governance guidelines for GenAI, prompt training and a company-wide GenAI ambassador programme. OTTO reports no productivity or cost effects yet ("still too early") and expects use to move from weekly to everyday. The only source is an interview with OTTO's own CIO, and the new AI roles it describes belong to OTTO's AI programme rather than to ogGPT.

## 9 Summary row for `Coding_results.csv`

Replaces the prepared row `01-[Max]`.

```
01-Otto,1,Max,Otto,Internal GenAI assistant “ogGPT” for employees,R16,Generate and converse,In-house,Specialists and planners,"AI drafts or proposes, human decides",Live at scale,Complementarity of people and AI,Task level,none reported,Governance rules; Training and enablement,own; third-party,yes,General merchandise / e-commerce,DE,strategic pressure,employee productivity,not reported,none reported,0,"3000 queries per day; not reported",unchanged or no customer part,not reported,not reported,"U1: primary not stated; U3: state as of 2025-09; U4: U4 inferred",draft,
```
