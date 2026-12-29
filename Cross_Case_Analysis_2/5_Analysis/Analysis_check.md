# Check of the cross-case analysis

**Verdict.** The counting is sound: all commands were rerun, and every count and case ID in the text and tables I tested matches the coding. The answer to the research question follows from the findings, but the text goes further than the data in 14 places and contains 8 errors, all in the interpretation or in statements on single cases, none in a count of a main finding. After the corrections below all eight main findings can stay; findings 1, 2, 4, 5, 7 and 8 need more careful wording, and finding 1 holds as a tendency, not as "only".

## 1 Findings

35 findings: 8 errors, 14 overstated, 6 missing, 7 unclear. The exact replacements are in section 2 under the same number.

| No. | Section and place | Problem | Severity | Proposed wording |
| --- | --- | --- | --- | --- |
| 1 | 7.7, last sentence | The number of sources does show a split, of the same size as the country split reported one sentence earlier: 9 of 12 cases with one or two sources reach the process level or beyond, against 3 of 8 with three or more (`count.py cross sources C1`). The sentence has no row in `claims.csv`. | error | section 2, no. 1 (1 replacement) |
| 2 | 9, limit "Sources"; 6.7 | Follows from the finding above: "a thin source tends to give a low level" is contradicted by the number of sources (single-source cases: 5 of 6 at process level or beyond). What the data show is that the earlier work is not described in four of the five task-level cases. In 6.7 "tend to" rests on two cases. | error | section 2, no. 2 (2 replacements) |
| 3 | 7.4 | (a) 01-REWE also says how its unit grew: the head of analytics says the larger number of trained young talents allowed them "to expand our workforce" (Morgenschweis 2025, p. 2). (b) 02-GUESS is a counterexample that the section does not name: the vice president set out to build a new inventory organization "from scratch" (Nextail 2025a, p. 1). It is a formal structure, not part of an AI program, and not from area 1. The case file lists it under "notable". | error | section 2, no. 3 (3 replacements) |
| 4 | 3 (row 01-Kroger); 7.2 | The vendor text describes changed work inside Kroger's data unit: a cross-functional team rethought "everything from the ground up", three teams moved to shared templates, data scientists spend less time on legacy systems (Databricks, p. 4). The coding excludes this by rule; it is not silence. | error | section 2, no. 4 (2 replacements) |
| 5 | 8, "What stays unchanged or unreported" | The vendor text on 01-Kroger quotes Erica Gentile, "Lead Data Scientist" (Databricks, p. 5); the blog on 04-Ocado quotes a product owner (Voica 2016, p. 6). What holds: no store, warehouse, planning or service employee below management is quoted. | error | section 2, no. 5 (1 replacement) |
| 6 | 8, "What changes", second point | Form B is "step taken over". Only four of its seven cases have a redesigned sequence or contact (process level). Section 5 says of 04-Ocado that "the process kept its logic", 7.2 says of 03-Zalando that "robots enter single steps", and 02-ShopRite is coded without a redesigned process. | error | section 2, no. 6 (1 replacement) |
| 7 | 7.5 | At least two more cases report something similar. 02-ALDI-SÜD introduced fill levels and a KPI dashboard "to support effective decision making" (Tschan et al. 2025, p. 3). In 01-Tchibo an agent shows which products are missing most often in over 20,000 shop-in-shop areas (König 2026, p. 3). The heading is also too narrow: 02-Kotsovolos concerns shelf stock, not work. | error | section 2, no. 7 (2 replacements) |
| 8 | 4, last paragraph | Sourcing and maturity are not fixed by the definition of the areas either, and sourcing is the dimension that differs most: four of five inventory cases use a vendor product, four of five customer-engagement cases are in-house (`count.py cross area T2`). The paragraph overlooks it, although 6.4 needs it. | error | section 2, no. 8 (1 replacement) |
| 9 | 6.1 "Tests"; 9 (table row 1, "Second readings"); 8 "How deep" | "Holds in every test" is wrong: with the second readings of U2 two proposing or informing cases are at process level (2 of 8). The second readings of C1 were also chosen in the favorable direction: for 02-ShopRite the coding names process level first and says "task level and process level are both defensible"; the analyst used only task level. With process level the count is 9 of 12 against 1 of 7, and 11 instead of 10 cases reach the process level or beyond in test L6. A test that is missing speaks for the finding: without the five cases that 6.1 calls true nearly by definition it is still 4 of 7 against 0 of 7. | overstated | section 2, no. 9 (4 replacements) |
| 10 | 1, finding 1 | The main finding stands without the caveat that 6.1, 8 and 9 give: five of the nine cases are close to true by definition. | overstated | section 2, no. 10 (1 replacement) |
| 11 | 1, first sentence | Causal wording (rule 6): "AI and data science change how work is done". | overstated | section 2, no. 11 (1 replacement) |
| 12 | 1, finding 4 | The sources do report new roles and posts (chief AI officer and over 80 ambassadors in 01-Otto, an AI team in 01-Rossmann). The coding leaves them out by rule, as 7.4 says. "Strong" holds only for the coded application. | overstated | section 2, no. 12 (2 replacements) |
| 13 | 1, answer and finding 5; 8, "Under which conditions" | (a) C4 records what was set up, not what was a precondition; 6.7 finds a precondition in six cases and says that the sources rarely tell what came first. (b) Section 9 says that finding 5 does not survive ("no"), but section 8 still writes "usually comes with". | overstated | section 2, no. 13 (3 replacements) |
| 14 | 1, finding 7; 7.1 | The heading says that forms A and C point in opposite directions, but the evidence for "opening" is 01-Otto, 01-Tchibo (form C) and 01-Kroger (form D). 01-REWE, the third case of form C, does not show it. "Side by side" suggests one company; only 02-ALDI-SÜD combines two directions. 01-Otto opens an AI tool, not data. Not mentioned: a second application in 01-Rossmann, which is part of the case title, lets staff query data instead of ordering reports (Retail-News 2026, p. 2). | overstated | section 2, no. 14 (3 replacements) |
| 15 | 7.1, table, form A | "People handle exceptions" is reported for four of the six cases (02-ALDI-SÜD, 02-Kotsovolos, 02-Shoeby, 03-REWE). For 02-GUESS and 03-Coupang no source describes it. Only one of the uncertain members is listed. | overstated | section 2, no. 15 (2 replacements) |
| 16 | 7.2, after the table | The third pair cannot support the sentence: 04-Ocado detects and 04-Best-Buy converses, so the AI function differs as well. And 04-Ocado replaces a manual step without a deeper change. Two pairs remain, one of them with a low-confidence level of change (02-ShopRite). | overstated | section 2, no. 16 (1 replacement) |
| 17 | 6.10 | "Met" is not shown: the table only says that an effect of the same kind is reported (30 of 44 named goals). "Three gaps" is too few: 14 goals have no reported effect. "Unplanned" is wrong for 02-ALDI-SÜD, where lower personnel cost was the primary goal (p. 3), coded as cost. And 03-JD.com reports a miss by the first, bought software: many automated warehouses did not ship enough to justify their construction costs (Maiello 2021, p. 2). | overstated | section 2, no. 17 (3 replacements) |
| 18 | 1, finding 8 | 18 of 20 cases name a benefit, 12 of 20 a challenge; "far more" is too strong. The number of sources is not mentioned (see 6.11 below). | overstated | section 2, no. 18 (1 replacement) |
| 19 | 6.9 | That the reported change concerns the earlier way of working is true by construction: a change can only be told against what was there before. By rule 5 this is not a finding; the label "moderate" fits only the warning about thin descriptions (4 of 9 against 1 of 11). | overstated | section 2, no. 19 (3 replacements) |
| 20 | 7.3 | For 02-GUESS the source only gives a general lesson (such technology "forces you to professionalize it and keep it clean", Nextail 2025a, p. 1). It does not say who does this work, nor that it is regular. Four cases remain. | overstated | section 2, no. 20 (4 replacements) |
| 21 | 7.6 | Google's service "took us a fair way" but "couldn't solve everything" (Donnelly 2016, p. 2); "did not fit" is stronger than the source. | overstated | section 2, no. 21 (1 replacement) |
| 22 | 1, finding 2; 6.2 | "Reaches the process level" also covers higher levels. Counted that way the two groups are equal: 7 of 12 against 3 of 5 (04-JD.com is above the process level). "At least as often" holds only for the process level itself. The conclusion, no split by user, stays. | overstated | section 2, no. 22 (2 replacements) |
| 23 | 6.4, first part; 9 (row 6) | (a) "Never" depends on one disputed value: the first coding gave 01-Tchibo, a co-development, a dedicated AI unit. With it the count is 5 of 10 against 1 of 10. (b) The simplest reason is not stated: whoever builds AI needs people who build it. | missing | section 2, no. 23 (2 replacements) |
| 24 | 6.4, last part | A trivial reason for "bought AI is not shallower" is not tested: in three of the five vendor cases at the process level the depth rests on vendor texts, which tell a before-and-after success story. Rule 5 names this source effect. Strength stays moderate. | missing | section 2, no. 24 (1 replacement) |
| 25 | 6.11 | The number of sources is a second explanation: a challenge is named in 5 of 12 cases with one or two sources and in 7 of 8 with three or more. The split by independence survives inside both groups (2 of 2 against 3 of 10; 6 of 6 against 1 of 2). | missing | section 2, no. 25 (1 replacement) |
| 26 | 6.14, "Reading" | Two more hints of narrower or monitored work are in the data: ranked lists direct the work in 02-ShopRite, and in 04-Best-Buy all conversations are logged and feed the quality review of agents (pp. 4, 6). The case files name both. | missing | section 2, no. 26 (1 replacement) |
| 27 | 7.3 | The one-off side of the same pattern: staff knowledge was built into the AI during development in 03-Coupang (interviews with logistics managers, p. 4), 04-JD.com (observing top service staff, p. 2) and 04-Ocado (the staff's own triage as model, Donnelly 2016, p. 3). | missing | section 2, no. 27 (1 replacement) |
| 28 | 10, point 9 (known point: delete) | Point 9 can go: `Agreement.md` shows the earlier recommendation of the single-case checker, `Decisions.md` follows the later adjudication. The place can be used for a question the analysis leaves out: finding 1 and the count of deeper cases depend on two C1 values that the coding itself calls open. | missing | section 2, no. 28 (1 replacement) |
| 29 | 2, "Evidence" | The definition says that an independent source "does not only repeat" the company. Section 9 says that independence "describes only the author", and 6.12 finds one confirmed effect. The two do not fit. | unclear | section 2, no. 29 (1 replacement) |
| 30 | 6.14, "Reading" | For 03-JD.com and 04-Best-Buy the lost task is implied, not described: 6.9 lists both among the cases whose earlier work is not described, and the text on 03-JD.com speaks of "a standard warehouse" (Maiello 2021, p. 2). | unclear | section 2, no. 30 (1 replacement) |
| 31 | 6.14, "Reading" | The sentence carries no information (automation is named in 15 of 20 cases), and it counts the direction of work against U4 and U2, which the fixed decisions only allow case by case. Delete. | unclear | section 2, no. 31 (1 replacement) |
| 32 | 6.11 | The answer of the GUESS manager is about introducing "advanced technology" in general, not only this tool (Nextail 2025a, p. 1); the case file says so. | unclear | section 2, no. 32 (1 replacement) |
| 33 | 8, "What stays unchanged" and "In one sentence" | "18 say nothing" does not fit 6.14 (hours saved in 02-ShopRite, journalist on 03-JD.com). "The jobs … are hardly mentioned" does not fit 13 cases with shifting tasks. | unclear | section 2, no. 33 (2 replacements) |
| 34 | 5, area 2 | The store budgets came in 2020, before the central models of 2021 and 2022 (Tschan et al. 2025, pp. 3-4), not "at the same time". | unclear | section 2, no. 34 (1 replacement) |
| 35 | 7.7; 7.6 | Two of the 12 "others" (02-GUESS, 03-Coupang) have no stated country. The Rossmann chatbot had been programmed by August 2024; the year is not given. | unclear | section 2, no. 35 (2 replacements) |

## 2 Exact replacements

Each old text occurs exactly once in `out/Cross_case_analysis_2.md`. All replacements were applied together to a trial copy (`tmp/r/applied.md`); they do not collide, and the answer in brief stays under 200 words (195). `out/` was not changed.

### 1 · error · 7.7, last sentence

Old:

```text
The number of sources shows no relation to the level of change either.
```

New:

```text
The number of sources shows a split of the same size, in an unexpected direction: 9 of 12 cases with one or two sources reach at least the process level, against 3 of 8 with three or more. The material does not explain it, so it is not kept as a pattern either. It is a warning that the coded depth may partly reflect how a case is told.
```

### 2 · error · 9, limit "Sources"; 6.7

Old 1:

```text
Silence still shapes patterns, because a thin source tends to give a low level and few enablers at the same time.
```

New 1:

```text
Silence still shapes patterns: in four of the five task-level cases the sources do not describe the earlier work (6.9). The number of sources is no measure of this, because cases with one or two sources are coded deeper, not shallower (7.7).
```

Old 2:

```text
Thin sources also tend to report neither data work nor depth (03-Zalando, 04-Michaels).
```

New 2:

```text
In 03-Zalando and 04-Michaels the sources say little about the inside of the company, which may be why they report neither data work nor depth.
```

### 3 · error · 7.4

Old 1:

```text
### 7.4 New structures belong to the AI program, not to the case
```

New 1:

```text
### 7.4 New structures are mostly described outside the coded application
```

Old 2:

```text
Of the five cases with an AI unit in the coded application, only 01-Kroger and 04-JD.com say how it came about or grew.
```

New 2:

```text
Of the five cases with an AI unit in the coded application, 01-Kroger, 04-JD.com and 01-REWE say how it came about or grew (for 01-REWE: Morgenschweis 2025, p. 2).
```

Old 3:

```text
All three cases are from area 1, where tools for the whole company invite such descriptions.
```

New 3:

```text
The three cases are from area 1, where tools for the whole company invite such descriptions. 02-GUESS does not fit: its vice president set out to build a specialized inventory organization "from scratch" (Nextail 2025a, p. 1). This is not part of an AI program, it is not coded as change, and the source does not say whether it was completed.
```

### 4 · error · 3 (row 01-Kroger); 7.2

Old 1:

```text
clients can work in self-service; nothing on Kroger's own staff
```

New 1:

```text
clients can work in self-service; the teams of the data unit moved to shared templates on one platform (V; by rule not coded as work change); nothing on store or category staff
```

Old 2:

```text
both offer an internal capability to other organizations, and both cases are silent on the retailer's own staff.
```

New 2:

```text
both offer an internal capability to other organizations. 01-Kroger describes new ways of working only inside its data unit (Databricks, p. 4), 04-JD.com none for its service staff.
```

### 5 · error · 8, "What stays unchanged or unreported"

Old:

```text
Managers and vendors speak in the sources; a search of the texts found no quote from an employee without management responsibility. The closest are a store manager quoted by the authors of 02-ALDI-SÜD (p. 10) and a store director quoted by the vendor of 02-ShopRite.
```

New:

```text
Managers, technical experts and vendors speak in the sources; a search of the texts found no quote from a store, warehouse, planning or service employee below management. The closest are a store manager quoted by the authors of 02-ALDI-SÜD (p. 10) and a store director quoted by the vendor of 02-ShopRite. Quotes from posts without evident management duties come from technical staff, for example a lead data scientist in 01-Kroger (Databricks, p. 5).
```

### 6 · error · 8, "What changes", second point

Old:

```text
Second, *the sequence of work and contact*: robots bring shelves to people, an app replaces the phone, a bot answers before a person does (form B, seven cases).
```

New:

```text
Second, *single steps and first contacts*: a check, a walk, sorting or the first answer passes to the AI (form B, seven cases). In four of them the sequence or the contact itself was redesigned (01-Rossmann, 03-JD.com, 03-Sams-Club, 04-Best-Buy); for 02-ShopRite, 03-Zalando and 04-Ocado this is not reported.
```

### 7 · error · 7.5

Old 1:

```text
### 7.5 AI makes daily work visible to headquarters
```

New 1:

```text
### 7.5 AI makes stores and service calls visible to headquarters
```

Old 2:

```text
The other cases report nothing similar. No dimension records
```

New 2:

```text
Two more come close: 02-ALDI-SÜD introduced fill levels and a KPI dashboard (Tschan et al. 2025, p. 3), and an agent in 01-Tchibo shows which products are missing most often in more than 20,000 shop-in-shop areas (König 2026, p. 3). The other cases report nothing similar. No dimension records
```

### 8 · error · 4, last paragraph

Old:

```text
Only the enablers and the level of change can differ in an informative way, and with five cases per area one case moves the picture.
```

New:

```text
Sourcing, maturity, the enablers and the level of change can differ in an informative way, but with five cases per area one case moves the picture. Sourcing differs most: four of five inventory cases use a vendor product, four of five customer-engagement cases were built in-house.
```

### 9 · overstated · 6.1 "Tests"; 9 (table row 1, "Second readings"); 8 "How deep"

Old 1:

```text
The pattern holds in every test in section 9. It weakens to 7 of 11 against 2 of 8 if three uncertain values take their second reading.
```

New 1:

```text
The pattern holds in every test that leaves cases out (section 9), also without the five cases in which it is nearly a definition (4 of 7 against 0 of 7). The word "only" depends on single values: if three uncertain values of the human role take their second reading, the count is 7 of 11 against 2 of 8, and if 02-ShopRite is read as process level, which its coding calls defensible, it is 9 of 12 against 1 of 7.
```

Old 2:

```text
second readings of C1: 8/12 vs 0/7 | yes, but close by definition |
```

New 2:

```text
second readings of C1: 8/12 vs 0/7 (1/7 with 02-ShopRite at process level); without the five cases close to a definition: 4/7 vs 0/7 | as a tendency yes, as "only" no; close by definition |
```

Old 3:

```text
02-ShopRite and 03-REWE as task level.
```

New 3:

```text
02-ShopRite and 03-REWE as task level. For 02-ShopRite the coding calls process level defensible too.
```

Old 4:

```text
with the second readings of the six most uncertain values it would be ten.
```

New 4:

```text
with the second readings of six uncertain values it would be ten or eleven.
```

### 10 · overstated · 1, finding 1

Old:

```text
| 1 | A redesigned process goes with AI whose output takes effect by default. No case in which the AI only informs or proposes reaches that level. |
```

New:

```text
| 1 | A redesigned process goes with AI whose output takes effect by default. No case in which the AI only informs or proposes is coded at that level. In five of the nine cases this is close to a definition. |
```

### 11 · overstated · 1, first sentence

Old:

```text
In these 20 cases, AI and data science change how work is done and who or what takes routine decisions.
```

New:

```text
In these 20 cases, the sources attribute to AI and data science a change in how work is done and in who or what takes routine decisions.
```

### 12 · overstated · 1, finding 4

Old 1:

```text
The sources hardly report new roles, moves to other jobs or effects on the number of jobs and hours. |
```

New 1:

```text
For the application itself the sources hardly report new roles, moves to other jobs or effects on the number of jobs and hours; new posts for the company as a whole are left out by rule (7.4). |
```

Old 2:

```text
| strong, as a statement about what is reported |
```

New 2:

```text
| strong, as a statement about what is reported for the application |
```

### 13 · overstated · 1, answer and finding 5; 8, "Under which conditions"

Old 1:

```text
The precondition named most often is work on data and systems.
```

New 1:

```text
The enabler reported most often is work on data and systems.
```

Old 2:

```text
| 5 | Work on data and systems is the most frequent precondition, and it is reported more often where the change is deep.
```

New 2:

```text
| 5 | Work on data and systems is the enabler reported most often, in five cases on weak evidence. It is reported more often where the change is deep, but there are too few shallow cases to test this.
```

Old 3:

```text
Deeper change usually comes with reported work on data and systems, which the sources describe both as a precondition and as a lasting duty.
```

New 3:

```text
Work on data and systems is reported more often in the deeper cases (10 of 12 against 2 of 5), but this contrast does not survive the tests. Six cases describe such work as a precondition, three as a lasting duty.
```

### 14 · overstated · 1, finding 7; 7.1

Old 1:

```text
| 7 | Two opposite movements run side by side: routine decisions move into a centrally kept model, and access to data and knowledge opens to more people. |
```

New 1:

```text
| 7 | Two movements point in different directions: in some cases routine decisions move into a centrally kept model, in others access to data, knowledge or AI tools opens to more people. |
```

Old 2:

```text
**Forms A and C point in opposite directions.**
```

New 2:

```text
**Decisions and access move in different directions.**
```

Old 3:

```text
more people get direct access to a general AI tool or to analysis that needed specialists before.
```

New 3:

```text
more people get direct access to a general AI tool or to analysis that needed specialists before. 01-REWE, the third case of form C, does not show this. A second application in 01-Rossmann, "Chat with your Data", does (Retail-News 2026, p. 2), but it is not coded.
```

### 15 · overstated · 7.1, table, form A

Old 1:

```text
is computed by a centrally kept model; people handle exceptions |
```

New 1:

```text
is computed by a centrally kept model; in four of the six cases people can override it or handle exceptions |
```

Old 2:

```text
| 03-Coupang: unclear whether suppliers can deviate |
```

New 2:

```text
| 03-Coupang: unclear whether suppliers can deviate; 02-GUESS: no role of people in the decision described; 02-Kotsovolos: unclear who approves orders |
```

### 16 · overstated · 7.2, after the table

Old:

```text
The first three pairs suggest that the depth of change goes with **what the AI replaces, not with what it detects or generates**. This is consistent with 6.1.
```

New:

```text
The first two pairs suggest that the depth of change goes with **what the AI replaces, not with what it detects or generates**: the function is the same, the replaced work is not. This is consistent with 6.1. The third pair does not show it, because the function differs too and 04-Ocado replaces a manual step without a deeper change.
```

### 17 · overstated · 6.10

Old 1:

```text
**Goals are reported as met or not mentioned again.** No source says that a goal was missed. 01-Otto comes closest:
```

New 1:

```text
**For 30 of the 44 named goals an effect of the same kind is reported, the other 14 stay without one.** An effect of the same kind does not show that the goal was met. No source says that the present application missed a goal; in 03-JD.com an earlier, bought software did (Maiello 2021, p. 2). 01-Otto comes closest:
```

Old 2:

```text
Three gaps are passed over in silence: revenue or growth is coded
```

New 2:

```text
The clearest gap concerns revenue: revenue or growth is coded
```

Old 3:

```text
The most frequent unplanned benefit is employee productivity,
```

New 3:

```text
The benefit most often reported without being coded as a goal is employee productivity,
```

### 18 · overstated · 1, finding 8

Old:

```text
| 8 | Sources report benefits far more readily than problems. All cases without a named challenge are cases without an independent source. |
```

New:

```text
| 8 | Sources report benefits more readily than problems. All cases without a named challenge are cases without an independent source; seven of these eight also rest on only one or two sources. |
```

### 19 · overstated · 6.9

Old 1:

```text
**The change mostly answers the earlier problem.** In 11 cases
```

New 1:

```text
**The change is told against the earlier way of working.** In 11 cases
```

Old 2:

```text
Case studies are usually told this way.
```

New 2:

```text
Case studies are usually told this way, so this is not a finding.
```

Old 3:

```text
**Strength: moderate**; the split of the cases rests on reading.
```

New 3:

```text
**Strength: moderate** for this warning; the split of the cases rests on reading.
```

### 20 · overstated · 7.3

Old 1:

```text
In five cases people outside the AI team regularly supply,
```

New 1:

```text
In four cases people outside the AI team regularly supply,
```

Old 2:

```text
documentation and configuration by departments (01-Tchibo), data upkeep (02-GUESS), events and assortment rules from the commercial team (02-Kotsovolos).
```

New 2:

```text
documentation and configuration by departments (01-Tchibo), events and assortment rules from the commercial team (02-Kotsovolos). In 02-GUESS a manager says that such a tool forces a company to keep its data clean, but not who does this work.
```

Old 3:

```text
The other 15 cases do not mention such regular work;
```

New 3:

```text
The other cases do not mention such regular work;
```

Old 4:

```text
Three of the five belong to area 1.
```

New 4:

```text
Three of the four belong to area 1.
```

### 21 · overstated · 7.6

Old:

```text
a ready-made language service did not fit the company's emails (04-Ocado, Donnelly 2016, p. 2)
```

New:

```text
a ready-made language service covered only part of the task (04-Ocado, Donnelly 2016, p. 2)
```

### 22 · overstated · 1, finding 2; 6.2

Old 1:

```text
AI for front-line staff and planners reaches the process level at least as often. | 7 of 12 against 2 of 5 |
```

New 1:

```text
AI for front-line staff and planners is at the process level at least as often. | 7 of 12 against 2 of 5; process level or beyond: 7 of 12 against 3 of 5 |
```

Old 2:

```text
AI for front-line staff and planners reaches the process level in 7 of 12 cases, AI for customers in 2 of 5.
```

New 2:

```text
AI for front-line staff and planners is at the process level in 7 of 12 cases, AI for customers in 2 of 5; from the process level upward it is 7 of 12 against 3 of 5.
```

### 23 · missing · 6.4, first part; 9 (row 6)

Old 1:

```text
Two things weaken the pattern. In 01-REWE and 04-bonprix
```

New 1:

```text
Part of the pattern is trivial, because whoever builds AI needs people who build it. Three things weaken it further. The first coding also gave 01-Tchibo, a co-development, an AI unit; with it the others are at 1 of 10. In 01-REWE and 04-bonprix
```

Old 2:

```text
| 04-Best-Buy as co-development: 5/9 vs 0/11 |
```

New 2:

```text
| 04-Best-Buy as co-development: 5/9 vs 0/11; 01-Tchibo with an AI unit, as first coded: 5/10 vs 1/10 |
```

### 24 · missing · 6.4, last part

Old:

```text
For the two offerings the reason is trivial: a company can sell only what it owns.
```

New:

```text
For the two offerings the reason is trivial: a company can sell only what it owns. The source may matter for the first result: in 02-GUESS, 02-Kotsovolos and 02-Shoeby, three of the five vendor cases at the process level, the depth rests on texts by the vendor.
```

### 25 · missing · 6.11

Old:

```text
The split holds without 01-REWE (8 of 8 against 4 of 11).
```

New:

```text
The split holds without 01-REWE (8 of 8 against 4 of 11). The number of sources points the same way (a challenge in 5 of 12 cases with one or two sources, in 7 of 8 with three or more), but the split remains inside both groups (2 of 2 against 3 of 10, and 6 of 6 against 1 of 2).
```

### 26 · missing · 6.14, "Reading"

Old:

```text
Two cases could be read the other way: in 03-REWE staff need less knowledge and the oven can refuse their work, in 03-JD.com packers stay at fixed stations.
```

New:

```text
Four cases could also be read the other way: in 03-REWE staff need less knowledge and the oven can refuse their work, in 03-JD.com packers stay at fixed stations, in 02-ShopRite ranked lists direct the work, and in 04-Best-Buy all conversations are logged and feed the quality review (pp. 4, 6).
```

### 27 · missing · 7.3

Old:

```text
in 02-Shoeby setting rules is only an option.
```

New:

```text
in 02-Shoeby setting rules is only an option. In three further cases staff knowledge went into the AI once, during development: interviews with logistics managers (03-Coupang, p. 4), observation of service staff (04-JD.com, p. 2) and the staff's own way of sorting emails (04-Ocado, Donnelly 2016, p. 3).
```

### 28 · missing · 10, point 9 (known point: delete)

Old:

```text
9. **Agreement file.** For eight values the "recommended" entry in `Agreement.md` differs from the final coding (for example 04-Best-Buy T2 and 04-bonprix C1), while `Decisions.md` says that all decisions follow the recommendation. The file probably shows an earlier state; please check.
```

New:

```text
9. **Level of change in 03-Coupang and 02-ShopRite.** In 03-Coupang one step of a supplier process changed; the rules do not say whether this is enough for network redesign. For 02-ShopRite the coding calls task level and process level both defensible. The count of deeper cases, and for 02-ShopRite also finding 1, depend on this.
```

### 29 · unclear · 2, "Evidence"

Old:

```text
that is, one that neither the company nor its vendor or partner wrote and that does not only repeat them.
```

New:

```text
that is, one that neither the company nor its vendor or partner wrote and that is more than a repeated press release. Its statements on the case may still come from the company (6.12, section 9).
```

### 30 · unclear · 6.14, "Reading"

Old:

```text
01-REWE reports only an added task, and 01-Tchibo leaves open whose task was dropped.
```

New:

```text
01-REWE reports only an added task, and 01-Tchibo leaves open whose task was dropped. For 03-JD.com and 04-Best-Buy the lost task is implied, because the sources do not describe the company's own earlier work (6.9).
```

### 31 · unclear · 6.14, "Reading"

Old:

```text
 In these cases automation is coded as a goal, and except in 02-ShopRite the output takes effect by default.
```

New:

```text
(delete)
```

### 32 · unclear · 6.11

Old:

```text
saw the tool as "imposed on them from the outside" (Nextail 2025a, p. 1).
```

New:

```text
saw the new way of working as "imposed on them from the outside" (Nextail 2025a, p. 1; the answer concerns advanced technology at the company in general).
```

### 33 · unclear · 8, "What stays unchanged" and "In one sentence"

Old 1:

```text
one says that staff are not replaced, and 18 say nothing.
```

New 1:

```text
one says that staff are not replaced, and 18 report no effect.
```

Old 2:

```text
routine decisions, checks and first contacts move into systems, the jobs and structures around them are hardly mentioned, and it stays open
```

New 2:

```text
routine decisions, checks and first contacts move into systems and tasks shift inside existing jobs. The number of jobs and the structures around them are hardly mentioned, and it stays open
```

### 34 · unclear · 5, area 2

Old:

```text
At the same time stores received a budget of their own for marking down small leftover stock (p. 3), so central control and local responsibility grew together.
```

New:

```text
Stores also have a budget of their own for marking down small leftover stock, introduced in 2020 before the central models (p. 3), so central control and local responsibility were combined.
```

### 35 · unclear · 7.7; 7.6

Old 1:

```text
against 9 of 12 others.
```

New 1:

```text
against 9 of 12 others, two of them without a stated country.
```

Old 2:

```text
01-Rossmann programmed a chatbot itself in 2024 and uses
```

New 2:

```text
01-Rossmann had programmed a chatbot itself by 2024 and uses
```

## 3 What I confirmed

**Numbers.** All 83 claims with a command were rerun; the cross counts were also computed a second time directly from the JSON files, without `count.py`. Counts and case lists match in all of them. The altered data copies were rebuilt with `alt.py` and are identical to the analyst's. Tables 6.1, 6.2, 6.3 and 6.11 and all 149 values of the grid in section 4 match. No unknown case ID.

**Claims.** Of 103 claims, 88 hold, 14 hold weaker and 1 does not hold (F4i, quotes); reasons are in `claims_checked.csv`. The robustness tests of section 9 were repeated with the same results. My additional tests:

| Test | Result |
| --- | --- |
| Finding 1 without the five cases that are close to a definition | 4 of 7 against 0 of 7 |
| Finding 1 without area 3; without areas 2 and 3 | 6 of 8 against 0 of 6; 2 of 4 against 0 of 5 |
| Finding 1 with 02-ShopRite at process level | 9 of 12 against 1 of 7 |
| Finding 1 with 02-ShopRite at process level and the second readings of U2 | 7 of 11 against 3 of 8 |
| Finding 2 from the process level upward | 7 of 12 against 3 of 5 |
| Finding 6 with an AI unit in 01-Tchibo, as first coded | 5 of 10 against 1 of 10 |
| Finding 8 inside cases with one or two sources; three or more | 2 of 2 against 3 of 10; 6 of 6 against 1 of 2 |
| Level of change by number of sources (process level or beyond) | one or two: 9 of 12; three or more: 3 of 8 |

**Facts looked up in the PDFs** (statement in the analysis confirmed unless marked):

| Case | Statements checked |
| --- | --- |
| 02-ALDI-SÜD | rules of thumb and no database before 2021, personnel cost left out, loss targets, store budget, external developers (p. 3); 29.1% and field test with 109 stores (p. 9); 6.4% against 2020 (pp. 8, 10); store manager quote (p. 10). Timing of the budget: no. 34 |
| 01-Rossmann | app replaced the phone, scans and prepares cases (p. 2); three knowledge managers (p. 3); 54% to 95%, 3,000 tickets, review by support staff (pp. 4-5); AI team and own chatbot (2024, pp. 1-2) |
| 03-REWE | 65% errors (p. 2); oven refuses wrong loading, "employee on site", 20% (p. 3); manual operation, baking times, network (p. 5); no prior knowledge (p. 6) |
| 02-Kotsovolos | exceptions, root cause analysis, 95% fewer messages, input of the commercial team (p. 1) |
| 02-GUESS | calculation per item, store and day; three quotes of the vice president (2025a, p. 1). Wrong or incomplete use: nos. 3, 20, 32 |
| 02-Shoeby | limits fixed for the season, automatic adjustment, override (case study, pp. 1-2) |
| 02-ShopRite | ranked lists, "often for the first time", 25-40 hours (Simbe 2025) |
| 03-Coupang | suppliers' own estimate before, model in the reservation system, "informs" and "allocated" (pp. 4-7) |
| 03-JD.com | bought software too slow, workers stay at stations (Maiello, p. 2); jobs that vanish, staff to be moved (LeVine, pp. 1-2) |
| 03-Sams-Club | about half leave without a check, door staff freed (Silverstein, pp. 1-2) |
| 03-Zalando | 10,000 picks (Rogerson, p. 2) against 100,000 (Zalando SE, p. 4); "simple processes" (FashionUnited, p. 2) |
| 04-Best-Buy | routine and complex contacts, "doesn't replace staff" (p. 5); all contacts logged (p. 4), quality review (p. 6) |
| 04-JD.com | team from 10 to 300 (p. 1); product for others (p. 3) |
| 04-Ocado | manual triage before, ready-made service (Donnelly, p. 2); "in the same way a human would" (p. 3); three departments (Voica, p. 6) |
| 04-Michaels, 04-bonprix | wording generated by the AI, 20% to 95% of email campaigns (Persado, pp. 3-4); in-house team and figure on returns (bonprix, p. 2) |
| 01-Otto | "a new way of working", chief AI officer (p. 3); available to all (p. 4); hub and teams (p. 5); too early to show gains (p. 6) |
| 01-Tchibo | nothing on the market (Giuri, p. 2), data collected and tagged (p. 3); departments maintain documentation (codecentric, p. 5); AI champions (König, p. 3) |
| 01-REWE | feedback of staff, Analytics Transformation 2021 (2025, pp. 1-2); pilot in about 100 stores (2024, p. 1). Growth of the unit overlooked: no. 3 |
| 01-Kroger | self-service for clients (Adams 2021a, p. 2). Not confirmed: "nothing on Kroger's own staff", no. 4; no quote below management, no. 5 |

## 4 Comparison with my own reading

- **Same result, reached independently:** tasks shift inside existing jobs; process level goes with acting AI and is close to a definition; no pattern for generative AI and maturity; AI unit never with vendor products; the offering link is circular; challenges depend on the source; control moves in two directions; job effects unknown.
- **In the analysis and better than mine:** the test with the 11 cases whose earlier work is described, the outcome table, purchase decisions that are revised (7.6), and company-wide structures left out by rule (7.4).
- **Missing in the analysis:** staff knowledge built into the AI during development (no. 27), the number of sources as an explanation (nos. 1, 25), two more hints of narrower or monitored work (no. 26), sourcing by area (no. 8).
- **Answered too quickly:** goals and results (6.10, no. 17) and before and after (6.9, no. 19), where the pattern is true by construction or the counterexample 03-JD.com is not named.

## 5 The answer to the research question

It follows from the findings, with three limits. The second point of "What changes" gives form B more than its cases show (no. 6). The first sentence is causal (no. 11). The sentence on data work contradicts the analysis's own test (no. 13). The answer does say what the data cannot show: frequency, success, effects on jobs, and what silence means; with the new first sentence also cause.

**Rules of the task.** Counterexamples are named in almost every relation; strength labels follow the definitions except in nos. 10, 12 and 19. C2, workforce effect and direction of work are kept out of the cross tables; one sentence comes close to counting them (no. 31). The text has about 5,650 words without tables, slightly over the target of 5,500.
