#!/usr/bin/env python3
"""Compares the final coding of this analysis with the group's draft coding (00_Framework/2_Coding/Coding_results.csv)."""
import json, glob, os, csv, collections
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); K = ["T1","T2","U1","U2","U3","U4","C1","C2","C4"]; MULTI = {"U4","C2","C4"}
G = {r["case_id"]: r for r in csv.DictReader(open(B + "/../00_Framework/2_Coding/Coding_results.csv", encoding="utf-8-sig"))}
def load(d): return {os.path.basename(f)[:-5]: json.load(open(f))["dimensions"] for f in sorted(glob.glob(f"{B}/{d}/json/*.json"))}
F, S1 = load("4_Final_coding"), load("2_Coding"); assert set(F) == set(G)
g = lambda c, k: frozenset(v.strip() for v in G[c][k].split(";") if v.strip()); f = lambda X, c, k: frozenset(X[c][k]["value"]); n = len(F)
def kappa(a, b):
    ca, cb = collections.Counter(a), collections.Counter(b); pe = sum(ca[v]*cb[v] for v in ca)/n**2; return (sum(x == y for x, y in zip(a, b))/n - pe)/(1 - pe)
print("| Dimension | First blind coding = group | Final coding = group | Cohen's kappa (final, exclusive dimensions) |\n| --- | --- | --- | --- |"); t1 = t2 = 0
for k in K:
    a, b, h = [f(S1, c, k) for c in F], [f(F, c, k) for c in F], [g(c, k) for c in F]; x, y = sum(p == q for p, q in zip(a, h)), sum(p == q for p, q in zip(b, h)); t1 += x; t2 += y
    print(f"| {k} | {x} of {n} | {y} of {n} | {'–' if k in MULTI else f'{kappa(b, h):.2f}'} |")
print(f"| All | {t1} of {9*n} ({100*t1/(9*n):.0f}%) | {t2} of {9*n} ({100*t2/(9*n):.0f}%) | |\n\n## Differences\n\n| Case | Dimension | Group (draft) | This analysis (final) | First blind coding |\n| --- | --- | --- | --- | --- |")
j = lambda s: "; ".join(sorted(s))
for c in F:
    for k in K:
        if g(c, k) != f(F, c, k): print(f"| {c} | {k} | {j(g(c,k))} | {j(f(F,c,k))} | {'same as final' if f(S1,c,k)==f(F,c,k) else j(f(S1,c,k))} |")

# The main findings, recounted with both codings
def prof(c, k): return json.load(open(f"{B}/4_Final_coding/json/{c}.json"))["profile"][k]["value"]
IND = {c: any(s.get("independent") for s in json.load(open(f"{B}/4_Final_coding/json/{c}.json"))["sources"]) for c in F}
HI = {"Process level", "Network redesign", "Offering and business model"}; ACT = {"AI acts, human supervises or overrides", "AI acts without review"}; SOFT = {"AI informs", "AI drafts or proposes, human decides"}
def frac(v, a, b): r = [c for c in F if a(c)]; return f"{sum(b(c) for c in r)} of {len(r)}"
def rows(v, ch, ind):
    has = lambda k, s: lambda c: bool(v(c, k) & s); P = has("C1", {"Process level"})
    return [("1 Process level where the output takes effect by default, against where the AI informs or proposes", frac(v, has("U2", ACT), P) + " against " + frac(v, has("U2", SOFT), P)),
     ("2 Process level with AI for employees, against AI for customers", frac(v, has("U1", {"Front-line staff", "Specialists and planners"}), P) + " against " + frac(v, has("U1", {"Customers"}), P)),
     ("3 Process level with vendor products, against all others", frac(v, has("T2", {"Vendor product"}), P) + " against " + frac(v, lambda c: "Vendor product" not in v(c, "T2"), P)),
     ("4 Tasks shift; new roles; none reported", "; ".join(str(sum(x in v(c, "C2") for c in F)) for x in ("Tasks shift within roles", "New roles", "none reported"))),
     ("5 Data and system foundation at process level or beyond, against task level", frac(v, has("C1", HI), has("C4", {"Data and system foundation"})) + " against " + frac(v, has("C1", {"Task level"}), has("C4", {"Data and system foundation"}))),
     ("6 Dedicated AI unit with owned AI, against vendor products and co-development", frac(v, has("T2", {"In-house", "Acquired"}), has("C4", {"Dedicated AI unit"})) + " against " + frac(v, has("T2", {"Vendor product", "Co-development"}), has("C4", {"Dedicated AI unit"}))),
     ("8 No challenge named without an independent source, against with one", frac(v, lambda c: not ind(c), lambda c: "none reported" in ch(c)) + " against " + frac(v, ind, lambda c: "none reported" in ch(c)))]
A = rows(lambda c, k: f(F, c, k), lambda c: prof(c, "main_challenge"), lambda c: IND[c]); H = rows(g, lambda c: G[c]["main_challenge"], lambda c: int(G[c]["independent_sources"] or 0) > 0)
print("\n## Do the main findings hold with the group's codes?\n\nFinding 7 rests on reading, not on counts.\n\n| Finding | This analysis | Group's draft codes |\n| --- | --- | --- |")
for (a, x), (_, y) in zip(A, H): print(f"| {a} | {x} | {y} |")
