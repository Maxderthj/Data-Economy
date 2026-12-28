# Final coding: 04-Michaels · Michaels · GenAI-written, personalised marketing messages (email, SMS, Facebook)

Final coding: blind coding, checked by a second agent, disputed values decided by a person. Status: draft until the personal check. Generated from the JSON file of the same name; change the JSON, not this file.

**Main application:** Generation of personalised marketing message wording for email, SMS and Facebook campaigns with the Persado Motivation AI Platform; second output of the same platform: insights on which language resonates with customers

**Other applications (not coded):** –

## Sources

| Source | PDF | Type | Independent | Date | Note |
| --- | --- | --- | --- | --- | --- |
| McKinsey (2023) | Michaels_1.pdf | Cs | no | 2023-12 | Harkness, Robinson, Stein, Wu: How generative AI can boost consumer marketing. One bullet on Michaels (pp. 2-3), which cites only the Persado article (footnote 2): repeats V for the figures; the statement that 'the company built' the platform differs from the cited article. Independent only for its general statements, which are not about Michaels. |
| Persado (2022) | Michaels_2.pdf | V | no | 2022-03-30 | Vendor's own case story with quotes from two Michaels managers (Shroff, Turner). Printed 2026-12-15; print holds pages 1-4 of 8, article text appears complete, the linked 'full case study' is not in the folder. |

## Dimensions

| Dimension | Value | Confidence | Evidence | Rationale | Second-best reading | Flags |
| --- | --- | --- | --- | --- | --- | --- |
| T1 AI function | **Generate and converse** | high | Michaels_2.pdf, p. 2: "using Generative AI to create the right messaging" – GenAI creates the marketing messages<br>Michaels_2.pdf, p. 3: "generates and predicts which words will perform best" – The platform generates wording and predicts its performance<br>Michaels_1.pdf, p. 3: "to help with copy development" – The platform supports writing copy | The main output is written message content; the prediction of the best wording serves the generation. | Predict / Recommend and optimize: the platform predicts which words perform best and picks the message for future campaigns. Rejected because the title and both sources present the written message as the main output. |  |
| T2 Sourcing | **Vendor product** | medium | Michaels_2.pdf, p. 3: "put the Persado Motivation AI Platform to work" – An existing vendor platform is applied at Michaels.<br>Michaels_2.pdf, p. 4: "Persado began by using the company’s content to build" – Persado builds a Michaels-specific language model.<br>Michaels_1.pdf, p. 3: "The company built a content generation and decision-making platform" – Counter-evidence: McKinsey describes Michaels as the builder. | Persado supplies its own named platform and adapts it to the Michaels brand voice; the sources show no development work by Michaels. The McKinsey wording 'the company built' cites only the Persado article. | Co-development: 'partnered' and a custom language model. Rejected because Persado alone is named as doing the building. In-house (McKinsey wording) rejected under P6. | conflict: Vendor product (Persado 2022) / In-house (McKinsey 2023), chosen: Vendor product because no company source exists and the vendor is the source closest to the implementation |
| U1 Primary user | **Customers** | medium | Michaels_2.pdf, p. 4: "enabling Michaels to deliver more relevant content to its Makers" – End customers receive the messages<br>Michaels_1.pdf, p. 3: "personalized and frequent interactions with its" – The interactions are with shoppers | The main output, the message, is addressed to and received by end customers. The sources name no primary user. | Specialists and planners: the marketing team uses the platform for copy development and insights. Rejected because the sources describe no marketer working with the generated text before it goes out, and the title names the messages. | primary not stated |
| U2 Human role and level of automation | **not reported** | medium |  | Neither source says whether Michaels marketers review, choose or release the generated messages (Persado pp. 3-4, McKinsey pp. 2-3 checked). McKinsey's remarks on human review (pp. 4-5) are general advice or concern another company. | AI drafts or proposes, human decides: 'to help with copy development' (McKinsey p. 3) hints at support. AI acts without review: 'generated and deployed language experiments' (Persado p. 4). Both rejected because no human step is described or excluded. |  |
| U3 Maturity | **Live at scale** | medium | Michaels_2.pdf, p. 4: "went from personalizing 20% of their email campaigns to" – The share rose to 95% of email campaigns.<br>Michaels_1.pdf, p. 3: "Michaels has gone from personalizing 20 percent of its email" – McKinsey repeats the coverage in December 2023. | 95% of email campaigns are personalised, without a market, user or test limit (V, 2022-03-30). Michaels found the partner in 2019; the start of use is not dated. The share of SMS and Facebook campaigns is not stated. | Partial rollout: limited to three channels; rejected because the channels define the use case. Pilot: McKinsey lists Michaels first among examples of GenAI uses that 'mostly consist of off-the-shelf pilots' (p. 2); rejected because the wording is general and the vendor is closest to the implementation (P6). |  |
| U4 Value logic | **Hyper-personalization; Complementarity of people and AI** | medium | Michaels_2.pdf, p. 3: "messages that would engage Makers on an individual level" – Goal: messages tailored to the individual customer.<br>Michaels_2.pdf, p. 2: "personalize each individual’s experience" – Goal: personalisation for each customer.<br>Michaels_2.pdf, p. 3: "Persado worked with Michaels with two goals in mind" – The source counts two goals.<br>Michaels_2.pdf, p. 3: "insights that would allow Michaels to make creative, strategic" – Second goal: AI gives insights, people take creative and strategic decisions. | Hyper-personalization is the explicit and dominant goal (high confidence). Complementarity rests only on the second stated goal, where the AI supplies language insight and people keep the creative decisions (low confidence). | Hyper-personalization alone, if the insight goal is read as plain decision support. Automation rejected: 'efficiently' and 'takes the guesswork out' occur, but taking over staff tasks is not named as a goal; the task was called humanly impossible. |  |
| C1 Level of change | **Task level** | low | Michaels_1.pdf, p. 3: "platform to help with copy development" – AI has entered the step of writing copy.<br>Michaels_1.pdf, p. 2: "off-the-shelf pilots integrated into existing workflows" – General statement that Michaels is to illustrate: workflows stay.<br>Michaels_2.pdf, p. 3: "our analysis of it was very subjective" – Before: customer data was analysed subjectively. | The level is defined by steps inside an unchanged process. The sources show AI in two existing marketing steps, writing copy and learning which wording works. They describe no redesigned process, decision path or structure, and not what employees do differently. | Not reported: about equally defensible, because no source describes how employees' work changed; that gap is recorded in C2. Process level: decision logic moves from subjective analysis to experiments and prediction, but the sources do not say who decides now or that the campaign process was redesigned. |  |
| C2 Roles | **none reported** | high |  | Neither source describes changed tasks, moved staff or new roles at Michaels (Persado pp. 1-4, McKinsey pp. 2-3 checked). McKinsey's remark on freeing employees (p. 2) is general. | Tasks shift within roles: could be inferred from AI-written copy, rejected because no source reports it. |  |
| C4 Organizational enablers | **none reported** (first coding: Cross-functional or partner team; Data and system foundation) | medium |  | The sources leave out what Michaels itself set up: no joint team, no data integration project, no rules, training, AI unit or changed KPIs. The described steps (custom language model from company content, language experiments, prediction; Persado 2022, p. 4) are all carried out by the vendor and are its delivery (T2) and work on the AI itself. Who owns the use case is not stated; a VP of CRM, Loyalty, and Marketing Technology and a Director of Targeted Marketing speak for it. | The first coding had Cross-functional or partner team and Data and system foundation. Not kept: 'Persado worked with Michaels with two goals in mind' (p. 3) lists goals, not a team, and training a model is neither data integration nor data quality work. McKinsey's guardrails (pp. 4, 6) are general advice. |  |

## Case profile

| Field | Value | Evidence | Note |
| --- | --- | --- | --- |
| data_basis_origin | own; partner | Michaels_2.pdf, p. 4: "by using the company’s content to build a custom" – Own content<br>Michaels_2.pdf, p. 3: "proprietary language knowledge base" – Vendor's language data | Own company content and customer data; Persado's language knowledge base of over a million tagged words and phrases (V, 2022-03-30). |
| genai | yes | Michaels_2.pdf, p. 2: "they chose to bring in Generative AI" – GenAI use | Persado Motivation AI Platform: custom language model in the brand voice, language experiments and predictive models. No foundation model named. Phrases are mapped to human emotion, but no emotion recognition of customers is described. |
| segment | Arts and crafts retail | Michaels_2.pdf, p. 2: "arts and crafts retail chain in North America" – Segment | Omnichannel chain; described by the vendor as the largest in North America. |
| country | US | Michaels_2.pdf, p. 2: "more than 1,200 stores in the U.S. and Canada" – Markets | Also Canada; more than 1,200 stores in both countries (V, 2022-03-30). |
| trigger_type | customer experience gap; volume or capacity pressure | Michaels_2.pdf, p. 3: "speaking to the particular needs of specific audiences" – Content missed specific needs<br>Michaels_2.pdf, p. 2: "This task was humanly impossible to manage" – Scale beyond manual work | Broad content did not speak to specific customers; individual communication with millions of customers could not be managed by hand. |
| intended_outcome | customer engagement and experience; revenue and sales | Michaels_2.pdf, p. 3: "personalized language that would drive loyalty and incremental" – Loyalty and incremental revenue | Engagement and loyalty first, through more personal and more frequent contact; incremental revenue also named. |
| reported_impact | customer engagement and experience | Michaels_2.pdf, p. 4: "41% CTR lift on SMS" – SMS result<br>Michaels_1.pdf, p. 3: "campaigns by 41 percent and email campaigns" – Repeats the vendor figures | Click-through rate +25% for email with the move from 20% to 95% personalised campaigns; +41% for SMS, share of personalised SMS campaigns not stated (V, 2022-03-30; McKinsey, 2023-12, repeats the figures but links both to the email share). Baseline, period and test design not stated; no revenue, loyalty or Facebook result. |
| main_challenge | none reported |  | Sources name only difficulties before the AI (using rich data, personalising at scale), none of the implementation. McKinsey's risks are general. |
| scale_outlook | 95% of email campaigns personalised; three channels (email, SMS, Facebook); partner found in 2019, go-live not stated | Michaels_2.pdf, p. 3: "Michaels found that partner in 2019" – Start year of the partnership | State as of 2022-03-30 (V). No next steps, number of users or number of recipients named; 'millions of Makers' is the community size. |
| customer_role | not reported |  | Customers receive the messages; the sources do not say whether their role changes. |
| workforce_effect | not reported |  | No statement on jobs, hires or hours. |
| direction_of_work_change | not reported |  | No statement on how the remaining marketing work develops. |

## The case

- **Before:** Michaels already used email and Facebook ads to announce promotions, products, classes and projects. The content was broad and missed specific audiences, gave few insights for other marketing activities, and analysis of customer data was 'very subjective' (Persado 2022, p. 3). The company decided to rethink its digital strategy and put personalisation at the forefront of marketing (p. 2). Who wrote and approved messages is not described.
- **AI:** Michaels found the vendor Persado in 2019. Its platform is applied to email, SMS and Facebook campaigns; the start of use is not dated. Persado built a language model in the Michaels brand voice, ran language experiments and predicts and generates the wording that should work best (pp. 3-4). Customers receive the messages; the marketing side also gets insights on language.
- **After:** The share of personalised email campaigns rose from 20% to 95%, and subject lines became less transactional (p. 4). AI entered the steps of writing copy and analysing reactions (McKinsey 2023, p. 3). What this changed for employees, roles or decision rights is not reported. Open are who reviews the texts, what copywriters do now, and which rules apply.
- **Result:** Click-through rates rose by 25% for email and 41% for SMS according to the vendor (p. 4); McKinsey repeats these figures (p. 3). Effects on revenue, loyalty, cost or workload are not given.

## What the dimensions do not capture

- The learning about customer language (model, experiments, prediction) is carried out by the vendor; whether Michaels built up this know-how itself stays open.
- The basis for wording is described as moving from subjective analysis to experiments and prediction, a shift in how decisions are justified rather than in formal structures.
- The sources tell a marketing-results story: they are silent on the people who did the writing before.
- Persado speaks of messages for each individual, but also of audiences; McKinsey speaks of customer segments. How fine the personalisation really is stays unclear.

## Doubts and questions

- No independent evidence: McKinsey cites only the Persado article for Michaels. Independent sources = 0 for the case statements.
- U1: the rules do not settle whether messages written for customers but handled by marketers belong to customers or to specialists.
- The Persado page is dated 2022-03-30 but was printed in December 2026; whether its wording was edited later cannot be seen.

## Corrections after the check

| Field | What | Applied | Why |
| --- | --- | --- | --- |
| C4 | Changed to none reported; rationale says what the sources leave out | yes | Decided value (Q11, Q14) |
| C1 | Flag C1 boundary removed, McKinsey passage on existing workflows added | yes | P9 does not lead to task level |
| main_application | Language insights moved in from other applications | yes | Second goal of the same platform; carries U4 |
| U1, U3, U4, T2 evidence | Cut-off anchors replaced; tension with McKinsey on pilots noted | yes | Checked in the PDFs |
| sources, scale_outlook, intended_outcome, reported_impact | Notes on McKinsey, go-live, frequency and SMS lift corrected | yes | Checked in the PDFs |
| independent_sources | Field added: 0 | yes | McKinsey repeats V |
| story | 20% no longer dated before the AI, start of use open, strategy decision added | yes | Checked in the PDFs |
