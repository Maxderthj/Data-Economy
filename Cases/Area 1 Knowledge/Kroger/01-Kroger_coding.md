# Coding sheet: 01-Kroger · Kroger · 84.51° – customer data science and retail media

| | |
| --- | --- |
| Case ID | 01-Kroger |
| Row in `Use_Case_List.xlsx` | R2 |
| Company | The Kroger Co. (subsidiary 84.51°) |
| Use-case title | 84.51° – customer data science and retail media |
| Area | 1 |
| Coded by | Max (first draft by Claude, see section 7) |
| Date | 2026-12-14 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft |

## 1 Main application

Coded, following provisional rule P5: **84.51° customer data science and retail media** – Kroger's data science subsidiary turns first-party loyalty-card data into customer insights, loyalty marketing and retail media (Kroger Precision Marketing, KPM), sold mainly to consumer packaged goods (CPG) brands. The coded services are the ones the sources describe: retail media with the Kroger Private Marketplace (Adams, 2021b) and the 84.51° Collaborative Cloud for CPG marketers (Adams, 2021a).

Not coded (notes only): 84.51°'s internal data science work for Kroger's pricing and promotions and its move to Databricks (Databricks, n.d.), used here only for enablers and the profile. The case is a unit with several services rather than one application (`Open_decisions.md`, A5); see question 1.

## 2 Sources

| No. | Citation key | PDF file name | In workbook (yes/no) | Source type | Independent (yes/no) | Date of the source | Read and checked personally (date) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Adams (2021a) | 01_Kroger unveils collaborative cloud plat...retail_s new mandates _ Marketing Dive.pdf | yes, as "Marketing Dive (n.d.)"; the PDF gives author and date | TP | yes; figures and quotes from a Kroger news release, a Kroger spokesperson and a Conagra statement (repeats Co) | 2021-11-08 | *(Max)* |
| 2 | Adams (2021b) | 02_Kroger_s new private programmatic marke...-optimized audiences_ Marketing Dive.pdf | no | TP | yes; interview with KPM's senior vice president at Advertising Week; figures are company figures | 2021-10-21 | *(Max)* |
| 3 | 84.51° (n.d.-a) | 03_About Us - 84.51°.pdf | yes, as "84.51° (n.d.)" ("Who we are"; the page now sits under /about-us) | Co | no | n.d. (retrieved 2026-12-14) | *(Max)* |
| 4 | 84.51° (n.d.-b) | 04_Our Solutions - 84.51°.pdf | no | Co | no | n.d. (retrieved 2026-12-14) | *(Max)* |
| 5 | Databricks (n.d.) | 05_84.51° improves collaboration and custo...with Databricks Notebooks _ Databricks.pdf | no | V | no | n.d. (retrieved 2026-12-14) | *(Max)* |

All five PDFs were made searchable with OCR (2026-12-14); page numbers are unchanged. In sources 3 and 4, several passages are text over images and were read from the page image; their OCR text is incomplete.

**Source conflicts and how they were settled** *(Coding guide, rule P6)*:

- Households: "60 million" (Adams, 2021a, 2021b) and "over 62 million" (84.51°, n.d.-a, p. 2; Databricks, n.d., p. 2). Different dates; the latest figure goes to scale and outlook.

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Analyze and explain | Adams (2021a), 01_….pdf, pp. 1–2; Kroger's "data and analytics unit 84.51°" offers a collaborative cloud with "a more granular view of customer behavior so companies can make informed decisions" | primary not stated | 84.51° calls itself a "retail data science, insights and media company" (Databricks, n.d., p. 2). Second reading: recommend and optimize ("pre-optimized audiences", Adams, 2021b, p. 2; promotion recommendations, Databricks, n.d., pp. 3, 6). P4: the answer named first in the independent source. |
| T2 Sourcing | Acquired | Adams (2021a), 01_….pdf, p. 3; 84.51° is "a unit formed as part of its acquisition of Dunnhumby's assets in 2015"; same in Adams (2021b), p. 2 | | The Collaborative Cloud was "built with tech partners Microsoft Azure, Databricks and Snowflake" (Adams, 2021a, p. 1); these are platforms (profile). |
| U1 Primary user | Suppliers and partners | Adams (2021a), 01_….pdf, p. 1; "a collaborative cloud for marketers"; clients such as Conagra; Adams (2021b), p. 4; "More than 1,300 brands engaged with KPM's portfolio last year" | primary not stated | CPG brands, their agencies and data scientists use the output. Second reading: specialists and planners at Kroger, who receive insights on what to advertise or display (Databricks, n.d., p. 3). 84.51° names The Kroger Co. first among those it helps (84.51°, n.d.-a, p. 1). Customer contact: none. |
| U2 Human role and level of automation | AI informs | Adams (2021a), 01_….pdf, p. 2; the cloud helps clients "make informed decisions around everything from marketing spending to production levels" | primary not stated | Clients' own data scientists run analyses with 84.51°'s support (p. 3). Second reading: AI drafts or proposes, human decides ("pre-optimized audiences" for campaigns, Adams, 2021b, p. 2). For a unit with several services, U2 is hard to fix on one value; see question 1. |
| U3 Maturity | Live at scale | 84.51° (n.d.-a), 03_….pdf, p. 2; "first-party retail data from over 62 million US households"; KPM has "operated its own offering in the space since 2017" (Adams, 2021b, p. 1) | state as of n.d. (84.51° website, retrieved 2026-12-14) | In regular use since 2015 (unit) and 2017 (retail media). The Private Marketplace started with programmatic display in 2021, other channels to follow (Adams, 2021b, p. 3). |
| U4 Value logic *(non-exclusive)* | Hyper-personalization; Selling data | Selling data: Adams (2021a), 01_….pdf, p. 2; "one of Kroger's growing number of bets on retail media"; Kroger "tries to build a robust retail media business". Hyper-personalization: Databricks (n.d.), 05_….pdf, p. 2; 84.51° "creates more personalized and valuable experiences for shoppers"; 84.51° (n.d.-b), p. 4: loyalty marketing with "personalized offers and messages" | | Selling data = data-based services sold to third parties (retail media, Collaborative Cloud). |
| C1 Level of change | Offering and business model | Adams (2021a), 01_….pdf, p. 3; Kroger Precision Marketing at 84.51°, "which is focused on retail media, debuted two years later" (2017); Adams (2021b), p. 2; clients get "self-service access" for the first time, "KPM previously offered only managed services" | same passage as U4 | A new revenue stream sold to third parties (rule P9). |
| C2 Roles *(non-exclusive)* | none reported | – | | Not coded: (a) 84.51°'s data scientists spend less time on legacy systems (Databricks, n.d., p. 4) – work of the team that runs the AI (Coding guide, section 5); (b) the shift from managed services to self-service for clients (Adams, 2021b, p. 2) is described for clients, not as a change of KPM staff roles; (c) the "organizational change" Pratt mentions concerns CPG companies (Adams, 2021b, p. 4). See question 3. |
| C4 Organizational enablers *(non-exclusive)* | Dedicated AI unit; Cross-functional or partner team; Data and system foundation | Unit: Adams (2021a), 01_….pdf, pp. 1, 3; "Kroger's data and analytics unit 84.51°", formed in 2015. Team: Databricks (n.d.), 05_….pdf, p. 4; "84.51° gathered a cross-functional team to rethink everything"; tech partners Azure, Databricks, Snowflake (Adams, 2021a, p. 1). Data: Adams (2021a), p. 2; 2 billion annual transactions, "unaggregated and encrypted with an anonymized, persistent household ID", updated weekly; Databricks (n.d.), pp. 3–6; move from legacy systems to Databricks, shared templates | same passage as T2 (unit) | The unit advises Kroger and sells services to clients; it is the case itself. Privacy measures (anonymized household ID, "deal ID") are standard safeguards and go to the profile. The cross-functional team and the platform move rest on the vendor source. |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Main: first-party loyalty-card data (Kroger Plus) from over 62 million US households; ~2 billion transactions a year, in-store, delivery and online; second: clickstream events and product metadata. Personal data: yes (household level, pseudonymised with an anonymized persistent household ID). Ownership and origin: own. Integration: cloud environments on Azure, Databricks and Snowflake; clients' own DSPs | 84.51° (n.d.-a), p. 2; Adams (2021a), pp. 1–2; Adams (2021b), p. 2; Databricks (n.d.), p. 3 | |
| AI details | Technique and GenAI | Customer analytics and data science; "Predictive & Prescriptive Machine Learning Algorithms" (vendor graphic, p. 3; the label is split in the OCR text, search for "Prescriptive"); data clean rooms; programmatic targeting. GenAI: not reported. Named model: not reported. Partners: Microsoft Azure, Databricks, Snowflake | Databricks (n.d.), p. 3; Adams (2021a), pp. 1, 3 | |
| Starting point | Segment and country | Grocery; US | Workbook R2; Adams (2021a), p. 2 | |
| Starting point | Trigger | Kroger leans on its first-party data to build a retail media business; CPGs lack point-of-sale data; Google's planned end of third-party cookies. For the internal data science: fragmented legacy systems. Type: strategic pressure; technology limitation | Adams (2021a), p. 2; Adams (2021b), p. 3; Databricks (n.d.), p. 3 | |
| Starting point | Intended outcome | Revenue and sales (retail media business; brand growth); customer engagement and experience (personalised experiences) | Adams (2021a), p. 2; 84.51° (n.d.-b), pp. 3–4 | |
| Results | Reported impact | Revenue and sales: 85 % of retail media clients of 2019 returned in 2020; over 1,300 brands engaged with KPM in 2020 (C, via TP, 2021). Conagra attracts and retains new customers in "disproportionately high numbers" (C, 2021). Employee productivity (internal data science): large jobs from six to eight hours to one hour; scenarios "5x faster" (V, n.d.) | Adams (2021b), p. 4; Adams (2021a), p. 1; Databricks (n.d.), pp. 5–6 | |
| Results | Main challenge | Privacy, regulation and trust (balancing privacy with accuracy; end of third-party cookies); data quality and integration (legacy systems) | Adams (2021a), p. 2; Adams (2021b), p. 3; Databricks (n.d.), p. 3 | |
| Results | Evidence level | Source types TP, TP, Co, Co, V. Independent sources: 2 (Adams, 2021a, 2021b), whose figures and quotes come from Kroger, KPM and a client. Source type of the change evidence: TP (repeats Co). Coding status: draft. The change evidence (C1) dates from 2021 | Section 2 | |
| Results | Scale and outlook | Over 62 million US households (C, website retrieved 2026); unit since 2015, retail media since 2017; Collaborative Cloud unveiled Nov 2021 (Conagra had used it for about 18 months); Private Marketplace Oct 2021, programmatic display first, video and CTV to follow; internal: thousands of workflows a day (V) | 84.51° (n.d.-a), p. 2; Adams (2021a), pp. 1, 3; Adams (2021b), pp. 1, 3; Databricks (n.d.), p. 7 | |
| Results | Customer role | Not reported (shoppers receive personalised offers and ads; whether their role changes is not described) | 84.51° (n.d.-b), p. 4 | |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Not reported (the shift of 84.51°'s data scientists toward "more time on data science" concerns the team that runs the AI; Databricks, n.d., p. 4) | – | |

## 5 Comparison with the screening values

| Dimension | Screening value | Coded value | Why different |
| --- | --- | --- | --- |
| T2 | Acquired | Acquired | – |
| U3 | Live | Live at scale | – |
| U4 | Data | Hyper-personalization; Selling data | Added: the company and vendor sources name personalised experiences and loyalty marketing as goals (sources 4 and 5 were not in the longlist). |
| C1 | Offering | Offering and business model | – |
| C2 | NR | none reported | – |
| C4 | ✓ unit | Dedicated AI unit; Cross-functional or partner team; Data and system foundation | Added from Adams (2021a) and Databricks (n.d.), which were not read in the screening. |
| former C3 (workforce effect) | NR | Not reported | – |
| former C5 (direction of work) | NR | Not reported | – |

## 6 Questions for the group

1. **Main application (A5).** 84.51° is a unit with several services. Coded as a whole under P5, which makes T1, U1 and U2 hard to fix (all three flagged "primary not stated"). Proposal: narrow the case to **retail media and data services for CPG brands** (KPM, Private Marketplace, Collaborative Cloud). All C1 and U4 evidence rests on these, and U1 would then clearly be suppliers and partners.
2. **One passage, both sides (P7).** That 84.51° was formed from acquired assets supports T2 (acquired) and C4 (dedicated AI unit); retail media supports both U4 (selling data) and C1 (offering). The relations "make or buy" (T2 → C4) and "goal and change" (U4 → C1) should leave Kroger out or report it separately.
3. **C2:** the move from managed services to self-service (Adams, 2021b, p. 2) changes what KPM does for clients. Is that a role change at Kroger, or only a change of the offering? Coded none reported.
4. **Dates:** the change evidence is from 2021; the 84.51° pages are undated. Enough for a case analysed in 2026?
5. **Longlist correction (B8):** "Marketing Dive (n.d.)" is Adams (2021-11-08); the "Who we are" page now sits under /about-us.

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude (Claude Code); model: *(Max)* |
| What the AI did | First draft of all values, evidence and notes from the five PDFs in the case folder (OCR text layer; image-only passages read from the page images). Claude had read the screening values before drafting, so step 5 of the coding guide (code first, compare later) was not blind for this draft. |
| Own check | *(Max: which values and passages you checked against the PDFs, and when)* |

## 8 The case in five sentences

In 2015 Kroger formed the data science unit 84.51° from the acquired assets of dunnhumby and added the retail media arm Kroger Precision Marketing in 2017. 84.51° uses loyalty-card data from over 62 million US households for customer insights, personalised loyalty marketing and advertising that CPG brands buy. In 2021 Kroger opened these services further: a private programmatic marketplace with self-service access and a collaborative cloud in which brands analyse Kroger's transaction data with their own data scientists. Kroger reports that 85 % of its retail media clients returned from 2019 to 2020 and that over 1,300 brands engaged in 2020 (company figures). The case shows a business-model change, but one passage carries cause and effect, and the evidence for change dates from 2021.

## 9 Summary row for `Coding_results.csv`

```
01-Kroger,1,Max,Kroger,84.51° – customer data science and retail media,R2,Analyze and explain,Acquired,Suppliers and partners,AI informs,Live at scale,Hyper-personalization; Selling data,Offering and business model,none reported,Dedicated AI unit; Cross-functional or partner team; Data and system foundation,own,not reported,Grocery,US,strategic pressure; technology limitation,revenue and sales; customer engagement and experience,revenue and sales; employee productivity,"privacy, regulation and trust; data quality and integration",2,"62 million households; 2015",not reported,not reported,not reported,"main application: 84.51° customer data science and retail media (P5); T1: primary not stated; U1: primary not stated; U2: primary not stated; U3: state as of n.d.; C1: same passage as U4; C4: same passage as T2",draft,
```
