# Disputed values: 15 rule questions and 8 single points

Two coders coded 20 cases with the same rules. Most values agree. The open ones go back to a few places where the rules can be read in two ways. This file names each place, recommends one reading and applies it to all 20 cases in the same way. You decide.

- If you agree with a line in the two tables, you need nothing else. If not, read the section with the same number.
- Reading A is always the recommended one. "Now" is the value of the first coding.
- **clear:** the wording of the rules decides. **leaning:** it favours one reading. **open:** close to a coin toss, please look yourself.
- Look hardest at the open points (13, S2 to S5) and at those where the recommendation departs from both coders (1, 5, 12, 14, S6).
- If you accept everything, 12 of 180 values change (list at the end).
- REWE HOLMES is case 01-REWE, REWE ovens is 03-REWE. JD.com warehouse is 03-JD.com, JD.com chatbot is 04-JD.com.

## Overview

| No. | Question | Recommendation | How sure | Cases that change |
| --- | --- | --- | --- | --- |
| 1 | **T2.** Is it co-development if a platform vendor only helps to build the technical basis? | No. What counts is who built the application itself. | leaning | Best Buy: Co-development → In-house.<br>If B: none. |
| 2 | **U2.** What counts as human supervision of the AI? | Only a reported check, approval, switch-off or correction of the AI's output. | leaning | None.<br>If B: JD.com warehouse and Ocado → AI acts, human supervises or overrides. |
| 3 | **U2.** Does a ranked task list only inform, or does it propose? | It proposes. The content decides, not whether a human check is described. | leaning | None.<br>If B: ShopRite, Coupang and OTTO → AI informs; REWE HOLMES → AI drafts or proposes, human decides. |
| 4 | **U2.** Does an assistant that answers by itself act, or does it only inform? | It acts. Its answer reaches the user without a check. | leaning | None.<br>If B: Rossmann, Best Buy and JD.com chatbot → AI informs. |
| 5 | **U4.** Does a claimed benefit count as a goal? | No. The sources must name it as an aim, a need or a purpose. | clear | GUESS loses Complementarity; JD.com chatbot loses Hyper-personalization.<br>If B: Sam's Club gains Complementarity. |
| 6 | **C1.** Is "Task level" right if the sources show the AI in a work step but not how staff work changed? | Yes. What staff do differently is a matter for C2. | leaning | None.<br>If B: Michaels, Zalando and OTTO → not reported. |
| 7 | **C2.** How concrete must a changed task be? | The source must name at least one task that changed. | clear | OTTO loses Tasks shift within roles.<br>If B: Zalando gains it. |
| 8 | **C2.** Do staff of suppliers and clients count in C2? | No. Only roles in the retailer's own organization. | leaning | None.<br>If B: Coupang, Kroger and JD.com chatbot gain Tasks shift within roles. |
| 9 | **C4, Dedicated AI unit.** Must the AI team have been set up for this case? | No. It is enough that the team built, runs or owns the application. | leaning | None.<br>If B: REWE HOLMES, JD.com chatbot, Ocado and bonprix lose the tick. |
| 10 | **C4, Dedicated AI unit.** Do job titles prove a dedicated AI unit? | No. The source must speak of a team and its AI work. | leaning | Tchibo loses the tick.<br>If B: none. |
| 11 | **C4, Cross-functional or partner team.** Does a supplier's normal work count as a partner team? | No. People of both sides must work together on the application. | leaning | REWE ovens and Michaels lose the tick.<br>If B: GUESS, Shoeby and Rossmann gain it. |
| 12 | **C4, Cross-functional or partner team.** Must the source name a team when people from several functions contribute? | No. It is enough that people from at least two functions work on the application. | leaning | Rossmann gains the tick.<br>If B: Coupang and REWE HOLMES lose it. |
| 13 | **C4, Data and system foundation.** Does connecting the AI to existing systems count as a data and system foundation? | Yes, if the source reports the link itself. The size does not matter. | open | ShopRite and Ocado gain the tick.<br>If B: Shoeby, OTTO and JD.com warehouse lose it. |
| 14 | **C4, Data and system foundation.** Do training data and model building count as a data and system foundation? | No. Only data integration, data quality work and system consolidation count. | leaning | Michaels loses the tick.<br>If B: Ocado, REWE HOLMES, bonprix, Sam's Club and JD.com chatbot gain it. |
| 15 | **C4, Governance rules.** Do limits built into the system count as governance rules? | No. Only rules on how AI or data may be used count. | clear | Kotsovolos loses the tick.<br>If B: ALDI SÜD, Coupang, Shoeby and bonprix gain it. |

| No. | Single point | Recommendation | How sure | Alternative |
| --- | --- | --- | --- | --- |
| S1 | **Kroger, T2.** Does the origin of the unit count, or the origin of the product? | Keep **Acquired** | leaning | In-house |
| S2 | **OTTO, U1.** Who is the main user of a tool that is open to all employees? | Keep **Specialists and planners** | open | Front-line staff |
| S3 | **ALDI SÜD, U1.** Who is the main user when a bundle of tools has several users? | Keep **Front-line staff** | open | Specialists and planners |
| S4 | **Kotsovolos, U2.** What counts when one source describes the same output in two ways? | Keep **AI acts, human supervises or overrides** | open | AI drafts or proposes, human decides |
| S5 | **Coupang, U2.** Is the number of trucks a proposal, or does it simply apply? | Keep **AI drafts or proposes, human decides** | open | AI acts without review |
| S6 | **bonprix, C1.** Is it proven that the AI does something nobody did before? | Change No direct work change to **not reported** | leaning | No direct work change |
| S7 | **Tchibo, C2.** Do AI Champions count as a new role? | Keep **Tasks shift within roles; New roles** | leaning | Tasks shift within roles |
| S8 | **Zalando, U2.** Is the value still right with better passages? | Keep **AI acts without review** | leaning | not reported |

## The rule questions

Each table shows the cases whose value depends on the question. The line below names the cases that keep their value either way; their passages stand in `adjudication.json`. All other cases are not touched.

### 1. Is it co-development if a platform vendor only helps to build the technical basis?

*T2.* Best Buy's own teams build the voice and chat assistants on a Google platform. Google's consultants helped to build the wider technical basis.

- **Reading A, recommended (leaning):** No. What counts is who built the application itself.
- **Reading B:** Yes. Any reported joint building counts, also of the technical basis.

Why A: T2 asks who built the AI. The main application is the troubleshooting assistant, and the passage on building the assistants names Best Buy's own teams. The rule counts "builds on external foundation models or cloud platforms" as in-house. The consultants' work is already recorded in C4 as a partner team. Kroger's data cloud was also "built with tech partners" and is not coded as co-development.

For B: The passage on the consultants is the only one that says outright that two sides built something together. The other one only says what the platform "allows". Both coders chose Co-development.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| Best Buy | Best Buy case study: "internal Best Buy teams to build conversational voice and chat" (p. 3); "Google Cloud Consulting, to build an AI-powered foundation" (p. 2) | Co-development | **In-house** | Co-development |

Same value either way: Kroger (the value rests on the purchase of the unit, see S1), Ocado (Google supplies a toolkit), Tchibo and JD.com warehouse (the application itself was built together), Kotsovolos (a ready suite was adapted).

### 2. What counts as human supervision of the AI?

*U2.* JD.com's algorithms decide every five seconds which shelf goes to which packer. The article says that automated warehouses still need people for oversight. It does not say that anyone checks the decisions.

- **Reading A, recommended (leaning):** Only a reported check, approval, switch-off or correction of the AI's output.
- **Reading B:** General oversight of the site and monitoring of the algorithms count too.

Why A: The rule looks at the output: it takes effect "without anyone checking it". An AI that sorts or routes items belongs here "even if people then work on the sorted items". Monitoring the algorithms is work on the AI itself (section 5). The sentence on oversight speaks about automated warehouses in general. If monitoring counted, Ocado would have to change too, because it measured the success of its model.

For B: Oversight is a form of supervision. The second coder chose this value.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| JD.com warehouse | Maiello-2021: "which shelves to bring to which packers once every five" (p. 2); "still need people to conduct oversight, service the robots" (p. 3); "all are continuously monitored and updated" (p. 3) | AI acts without review | AI acts without review | **AI acts, human supervises or overrides** |
| Ocado | "at full scale and measuring its success rate" (Ocado_3, p. 3) | AI acts without review | AI acts without review | **AI acts, human supervises or overrides** |

Same value either way: ALDI SÜD, Shoeby and REWE ovens (a correction or a manual switch is reported); Rossmann, Best Buy and JD.com chatbot (cases are handed over, but no answer is checked).

### 3. Does a ranked task list only inform, or does it propose?

*U2.* ShopRite's robot scans the shelves. The system then gives store staff ranked task lists.

- **Reading A, recommended (leaning):** The content decides. An action, an option, an amount or a draft that a person can take over is a proposal. A state or a finding only informs.
- **Reading B:** The human step decides. It is a proposal only if the source shows a person who checks, accepts or rejects it.

Why A: The rule defines "AI informs" by its content: it "delivers insight without proposing a decision". A list that says what to restock first proposes a decision. B leads to odd results. HOLMES would become a proposal, because REWE staff report whether a hit was right. ShopRite's task lists would not be one. The person can also be a customer or a supplier (bonprix, Coupang). The rule only says "human".

For B: The retailer's own managers mostly speak of insight and alerts, and nobody is described as accepting or rejecting the list. The second coder chose "AI informs".

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| ShopRite | "Generate prioritized daily task lists by department and vendor" (Simbe-Robotics, p. 1)<br>"what needs to be restocked first, which products need to"; "to provide store teams with insight into shelf conditions" (Swedberg-2023, p. 1) | AI drafts or proposes, human decides | AI drafts or proposes, human decides | **AI informs** |
| REWE HOLMES | "helps to identify gaps on the shelf"; "provide digital feedback on whether the AI has recognised anomalies" (01_How AI helps us…, p. 2) | AI informs | AI informs | **AI drafts or proposes, human decides** |
| Coupang | "informs the vendor of the appropriate number of trucks" (Yang-Cho-2023, p. 6) | AI drafts or proposes, human decides | AI drafts or proposes, human decides | **AI informs** |
| OTTO | "prompts for text and image creation" (01_(Gen)AI First, p. 4) | AI drafts or proposes, human decides | AI drafts or proposes, human decides | **AI informs** |

Same value either way: Tchibo and bonprix (a proposal, and people decide), Kroger (insight only).

### 4. Does an assistant that answers by itself act, or does it only inform?

*U2.* Rossmann's voice agent finds the right knowledge article and talks with the store employee on this basis. No check of the answer is described.

- **Reading A, recommended (leaning):** It acts. Its answer reaches the user without a check.
- **Reading B:** It informs. The user decides what to do with the answer.

Why A: "AI informs" stands for insight. These assistants settle a request. They also pass cases on to people. The rule puts routing under "AI acts without review". Best Buy and the JD.com chatbot work in the same way and already have this value.

For B: Rossmann's main application is a knowledge base. It hands over an article, and the employee does the rest.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| Rossmann | 02_Rossmann skaliert…: "führe auf dieser Basis eine natürliche Konversation" (p. 4); "automatisch den passenden Wissensartikel finden" (p. 3); "Weiterleitung vollständig aufbereiteter Fälle an menschliche Servicekräfte" (p. 2) | AI acts without review | AI acts without review | **AI informs** |
| Best Buy | Best Buy case study: "walks them through the fix if possible" (p. 3); "Customers handled routine tasks without needing assistance" (p. 5) | AI acts without review | AI acts without review | **AI informs** |
| JD.com chatbot | JD.com_1: "efficiently handle customer queries" (p. 1); "the system redirected it to" (p. 3) | AI acts without review | AI acts without review | **AI informs** |

### 5. Does a claimed benefit count as a goal?

*U4.* A GUESS manager says that the tool "empowered us to dedicate our energy to what really matters". The stated aim of the project was to end rigid rules and manual adjustments.

- **Reading A, recommended (clear):** No. The sources must name it as an aim, a need or a purpose. If they name only a business target, rule P2 decides.
- **Reading B:** Yes. A benefit that the company or the vendor reports counts as well.

Why A: The rule says "every logic the sources name as a goal". Reported effects have their own field in the profile. GUESS reports a result, under the heading "Impact". Sam's Club wants to end the wait at the exit. The freed staff time is only "noted". At JD.com, matching the customer's tone is something the chatbot can do. The named aims are trust, cost, efficiency and experience.

For B: The sentences fit the definitions of the two logics well.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| GUESS, Complementarity of people and AI | "empowered us to dedicate our energy to what really matters"; "The collaboration aimed to resolve challenges such as rigid store" (Nextail-GUESS-Case, p. 1) | yes | **no** | yes |
| JD.com chatbot, Hyper-personalization | JD.com_1: "respond with a tone that matches or acknowledges the tone" (p. 3); "lowering costs, increasing efficiency and enhancing experience" (p. 4) | yes | **no** | yes |
| Sam's Club, Complementarity of people and AI | "to instead help people as they shop"; "developed the equipment to address what it said is a" (Silverstein-2024, p. 2) | no | no | **yes** |

Same value either way: Kotsovolos, ShopRite, Best Buy, Ocado, Rossmann, Zalando, ALDI SÜD, Michaels, Tchibo, Kroger and bonprix (the source states the aim itself).

### 6. Is "Task level" right if the sources show the AI in a work step but not how staff work changed?

*C1.* AI now helps Michaels to write its marketing messages. The sources do not say what staff do differently.

- **Reading A, recommended (leaning):** Yes. The level describes the step the AI has entered. What staff do differently belongs to C2.
- **Reading B:** No. Without a reported change in staff work the value is "not reported".

Why A: The rule defines the level by steps, not by people: "steps inside an unchanged process". The source names the step: copy development. Zalando (picking and scanning) and OTTO (texts and images) stand on the same ground. B would change all three.

For B: Section 5 says "Only reported change", and the evidence is thin in all three cases.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| Michaels | Michaels_1: "platform to help with copy development" (p. 3); "off-the-shelf pilots integrated into existing workflows" (p. 2) | Task level | Task level | **not reported** |
| Zalando | "delegating simple processes to AI-powered robots" (FashionUnited-2026, p. 2) | Task level | Task level | **not reported** |
| OTTO | 01_(Gen)AI First: "prompts for text and image creation" (p. 4); "this was the start of a new way of working" (p. 3) | Task level | Task level | **not reported** |

Same value either way: REWE HOLMES and Ocado (a changed staff step is named).

### 7. How concrete must a changed task be?

*C2, tick Tasks shift within roles.* The OTTO interview says about ogGPT: "this was the start of a new way of working". It names no task.

- **Reading A, recommended (clear):** The source must name at least one task that staff gave up, took on or now do differently.
- **Reading B:** A general statement that work has changed or got easier is enough.

Why A: The rule says "same job, different tasks". Without a task there is nothing to code. With B, Zalando would need the tick too. OTTO's over 80 AI ambassadors have named tasks, but the source calls the programme "company-wide", and section 5 leaves such programmes out. If you count it to ogGPT, the tick stays. GUESS keeps the tick as the weakest case. The manual stock work is named and the decisions are now automated, but only one sentence says where the energy goes.

For B: The OTTO sentence follows directly on ogGPT, so some change is reported.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| OTTO | 01_(Gen)AI First: "this was the start of a new way of working" (p. 3); "are also involved in our company-wide GenAI ambassador program" (p. 5) | yes | **no** | yes |
| Zalando | "delegating simple processes to AI-powered robots" (FashionUnited-2026, p. 2)<br>"both to make the work of employees easier" (Rogerson-2025, p. 2) | no | no | **yes** |
| GUESS | "manual inventory adjustments"; "automated inventory decisions"; "empowered us to dedicate our energy to what really matters" (Nextail-GUESS-Case, p. 1) | yes | yes | yes |

Same value either way: Sam's Club, Best Buy, REWE HOLMES, Rossmann, Tchibo, ALDI SÜD, Kotsovolos, Shoeby, ShopRite, JD.com warehouse, REWE ovens and Ocado (a task is named); Kroger (no tick: its data scientists have less system work, but through a new platform and not through an AI).

### 8. Do staff of suppliers and clients count in C2?

*C2, tick Tasks shift within roles.* Coupang's suppliers used to estimate the number of trucks themselves. Now Coupang's model gives them the number. Nothing is reported about Coupang's own staff.

- **Reading A, recommended (leaning):** No. C2 covers roles in the retailer's own organization.
- **Reading B:** Yes. C2 covers everyone whose tasks change through the application.

Why A: Where the rules mean "staff of other organizations", they say so (U1). C2 does not. For applications that link organizations, the rules name U1 and C1 as the place to record it. Coupang has both values. The source speaks of vendors as firms. It names no job. With B, Kroger (clients now serve themselves) and the JD.com chatbot (hotline staff of the city of Datong) would have to change too.

For B: The rule says "ticks every role change" and sets no limit. The second coder chose this value.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| Coupang | "when vendors had predicted the appropriate number of"; "trucks by themselves and registered it on the reservation system" (Yang-Cho-2023, p. 7) | no | no | **yes** |
| Kroger | "KPM previously offered only managed services"; "marks the first time clients can get self-service access" (02_Kroger_s new private…, p. 2) | no | no | **yes** |
| JD.com chatbot | "first handled by the robot customer service and seamlessly" (JD.com_1, p. 4) | no | no | **yes** |

### 9. Must the AI team have been set up for this case?

*C4, tick Dedicated AI unit.* Ocado already had a data science team. This team built the email model.

- **Reading A, recommended (leaning):** No. It is enough that the sources name a team for AI or data science that built, runs or owns the application.
- **Reading B:** Yes. The sources must say that the team was set up for this application.

Why A: The rule defines the unit by its work: "a team whose main job is AI or data science". It also asks "whether it sets processes for the business units or advises them", and only a standing unit does that. Section 5 wants work on the AI to be "set up for the case". That is met if the team built this application. A general AI programme is not enough. The sources do not tie OTTO's AI hub or Rossmann's AI team to the application.

For B: C4 asks "What did the organization set up for it?". bonprix is the weakest of the four: one sentence on the team and one job title.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| REWE HOLMES | "Our analytics team is constantly on the lookout" (02_How HOLMES finds…, p. 1) | yes | yes | **no** |
| JD.com chatbot | "used to be 10 people and has since expanded to" (JD.com_1, p. 1) | yes | yes | **no** |
| Ocado | "developed by the Ocado Technology data science team" (Ocado_1, p. 2) | yes | yes | **no** |
| bonprix | "by a team of AI experts and programmers at bonprix" (Bonprix_1, p. 2) | yes | yes | **no** |

Same value either way: Kroger (the unit is the application); OTTO and Rossmann (no tick).

### 10. Do job titles prove a dedicated AI unit?

*C4, tick Dedicated AI unit.* Tchibo has a "Head of Data & AI" and a "Lead AI Platform & Engineering". No source says which Tchibo team built or runs the platform.

- **Reading A, recommended (leaning):** No. The source must speak of a team and its AI work.
- **Reading B:** Yes. Such a title shows that there is a unit.

Why A: The rule asks for a team. A title names a person. The article mentions the manager's own teams, but not what they do. The only developer team that is named belongs to the partner codecentric. bonprix also has a title, but there the source says that a team of AI experts built the feature.

For B: Two AI titles and the decision to build the platform "selbst" (themselves) make a unit likely.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| Tchibo | "Head of Data & AI bei Tchibo"; "die eigenen Teams im Blick" (02_Tchibo investiert…, p. 2)<br>"Lead AI Platform & Engineering, Tchibo GmbH" (03_How Agentic AI…, p. 6) | yes | **no** | yes |

Same value either way: bonprix (a team is named too); OTTO (no tick: company-wide programme).

### 11. Does a supplier's normal work count as a partner team?

*C4, tick Cross-functional or partner team.* An oven maker joined REWE's baking project, and the project lead would like more technical partners. No joint work is described.

- **Reading A, recommended (leaning):** No. People of both sides must work together on the application. Delivering, adapting or installing a product is covered by T2.
- **Reading B:** Yes. Every named supplier or partner that works on the application counts.

Why A: The value is called a team, and C4 asks what the organization set up. The rules name "vendor or partner" side by side. A supplier is not a partner just because it delivers. At Michaels the supplier does all described steps alone.

For B: The definition reads "people from several functions or from partners working on the use case". Supplier staff can fall under it.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| REWE ovens | Klopsch-2024: "2018 kam Welbilt mit dem Convotherm ins Boot" (p. 3); "hätte allerdings gerne weitere technische Partner mit an Bord" (p. 5) | yes | **no** | yes |
| Michaels | Michaels_2: "Persado worked with Michaels with two goals in mind" (p. 3); "Persado then generated and deployed language experiments to feed" (p. 4) | yes | **no** | yes |
| GUESS | "Guess partnered with Nextail to revolutionize their in-season" (Nextail-GUESS-Case, p. 1) | no | no | **yes** |
| Shoeby | "AI Replenisher provides Shoeby with a custom machine learning model" (WAIR-Shoeby-Case-Study-2023, p. 2) | no | no | **yes** |
| Rossmann | "auf Basis von ServiceNow Retail Service Management (RSM)" (02_Rossmann skaliert…, p. 2) | no | no | **yes** |

Same value either way: ShopRite, Kotsovolos, Zalando, Best Buy, Tchibo and JD.com warehouse (work side by side is described); Kroger (own team).

### 12. Must the source name a team when people from several functions contribute?

*C4, tick Cross-functional or partner team.* At Coupang, engineers interviewed logistics managers and agreed the error balance with other departments. At Rossmann, the IT team used AI to turn old tickets into knowledge articles, and store-support staff checked and improved them. Neither source names a team. Now Coupang has the tick and Rossmann does not.

- **Reading A, recommended (leaning):** No. It is enough that people from at least two functions work on the application.
- **Reading B:** Yes. The source must speak of a team or of close collaboration.

Why A: The definition asks for "people from several functions" who work on the use case, not for a named team. Coupang and REWE HOLMES have the tick on this basis. Rossmann then needs it too. Watching staff (JD.com chatbot) or listing stakeholders (ALDI SÜD) is not enough.

For B: The value is called a team. At Rossmann the source does not say whether store support belongs to IT, and both coders left the tick out.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| Rossmann | "Metzner und sein Team analysierten"; "von den Mitarbeitern im Filial-Support überprüft und gezielt optimiert" (02_Rossmann skaliert…, p. 5) | no | **yes** | no |
| Coupang | Yang-Cho-2023: "interviews with the Coupang logistics managers" (p. 4); "After discussing with relevant departments, we agreed that it would" (p. 6) | yes | yes | **no** |
| REWE HOLMES | 02_How HOLMES finds…: "but also help to keep improving them" (p. 1); "Projects and Processes - Sales Department at PENNY" (p. 2) | yes | yes | **no** |

Same value either way: Ocado (collaboration is named); JD.com chatbot and ALDI SÜD (no tick).

### 13. Does connecting the AI to existing systems count as a data and system foundation?

*C4, tick Data and system foundation.* Shoeby connected a ready forecasting tool to its ERP in 10 days. No other set-up work is described.

- **Reading A, recommended (open):** Yes, if the source reports the link itself: the AI was connected to another system of the retailer, or data sources were linked for it. The size of the work does not matter.
- **Reading B:** No. The sources must report work on the data or systems themselves: sources brought together, data cleaned, systems merged.

Why A: The rule names "data integration" without a minimum size. B adds a threshold, and the sources rarely say how big the work was. Coupang already has the tick for such a link. ShopRite and Ocado then need it too. ShopRite's robot data run into the company's store app. Ocado's model sits in the contact-centre system; a picture shows emails going in and tags coming back (Ocado_Medium_2, p. 4). Naming the data the AI uses is not enough (bonprix, Sam's Club).

For B: A plug-in is hardly a foundation. ShopRite's supplier says that the robot "does not require any new infrastructure".

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| ShopRite | "roll right into our technology ecosystem, sending real-time shelf condition"; "our in-store mobile application presents a prioritized aisle by aisle" (Simbe-Robotics-2023, p. 1)<br>"It does not require any new infrastructure or" (Swedberg-2023, p. 1) | no | **yes** | no |
| Ocado | "The model is now deployed within the contact system" (Ocado_3, p. 3)<br>"Working together allowed us to share data" (Ocado_Medium_2, p. 6) | no | **yes** | no |
| Shoeby | "Shoeby implemented the AI Replenisher"; "with Microsoft Dynamics 365, powered by ACA" (WAIR-Shoeby-Case-Study-2023, p. 2) | yes | yes | **no** |
| OTTO | "ogGPT has connectors to the Otto" (01_(Gen)AI First, p. 4) | yes | yes | **no** |
| JD.com warehouse | "integrated management layer meshes fulfillment with other systems" (Maiello-2021, p. 3) | yes | yes | **no** |

Same value either way: Coupang, Kotsovolos, Tchibo, Best Buy, REWE ovens, Rossmann, ALDI SÜD, GUESS and Kroger (work on data or systems is reported as well); bonprix and Sam's Club (no tick).

### 14. Do training data and model building count as a data and system foundation?

*C4, tick Data and system foundation.* A supplier used Michaels' own texts to build a language model. No other data work is described.

- **Reading A, recommended (leaning):** No. Only data integration, data quality work and system consolidation count. Training a model goes to the profile.
- **Reading B:** Yes. Section 5 sends work on the AI itself to C4 if it was set up for the case.

Why A: Section 5 says where such work is recorded. Section 6 says what the value means, and rule P6 sends us to section 6 when two codes are possible. Now only Michaels has the tick on this ground. Five comparable cases do not. Either Michaels loses it, or all five get it. With question 11, Michaels is left with "none reported".

For B: Section 5 names this value outright.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| Michaels | "content to build a custom language model that is"; "Persado then generated and deployed language experiments to feed" (Michaels_2, p. 4) | yes | **no** | yes |
| Ocado | "data sets created by Ocado Technology" (Ocado_1, p. 2) | no | no | **yes** |
| REWE HOLMES | "the AI with billions of lines of till receipts so" (01_How AI helps us…, p. 2) | no | no | **yes** |
| bonprix | "and transaction data, we have developed an AI model that" (Bonprix_1, p. 2) | no | no | **yes** |
| Sam's Club | "constantly learning and improving across thousands of exit transactions" (Chain-Store-Age-2024, p. 2) | no | no | **yes** |
| JD.com chatbot | "fully-customized to suit the unique needs of" (JD.com_1, p. 3) | no | no | **yes** |

### 15. Do limits built into the system count as governance rules?

*C4, tick Governance rules.* The system at Kotsovolos follows the product mix and shelf rules of the commercial team. The implementation partner also names "a strong focus on governance", without saying what that means.

- **Reading A, recommended (clear):** No. Only rules on how AI or data may be used count: who approves, what must be checked, what the AI may not do.
- **Reading B:** Yes. The words "agreed limits" cover every limit that the company sets for the output.

Why A: The rule speaks of "rules the company sets for AI and data use in the case". Product mix and shelf rules exist without AI too. The word "governance" alone names no rule. With B, ALDI SÜD, Coupang, Shoeby and bonprix would need the tick as well.

For B: The rule lists "agreed limits", and these limits do bind what the system may put out.

| Case | Passage | Now | A | B |
| --- | --- | --- | --- | --- |
| Kotsovolos | "approved product mix and planogram rules as defined by"; "combined with a strong focus on governance and continuous improvement" (ToolsGroup-Kotsovolos-Case, p. 1) | yes | **no** | yes |
| ALDI SÜD | "DAVE also limits the number of markdowns per period" (Tschan-et-al-2025, p. 7) | no | no | **yes** |
| Coupang | "maintaining the ratio of underprediction at an appropriate level" (Yang-Cho-2023, p. 6) | no | no | **yes** |
| Shoeby | "override recommendations, set business rules" (WAIR-Shoeby-Case-Study-2023, p. 2) | no | no | **yes** |
| bonprix | "only makes a recommendation if the forecast accuracy is sufficiently" (Bonprix_1, p. 2) | no | no | **yes** |

Same value either way: OTTO (guidelines for the use of generative AI).

## The single points

### S1. Kroger, T2: Does the origin of the unit count, or the origin of the product?

- **Recommended (leaning): Acquired**, as now. The rule says "the company bought the developer or its assets". The unit that built the application was formed when Kroger bought assets of Dunnhumby. The rule looks at the developer, not at the product.
- **For In-house:** The unit itself started the media business two years later and presented the data cloud in 2021.
- Passages: "formed as part of its acquisition of"; "media, debuted two years later" (01_Kroger unveils…, p. 3).

### S2. OTTO, U1: Who is the main user of a tool that is open to all employees?

- **Recommended (open): Specialists and planners**, as now. The list has no value for all employees, so every choice is forced. The source places the tool in the business units and names texts, images and questions. That is office work. Keep the flag "primary not stated" and do not use the value as a finding.
- **For Front-line staff:** "available to all employees" does not exclude store, service or warehouse staff. But no source shows them using it.
- Passages: 01_(Gen)AI First: "available to all employees" (p. 4); "the heart of our business units" (p. 5); "prompts for text and image creation" (p. 4).

### S3. ALDI SÜD, U1: Who is the main user when a bundle of tools has several users?

- **Recommended (open): Front-line staff**, as now. No source names a main user. Rule P4 then takes the group named first in the company source, and both company texts name the stores before the buying department. Store staff carry out the prescribed markdowns.
- **For Specialists and planners:** The main model sets order quantities for the buying department. A figure gives the weekly price changes to the project management of the buying committee (Tschan-et-al-2025, p. 5, picture). The second coder chose this value.
- Passages: "stakeholders involved (stores, national buying, project management, German board)" (Tschan-et-al-2024, p. 1); Tschan-et-al-2025: "positively impacting the daily operations of 40,000 store employees" (p. 2); "centrally prescribed markdowns through DAVE" (p. 3); "National Buying and Services (NB&S) 12 months in" (p. 3).

### S4. Kotsovolos, U2: What counts when one source describes the same output in two ways?

- **Recommended (open): AI acts, human supervises or overrides**, as now. The only source calls the output "Autonomous" in the headline and later speaks of "proposals". Rule P6 sends us to the definitions, which fit both. Rule P4 then takes the wording named first, the headline. Planners work by exception, so people supervise.
- **For AI drafts or proposes, human decides:** "supplier order proposals" is close to the rule's own example for a proposal. Automation is stated outright only for large appliances.
- Passages: "With AI-Driven Forecasting and Autonomous Replenishment"; "automating store replenishment for Major Domestic Appliances (MDA)"; "This exception-driven planning approach allows planners to focus"; "Daily replenishment and supplier order proposals" (ToolsGroup-Kotsovolos-Case, p. 1).

### S5. Coupang, U2: Is the number of trucks a proposal, or does it simply apply?

- **Recommended (open): AI drafts or proposes, human decides**, as now. The source does not say whether the supplier may change the number. Same path as in S4: the wording named first is that the number is displayed when suppliers make a request. That is a proposal.
- **For AI acts without review:** Later the source says that slots are "allocated" to suppliers. In a figure the supplier only gets the number back (Yang-Cho-2023, p. 6, picture).
- Passages: Yang-Cho-2023: "displayed on the system right away when vendors make" (p. 4); "informs the vendor of the appropriate number of trucks" (p. 6); "too few slots are allocated to them" (p. 6).

### S6. bonprix, C1: Is it proven that the AI does something nobody did before?

- **Recommended (leaning): not reported**, instead of No direct work change. Section 5 allows "No direct work change" only if the process is described in full, no employee appears in it, and "the AI does something nobody did before". For the third point there is no passage: no source says how customers got size advice before. Section 5 then asks for "not reported". One article even links the feature to returns work that ties up staff.
- **For No direct work change:** The feature is presented as new, and nothing supports a higher level. Both coders chose the present value.
- Passages: "then appears automatically on the product page" (Bonprix_1, p. 2); "has introduced a new tool for determining sizes" (Bonprix_2, p. 2); "tie up personnel resources in quality control and product" (Bonprix_3, p. 3).

### S7. Tchibo, C2: Do AI Champions count as a new role?

- **Recommended (leaning): Tasks shift within roles; New roles**, as now. The rule defines new roles as "roles that did not exist before" and lists "enabler" as a type. The article says that the champions were established, in the paragraph on the platform.
- **For Tasks shift within roles:** It may only be an extra duty. Then it belongs to Training and enablement, which is ticked already.
- Passages: "Ergänzend wurden AI Champions etabliert, die als Multiplikatoren" (01_Agentic AI…, p. 3).

### S8. Zalando, U2: Is the value still right with better passages?

- **Recommended (leaning): AI acts without review**, as now. Only the quotes were weak: one belongs to the shoebox robot, a variant. Better passages show that the robots adjust their grip themselves and hand the item straight to the sorter. The rule names sorting and routing here. Replace the quotes.
- **For not reported:** No source says whether anyone watches the robots.
- Passages: "seamless induction into automated pocket sorters"; "recognise materials and shapes to adjust their grip in real-time" (Zalando-SE-2026, p. 2).

## The 12 changes if you accept everything

| Case | Change | New value | Decided in |
| --- | --- | --- | --- |
| OTTO, C2 | loses Tasks shift within roles | none reported | 7 |
| Rossmann, C4 | gains Cross-functional or partner team | Cross-functional or partner team; Data and system foundation | 12 |
| Tchibo, C4 | loses Dedicated AI unit | Cross-functional or partner team; Training and enablement; Data and system foundation | 10 |
| GUESS, U4 | loses Complementarity of people and AI | Automation | 5 |
| Kotsovolos, C4 | loses Governance rules | Cross-functional or partner team; Data and system foundation | 15 |
| ShopRite, C4 | gains Data and system foundation | Cross-functional or partner team; Training and enablement; Data and system foundation | 13 |
| REWE ovens, C4 | loses Cross-functional or partner team | Data and system foundation | 11 |
| Best Buy, T2 | Co-development → In-house | In-house | 1 |
| JD.com chatbot, U4 | loses Hyper-personalization | Automation; Innovation | 5 |
| Michaels, C4 | loses Cross-functional or partner team; Data and system foundation | none reported | 11, 14 |
| Ocado, C4 | gains Data and system foundation | Dedicated AI unit; Cross-functional or partner team; Data and system foundation | 13 |
| bonprix, C1 | No direct work change → not reported | not reported | S6 |

Quotes to replace with the ones given here: REWE HOLMES C4 (question 12), GUESS C2 (question 7), OTTO U1 (S2), Zalando U2 (S8).

Flags to adjust: Best Buy T2, rewrite the conflict note. Michaels C1, drop "C1 boundary" (rule P9 never leads to task level). bonprix C2, drop "(n/a?)" if you accept S6. Kotsovolos U2, add "primary not stated". ALDI SÜD and JD.com chatbot U4, add "U4 inferred", because Automation follows from rule P2.

## Where the 27 listed values are decided

Kroger T2: S1; OTTO U1: S2; OTTO C2: 7; REWE HOLMES C4: 9, 12; Rossmann U2: 2, 4; Tchibo C4: 10; ALDI SÜD U1: S3; GUESS U4: 5; GUESS C2: 7; Kotsovolos U2: S4; Kotsovolos C4: 15; Shoeby C4: 13; ShopRite U2: 3; ShopRite C4: 13; Coupang U2: 3, S5; Coupang C2: 8; JD.com warehouse U2: 2; REWE ovens C4: 11; Sam's Club U4: 5; Zalando U2: S8; Best Buy T2: 1; JD.com chatbot U4: 5; Michaels C1: 6; Michaels C4: 11, 14; Ocado C4: 13, 14; bonprix C1: S6; bonprix C4: 9.

PDF names are shortened to the beginning or the end of the file name. Full names and all passages stand in `adjudication.json`.
