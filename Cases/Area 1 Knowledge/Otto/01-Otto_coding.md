# Coding sheet: 01-Otto · Otto · Internal GenAI assistant "ogGPT" for employees

| | |
| --- | --- |
| Case ID | 01-Otto (fifth place in Area 1) |
| Row in `Use_Case_List.xlsx` | R16 |
| Company | OTTO (Otto Group) |
| Use-case title | Internal GenAI assistant "ogGPT" for employees |
| Area | 1 |
| Coded by | Max (first draft by Claude, see section 7) |
| Date | 2026-12-14 |
| Folder version used | 00_Framework v1.0 |
| Coding status | checked against all PDFs |

## 1 Main application

Coded: **ogGPT**, the Otto Group's internal ChatGPT-like assistant for all employees, running in the company's own infrastructure (Müller-Wünsch et al., 2025, pp. 288–289).

Not coded (notes only): OTTO's other AI applications named in the same interview – sales and returns forecasts, image recognition for content compliance, GenAI product texts, semantic search and personalisation, shopping assistant and chatbot "Clara", review insights, GenAI tools for software development (pp. 288–289) – and the organisation of AI at OTTO overall (AI strategy, chief AI officer, hub-and-spoke, "Pushing AI" team; pp. 288, 290). The longlist cell of R16 also holds a pasted second line ("AI-based image recognition for content compliance"), which belongs to another application (`Open_decisions.md`, B8).

## 2 Sources

| No. | Citation key | PDF file name | In workbook (yes/no) | Source type | Independent (yes/no) | Date of the source | Read and checked personally (date) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Müller-Wünsch et al. (2025) | 01_(Gen)AI First_ at OTTO Germany_s Largest Online Store (MIS Quarterly).pdf | yes | Ac* (interview with OTTO's CIO, who is the first author; MIS Quarterly Executive 24(3), 287–291) | no | 2025-09 | 2027-01-01 (Max) |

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
| C2 Roles *(non-exclusive)* | Tasks shift within roles | Müller-Wünsch et al. (2025), 01_….pdf, p. 290; "Over 80 colleagues from different departments" in the "company-wide GenAI ambassador program" build expertise, share practices and are "actively channeling business needs into the development group" | | Coder's decision (Max, 2027-01-01): the program belongs to ogGPT, because ogGPT is the GenAI tool for all employees. Extra tasks in an unchanged job, so not New roles. Second reading: none reported, because the program is company-wide (second coding; coding guide, section 5). Not coded, because they concern OTTO's AI programme overall: the chief AI officer, whose task is a "comprehensive AI strategy" (p. 288); the chief tech transformation officer, who "drives the GenAI transformation" (p. 290); the "Pushing AI" team (p. 290). |
| C4 Organizational enablers *(non-exclusive)* | Cross-functional or partner team; Governance rules; Training and enablement; Data and system foundation | Governance: Müller-Wünsch et al. (2025), 01_….pdf, p. 290; IT provides "a secure infrastructure (such as our internal GenAI solution “ogGPT”)", "clear governance guidelines and a data protection-compliant framework for the use of generative AI". Training: p. 290; "offering prompt training"; "Over 80 colleagues from different departments" in the "company-wide GenAI ambassador program", a "train-the-trainer approach" for GenAI use. Team: p. 290; the ambassadors come from different departments and are "actively channeling business needs into the development group". Data: p. 289; "ogGPT has connectors to the Otto Group's apps too"; answers are "based on a secure database" | | The governance guidelines and the ambassador programme cover GenAI use in general, with ogGPT named as the GenAI tool for employees. Not coded: mandatory AI training for managers and the hub-and-spoke AI organisation with "more than 100 AI experts" (pp. 288, 290), which concern AI at OTTO overall (question 5). Owner: IT, which provides ogGPT as infrastructure for the business units (p. 290). The team follows from counting the ambassador programme to the case (see C2). Data and system foundation rests on the link to existing systems alone; weak, depends on the group's decision B2. |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Main: employees' prompts; second: a "secure database" and connectors to the Otto Group's apps. Personal data: not reported. Ownership: own. Origin: own (linked to the group's own apps; what the database holds is not described). Integration: connectors to Otto Group apps; runs in OTTO's own infrastructure | Müller-Wünsch et al. (2025), pp. 288–289 | |
| AI details | Technique and GenAI | LLM-based assistant for text and image creation; "can use different models too". GenAI: yes. Named model: OpenAI model. Vendor: OpenAI (model) | Müller-Wünsch et al. (2025), p. 289 | |
| Starting point | Segment and country | General merchandise / e-commerce; DE | Workbook R16; Müller-Wünsch et al. (2025), p. 287 | |
| Starting point | Trigger | The spread of GenAI since the end of 2022 made AI "tangible" for many; OTTO wanted employees to use GenAI securely and in line with data protection. Type: strategic pressure | Müller-Wünsch et al. (2025), p. 288 | |
| Starting point | Intended outcome | Employee productivity (support in everyday work; individual productivity, stated for GenAI training in general) | Müller-Wünsch et al. (2025), pp. 289–290 | |
| Results | Reported impact | Not reported: "It is still too early" for productivity or cost figures. Usage: over 3,000 queries and up to 1,700 images per day (C, Sept 2025) | Müller-Wünsch et al. (2025), pp. 289, 291 | |
| Results | Main challenge | None reported for ogGPT | – | |
| Results | Evidence level | Source type Ac*. Independent sources: 0. Source type of the change evidence: Ac* (statements of the CIO). Coding status: checked against all PDFs. Usage figures only | Section 2 | |
| Results | Scale and outlook | All employees of the Otto Group (36,300 worldwide; OTTO about 5,300 in Germany); over 3,000 queries and up to 1,700 images per day (C, 2025); start year not stated. Outlook: from use "at least once a week" to everyday use | Müller-Wünsch et al. (2025), pp. 287, 289, 291 | |
| Results | Customer role | Unchanged or no customer part (internal tool) | Müller-Wünsch et al. (2025), p. 289 | |
| Results | Workforce effect | Not reported for ogGPT | – | |
| Results | Direction of work change | Not reported | – | |

## 6 Questions for the group

*State of 2026-12-14, restored on 2027-01-01. Now on the group's decision list (`Cross_case_joint/4_Decision_list.md`): question 1 (B9), 2 (A1, B6), 3 (A2), 4 (A3, names only Tchibo) and 5 (B2). Question 6 is not. Max's answers of 2027-01-01: question 1: keep the value with its flag; question 2: Task level stays, marked as thin; question 3: C2 is now "Tasks shift within roles", so Otto no longer counts as "none reported"; question 4: the program counts as extra tasks in an unchanged role (C2) and in C4. Questions 5 and 6 are still open.*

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
| What the AI did | First draft of all values, evidence and notes from the PDF in the case folder. Claude had read the screening values before drafting, so step 5 of the coding guide (code first, compare later) was not blind for this draft. The decision that Otto takes the fifth place is the coder's. On 2027-01-01 Claude added section 10 and restored section 6 from the version of 2026-12-14; no coded value was changed. The same day Claude showed Max the passages for seven points, Max decided, and Claude entered the decisions and worded the reasons (section 10); three values changed: C2, C4 and the origin of the data. |
| Own check | 2027-01-01 (Max): PDF read, all nine dimensions and twelve profile fields checked. Three values changed: C2, C4 and the origin of the data. |

## 8 The case in five sentences

After the spread of ChatGPT, OTTO built ogGPT, an internal assistant on an OpenAI model that runs in its own infrastructure and is available to all Otto Group employees. Employees use it to ask questions, write texts and create images; it handles over 3,000 queries and up to 1,700 images a day. OTTO's IT provides it together with governance guidelines for GenAI, prompt training and a company-wide GenAI ambassador programme. OTTO reports no productivity or cost effects yet ("still too early") and expects use to move from weekly to everyday. The only source is an interview with OTTO's own CIO, and the new AI roles it describes belong to OTTO's AI programme rather than to ogGPT.

## 9 Summary row for `Coding_results.csv`

Replaces the prepared row `01-[Max]`.

```
01-Otto,1,Max,Otto,Internal GenAI assistant “ogGPT” for employees,R16,Generate and converse,In-house,Specialists and planners,"AI drafts or proposes, human decides",Live at scale,Complementarity of people and AI,Task level,Tasks shift within roles,Cross-functional or partner team; Governance rules; Training and enablement; Data and system foundation,own,yes,General merchandise / e-commerce,DE,strategic pressure,employee productivity,not reported,none reported,0,"3000 queries per day; not reported",unchanged or no customer part,not reported,not reported,"U1: primary not stated; U3: state as of 2025-09; U4: U4 inferred",checked against all PDFs,
```

## 10 Comparison with the second coding

Prepared by Claude on 2027-01-01 for the coder's check; no coded value was changed. "Second coding" is the final coding of analysis 2 (`Cross_Case_Analysis_2/4_Final_coding/01-Otto_final.md`). Both codings were drafted with Claude, so the second one is another opinion, not a referee: the passage decides.

For each point, fill in "Decision" (keep, change to …, or ask the group) and "Reason". Changed values then go into section 3 or 4, section 9 and `00_Framework/2_Coding/Coding_results_checked.csv`; `Coding_results.csv` stays as it was before this check. "Decision list" means `Cross_case_joint/4_Decision_list.md`.

### 10.1 Values that differ (3)

#### C4 Organizational enablers

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | Governance rules; Training and enablement | Müller-Wünsch et al. (2025), p. 290 (PDF p. 5): "clear governance guidelines and a data protection-compliant framework"; Müller-Wünsch et al. (2025), p. 290 (PDF p. 5): "offering prompt training" | Guidelines and prompt training are named together with ogGPT. The links to other apps stand only in the profile. |
| Second coding | Governance rules; Training and enablement; **Data and system foundation** | Müller-Wünsch et al. (2025), p. 289 (PDF p. 4): "ogGPT has connectors to the Otto Group’s apps too" | Linking the AI to existing systems counts as data integration. The second coding calls this the weakest of the three values. |

**To decide:** Does a mere link to existing systems count as a data and system foundation? Yes: add it. No: keep. The group decides this for all cases; give your view here.

**Rule:** Coding guide, section 6 (C4); decision list B2.

- **Decision:** Change to: Cross-functional or partner team; Governance rules; Training and enablement; Data and system foundation (Max, 2027-01-01)
- **Reason:** Connecting the AI to existing systems is data integration (Max's view on decision list B2). The team was added because the ambassadors come from different departments and pass business needs on to the development group (p. 290); this follows from the decision on C2.

#### Data basis: origin (case profile)

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **own**; **third-party** | Müller-Wünsch et al. (2025), p. 289 (PDF p. 4): "based on a secure database"; Müller-Wünsch et al. (2025), p. 289 (PDF p. 4): "ogGPT is based on the OpenAI model" | Otto's own database and apps; the model comes from OpenAI. |
| Second coding | **not reported** | Müller-Wünsch et al. (2025), p. 289 (PDF p. 4): "based on a secure database" | The source does not say what the database holds or whose data it is. |

**To decide:** Does the source say whose data it is? Yes: keep "own". No: "not reported". Check "third-party" as well: it rests on the model, which is already recorded under technique.

**Rule:** Coding guide, section 2 (no guessing) and section 7 (data basis, technique).

- **Decision:** Change to: own (Max, 2027-01-01)
- **Reason:** ogGPT runs in OTTO's own infrastructure and is linked to the group's own apps. The OpenAI model is not a data source; it is recorded under technique.

#### Trigger (case profile)

| | Value | Passage | Reading |
| --- | --- | --- | --- |
| This sheet | **strategic pressure** | Müller-Wünsch et al. (2025), p. 288 (PDF p. 3): "We used this spirit of optimism" | Generative AI had become tangible for many people, and Otto wanted employees to use it securely. |
| Second coding | **not reported** | Müller-Wünsch et al. (2025), p. 288 (PDF p. 3): "We used this spirit of optimism" | Optimism after ChatGPT is not pressure and fits no listed value. The owner's demand to push AI (p. 290) concerns the whole group. |

**To decide:** Is the optimism after ChatGPT "strategic pressure"? Yes: keep. No: "not reported", with a note on what the source names. Use the same standard for the triggers of Rossmann, Otto and REWE.

**Rule:** Coding guide, section 7 (trigger = the reason, intended outcome = the goal) and section 2 (no guessing).

**Standard set for 01-Rossmann (Max, 2027-01-01):** only a reason the source itself names counts as trigger, an aim does not.

- **Decision:** Keep: strategic pressure (Max, 2027-01-01)
- **Reason:** The source itself names what led to ogGPT: the wave of generative AI after ChatGPT, which made the company act.

### 10.2 Same value, but uncertain (3)

#### U1 Primary user

| | |
| --- | --- |
| Value in both codings | Specialists and planners |
| Passage | Müller-Wünsch et al. (2025), p. 289 (PDF p. 4): "available to all employees"; Müller-Wünsch et al. (2025), p. 290 (PDF p. 5): "the heart of our business units" |
| Why uncertain | Low confidence in the second coding. The list has no value for all employees, so every choice is forced. |

**To decide:** Keep the closest value with its flag, or do you support a new value "all employees"?

**Rule:** Decision list B9; question 1 in section 6.

- **Decision:** Keep: Specialists and planners, with the flag "primary not stated" (Max, 2027-01-01)
- **Reason:** Closest value for office work; the list has no value for all employees.

#### C1 Level of change

| | |
| --- | --- |
| Value in both codings | Task level |
| Passage | Müller-Wünsch et al. (2025), p. 288 (PDF p. 3): "this was the start of a new way of working" |
| Why uncertain | Low confidence in the second coding. The sentence follows directly on ogGPT, but no changed task or process is named. |

**To decide:** Is this one sentence enough for Task level? Yes: keep. No: "not reported"; then question 2 in section 6 applies (selection rule S1 (b)).

**Rule:** Coding guide, section 6 (C1); decision list A1 and B6; question 2 in section 6.

- **Decision:** Keep: Task level, marked as thin (Max, 2027-01-01)
- **Reason:** The sentence stands directly after ogGPT and reports that work changed, although no task is named.

#### C2 Roles

| | |
| --- | --- |
| Value in both codings | none reported |
| Passage | Müller-Wünsch et al. (2025), p. 290 (PDF p. 5): "Over 80 colleagues from different departments"; Müller-Wünsch et al. (2025), p. 290 (PDF p. 5): "company-wide GenAI ambassador program" |
| Why uncertain | Disputed in the second coding: one of its two blind codings had "Tasks shift within roles". The ambassadors have named tasks, but the program is company-wide and not linked to ogGPT. |

**To decide:** Does the ambassador program belong to ogGPT? No: keep, and check whether it may still count as training in C4. Yes: C2 changes. Use the same answer for the AI Champions at Tchibo.

**Rule:** Coding guide, section 5; decision list A2 and A3; questions 3 and 4 in section 6.

- **Decision:** Change to: Tasks shift within roles (Max, 2027-01-01)
- **Reason:** The ambassador program belongs to ogGPT, because ogGPT is the GenAI tool for all employees. More than 80 colleagues keep their job and take on extra tasks. This departs from both codings: this sheet had counted the program only as training (C4), and the second coding leaves it out because it is company-wide.
