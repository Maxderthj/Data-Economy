#!/usr/bin/env python3
"""Turns the coding JSONs into one readable sheet per case and one table for all cases.
Usage: render.py          first blind coding (2_Coding/)
       render.py final    final coding (4_Final_coding/)"""
import json, glob, os, csv, sys
FINAL = "final" in sys.argv[1:]
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "4_Final_coding" if FINAL else "2_Coding")
SUF = "_final" if FINAL else "_coding_2"
NAMES = {"T1":"T1 AI function","T2":"T2 Sourcing","U1":"U1 Primary user","U2":"U2 Human role and level of automation","U3":"U3 Maturity","U4":"U4 Value logic","C1":"C1 Level of change","C2":"C2 Roles","C4":"C4 Organizational enablers"}
PROF = ["data_basis_origin","genai","segment","country","trigger_type","intended_outcome","reported_impact","main_challenge","scale_outlook","customer_role","workforce_effect","direction_of_work_change"]
c = lambda s: str(s or "").replace("|", "/").replace("\n", " ").strip()
val = lambda v: "; ".join(map(str, v)) if isinstance(v, list) else str(v)
def evid(l):
    return "<br>".join(f"{c(e.get('pdf'))}, p. {e.get('page')}: \"{c(e.get('quote'))}\"" + (" (image)" if e.get("image_only") else "") + (f" – {c(e['says'])}" if e.get("says") else "") for e in l or [])
rows = []
for f in sorted(glob.glob(os.path.join(R, "json", "*.json"))):
    d = json.load(open(f, encoding="utf-8")); D, P = d["dimensions"], d["profile"]
    o = [f"# {'Final coding' if FINAL else 'Coding 2'}: {d['case_id']} · {d['company']} · {d['use_case']}", "", ("Final coding: blind coding, checked by a second agent, disputed values decided by a person. Status: draft until the personal check. " if FINAL else "Blind second coding by Claude, one agent per case. Status: draft. ") + "Generated from the JSON file of the same name; change the JSON, not this file.", "",
         f"**Main application:** {d['main_application']}", "", "**Other applications (not coded):** " + ("; ".join(x for x in d.get("other_applications", []) if x) or "–"), "", "## Sources", "",
         "| Source | PDF | Type | Independent | Date | Note |", "| --- | --- | --- | --- | --- | --- |"]
    o += [f"| {c(s['key'])} | {c(s['pdf'])} | {c(s['type'])} | {'yes' if s.get('independent') else 'no'} | {c(s.get('date'))} | {c(s.get('note'))} |" for s in d["sources"]]
    o += ["", "## Dimensions", "", "| Dimension | Value | Confidence | Evidence | Rationale | Second-best reading | Flags |", "| --- | --- | --- | --- | --- | --- | --- |"]
    o += [f"| {NAMES[k]} | **{c(val(D[k]['value']))}**{' (first coding: ' + c(val(D[k]['changed_from'])) + ')' if D[k].get('changed_from') else ''} | {c(D[k].get('confidence'))} | {evid(D[k].get('evidence'))} | {c(D[k].get('rationale'))} | {c(D[k].get('alternative'))} | {c(val(D[k].get('flags', [])))} |" for k in NAMES]
    o += ["", "## Case profile", "", "| Field | Value | Evidence | Note |", "| --- | --- | --- | --- |"]
    o += [f"| {k} | {c(val(P[k].get('value')))} | {evid(P[k].get('evidence'))} | {c(P[k].get('note'))} |" for k in PROF]
    o += ["", "## The case", ""] + [f"- **{'AI' if k == 'ai' else k.capitalize()}:** {d['story'].get(k, '')}" for k in ("before", "ai", "after", "result")]
    for t, k in (("What the dimensions do not capture", "notable"), ("Doubts and questions", "questions")):
        if d.get(k): o += ["", f"## {t}", ""] + [f"- {x}" for x in d[k]]
    if d.get("corrections"): o += ["", "## Corrections after the check", "", "| Field | What | Applied | Why |", "| --- | --- | --- | --- |"] + [f"| {c(x.get('field'))} | {c(x.get('what'))} | {'yes' if x.get('applied') else 'no'} | {c(x.get('why'))} |" for x in d["corrections"]]
    open(os.path.join(R, d["case_id"] + SUF + ".md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
    rows.append([d["case_id"], d["case_id"][1], d["company"], d["use_case"]] + [val(D[k]["value"]) for k in NAMES] + [val(P[k].get("value")) for k in PROF] +
                [sum(bool(s.get("independent")) for s in d["sources"]), "; ".join(f"{k}: {x}" for k in NAMES for x in D[k].get("flags", []) or []), "; ".join(k for k in NAMES if D[k].get("confidence") == "low")])
with open(os.path.join(R, "Coding_results_final.csv" if FINAL else "Coding_results_2.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["case_id","area","company","use_case",*NAMES,*PROF,"independent_sources","flags","low_confidence"]); w.writerows(rows)
print(len(rows), "cases rendered")
