#!/usr/bin/env python3
"""Counts for the cross-case analysis, computed from 4_Final_coding/json. No count is made by hand.
Usage:
  count.py matrix                      one row per case, all dimensions
  count.py grid                        areas x dimensions
  count.py dim <field>                 one dimension or profile field, with the cases
  count.py cross <field> <field>       two fields crossed, with the cases
Options (after the command):
  --without 01-REWE,03-JD.com          leave cases out
  --drop-flag "U4 inferred"            leave out cases that carry this flag in one of the counted dimensions
  --drop-low                           leave out cases with low confidence in one of the counted dimensions
  --areas 1,2                          only these areas
  --data <folder>                      folder with the JSON files
Fields: T1 T2 U1 U2 U3 U4 C1 C2 C4, profile fields (genai, trigger_type, reported_impact, ...), area, evidence (independent / none), sources."""
import json, glob, os, sys
DIM = ["T1","T2","U1","U2","U3","U4","C1","C2","C4"]
ORDER = {"T1":["Recognize","Analyze and explain","Predict","Recommend and optimize","Generate and converse","Act physically"],"T2":["In-house","Acquired","Co-development","Vendor product","not reported"],
 "U1":["Customers","Front-line staff","Specialists and planners","Suppliers and partners","No direct user"],"U2":["AI informs","AI drafts or proposes, human decides","AI acts, human supervises or overrides","AI acts without review","not reported"],
 "U3":["Pilot","Partial rollout","Live at scale","Scaled back or stopped","not reported"],"U4":["Automation","Hyper-personalization","Complementarity of people and AI","Innovation","Selling data"],
 "C1":["No direct work change","Task level","Internal integration","Process level","Network redesign","Offering and business model","not reported"],
 "C2":["Tasks shift within roles","Redeployment and reskilling","New roles","none reported"],
 "C4":["Dedicated AI unit","Cross-functional or partner team","Governance rules","Training and enablement","Data and system foundation","Changed performance criteria and incentives","none reported"]}
a = sys.argv[1:]; opt = {}; pos = []
i = 0
while i < len(a):
    if a[i] == "--drop-low": opt["low"] = True
    elif a[i].startswith("--"): opt[a[i][2:]] = a[i+1]; i += 1
    else: pos.append(a[i])
    i += 1
if not pos: sys.exit(__doc__)
folder = opt.get("data") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "4_Final_coding", "json")
CASES = {}
for f in sorted(glob.glob(os.path.join(folder, "*.json"))): d = json.load(open(f, encoding="utf-8")); CASES[d["case_id"]] = d
def val(d, k):
    if k in DIM: return d["dimensions"][k]["value"]
    if k == "area": return ["Area " + d["case_id"][1]]
    if k == "sources": return [str(len(d["sources"]))]
    if k == "evidence": return ["at least one independent source" if any(s.get("independent") for s in d["sources"]) else "no independent source"]
    v = d["profile"][k]["value"]; return v if isinstance(v, list) else [str(v)]
def keep(c, ks):
    d = CASES[c]
    if c in opt.get("without", "").split(","): return False
    if "areas" in opt and c[1] not in opt["areas"].split(","): return False
    for k in ks:
        if k in DIM:
            if "drop-flag" in opt and any(opt["drop-flag"].lower() in x.lower() for x in d["dimensions"][k].get("flags") or []): return False
            if opt.get("low") and d["dimensions"][k].get("confidence") == "low": return False
    return True
def vals(k, cs):
    s = {v for c in cs for v in val(CASES[c], k)}; o = ORDER.get(k)
    return [v for v in o if v in s] if o else sorted(s)
cmd = pos[0]; ks = pos[1:]; cs = [c for c in CASES if keep(c, ks)]
out = [c for c in CASES if c not in cs]
print(f"n = {len(cs)} cases" + (f" (left out: {', '.join(out)})" if out else "") + "\n")
if cmd == "matrix":
    print("| Case | " + " | ".join(DIM) + " |\n|" + " --- |" * 10)
    for c in cs: print(f"| {c} | " + " | ".join("; ".join(val(CASES[c], k)) for k in DIM) + " |")
elif cmd == "grid":
    ar = sorted({c[1] for c in cs})
    print("| Dimension | Value | " + " | ".join(f"Area {x} (n={sum(c[1]==x for c in cs)})" for x in ar) + f" | All (n={len(cs)}) |\n|" + " --- |" * (len(ar)+3))
    for k in DIM:
        for v in ORDER[k]:
            h = [sum(v in val(CASES[c], k) for c in cs if c[1] == x) for x in ar]
            print(f"| {k} | {v} | " + " | ".join(str(x) if x else "–" for x in h) + f" | {sum(h)} |")
elif cmd == "dim":
    print(f"| {ks[0]} | Cases | Which |\n| --- | --- | --- |")
    for v in vals(ks[0], cs): h = [c for c in cs if v in val(CASES[c], ks[0])]; print(f"| {v} | {len(h)} of {len(cs)} | {', '.join(h)} |")
elif cmd == "cross":
    x, y = ks; Y = vals(y, cs)
    print(f"| {x} \\ {y} | " + " | ".join(Y) + " | Cases |\n|" + " --- |" * (len(Y)+2))
    for v in vals(x, cs):
        r = [c for c in cs if v in val(CASES[c], x)]
        print(f"| {v} | " + " | ".join((lambda h: f"{len(h)}: {', '.join(h)}" if h else "–")([c for c in r if w in val(CASES[c], y)]) for w in Y) + f" | {len(r)} |")
else: sys.exit(__doc__)
