# Coding sheet: 03-Zalando · Zalando · AI-powered picking and induction robots (Nomagic) in fulfilment centres

| | |
| --- | --- |
| Case ID | 03-Zalando (proposed replacement for 03-Tesco, team to confirm) |
| Row in `Use_Case_List.xlsx` | R49 |
| Company | Zalando |
| Use-case title | AI-powered picking and induction robots (Nomagic) in fulfilment centres |
| Area | 3 |
| Coded by | Sushanth (first draft by Claude, see section 7) |
| Date | 2026-12-15 |
| Folder version used | 00_Framework v1.0 |
| Coding status | draft (checked by Claude against the PDFs; Sushanth's own check pending) |

Page numbers = page of the PDF in this folder (browser prints). Zalando SE (2026) and FashionUnited (2026) carry the same press release (FashionUnited: automated translation of the German original, p. 7); quotes are cited from Zalando SE (2026).

> **Why this case.** Area 3 had exactly five eligible cases in the screening, so no fully eligible replacement exists for 03-Tesco. Zalando (R49) failed S1 (b) in the screening because only C1 was documented. The March 2026 company release adds a role statement (robots take over simple processes so staff can do other work), which may give C2. It is the strongest fill: three sources that can be opened (company, two trade press), a recent state (2026), and partial rollout with a vendor product. That contrasts with JD.com's co-developed in-house robots. The other non-eligible cases are weaker: Walmart R8 has no builder named and one source; ASOS R53 is vendor-only; Kroger R55 is scaled back with no staff change; Picnic R50 and Amazon R54 report no change. Same logic as the Area 1 fill (01-Otto).

## 1 Main application

Coded: **Nomagic robots ("Richard")** that pick single items, scan them and induct them into automated pocket sorters, using computer vision to recognise materials and shapes and adapt the grip; incl. the "Shoebox Picker" variant (Zalando SE, 2026; FashionUnited, 2026).

## 2 Sources

| No. | Citation key | PDF file name | In workbook | Source type | Independent | Date of the source | Read and checked personally |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Zalando SE (2026) | 03-Zalando_Zalando-SE-2026.pdf | yes | Co (press release) | no | 2026-03-19 | *(Sushanth)* |
| 2 | FashionUnited (2026) | 03-Zalando_FashionUnited-2026.pdf | yes | TP, labelled "PRESS RELEASE" by Press Club, machine-translated ("repeats Co") | no | 2026-03-20 | *(Sushanth)* |
| 3 | Rogerson (2025) | 03-Zalando_Rogerson-2025.pdf | yes | TP (IoT M2M Council), based on the 2025 press release ("repeats Co") | no | 2025-11-03 | *(Sushanth)* |

**Source conflicts and how they were settled** *(rule P6)*:

- Pilot throughput: Rogerson (2025), p. 2, "an average of 10 000 picks per day"; Zalando SE (2026), p. 4, "a staggering 100,000 picks per day". Both are company figures; the later company source is followed for the record, but the difference is noted. `conflict: 10,000 / 100,000 picks per day, chosen: report both`
- Deployed units: Rogerson (2025), p. 2, "nine robots will be live in 2025"; Zalando SE (2026), p. 2, "the first ten units". Latest state counts (P8).

## 3 Taxonomy

| Dimension | Value | Evidence | Flags | Note |
| --- | --- | --- | --- | --- |
| T1 AI function | Act physically | Zalando SE (2026), p. 2; "item-level picking, scanning, and seamless induction"; robots "adjust their grip in real-time" | | Vision + robot control. |
| T2 Sourcing | Vendor product | Rogerson (2025), p. 1; Zalando "has selected Polish firm Nomagic to provide AI-powered robotics"; p. 2: "minority investment in Nomagic" | | Investment ≠ acquisition. Second reading: co-development (Rogerson p. 2: Nomagic develops "tailored options" with customers; Zalando SE p. 3: joint work on the new Shoebox Picker). |
| U1 Primary user | No direct user | Zalando SE (2026), p. 2; induction "into automated pocket sorters" | | Like 03-JD.com: output goes into machines. Customer contact: none. |
| U2 Human role and level of automation | AI acts without review | Zalando SE (2026), p. 3; vision "automatically adjusting its grip type and picking technique" | primary not stated | Sources name no human supervision of individual picks. |
| U3 Maturity | Partial rollout | Zalando SE (2026), p. 2; "the first ten units" of "up to 50"; p. 4: in use in Lahr, Moenchengladbach, Verona | state as of 2026-03-19 | |
| U4 Value logic | Automation; Complementarity of people and AI | Automation: Zalando SE (2026), p. 2; "delegating simple processes to AI-powered robots". Complementarity: p. 2; "automation that works with our people, not alongside them" | | |
| C1 Level of change | Task level | Zalando SE (2026), p. 2; robots take over picking and induction into existing "automated pocket sorters" | | |
| C2 Roles | Tasks shift within roles | Zalando SE (2026), p. 2; "delegating simple processes" to robots "while supporting employees' growth"; Rogerson (2025), p. 1: "supporting employees with daily tasks" | | Thin: the sources say simple steps move to robots but not what staff do instead. Second reading: none reported (question 2). |
| C4 Organizational enablers | Cross-functional or partner team | Zalando SE (2026), p. 3; Nomagic CEO: "a great team we collaborate with, both on a project management level and in the warehouses" | | Confirmed: joint team with the vendor. Owner: Logistics Network (VP Marcus Daute, p. 2). |

## 4 Case profile

| Block | Field | Value | Evidence | Flags |
| --- | --- | --- | --- | --- |
| AI details | Data basis | Camera images of items; personal data: no; origin: vendor (Nomagic models keep learning from changing inventory) | Rogerson (2025); FashionUnited (2026) | |
| AI details | Technique and GenAI | Computer vision + machine learning for robotic grasping; GenAI: no; vendor Nomagic (PL) | Rogerson (2025) | |
| Starting point | Segment and country | Fashion & apparel / e-commerce; DE (European network) | Workbook R49 | |
| Starting point | Trigger | Scale of operations and high-turnover assortment; shoeboxes hard to automate. Type: volume or capacity pressure; technology limitation | Zalando SE (2026) | |
| Starting point | Intended outcome | Cost and efficiency; employee productivity | Zalando SE (2026) | |
| Results | Reported impact | Cost and efficiency: pilot about 10,000 picks/day (C, 2025) or 100,000 picks/day (C, 2026); "clear, measurable value in our operations" (C) | Rogerson (2025), p. 2; Zalando SE (2026), p. 4 | conflict (section 2) |
| Results | Main challenge | Accuracy and reliability (handling varied items, loose shoebox lids) | FashionUnited (2026) | |
| Results | Evidence level | Types: Co, TP (press release, repeats Co), TP (repeats Co; quotes Zalando VP). Independent sources: 0. Change evidence: Co. Coding status: draft | Section 2 | |
| Results | Scale and outlook | 10 robots at 3 sites (2026); start 2025 after pilot. Outlook: up to 50 robots; Rotterdam, Stockholm, Paris, Giessen | FashionUnited (2026) | |
| Results | Customer role | Unchanged or no customer part | – | |
| Results | Workforce effect | Not reported | – | |
| Results | Direction of work change | Not reported | – | "Grow in their roles" names no direction. |

## 5 Comparison with the screening values

Screening (R49): T2 vendor, U3 partial, U4 automation, C1 task, C2 NR, C4 NR, failed S1 (b). Coded: C4 partner team (Nomagic CEO on joint project and warehouse team, 2026 release, p. 3); C2 tasks shift (thin); U4 adds complementarity. With C4 documented, the case now meets S1 (b).

## 6 Questions for the group

- Accept Zalando as the Area 3 fill for Tesco (not fully eligible in the screening, like 01-Otto in Area 1)?
- Do a press-release statement on staff ("grow in their roles") and a vendor investment count as C2 and C4?

## 7 Use of AI

| | |
| --- | --- |
| Tool and model | Claude Opus 5.5 (Claude Code) |
| What the AI did | 2026-12-15: chose the replacement from the screening record, drafted all values, then checked them against the three PDFs (pages and quotes added; C4 confirmed, C2 kept as thin) |
| Own check | *Sushanth: date and what was checked* |

## 8 The case in five sentences

Zalando bought AI-powered picking robots from the Polish start-up Nomagic and took a minority stake in it. The robots pick single items, scan them and feed them into pocket sorters, recognising materials and shapes with computer vision. After a pilot, ten robots run at three sites, with up to 50 planned across Europe. Zalando says the robots take over simple steps so staff can do other work. All evidence comes from company releases, and their throughput figures differ by a factor of ten.

## 9 Summary row for `Coding_results.csv`

```
03-Zalando,3,Sushanth,Zalando,AI-powered picking and induction robots (Nomagic) in fulfilment centres,R49,Act physically,Vendor product,No direct user,AI acts without review,Partial rollout,Automation; Complementarity of people and AI,Task level,Tasks shift within roles,Cross-functional or partner team,third-party,no,Fashion & apparel,DE,volume or capacity pressure; technology limitation,cost and efficiency; employee productivity,cost and efficiency,accuracy and reliability,0,"10 robots, 3 sites; 2025",unchanged or no customer part,not reported,not reported,"U2: primary not stated; U3: state as of 2026-03-19; impact: conflict: 10,000 / 100,000 picks per day",draft,
```
