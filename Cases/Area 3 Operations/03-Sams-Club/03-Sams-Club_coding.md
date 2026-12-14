# Coding sheet: 03-Sams-Club · Sam's Club (Walmart Inc.) · AI exit technology – computer-vision receipt verification

| | |
| --- | --- |
| Case ID | 03-Sams-Club |
| Row in `Use_Case_List.xlsx` | R56 |
| Company | Sam's Club (Walmart Inc.) |
| Use-case title | AI exit technology – computer-vision receipt verification |
| Area | 3 |
| Coded by | Sushanth (draft by Claude, see section 7) |
| Date | 2026-12-15 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft (checked by Claude against the PDFs; Sushanth's own check pending) |

Page numbers = page of the PDF in this folder (browser prints).

## 1 Main application

Coded: **AI exit technology**: after payment at a register or via Scan & Go, computer vision in the exit area "captures images of carts and verifies payment for all items" (Chain Store Age, 2024, p. 2), so shoppers can leave without showing a receipt.

Not coded (notes, Chain Store Age p. 2): digital cake ordering; AI "Did You Forget" prompt; employee app "Own Your Inventory".

## 2 Sources

| No. | Citation key | PDF file name | In workbook | Source type | Independent | Date of the source | Read and checked personally |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Silverstein (2024) | 03-Sams-Club_Silverstein-2024.pdf | yes | TP (Retail Dive) | no: repeats Co (company announcement) | 2024-05-02 | *(Sushanth)* |
| 2 | Chain Store Age (n.d.-b) | 03-Sams-Club_Chain-Store-Age-2024.pdf | yes | TP (Chain Store Age, Dan Berthiaume; photo via Business Wire) | no: repeats Co | 2024-04-30 (the workbook says n.d.; update the key to Berthiaume, 2024) | *(Sushanth)* |

**Source conflicts and how they were settled** *(rule P6)*:

- None. Both give >120 stores, 23% faster exit, all stores by end of 2024.

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Recognize | Silverstein (2024), p. 2; "uses computer vision to identify the items in people's shopping carts and match them with their payments" | | No hardware control. |
| T2 Sourcing | In-house | Chain Store Age (2024), p. 2; "in-house-developed computer vision and digital technology"; Silverstein (2024), p. 2: "Sam's Club developed the equipment" | | **Changed from not reported.** |
| U1 Primary user | Customers | Silverstein (2024), p. 1; about half of customers "walk out without needing to show proof to an employee" | primary not stated | Second reading: front-line staff (an employee stands at the exit, photo caption p. 1). Customer contact: direct. |
| U2 Human role and level of automation | AI acts, human supervises or overrides | Silverstein (2024), p. 1; photo caption: "A Sam's Club employee stands in front of AI-based scanners"; about half still show proof | | Second reading: AI acts without review (cleared carts pass with no check). |
| U3 Maturity | Partial rollout | Silverstein (2024), p. 2; "about 120 of its almost 600 locations since unveiling it in January" | state as of 2024-05-02 | |
| U4 Value logic | Automation | Silverstein (2024), p. 2; systems "free workers who otherwise might be stationed at the door" | U4 inferred | Goal named: quicker exit, "a top complaint from shoppers" (p. 2). |
| C1 Level of change | Process level | Chain Store Age (2024), p. 1; "streamlining the process of exiting its stores"; Silverstein (2024), p. 2: workers moved from the door "to instead help people as they shop" | C1 boundary | Customer interface redesigned, and staff work around it changes (P9). Second reading: task level. |
| C2 Roles | Tasks shift within roles | Silverstein (2024), p. 2; free workers at the door "to instead help people as they shop" | | Same employees, different tasks. Second reading: redeployment (no retraining named, so not coded). |
| C4 Organizational enablers | none reported | – | | Data feedback ("continue refining the technology as it gathers data", Silverstein p. 2) is work on the AI itself → profile. |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Images of carts at the exit + payment data (register or Scan & Go); personal data: not reported; origin: own | Chain Store Age (2024), p. 2 | |
| AI details | Technique and GenAI | Computer vision, "constantly learning and improving across thousands of exit transactions"; GenAI: no; built in-house | Chain Store Age (2024), p. 2 | |
| Starting point | Segment and country | General merchandise (warehouse club); US | Chain Store Age (2024), p. 2 | |
| Starting point | Trigger | Waiting in line to show a receipt is "a top complaint from shoppers". Type: customer experience gap | Silverstein (2024), p. 2 | |
| Starting point | Intended outcome | Customer engagement and experience | Silverstein (2024), p. 1 | |
| Results | Reported impact | Customer engagement and experience: shoppers leave 23% faster (C, 2024); >half of shoppers have a "friction-free exit" (C, 2024) | Silverstein (2024), p. 2; Chain Store Age (2024), p. 2 | |
| Results | Main challenge | None reported | – | |
| Results | Evidence level | Types: TP, TP. Independent sources: 0 (both repeat Co). Change evidence: TP repeating Co. Coding status: draft. Company figures only | Section 2 | |
| Results | Scale and outlook | >120 of ~600 clubs (>20%), since January 2024. Outlook: all clubs by end of 2024 | Chain Store Age (2024), p. 2 | |
| Results | Customer role | Not reported | – | The exit changes, but the customer takes over no task from staff (scanning via Scan & Go dates from 2016). See question. |
| Results | Workforce effect | Not reported | – | Nothing on headcount. |
| Results | Direction of work change | Toward judgment, empathy and advice | Silverstein (2024), p. 2; "to instead help people as they shop" | Confirmed by the full text (company statement). |

## 5 Comparison with the screening values

*Sushanth: compare with the 03-Sams-Club row in `3_Cases/Shortlist_screening_record.md`. Expect a difference in T2.*

## 6 Questions for the group

- Customer role: which value fits when the customer's exit changes but they take over no task?
- C1: process level (customer interface) or task level for removing the receipt check?
- C4 none reported and two sources repeating one press release. Is the case strong enough, or should it stay as the Area 3 example where staff move toward customer help?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude Opus 5.5 (Claude Code) |
| What the AI did | 2026-12-14: first draft from web summaries. 2026-12-15: all values checked against the two PDFs, pages and quotes added; T2 changed to in-house |
| Own check | *Sushanth: date and what was checked* |

## 8 The case in five sentences

Sam's Club built its own computer-vision system that checks carts at the exit against payments. In about 120 of 600 clubs, half of shoppers now leave without showing a receipt. The exit process changed, and the company says the door staff now help people as they shop. Sam's Club reports a 23% faster exit and planned all clubs by end of 2024. Both sources repeat the company's announcement.

## 9 Summary row for `Coding_results.csv`

```
03-Sams-Club,3,Sushanth,Sam's Club (Walmart Inc.),AI exit technology – computer-vision receipt verification,R56,Recognize,In-house,Customers,"AI acts, human supervises or overrides",Partial rollout,Automation,Process level,Tasks shift within roles,none reported,own,no,General merchandise,US,customer experience gap,customer engagement and experience,customer engagement and experience,none reported,0,"120 stores; 2024",not reported,not reported,"toward judgment, empathy and advice","U1: primary not stated; U3: state as of 2024-05-02; U4: U4 inferred; C1: C1 boundary",draft,
```
