# Coding sheet: 03-Sams-Club · Sam's Club (Walmart Inc.) · AI exit technology – computer-vision receipt verification

| | |
| --- | --- |
| Case ID | 03-Sams-Club |
| Row in `Use_Case_List.xlsx` | R56 |
| Company | Sam's Club (Walmart Inc.) |
| Use-case title | AI exit technology – computer-vision receipt verification |
| Area | 3 |
| Coded by | Sushanth (first draft by Claude, see section 7) |
| Date | 2026-12-14 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft (not yet checked against PDFs) |

> **Draft note.** Claude read the articles through a reader tool that returns summaries only. Evidence is paraphrase without location. Save the PDFs, check every value, add paragraph and a verbatim anchor of at most 10 words.

## 1 Main application

Coded: **AI exit technology**: cameras at the store exit check carts with computer vision and confirm that payment covers every item, so customers leave without a receipt check (Silverstein, 2024; Chain Store Age, n.d.-b).

Not coded (notes, Chain Store Age): digital cake ordering, AI "Did You Forget" prompt in the app, employee app "Own Your Inventory".

## 2 Sources

| No. | Citation key | PDF file name | In workbook | Source type | Independent | Date of the source | Read and checked personally |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Silverstein (2024) | *to add: 03-Sams-Club_Silverstein-2024.pdf* | yes | TP (Retail Dive) | figures repeat Co | 2024-05-02 | *(Sushanth)* |
| 2 | Chain Store Age (n.d.-b) | *to add: 03-Sams-Club_Berthiaume-2024.pdf* | yes | TP (Chain Store Age; author Dan Berthiaume) | figures repeat Co | 2024-04-29 (page date; workbook has n.d.) | *(Sushanth)* |

**Source conflicts and how they were settled** *(rule P6)*:

- None found. Both say >120 stores, 23% faster exit, all stores by end 2024. Note: Chain Store Age now has a date (29 Apr 2024); update the citation key in the workbook.

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Recognize | Silverstein (2024): computer vision matches cart items to payments | | No hardware control. |
| T2 Sourcing | not reported | – | | Neither page read names who built it. Check the PDFs. |
| U1 Primary user | Customers | Chain Store Age (2024): over half of shoppers get a friction-free exit | primary not stated | Second reading: front-line staff (exit associates act on carts that are not cleared). Customer contact: direct. |
| U2 Human role and level of automation | AI acts, human supervises or overrides | Silverstein (2024): about half of customers leave without showing a receipt to an employee | | Cleared carts pass without review; staff stay at the exit for the rest. Second reading: AI acts without review. |
| U3 Maturity | Partial rollout | Silverstein (2024): about 120 of nearly 600 clubs; all clubs planned by end of 2024 | state as of 2024-05-02 | |
| U4 Value logic | Automation | Silverstein (2024): replaces the manual receipt check at the door | U4 inferred | Business target: faster exit (customer experience). |
| C1 Level of change | Process level | Silverstein (2024): exit process without receipt check; workers who checked carts freed | C1 boundary | Customer interface redesigned (P9). Second reading: task level. |
| C2 Roles | Tasks shift within roles | Silverstein (2024): frees workers who once checked carts at the door | | Check whether the source says what they do instead ("help shoppers", per shortlist). |
| C4 Organizational enablers | none reported | – | | |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Camera images of carts at the exit + payment data (Scan & Go / checkout); personal data: not reported; origin: own | Chain Store Age (2024) | |
| AI details | Technique and GenAI | Computer vision; GenAI: no; vendor not reported | Silverstein (2024) | |
| Starting point | Segment and country | General merchandise (warehouse club); US | Workbook R56 | |
| Starting point | Trigger | Slow exit due to receipt checks. Type: customer experience gap | Silverstein (2024) | |
| Starting point | Intended outcome | Customer engagement and experience; cost and efficiency | Silverstein (2024) | |
| Results | Reported impact | Customer engagement and experience: shoppers exit 23% faster (C via TP, 2024); >50% of shoppers in equipped clubs exit without a check | Silverstein (2024); Chain Store Age (2024) | |
| Results | Main challenge | None reported | – | |
| Results | Evidence level | Types: TP, TP. Independent sources: 0 for the figures (both repeat Co). Change evidence: TP repeating Co. Coding status: draft. Company figures only | Section 2 | |
| Results | Scale and outlook | ~120 of ~600 clubs (>20%), 2024; all clubs planned by end of 2024 | Both | |
| Results | Customer role | Not reported | – | The customer part changes (no receipt shown) but the customer takes over no task; see question. |
| Results | Workforce effect | Not reported | – | Sources say staff are freed, nothing on headcount (shortlist). |
| Results | Direction of work change | Toward judgment, empathy and advice | Silverstein (2024): freed exit workers | Only if the PDF says they now help shoppers; otherwise not reported. |

## 5 Comparison with the screening values

*To fill after checking (`3_Cases/Shortlist_screening_record.md`).*

## 6 Questions for the group

- Customer role: which value fits when the customer's experience changes but they take over no task?
- C1: process level (customer interface) or task level for removing the receipt check?
- Thin case for organizational change (C4 none reported, workforce not reported). Keep it as the Area 3 example of customer-facing operations, or swap?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude Opus 5.5 (Claude Code) |
| What the AI did | First draft of all values from reader-tool summaries of the two articles (no full text, no PDFs); 2026-12-14 |
| Own check | *Sushanth: date and what was checked* |

## 8 The case in five sentences

Sam's Club uses cameras and computer vision at the exit to check that every item in a cart was paid for. In about 120 of 600 clubs, half of shoppers now leave without a receipt check. The exit process changed and the staff who checked carts were freed for other work. Sam's Club reports a 23% faster exit and planned to roll out to all clubs in 2024. Evidence is two trade-press articles repeating company figures.

## 9 Summary row for `Coding_results.csv`

```
03-Sams-Club,3,Sushanth,Sam's Club (Walmart Inc.),AI exit technology – computer-vision receipt verification,R56,Recognize,not reported,Customers,"AI acts, human supervises or overrides",Partial rollout,Automation,Process level,Tasks shift within roles,none reported,own,no,General merchandise,US,customer experience gap,customer engagement and experience; cost and efficiency,customer engagement and experience,none reported,0,"120 stores; 2024",not reported,not reported,"toward judgment, empathy and advice","U1: primary not stated; U3: state as of 2024-05-02; U4: U4 inferred; C1: C1 boundary",draft,
```
