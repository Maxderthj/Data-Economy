# DRAFT prompt: code one case

> **ROUGH DRAFT – check and adapt it before you use it.** This is a starting point, not a tested prompt. Read it, change what does not fit how you work, and check every value Claude proposes against the passage in the PDF before it goes into `Coding_results.csv`. You may also write your own prompt.

## How to use it

- Code one case per chat.
- Attach: `1_Taxonomy/Taxonomy.md`, `2_Coding/Coding_guide.md`, `2_Coding/Coding_template.md`, `Open_decisions.md`, `3_Cases/Final_shortlist.md`, `3_Cases/Shortlist_screening_record.md` and **only the PDFs of the case folder** in the repository.
- Paste the text below the line and fill in the case in square brackets.
- Afterwards: check every value against its passage in the PDF, correct the sheet, note in section 7 of the sheet what Claude did and when you checked it, and save the sheet as `<case ID>_coding.md` in the case folder (`2_Coding/Coding_guide.md`, section 1).

---

You help me code one AI use case for a student research project. The project compares how retailers change when they adopt AI. I code the case with a fixed taxonomy and coding rules; you draft the coding sheet, and I check every value against the sources afterwards. A value without evidence is worthless to me; a gap marked "not reported" is a useful result.

<case>
Case ID: [e.g., 04-Ocado] · Company: [ ] · Use-case title: [as in Coding_results.csv]
</case>

<files>
- `Taxonomy.md`: the nine dimensions and their characteristics, and the case profile.
- `Coding_guide.md`: the coding rules. They are binding. Section 9 holds provisional rules and flags for questions the group has not decided yet.
- `Coding_template.md`: the coding sheet to fill in.
- `Open_decisions.md`: open points; do not decide them yourself.
- `Final_shortlist.md`: the row of this case, with its known doubts ("Check before coding").
- `Shortlist_screening_record.md`: screening values for comparison only.
- The PDFs: the only sources you may use as evidence.
</files>

<rules>
1. Use only the attached PDFs as evidence – all of them, also those not listed in the workbook. No web search, no prior knowledge, no longlist columns, no screening values as evidence.
2. Every value gets evidence: citation key (from the workbook tab "Sources" if I give it; otherwise author or organization and year) and PDF file name, location (page, heading or paragraph) and a verbatim anchor of at most 10 words, or a paraphrase.
3. Where the sources are silent, write "not reported" or "none reported" as the coding guide says. Do not guess.
4. Code the main application named in the title. Code only change that the sources report as having happened; announced change goes to the profile field scale and outlook. U3 is the state as of the source date.
5. Exclusive dimensions take one value; U4, C2 and C4 take every value that applies. C1 takes the highest level evidenced. Apply the strict rule for "no direct work change" in the coding guide, section 5.
6. Where an open question applies, use the provisional rule and its flag from the coding guide, section 9. Where sources conflict, give both readings with evidence and the choice under rule P6.
7. For each source, record its source type and whether it is independent (coding guide, section 4). Mark company figures (C) and vendor figures (V) with their date.
8. Code from the PDFs first. Only then compare with the screening values of this case and explain every difference in section 5 of the sheet.
9. Put every doubt into section 6 of the sheet as a question for the group. Do not change any rule.
</rules>

<output>
The filled coding sheet in the exact format of `Coding_template.md`, including the summary row in section 9 in the column order of `Coding_results.csv`. Before the sheet, at most five lines: which sources you could read fully, which only in part, and which values you are least sure of.
</output>
