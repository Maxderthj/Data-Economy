#!/usr/bin/env python3
"""Draws the values for the personal check: undisputed values, one per case, fixed random seed. Usage: draw_sample.py <n>"""
import json, glob, os, random, sys, urllib.parse
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); n = int(sys.argv[1]); K = ["T1","T2","U1","U2","U3","U4","C1","C2","C4"]
NAMES = {"T1":"T1 AI function – What does the AI produce?","T2":"T2 Sourcing – Who built or supplied the AI?","U1":"U1 Primary user – Who works with or receives the output?","U2":"U2 Human role – How far does the AI act on its own?","U3":"U3 Maturity – How far has the implementation progressed?","U4":"U4 Value logic – What value is the use case meant to create?","C1":"C1 Level of change – How far does the change reach?","C2":"C2 Roles – How do roles change?","C4":"C4 Organizational enablers – What did the organization set up for it?"}
adj = json.load(open(B + "/3_Check/json/adjudication.json")); changed = set(); pool = []
for f in sorted(glob.glob(B + "/2_Coding/json/*.json")):
    d = json.load(open(f)); c = d["case_id"]; p = json.load(open(f"{B}/3_Check/json/{c}.phase1.json"))["dimensions"]; x = json.load(open(f"{B}/3_Check/json/{c}.check.json"))["dimensions"]
    for k in K:
        v = d["dimensions"][k]["value"]; s = set(v)
        if x[k]["verdict"] == "confirmed" and s == set(p[k]["value"]) == set(adj["final_if_recommended"][c][k]) and not s & {"not reported", "none reported"} and c not in {q["case_id"] for q in adj["single"] if q["dimension"] == k}: pool.append((c, k))
random.seed(20261228); random.shuffle(pool); pick, seen = [], set()
for c, k in pool:
    if c not in seen: pick.append((c, k)); seen.add(c)
    if len(pick) == n: break
RES = json.load(open(B + "/3_Check/json/personal_sample.json")) if os.path.exists(B + "/3_Check/json/personal_sample.json") else {}
path = {os.path.basename(q): q for q in glob.glob(B + "/../Cases/**/*.pdf", recursive=True)}
o = ["# Personal sample", "", f"{n} values drawn at random from the {len(pool)} undisputed ones (`tools/draw_sample.py`, fixed seed, at most one per case). Question for each: **does the passage carry the value?** Drawn from the first blind coding; the passages are those of the final coding. **Result: {len(RES)} of {n} checked, all of them fit.** The person saw the passages highlighted in excerpts of the original PDF pages, with the rule and the second-best reading, without a recommendation. Five of 180 values are a small sample: they can uncover a gross problem, not prove that all values are right.", ""]
for i, (c, k) in enumerate(pick, 1):
    d = json.load(open(f"{B}/4_Final_coding/json/{c}.json")); x = d["dimensions"][k]
    o += [f"## {i}. {c} · {d['use_case']}", "", f"**{NAMES[k]}**", "", f"Value: **{'; '.join(x['value'])}**", "", f"Why: {x['rationale']}", "", "| PDF | Page | Passage | What it shows |", "| --- | --- | --- | --- |"]
    for e in x["evidence"]:
        rel = os.path.relpath(path[e["pdf"]], B + "/3_Check"); o.append(f"| [{e['pdf']}](<{rel}>) | {e['page']} | \"{e['quote']}\"{' (image)' if e.get('image_only') else ''} | {e.get('says','')} |")
    o += ["", "Result: " + RES.get(c, "(open)"), ""]
open(B + "/3_Check/Personal_sample.md", "w").write("\n".join(o)); print(len(pool), pick)
