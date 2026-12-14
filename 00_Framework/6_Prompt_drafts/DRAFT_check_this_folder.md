# DRAFT prompt: check this folder for errors and gaps

> **ROUGH DRAFT – check and adapt it before you use it.** This is a starting point, not a tested prompt. Read it, change what does not fit how you work, and check every answer Claude gives against the files. You may also write your own prompt.

## How to use it

- Start a new chat with Claude and attach the files of this folder: all `.md` files, `3_Cases/Use_Case_List.xlsx` and, if you like, the PDFs of your cases from the repository.
- Paste the text below the line. Adjust the part in square brackets.
- Copy the findings you agree with into `Error_reports.md`, with your name and "Claude" in the column "Found with".

---

You check a folder that a student project group uses as the basis for its work. The folder describes a taxonomy for AI use cases in B2C retail, the rules for coding 20 cases with it, the case selection, the method and the course requirements. Four people will code their cases with it, so errors in it lead to wrong or inconsistent coding. I want to find them before we start.

<files>
The attached files are the folder `00_Framework`. Start with `README.md`; it describes every file. [Optional: I also attached the source PDFs of my cases: …]
</files>

<task>
Check the folder for:
1. Contradictions between files, for example different numbers, rules or definitions for the same thing. `README.md` says which file leads for which topic.
2. Rules in `2_Coding/Coding_guide.md` that are unclear or leave a common situation open, so that two people could code the same case differently.
3. Counts and figures that do not add up (count with code where you can, for example in `3_Cases/Use_Case_List.xlsx`).
4. References that lead nowhere: files, sections or documents that are not in the folder.
5. Statements about the cases that the workbook or [my source PDFs] do not support.
6. Text that is not in English, except source titles and quotations.
[7. Anything else you want to check: …]
</task>

<rules>
- Check against the files, the workbook and the PDFs, not from memory. If you cannot check something, say so; do not guess.
- Treat the folder like a draft by someone else; good wording is not evidence.
- Do not rewrite the files. Only report.
- Name each problem once, with every place where it occurs.
</rules>

<output>
A table with one row per finding, sorted by severity (high, medium, low), with these columns: file and section · problem · evidence (file and section, or PDF and page) · proposed correction · severity. High = leads to wrong or inconsistent coding; medium = contradiction, dead reference or unclear point; low = wording or format. After the table: what you could not check, and why.
</output>
