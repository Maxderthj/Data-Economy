"""Cross-case comparison: counts computed from Coding_results.csv.

Implements the counting rules of 00_Framework/1_Taxonomy/Analysis_plan.md:
base n = all cases, "not reported" counted as a value of its own,
non-exclusive dimensions counted once per characteristic ("x of n"),
ordinal summaries, the threshold of at most 5 of 20 "not reported",
flags counted per table, rule P7 ("same passage as ...") applied to
relations, and U4 relations shown with and without "U4 inferred".

Usage (from the repository root, Python 3.9+, standard library only):

    python3 Cross_case/cross_case.py

Writes Cross_case/Cross_case_counts.md. Re-run it after every change
to the CSV; never edit the output by hand.
"""

from __future__ import annotations

import csv
import datetime as dt
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "00_Framework" / "2_Coding" / "Coding_results.csv"
OUT_PATH = ROOT / "Cross_case" / "Cross_case_counts.md"

THRESHOLD = 5  # at most 5 of 20 "not reported" per dimension

AREAS = {
    "1": "1 Knowledge and insight management",
    "2": "2 Inventory management",
    "3": "3 Operations optimization",
    "4": "4 Customer engagement",
}

# Characteristics in the order of 1_Taxonomy/Taxonomy.md
DIMENSIONS = {
    "T1": ("AI function", False, [
        "Recognize", "Analyze and explain", "Predict", "Recommend and optimize",
        "Generate and converse", "Act physically"]),
    "T2": ("Sourcing", False, [
        "In-house", "Acquired", "Vendor product", "Co-development", "not reported"]),
    "U1": ("Primary user", False, [
        "Customers", "Front-line staff", "Specialists and planners",
        "Suppliers and partners", "No direct user"]),
    "U2": ("Human role and level of automation", False, [
        "AI informs", "AI drafts or proposes, human decides",
        "AI acts, human supervises or overrides", "AI acts without review",
        "not reported"]),
    "U3": ("Maturity", False, [
        "Pilot", "Partial rollout", "Live at scale", "Scaled back or stopped",
        "not reported"]),
    "U4": ("Value logic", True, [
        "Automation", "Hyper-personalization", "Complementarity of people and AI",
        "Innovation", "Selling data"]),
    "C1": ("Level of change", False, [
        "No direct work change", "Task level", "Internal integration",
        "Process level", "Network redesign", "Offering and business model",
        "not reported"]),
    "C2": ("Roles", True, [
        "Tasks shift within roles", "Redeployment and reskilling", "New roles",
        "none reported"]),
    "C4": ("Organizational enablers", True, [
        "Dedicated AI unit", "Cross-functional or partner team", "Governance rules",
        "Training and enablement", "Data and system foundation",
        "Changed performance criteria and incentives", "none reported"]),
}
GAP_VALUES = {"not reported", "none reported", "not applicable"}

# Ordinal orders (gap values stand outside the order)
ORDINAL = {
    "U2": ["AI informs", "AI drafts or proposes, human decides",
           "AI acts, human supervises or overrides", "AI acts without review"],
    "U3": ["Pilot", "Partial rollout", "Live at scale"],
    "C1": ["No direct work change", "Task level", "Internal integration",
           "Process level", "Network redesign", "Offering and business model"],
}

PROFILE_VALUES = {
    "genai": ["yes", "no", "not reported"],
    "data_basis_origin": ["own", "partner", "third-party", "not reported"],
    "segment": ["Grocery", "Fashion & apparel", "Beauty",
                "General merchandise / e-commerce", "Sporting goods (brand DTC)",
                "Food service", "Convenience", "Other"],
    "trigger_type": ["volume or capacity pressure", "manual effort",
                     "customer experience gap", "technology limitation",
                     "cost or loss", "strategic pressure", "not reported"],
    "intended_outcome": ["cost and efficiency", "revenue and sales",
                         "customer engagement and experience",
                         "availability and forecast quality",
                         "waste and sustainability", "employee productivity",
                         "not reported"],
    "reported_impact": ["cost and efficiency", "revenue and sales",
                        "customer engagement and experience",
                        "availability and forecast quality",
                        "waste and sustainability", "employee productivity",
                        "not reported", "none reported"],
    "main_challenge": ["data quality and integration", "privacy, regulation and trust",
                       "accuracy and reliability", "employee acceptance and skills",
                       "cost, ROI and scalability", "vendor dependence",
                       "bias and appropriateness", "silos and coordination",
                       "strain and monitoring of staff", "none reported"],
    "customer_role": ["takes over tasks", "co-creates or customizes",
                      "unchanged or no customer part", "not reported"],
    "workforce_effect": ["fewer jobs, hires or working hours", "kept, staff redeployed",
                         "more jobs", "not reported"],
    "direction_of_work_change": ["toward judgment, empathy and advice",
                                 "toward technical and data work",
                                 "toward narrower, paced or monitored work",
                                 "in several directions", "not reported"],
}
# Profile fields that may hold several values separated by "; "
MULTI_PROFILE = {"data_basis_origin", "trigger_type", "intended_outcome",
                 "reported_impact", "main_challenge"}

FLAG_TYPES = [  # (label, rule, regex on one flag item)
    ("Live* (scale not stated)", "P1", re.compile(r"Live\*?\s*\(scale not stated\)", re.I)),
    ("U4 inferred", "P2", re.compile(r"U4 inferred", re.I)),
    ("(n/a?)", "P3", re.compile(r"\(n/a\?\)")),
    ("primary not stated", "P4", re.compile(r"primary not stated", re.I)),
    ("main application", "P5", re.compile(r"^main application", re.I)),
    ("conflict", "P6", re.compile(r"conflict:", re.I)),
    ("same passage as", "P7", re.compile(r"same passage as", re.I)),
    ("state as of", "P8", re.compile(r"state as of", re.I)),
    ("C1 boundary", "P9", re.compile(r"C1 boundary", re.I)),
]
FLAG_PREFIX = re.compile(r"^([A-Za-z0-9_]+):\s*(.*)$")


# --------------------------------------------------------------------------- data

def split_values(cell: str) -> list[str]:
    return [v.strip() for v in cell.split(";") if v.strip()]


def parse_flags(cell: str) -> list[tuple[str, str]]:
    """Return (field, text) pairs. Items without a known prefix belong to the previous one."""
    items: list[tuple[str, str]] = []
    for part in [p.strip() for p in cell.split("; ") if p.strip()]:
        m = FLAG_PREFIX.match(part)
        if m and (m.group(1) in DIMENSIONS or m.group(1) in PROFILE_VALUES
                  or m.group(1) in {"case", "impact", "scale_outlook", "independent_sources",
                                    "country", "segment"}):
            items.append((m.group(1), m.group(2)))
        elif part.lower().startswith("main application"):
            items.append(("case", part))
        elif items:
            items[-1] = (items[-1][0], items[-1][1] + "; " + part)
        else:
            items.append(("case", part))
    return items


def load_cases() -> tuple[list[dict], list[str]]:
    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        cases = []
        for row in reader:
            case = dict(row)
            for dim, (_, multi, _) in DIMENSIONS.items():
                vals = split_values(row[dim])
                case[dim] = vals if multi else (vals[0] if vals else "")
            case["_flags"] = parse_flags(row.get("flags", ""))
            cases.append(case)
    return cases, header


def flags_on(case: dict, field: str) -> list[str]:
    """Provisional flags (rules P1-P9) on one field; other notes in the flags column are ignored."""
    return [text for fld, text in case["_flags"]
            if fld == field and any(rx.search(text) for _, _, rx in FLAG_TYPES)]


def same_passage(case: dict, a: str, b: str) -> bool:
    """Rule P7: a passage supports both a and b."""
    for fld, text in case["_flags"]:
        if re.search(r"same passage as", text, re.I):
            target = re.search(r"same passage as\s+([A-Z][0-9])", text)
            if target and {fld, target.group(1)} == {a, b}:
                return True
    return False


def values(case: dict, dim: str) -> list[str]:
    v = case[dim]
    return v if isinstance(v, list) else ([v] if v else [])


def is_gap(v: str) -> bool:
    return v.strip().lower() in GAP_VALUES


# --------------------------------------------------------------------------- output helpers

def table(header: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def fmt(count: int, n: int) -> str:
    return f"{count} of {n}" if count else "–"


def short(case_id: str) -> str:
    return case_id


# --------------------------------------------------------------------------- sections

def section_checks(cases: list[dict], header: list[str]) -> str:
    lines = ["## 1 Data checks", ""]
    n = len(cases)
    by_area = Counter(c["area"] for c in cases)
    lines.append(f"- Cases: {n} · per area: " + ", ".join(f"Area {a}: {by_area.get(a, 0)}" for a in AREAS))
    status = Counter(c["coding_status"] for c in cases)
    lines.append("- Coding status: " + ", ".join(f"{k} {v}" for k, v in status.most_common()))
    if any(c["coding_status"] != "final" for c in cases):
        lines.append("- **All counts below are provisional** as long as values are not checked by their coder "
                     "against the PDFs (`2_Coding/Coding_guide.md`, section 3).")
    problems = []
    for c in cases:
        for dim, (_, multi, allowed) in DIMENSIONS.items():
            vals = values(c, dim)
            if not vals:
                problems.append((c["case_id"], dim, "(empty)", "no value"))
            if not multi and len(vals) > 1:
                problems.append((c["case_id"], dim, "; ".join(vals), "several values in an exclusive dimension"))
            for v in vals:
                if v not in allowed:
                    hint = next((a for a in allowed if a.lower() == v.lower()), None)
                    problems.append((c["case_id"], dim, v, f"not a characteristic of {dim}"
                                     + (f" (write \"{hint}\")" if hint else "")))
        for field, allowed in PROFILE_VALUES.items():
            vals = split_values(c[field]) if field in MULTI_PROFILE else [c[field].strip()]
            for v in vals:
                if v and v not in allowed:
                    hint = next((a for a in allowed if a.lower() == v.lower()), None)
                    problems.append((c["case_id"], field, v, "not a listed value"
                                     + (f" (write \"{hint}\")" if hint else "")))
        if c["independent_sources"].strip() and not c["independent_sources"].strip().isdigit():
            problems.append((c["case_id"], "independent_sources", c["independent_sources"], "not a number"))
    lines.append(f"- Values that do not match `1_Taxonomy/Taxonomy.md` or the profile value lists: **{len(problems)}**")
    lines.append("")
    if problems:
        lines.append(table(["Case", "Field", "Value", "Problem"], [list(p) for p in problems]))
        lines.append("")
        lines.append("Segment values are checked against the workbook list (`Use_Case_List.xlsx`, tab \"Codebook\"), "
                     "as the coding guide asks for the segment \"as in the longlist\".")
    return "\n".join(lines)


def section_threshold(cases: list[dict]) -> tuple[str, set[str]]:
    n = len(cases)
    rows, over = [], set()
    for dim, (name, _, allowed) in DIMENSIONS.items():
        if not any(is_gap(a) for a in allowed):
            rows.append([f"{dim} {name}", "– (no gap value)", "", ""])
            continue
        gap_cases = [c["case_id"] for c in cases if any(is_gap(v) for v in values(c, dim))]
        status = "**exceeds**" if len(gap_cases) > THRESHOLD else "within"
        if len(gap_cases) > THRESHOLD:
            over.add(dim)
        rows.append([f"{dim} {name}", f"{len(gap_cases)} of {n}", status, ", ".join(gap_cases)])
    text = ["## 2 \"Not reported\" per dimension (threshold: at most 5 of 20)", "",
            "Analysis plan, rule 5: the threshold applies to the coded values. A dimension above it moves to the case "
            "profile, as C3 and C5 did; its relations are then described case by case (rule 6).", "",
            table(["Dimension", "Not / none reported", "Threshold", "Cases"], rows)]
    for dim in sorted(over):
        text.append("")
        text.append(f"**{dim} exceeds the threshold.** The group decides (`Open_decisions.md`, B1). Until then, the "
                    f"tables below still show {dim}, marked as affected.")
    return "\n".join(text), over


def section_grid(cases: list[dict], over: set[str]) -> str:
    out = ["## 3 Comparison grid: areas × dimensions", "",
           "Each case counts in one row (its area) and in every dimension. Cells: number of the area's cases with "
           "this characteristic. Non-exclusive dimensions (U4, C2, C4) count a case once per characteristic, so their "
           "columns can add up to more than n. **Flagged** = cases whose value in this dimension carries a provisional "
           "flag of rules P1–P9 (`Coding_guide.md`, section 9); other notes in the flags column are not counted."]
    area_n = Counter(c["area"] for c in cases)
    n = len(cases)
    for dim, (name, multi, allowed) in DIMENSIONS.items():
        counts = defaultdict(Counter)
        extra = []
        for c in cases:
            for v in values(c, dim):
                counts[v][c["area"]] += 1
                if v not in allowed and v not in extra:
                    extra.append(v)
        rows = []
        for ch in allowed + extra:
            if ch not in counts and ch not in allowed:
                continue
            cells = [fmt(counts[ch][a], area_n[a]) for a in AREAS]
            total = sum(counts[ch].values())
            cases_with = [c["case_id"] for c in cases if ch in values(c, dim)]
            rows.append([ch + (" *(not in taxonomy)*" if ch not in allowed else "")] + cells
                        + [fmt(total, n), ", ".join(cases_with)])
        flagged = [c["case_id"] for c in cases if flags_on(c, dim)]
        kind = "non-exclusive, x of n" if multi else "exclusive"
        note = " · **above the threshold**" if dim in over else ""
        out += ["", f"### {dim} {name} ({kind}){note}", "",
                table(["Characteristic"] + [f"Area {a}" for a in AREAS] + ["All", "Cases"], rows), "",
                f"Flagged values: {len(flagged)} of {n}" + (f" ({', '.join(flagged)})" if flagged else "")]
    return "\n".join(out)


def ordinal_summary(cases: list[dict]) -> str:
    area_n = Counter(c["area"] for c in cases)
    n = len(cases)

    def row(label: str, pred) -> list[str]:
        per = [sum(1 for c in cases if c["area"] == a and pred(c)) for a in AREAS]
        return [label] + [fmt(x, area_n[a]) for x, a in zip(per, AREAS)] + [fmt(sum(per), n)]

    u2 = lambda c: values(c, "U2")[0] if values(c, "U2") else ""
    u3 = lambda c: values(c, "U3")[0] if values(c, "U3") else ""
    c1 = lambda c: values(c, "C1")[0] if values(c, "C1") else ""
    order = ORDINAL["C1"]
    rows = [
        row("U2: AI informs or proposes (supports staff)", lambda c: u2(c) in ORDINAL["U2"][:2]),
        row("U2: AI acts, with or without review (substitutes a task)", lambda c: u2(c) in ORDINAL["U2"][2:]),
        row("U2: not reported", lambda c: is_gap(u2(c))),
        row("U3: live at scale", lambda c: u3(c) == "Live at scale"),
        row("U3: live at scale with Live* flag (scale not stated)",
            lambda c: u3(c) == "Live at scale" and any(FLAG_TYPES[0][2].search(t) for t in flags_on(c, "U3"))),
        row("U3: partial rollout", lambda c: u3(c) == "Partial rollout"),
        row("C1: task level or below (incl. no direct work change)",
            lambda c: c1(c) in order[:2]),
        row("C1: process level or above", lambda c: c1(c) in order[3:]),
        row("C1: not reported", lambda c: is_gap(c1(c))),
    ]
    return "\n".join(["## 4 Ordinal summaries", "",
                      "Analysis plan, rule 4. \"Not reported\" stands outside the order and is shown separately. "
                      "Supports / substitutes follows Larivière et al. (2017) as in the coding guide, section 6.", "",
                      table(["Summary"] + [f"Area {a}" for a in AREAS] + ["All"], rows)])


def crosstab(cases: list[dict], x: str, y: str, x_label: str = None, x_values=None,
             exclude_inferred_u4: bool = False, over: set[str] = frozenset()) -> str:
    def vals(c, d):
        if d == "genai":
            return [c["genai"].strip() or "(empty)"]
        if d in PROFILE_VALUES:
            return split_values(c[d]) or ["(empty)"]
        return values(c, d)

    used, excluded, dropped_inferred = [], [], []
    for c in cases:
        if same_passage(c, x, y):
            excluded.append(c["case_id"])
            continue
        if exclude_inferred_u4 and "U4" in (x, y) and any("U4 inferred" in t for t in flags_on(c, "U4")):
            dropped_inferred.append(c["case_id"])
            continue
        used.append(c)
    xs = x_values or (DIMENSIONS[x][2] if x in DIMENSIONS else PROFILE_VALUES.get(x, []))
    ys = DIMENSIONS[y][2] if y in DIMENSIONS else PROFILE_VALUES.get(y, [])
    xs = [v for v in xs if any(v in vals(c, x) for c in used)]
    ys = [v for v in ys if any(v in vals(c, y) for c in used)]
    rows, details = [], []
    for xv in xs:
        group = [c for c in used if xv in vals(c, x)]
        cells = []
        for yv in ys:
            hit = [c["case_id"] for c in group if yv in vals(c, y)]
            cells.append(fmt(len(hit), len(group)))
            if hit:
                details.append(f"- {xv} → {yv}: {', '.join(hit)}")
        rows.append([f"{xv} (n={len(group)})"] + cells)
    flagged = sorted({c["case_id"] for c in used if flags_on(c, x) or flags_on(c, y)})
    notes = [f"Cases in this table: {len(used)}"]
    if excluded:
        notes.append(f"left out under rule P7 (same passage supports {x} and {y}): {', '.join(excluded)}")
    if dropped_inferred:
        notes.append(f"left out because U4 is inferred (P2): {', '.join(dropped_inferred)}")
    notes.append(f"flagged values among them: {len(flagged)}" + (f" ({', '.join(flagged)})" if flagged else ""))
    if x in over or y in over:
        notes.append(f"**{x if x in over else y} is above the threshold**: if it moves to the profile, describe this "
                     f"relation case by case instead (Analysis plan, rule 6)")
    out = [table([x_label or x] + ys, rows), "", " · ".join(notes) + ".", "",
           "<details><summary>Cases per cell</summary>", "", *details, "", "</details>"]
    return "\n".join(out)


def section_relations(cases: list[dict], over: set[str]) -> str:
    out = ["## 5 Relations between dimensions", "",
           "Relations from `1_Taxonomy/Analysis_plan.md`. Rows: the explaining side; cells: how many of the row's "
           "cases show the column's characteristic (\"x of n\", n = cases in the row). Non-exclusive dimensions count a "
           "case in every row and column that applies. The tables show what occurs together, not causes."]
    specs = [
        ("5.1 Technology shapes change (T1 → C1)", "T1", "C1", {}),
        ("5.2 Technology shapes change (T1 → C2)", "T1", "C2", {}),
        ("5.3 Technology shapes change (T1 → C4)", "T1", "C4", {}),
        ("5.4 GenAI → C1", "genai", "C1", {"x_label": "GenAI", "x_values": ["yes", "no", "not reported"]}),
        ("5.5 GenAI → C2", "genai", "C2", {"x_label": "GenAI", "x_values": ["yes", "no", "not reported"]}),
        ("5.6 GenAI → C4", "genai", "C4", {"x_label": "GenAI", "x_values": ["yes", "no", "not reported"]}),
        ("5.7 Who is affected (U1 → C1)", "U1", "C1", {}),
        ("5.8 Who is affected (U1 → C2)", "U1", "C2", {}),
        ("5.9 Division of labor shapes roles (U2 → C2)", "U2", "C2", {}),
        ("5.10 Make or buy (T2 → C4)", "T2", "C4", {}),
        ("5.11 Maturity and depth (U3 → C1)", "U3", "C1", {}),
        ("5.12 Goal and change (U4 → C1), all values", "U4", "C1", {}),
        ("5.13 Goal and change (U4 → C1), without \"U4 inferred\"", "U4", "C1", {"exclude_inferred_u4": True}),
        ("5.14 Enabler vs. effect (C4 → C1)", "C4", "C1", {}),
        ("5.15 Enabler vs. effect (C4 → C2)", "C4", "C2", {}),
        ("5.16 Change reaches customers (C1 → customer role)", "C1", "customer_role", {}),
        ("5.17 Change reaches customers (C2 → customer role)", "C2", "customer_role", {}),
        ("5.18 Before vs. after (trigger → C1)", "trigger_type", "C1", {"x_label": "Trigger type"}),
    ]
    for title, x, y, kw in specs:
        out += ["", f"### {title}", "", crosstab(cases, x, y, over=over, **kw)]
    return "\n".join(out)


def section_profile_relations(cases: list[dict]) -> str:
    out = ["## 6 Relations with profile fields", ""]
    # Expected vs achieved
    rows = []
    tally = Counter()
    for c in cases:
        intended = {v for v in split_values(c["intended_outcome"]) if not is_gap(v)}
        reported = {v for v in split_values(c["reported_impact"]) if not is_gap(v)}
        if not intended:
            verdict = "no intended outcome"
        elif not reported:
            verdict = "no impact reported"
        elif intended <= reported:
            verdict = "all intended types reported"
        elif intended & reported:
            verdict = "some intended types reported"
        else:
            verdict = "other types reported"
        tally[verdict] += 1
        rows.append([c["case_id"], "; ".join(sorted(intended)) or "–", "; ".join(sorted(reported)) or "–", verdict])
    out += ["### 6.1 Expected vs. achieved (intended outcome ↔ reported impact)", "",
            "Compares the types only; whether a goal was met needs the KPI in the coding sheet.", "",
            ", ".join(f"{k}: {v}" for k, v in tally.most_common()), "",
            "<details><summary>Per case</summary>", "",
            table(["Case", "Intended outcome", "Reported impact", "Types"], rows), "", "</details>"]
    # Benefits vs downsides
    both = [c["case_id"] for c in cases
            if any(not is_gap(v) for v in split_values(c["reported_impact"]))
            and any(not is_gap(v) for v in split_values(c["main_challenge"]))]
    only_benefit = [c["case_id"] for c in cases
                    if any(not is_gap(v) for v in split_values(c["reported_impact"]))
                    and not any(not is_gap(v) for v in split_values(c["main_challenge"]))]
    neither = [c["case_id"] for c in cases if c["case_id"] not in both + only_benefit]
    out += ["", "### 6.2 Benefits vs. downsides (reported impact ↔ main challenge)", "",
            table(["Sources report", "Cases", "Which"], [
                ["impact and a challenge", len(both), ", ".join(both)],
                ["impact, no challenge", len(only_benefit), ", ".join(only_benefit)],
                ["no impact", len(neither), ", ".join(neither)]])]
    # Trust in results
    by_ind = defaultdict(list)
    for c in cases:
        by_ind[c["independent_sources"].strip() or "(empty)"].append(c["case_id"])
    out += ["", "### 6.3 Trust in results (independent sources)", "",
            "Number of independent sources per case (`Coding_guide.md`, section 4). Outcomes of cases with 0 rest on "
            "company, vendor or Ac* sources only.", "",
            table(["Independent sources", "Cases", "Which"],
                  [[k, len(v), ", ".join(v)] for k, v in sorted(by_ind.items())])]
    # Case by case: workforce effect and direction of work change
    rows = []
    for c in cases:
        we, dw = c["workforce_effect"].strip(), c["direction_of_work_change"].strip()
        if not is_gap(we) or not is_gap(dw):
            rows.append([c["case_id"], we, dw, values(c, "U2")[0] if values(c, "U2") else "",
                         "; ".join(values(c, "U4")), "; ".join(values(c, "C2")), "; ".join(values(c, "C4"))])
    out += ["", "### 6.4 Described case by case: workforce effect and direction of work change", "",
            "Analysis plan: these relations are not counted across cases. Only cases where the sources report one of "
            "the two fields are listed, with the dimensions the relations name (U2, U4, C2, C4).", "",
            table(["Case", "Workforce effect", "Direction of work change", "U2", "U4", "C2", "C4"], rows)]
    return "\n".join(out)


def section_flags(cases: list[dict]) -> str:
    rows = []
    for label, rule, rx in FLAG_TYPES:
        hit = sorted({c["case_id"] for c in cases for _, t in c["_flags"] if rx.search(t)})
        rows.append([rule, label, len(hit), ", ".join(hit)])
    return "\n".join(["## 7 Flags (provisional rules P1–P9)", "",
                      "Cases carrying each flag somewhere in their row. A group decision on a rule changes only these "
                      "values (`Coding_guide.md`, section 9).", "",
                      table(["Rule", "Flag", "Cases", "Which"], rows)])


def main() -> None:
    cases, header = load_cases()
    checks = section_checks(cases, header)
    threshold, over = section_threshold(cases)
    parts = [
        "# Cross-case comparison – counts from `Coding_results.csv`",
        "",
        f"Generated {dt.date.today().isoformat()} by `Cross_case/cross_case.py` from "
        "`00_Framework/2_Coding/Coding_results.csv`. Do not edit by hand: change the CSV and run the script again. "
        "Counting rules: `00_Framework/1_Taxonomy/Analysis_plan.md`.",
        "",
        "The counts describe the shortlist, not how common something is in retail (`3_Cases/Final_shortlist.md`, "
        "\"Limitations\").",
        "",
        checks, "", threshold, "", section_grid(cases, over), "", ordinal_summary(cases), "",
        section_relations(cases, over), "", section_profile_relations(cases), "", section_flags(cases), "",
    ]
    OUT_PATH.write_text("\n".join(parts), encoding="utf-8")
    print(f"Wrote {OUT_PATH.relative_to(ROOT)} ({len(cases)} cases; above threshold: {', '.join(sorted(over)) or 'none'})")


if __name__ == "__main__":
    main()
