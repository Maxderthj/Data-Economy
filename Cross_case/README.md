# Cross-case comparison

This folder holds the counts for the cross-case comparison (course session of 2026-12-22). They are computed from `00_Framework/2_Coding/Coding_results.csv` with the counting rules of `00_Framework/1_Taxonomy/Analysis_plan.md`, as the analysis plan asks ("computed from the CSV, not by hand").

| File | What it is |
| --- | --- |
| `cross_case.py` | The script. Python 3.9+, standard library only. |
| `Cross_case_counts.md` | Its output. Do not edit by hand. |
| `Cross_case_analysis.md` | The written cross-case analysis: findings per area and per relation, case-by-case workforce notes, five patterns for the presentation. Update it after each new run. |
| `Discussion_points.md` | New points for the group from the comparison (decide, check, presentation). |

**Run it again after every change to the CSV**, from the repository root:

```bash
python3 Cross_case/cross_case.py
```

What the output contains:

1. **Data checks:** cases per area, coding status, and every value that does not match a characteristic in `1_Taxonomy/Taxonomy.md` or the profile value lists.
2. **"Not reported" per dimension** against the threshold of at most 5 of 20 (Analysis plan, rule 5).
3. **Comparison grid:** areas × dimensions, one table per dimension, with the flagged values (rules P1–P9).
4. **Ordinal summaries** for U2, U3 and C1 (rule 4).
5. **Relations between dimensions** from the analysis plan, as cross-tables. Cases whose two sides rest on the same passage are left out (rule P7); "goal and change" is shown with and without values flagged "U4 inferred" (rule 7).
6. **Relations with profile fields:** expected vs. achieved, benefits vs. downsides, independent sources, and the case-by-case list for workforce effect and direction of work change.
7. **Flags:** which cases carry which provisional flag.

As long as the coding status is "draft", all counts are provisional. The counts describe the 20 shortlist cases, not how common something is in retail.
