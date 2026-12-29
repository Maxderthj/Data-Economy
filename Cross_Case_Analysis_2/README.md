# Second, independent cross-case analysis

Started 2026-12-28 · Group 2, AI and data science in B2C retail · Branch `claude/cool-pasteur-ul6p4c`

**Why a second analysis:** a member of the group has already written a first cross-case analysis (a Word document, not in this repository). This second one is done without knowledge of the first, so that findings can be checked against each other: what both find is solid; what only one finds is looked at again. This file is the protocol. It was committed before the first case was coded.

## Decisions on the design (2026-12-28)

| Question | Decision |
| --- | --- |
| Basis | All 20 cases are coded again from the PDFs, blind to the group's codes. The analysis uses only the new codes. |
| Cases | The 20 cases of `Coding_results.csv`, with 03-Zalando (not 03-Tesco; the group still has to confirm this, `Open_decisions.md`, A10). |
| Rules | The group's taxonomy and coding guide with the provisional rules P1–P9, without the examples that name the 20 cases. |
| Method | The group's `Analysis_plan.md` (grid of areas and dimensions, 13 relations), then an open search for case groups and patterns the plan does not foresee. |
| C2 roles | If more than 5 of 20 cases are "none reported", it is decided after the coding how C2 is used. |
| Personal check | A person decides the disputed values and checks a small random sample against the PDFs. Until then every value is a draft. |
| Result | Markdown in this folder, in English. |
| Comparison | A separate step after this analysis is frozen. Only then is the first analysis opened. |

## Steps

| Step | Who | Effort level | Output |
| --- | --- | --- | --- |
| 1 Blind coding | one new agent per case, one after the other | high | `2_Coding/` |
| 2 Check | one new agent per case: first codes the case itself, only then sees the first coding | xhigh | `3_Check/` |
| 3 Disputed values | a new agent, then a person decides | max | `3_Check/Disputed_values.md` |
| 4 Final coding | decided values entered by script; a new agent corrects evidence, profile and story after the check | high | `4_Final_coding/` |
| 5 Cross-case analysis | a new agent; counts by script | xhigh | `5_Analysis/` |
| 6 Check of the analysis | a new agent recounts and tests every claim | xhigh | `5_Analysis/` |
| 7 Comparison with the first analysis | codes by script; a new agent compares the findings, after the freeze | xhigh | `6_Comparison/` |

One Claude session coordinates the steps. It prepares the folders, starts the agents, runs the scripts and commits after every case. It codes nothing.

## How the coding is kept blind

- Each agent starts without any earlier conversation and gets its own folder with the PDFs of one case, the rules and its task. It is told not to open anything else and not to use the web or prior knowledge.
- The group's taxonomy and coding guide name the 20 cases as examples of the values, which would give the codes away. `1_Blind_rules/Coding_rules_blind.md` leaves these examples out.
- The agents do not know the threshold for "not reported", the relations of the analysis plan or the group's open questions.
- Main application: named for 01-Rossmann, 01-Kroger and 01-Tchibo, because the coding guide fixes it (P5). For all other cases the agent gets only the use-case title and decides itself.
- `tools/validate.py` checks that every value is allowed and that every quote stands on the stated page of the PDF.

## Limits

- **Blind by instruction, not by lock.** The agents work on the same machine as the repository. The coordinator checks their logs for access to other folders.
- **The coordinator is not blind.** It had read `Coding_results.csv` and `Open_decisions.md` before the start, but not the first cross-case analysis. It therefore leaves the coding, the check and the analysis to the agents.
- **The blind rules left out more than hints (found on 2026-12-29).** Section 6 of the coding guide uses some of the 20 cases as anchor examples. Taking them out kept the coding blind, but these examples also fix how the group reads the rule. In four places the final coding differs from such an example: 02-Kotsovolos U2 (guide: "proposes orders that planners review"), 04-bonprix U2 (guide: "shows a size without review"), 03-Coupang C4 (guide: the agreed underprediction rate is a governance rule) and 04-JD.com C2 (guide: new roles; here the group's own draft also has "none reported"). The coordinator should have compared the result with the examples before the disputed values were decided, and did not say so when 02-Kotsovolos was put to the decision.
- **One relation differs from the group's plan.** `Analysis_plan.md` links the human role (U2) to roles (C2). Because C2 left the comparison, the coordinator set the level of change (C1) in its place in the task for the analyst, and first did not say so. Finding 1 of the analysis rests on this relation, so it was not planned beforehand by the group.
- **Not a second human coder.** The group's coding sheets of Areas 1 and 3 were also drafted with Claude. Agreement between two Claude codings shows that the rules lead to stable values; it does not replace agreement between people, because both can share the same misreading.
- **Same sources.** The second analysis cannot correct what the sources leave out or gloss over.

## Files

- `1_Blind_rules/`: the rules and the tasks as given to the agents.
- `2_Coding/`: one sheet per case, `Coding_results_2.csv`, and the JSON files both are generated from.
- `3_Check/`: agreement of the two blind codings, disputed values, decisions, personal sample.
- `4_Final_coding/`: the final coding, the basis of the analysis.
- `5_Analysis/`: **`Cross_case_analysis_2.md` is the result.** `Analysis_check.md` and `Claims_checked.csv` hold the check of every claim, `Checker_own_reading.md` what the checker saw in the data before reading the analysis.
- `6_Comparison/`: codes against the group's draft, and the comparison with the first analysis.
- What the group has to decide is in `../Cross_case_joint/4_Decision_list.md`.
- `tools/`: `validate.py` (values and quotes), `render.py` (sheets and table), `agreement.py`, `draw_sample.py`, `count.py` (every count of the analysis; `python3 tools/count.py` shows the commands).

## Log

| Date | Step | Note |
| --- | --- | --- |
| 2026-12-28 | Protocol, blind rules and tools written | before the first coding |
| 2026-12-28 | Step 1 finished: 20 of 20 cases coded | one agent per case, one after the other; every quote found on the stated page (four image-only quotes to be checked by eye); no agent opened files outside its case folder |
| 2026-12-28 | Step 2 finished: 20 of 20 cases checked | the two blind codings agree in 168 of 180 values (93%); 22 values disputed, mostly C4 and U2 (`3_Check/Agreement.md`) |
| 2026-12-28 | Step 3 finished: disputed values decided | 15 rule questions and 8 single points; 12 of 180 values change; C2 moves to the profile; REWE HOLMES stays as a pilot (`3_Check/Decisions.md`) |
| 2026-12-28 | Step 4 finished: final coding of 20 cases | all decided values entered; evidence, profile and story corrected after the check, one standard per profile field; every correction is listed at the end of each sheet |
| 2026-12-28 | Steps 5 and 6 finished: analysis written and checked | the checker reran every count and confirmed them, found 8 errors and 27 weaker points in the wording, and looked up more than 25 statements in the PDFs; all 35 corrections applied |
| 2026-12-28 | **Analysis frozen** for the comparison | nobody involved has seen the first analysis; later changes are listed here |
| 2026-12-28 | Personal sample checked | 5 of 5 values fit (`3_Check/Personal_sample.md`) |
| 2026-12-28 | Step 7 started: codes compared with the group's draft | 153 of 180 values are the same (`6_Comparison/Codes_vs_group.md`); the comparison of the findings waits for the Word document of the first analysis |
| 2026-12-29 | Both analyses merged into `main` | the first analysis is `Cross_case/` (Sushanth, draft 0.1 of 2026-12-21, first draft by Claude, based on `Coding_results.csv`) |
| 2026-12-29 | Step 7 finished: both analyses compared | `6_Comparison/Comparison.md`; all 81 quotes verified. It also found that the final coding differs from examples in the group's coding guide (see "Limits") |
| 2026-12-29 | Three codes changed to follow the examples in the coding guide | 02-Kotsovolos U2, 04-bonprix U2, 03-Coupang C4 (`3_Check/Decisions.md`); 155 of 180 values now match the group's draft |
| 2026-12-29 | Analysis revised to version 1.1 | recounted with the new codes, mistakes found by the comparison corrected (`5_Analysis/Changes_1.1.md`) |
| 2026-12-29 | Both analyses merged into joint documents | `../Cross_case_joint/`: joint analysis, summary, contradictions and problems, decision list; written by a new agent, checked by another, 57 corrections applied |
