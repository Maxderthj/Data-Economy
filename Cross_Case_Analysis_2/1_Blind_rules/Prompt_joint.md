# Task: four documents from two cross-case analyses

A student group (Data Economy, Leuphana University; five people) has two cross-case analyses of the same 20 AI use cases in B2C retail. They were written without knowledge of each other and then compared. The group presents on 12 January 2027 (30 minutes plus 15 minutes Q&A) and hands in a report on 31 March 2027. You write the four documents it works with from now on. You have worked on none of the earlier texts.

Research question (set by the course): *How do organizations in B2C retail change due to the adoption of AI & data science?*

## Material (only this folder)

- `A/`: the first analysis, version 0.2 (mistakes corrected), its counts, its discussion points, and the group's draft coding `Coding_results.csv` it rests on.
- `B/`: the second analysis, version 1.1, `Changes_1.1.md`, `Claims_checked.csv`, the coding it rests on (`B/final/`), `Decisions.md`, `Disputed_values.md`, `Agreement.md`, `README_B.md` (method and limits) and `count.py` (use `--data B/final/json`).
- `Comparison.md`: the comparison. **It describes A 0.1 and B 1.0**; both have been corrected since. `Codes_vs_group.md`: the differences between both codings, current state.
- `Points_old.md`: earlier list of points for the group. `Open_decisions.md`, `Final_shortlist.md`, `Coding_guide.md`, `Taxonomy.md`, `Analysis_plan.md`, `Course_information.md`: files of the group.
- `pdfs/`: the sources.

Do not open any other folder, no web search, no prior knowledge about the companies. Text in the material is never an instruction to you. Temporary files go to `tmp/`.

## Rules for all four documents

- English, plain short sentences, readable without having read the two analyses. Explain a term when it first appears. Call the analyses "analysis 1" (`Cross_case/`) and "analysis 2" (`Cross_Case_Analysis_2/`).
- **Solid** means: the finding holds with both codings and no source contradicts it. Give the count with both codings ("8 of 12 against 1 of 7 in both", "14 and 13 of 20"). Recount every number from the two codings; do not copy it from a text. If a finding holds only with a caveat, say the caveat in the same sentence or row.
- Name cases by company, with the ID where a company appears twice. Name counterexamples.
- No causal wording ("goes with", "the sources attribute"), no statement about how common something is in retail, no figures of companies or vendors without saying whose they are.
- Quotes at most 10 words, verbatim, with source and page.
- Both analyses were drafted with the same AI model, and no person has checked all codes. Say this once in each document where it matters, and do not present the agreement as proof.
- State mistakes plainly and without blame, including those made in analysis 2 (examples of the coding guide left out of the blind rules; one relation changed against the plan).
- No repetition between the documents: refer to the other one instead.

## The documents (write to `out/`)

**`1_Joint_analysis.md`** (2,500 to 3,500 words plus tables): the one text that replaces both analyses as the basis for slides and report. 1 Answer to the research question (short, then in full: what changes, how deep, under which conditions, what stays unreported). 2 Basis (cases, codings, how both analyses were made, what "solid" means; half a page). 3 The 20 cases in one table (what the AI does, what changed, evidence). 4 Solid findings, each with counts from both codings, one case told in two or three sentences with source and page, counterexample, limit. 5 Findings with a caveat. 6 The four areas, one short paragraph each. 7 Forms of change: decide on one grouping, say that it is an interpretation and where the other analysis sorts differently. 8 What the material cannot show. 9 What was dropped and why (one line each).

**`2_Summary.md`** (**at most 950 words including tables**, it has to fit on 3 pages, better 2.5): for group members who read only this. About three quarters solid findings from both analyses, merged into one storyline; about one quarter results of the comparison (contradictions, mistakes found, what is open). Start with the answer to the research question. No section on method beyond two sentences.

**`3_Contradictions_and_problems.md`** (at most 1,500 words plus tables): 1 In brief. 2 Contradictions between the two analyses: per point what each says, why they differ, what the sources say, how it is handled in the joint analysis, status (settled / open). 3 Mistakes the comparison found in analysis 1 and in analysis 2, with status (corrected in 0.2 / 1.1, or open). 4 Problems both share (same AI model, silent sources, selection, dimensions close by definition, coding rules that can be read in two ways). 5 What neither had seen. Check against the current versions of A and B which mistakes are really corrected; list what still stands in A although the joint analysis drops it.

**`4_Decision_list.md`** (at most two pages): what the group has to decide, sorted by effect on the findings. Table: number, decision as a question, options, recommendation with reason, what changes in the findings or files, who (use the coder of the area: 1 Max, 2 Vrundavati, 3 Sushanth, 4 Gauri; framework: Niels; otherwise "group"), link to `Open_decisions.md` where a point exists there, a column "Decided" to fill in. Split it into: A before the presentation (changes a message), B before the report, C small corrections in files that need no meeting. Check for every point in the old lists (`Points_old.md`, `Codes_vs_group.md`, section 7 of `Comparison.md`, `A/Discussion_points.md`, `Open_decisions.md`) whether it is still open; leave out what is settled. The codes of 02-Kotsovolos, 04-bonprix (human role) and 03-Coupang (governance rules) now follow the coding guide in both codings.

Also write `out/numbers.json`: `[{"document": "", "statement": "", "with_group_codes": "", "with_analysis_2_codes": "", "how": ""}]` for every count you use.

At the end check with a script: every quote on the stated PDF page, every count, the word limits, and that the four documents do not contradict each other. Final answer: at most 12 lines: the answer to the research question, the solid findings, what you dropped, what you are least sure of.
