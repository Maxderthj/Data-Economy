# Our taxonomy in plain words – an overview for the group

As of 2026-12-28 · Niels · Folder `00_Framework`, v1.1

## The short version

We have built one set of questions from the AI use cases of our longlist. We answer it for the 20 cases of our shortlist, five per area. Because every case answers the same questions, we can compare cases across all four areas. That shows how retailers change when they adopt AI, which is our research question.

In research terms, this set of questions is a taxonomy: each question is a dimension, each possible answer a characteristic. The group has chosen the final version with 9 questions (`1_Taxonomy/Taxonomy.md`); we code the 20 shortlist cases with it. The A3 figure "Framework at a glance" shows the whole framework on one page.

## The question behind it

Our course, Data Economy (Prof. Dr. Paul Drews, Leuphana), asks: *How do organizations in context X change due to the adoption of AI & data science?* Our context X is B2C retail. We collected 57 use cases (longlist) in the four areas of Oosthuizen et al. (2021) and analyze 20 of them (shortlist):

| Area (collected by) | Typical AI use | Longlist | Shortlist (coded by) |
| --- | --- | --- | --- |
| 1 Knowledge and insight management (Max) | assistants and analytics on company data | 9 | 5 (Max) |
| 2 Inventory management (Vrundavati) | forecasting, replenishment, allocation | 10 | 5 (Vrundavati) |
| 3 Operations optimization (Sushanth) | warehouse, store and delivery processes | 12 | 5 (Sushanth) |
| 4 Customer engagement (Gauri, Niels) | personalization, service, marketing | 26 | 5 (Gauri) |

The group decided the shortlist on 13 December (`3_Cases/Final_shortlist.md`); one place in Area 1 is still open.

The areas sort our cases, but they are not one of our questions. We collected the cases by area, so a question "which area?" would only repeat our case selection. In the comparison the areas become the rows of a table and the questions its columns: for each area we count how its cases answered.

We use only public documents, such as press releases, company blogs and annual reports. When they say nothing about a question, the answer is "not reported". The course suggests this process: identify cases → build a framework → select cases → analyze cases → compare cases. The taxonomy is our framework. The case selection picks the 20 cases we analyze with it, and the taxonomy makes the final comparison possible.

## What a taxonomy is

Think of a form with fixed questions and tick boxes; every case gets the same form.

- **Dimension** = a question, such as "How far does the AI act on its own?"
- **Characteristic** = a possible answer, such as "AI drafts or proposes, human decides".
- **Exclusive** = tick one box; **non-exclusive** = tick every box that applies. **Ordinal** = the answers run from less to more.
- **Not reported** = the sources say nothing, a gap in the data. **No direct work change** = the sources show that nobody's work changes, a finding. It counts only if they describe the whole process, no employee appears in it and the AI does something nobody did before – or if a source says explicitly that staff work does not change.

**Example: Ocado (Area 4, 04-Ocado).** These values are first readings: C1, C2 and C4 come from the screening of the shortlist (`3_Cases/Shortlist_screening_record.md`), the others from the longlist description. The coding confirms or replaces them.

| Question | Answer for Ocado |
| --- | --- |
| T1 What does the AI produce? | Recognize: it sorts incoming customer emails and detects their mood |
| U1 Who works with the output? | Front-line staff: the customer service agents |
| U2 How far does the AI act on its own? | AI acts without review: it sorts the emails, agents answer them |
| C1 How far does the change reach? | Task level: agents no longer sort emails by hand, the process stays |
| C2 How do roles change? | Tasks shift within roles: agents focus on solving problems |
| C4 What did the company set up for it? | Cross-functional or partner team |

T2, U3 and U4 complete the form. Twenty such forms make one table. In it we can ask, for example, whether cases where the AI acts on its own show other role changes than cases where it only proposes.

## What our framework contains

The framework has two parts. The **taxonomy** holds the questions we compare across all shortlist cases. The **case profile** holds further facts per case in three blocks: **AI details** (data and technique), the **starting point** (segment and country, trigger, intended outcome) and the **results** (reported impact, main challenge, strength of evidence, scale, what customers now do themselves, and how jobs and work change). The application area is the **grouping variable**: it sorts the cases.

The taxonomy has two sides: the AI and its use (T, U), which we expect to help explain the organizational change (C).

| Dimension | The question in plain words |
| --- | --- |
| T1 AI function | What does the AI produce, e.g. a forecast? |
| T2 Sourcing | Built in-house, bought, licensed or co-developed? |
| U1 Primary user | Who uses the output: customers, staff, suppliers? |
| U2 Automation level | Does the AI inform, propose or act on its own? |
| U3 Maturity | Pilot, partial rollout, live at scale or stopped? |
| U4 Value logic | What value should it create, e.g. automation? |
| C1 Level of change | How deep: tasks, a process, or the offering? |
| C2 Roles | Do tasks shift, people move, new roles appear? |
| C4 Enablers | What was set up: team, rules, training, data? |

Two questions are profile fields: workforce effect (fewer jobs, hires or hours, or is the staff kept?) and direction of work (does the remaining work get richer or narrower?). The sources say nothing about them in 17 and 11 of the 20 shortlist cases. They were C3 and C5; the other codes stay, so C4 follows C2.

**Dimension or profile field?** Both are filled in for every case. Dimensions have fixed answers with coding rules and count toward 7 ± 2; we classify and compare cases by them. Profile fields may hold free text or several values and serve as background, for example for expected versus achieved results. Only what shows how the AI is used and how the organization changes becomes a dimension.

Every part has a role in our analysis; the A3 figure gives each role a color.

| Role | It asks | Taxonomy | Case profile |
| --- | --- | --- | --- |
| Context | Where and why? | – | segment and country, trigger, intended outcome |
| Design · explanatory | Which AI, used how? | T1, T2, U1–U4 | data basis, technique and GenAI |
| Enabler · mediating | What was set up for it? | C4 | – |
| Effect · to be explained | How does the organization change? | C1, C2 | customer role, workforce effect, direction of work |
| Outcome | What came out of it? | – | reported impact, main challenge |
| Evidence | How sure are we? | – | evidence level, scale and outlook |

## How it came about

Our cases and 12 research papers each gave us dimensions; together they made a long version with 20 dimensions. The cut left two candidates with 11 and 8 dimensions; the group chose the one with 11. The steps and decisions are in `4_Method_and_course/Development_history.md`.

The 11 included sourcing (T2), maturity (U3) and value logic (U4), which the leaner variant would have put in the case profile. They may help explain *how* organizations change, for example whether in-house builds come with AI teams. With the shortlist, the group set a limit: a dimension that the sources leave "not reported" in more than 5 of the 20 cases moves to the profile. Workforce effect (C3, 17 of 20) and direction of work (C5, 11 of 20) did. Nine dimensions remain, the upper end of the 7 ± 2 that Nickerson et al. (2013) suggest.

## Why we work this way

- **A taxonomy** gives every case the same questions, so the cases can be compared. Nickerson et al. (2013) is the standard method for building one (Kundisch et al., 2022). The course asks for a framework that we apply to the cases as the basis of the cross-case comparison (TU01, slide 69).
- **Two directions:** bottom-up keeps the questions close to what our sources report; top-down adds what research already knows. Kundisch et al. (2022) recommend at least one round of each.
- **The cut:** 20 questions are too many to code consistently. Nickerson et al. (2013) suggest about 7 ± 2 dimensions, a rule of thumb that goes back to Miller (1956).

Every dimension had to pass five tests. What failed moved to the profile or a coding note; a few fields that no comparison needs were dropped.

| Test | Question | Example of what failed |
| --- | --- | --- |
| K1 Cross-category | Can we answer it for all four areas? | Type of service, which only fits customer service |
| K2 Grounding | Is it in two of our lists, or needed by the research question? | Offering and business model, now the top level of C1 |
| K3 Relevance | Is it change, or does it shape change? | Decision horizon: it describes the use, not the change |
| K4 Parsimony | Does it repeat another question? | Customer contact, which follows from U1 |
| K5 Discrimination | Does it separate cases we want to compare? | Customer role: "unchanged" for most cases |

## How we pick the 20 cases

The course asks for criteria to pick cases from the longlist (TU07, slides 7–8); 20 cases were named in class. We use two criteria.

- **S1 Explanatory power.** Sourcing (T2), maturity (U3) and value logic (U4) are in the taxonomy because they may explain why organizations change differently. That only works if our cases can show it. So the sources must report these three questions and the change itself. And the 20 cases must differ in them: each question needs at least three different answers, each with at least two cases.
- **S2 Even distribution.** Five cases per area.

Why S1? If all 20 cases gave the same answer, a question could not separate cases (test K5) and would drop out of the taxonomy. We do not aim for equal shares, though: 10 / 6 / 4 is fine. And we never pick a case because it fits what we expect, for example that in-house builds come with their own AI team; otherwise our selection would make our result.

One consequence: how often an answer appears among the 20 cases says nothing about how common it is in retail. We compare how the answers go together within the cases. All selection rules are in `3_Cases/Final_shortlist.md`.

On 13 December the group fixed the list and decided three more things: no pilot cases, so maturity now separates only partial rollout and live at scale; at most 5 of 20 "not reported" per dimension; and case IDs made of area number and company name, such as 04-Ocado. One place in Area 1 waits for the result of Max's check of Otto ogGPT.

## Where we are now and what comes next

The shortlist is decided, and draft values for 20 cases are in `2_Coding/Coding_results.csv` (28 December). Next, we check and finalize the coding and compare the cases.

1. Max has checked Otto ogGPT for the last place in Area 1, and a draft coding exists; the result is still to be entered in the shortlist. In Area 3, Sushanth proposes Zalando instead of Tesco. The group still decides on both (`Open_decisions.md`, A1 and A10).
2. Niels shares this folder with the final state of all project documents; everyone checks it for errors and gaps and notes them in `Error_reports.md`.
3. Each person settles the source conflicts of their cases and saves the source PDFs in the repository: one folder per area, one per case (see `README.md`).
4. Max, Vrundavati, Sushanth and Gauri check and finalize the coding of the five cases of their area; every answer needs a passage in the sources (`2_Coding/Coding_guide.md`).
5. Some cases may be coded twice by different people, to sharpen the rules (proposal in `Open_decisions.md`).
6. We check the ending conditions: every characteristic used (or marked as coming from the literature or from longlist cases only), nothing changed in the last round.

The group still settles: does a case without direct work change take "not applicable" or "not reported" in C2? Until then, the provisional rule in `2_Coding/Coding_guide.md` applies.

Next in the course: by our presentation on 12 January we finalize the cross-case comparison, answer the research question with it, reflect on our project work and prepare the slides (TU11, slide 7). We present 45 minutes; the session starts at 2:15 pm. Niels presents introduction, framework and results; the others are experts for the cases of their area. The final session on 26 January brings further information on the report, which is due on 31 March 2027. Details are in `4_Method_and_course/Course_information.md`.
