#!/usr/bin/env python3
"""Agreement between the first blind coding (2_Coding/json) and the checker's own blind coding (3_Check/json/*.phase1.json).
Share of cases with the same value per dimension (non-exclusive dimensions: identical set, and per characteristic); Cohen's kappa for exclusive dimensions."""
import json, glob, os, collections
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
K = ["T1","T2","U1","U2","U3","U4","C1","C2","C4"]; MULTI = {"U4","C2","C4"}
A, P, C = {}, {}, {}
for f in sorted(glob.glob(B + "/2_Coding/json/*.json")):
    c = os.path.basename(f)[:-5]
    A[c] = json.load(open(f))["dimensions"]; P[c] = json.load(open(f"{B}/3_Check/json/{c}.phase1.json"))["dimensions"]; C[c] = json.load(open(f"{B}/3_Check/json/{c}.check.json"))["dimensions"]
n = len(A); tot = 0
print("| Dimension | Same value in both blind codings | Cohen's kappa | Verdicts of the checker: confirmed / evidence weak / disputed |\n| --- | --- | --- | --- |")
for k in K:
    a = [frozenset(A[c][k]["value"]) for c in A]; b = [frozenset(P[c][k]["value"]) for c in A]
    s = sum(x == y for x, y in zip(a, b)); tot += s
    if k in MULTI: kap = "–"
    else:
        ca, cb = collections.Counter(a), collections.Counter(b); pe = sum(ca[v] * cb[v] for v in ca) / n**2; kap = f"{(s/n - pe)/(1 - pe):.2f}"
    v = collections.Counter(C[c][k]["verdict"] for c in A)
    print(f"| {k} | {s} of {n} | {kap} | {v['confirmed']} / {v['evidence weak']} / {v['disputed']} |")
print(f"| All | {tot} of {n*9} ({100*tot/(n*9):.0f}%) | | |\n")
for c in A:
    for k in K:
        x = C[c][k]
        if x["verdict"] != "confirmed" or set(A[c][k]["value"]) != set(P[c][k]["value"]): print(f"- {c} {k} [{x['verdict']}]: coder {A[c][k]['value']} · checker blind {P[c][k]['value']} · recommended {x['recommended']}")
