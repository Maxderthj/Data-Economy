#!/usr/bin/env python3
"""Checks a coding JSON: allowed values, one value in exclusive dimensions, and every quote against the PDF text.
Usage: validate.py <coding.json> <folder with the PDFs>"""
import json, sys, os, re, subprocess, unicodedata, difflib, functools

ALLOWED = {
 "T1": ["Recognize","Analyze and explain","Predict","Recommend and optimize","Generate and converse","Act physically"],
 "T2": ["In-house","Acquired","Vendor product","Co-development","not reported"],
 "U1": ["Customers","Front-line staff","Specialists and planners","Suppliers and partners","No direct user"],
 "U2": ["AI informs","AI drafts or proposes, human decides","AI acts, human supervises or overrides","AI acts without review","not reported"],
 "U3": ["Pilot","Partial rollout","Live at scale","Scaled back or stopped","not reported"],
 "U4": ["Automation","Hyper-personalization","Complementarity of people and AI","Innovation","Selling data"],
 "C1": ["No direct work change","Task level","Internal integration","Process level","Network redesign","Offering and business model","not reported"],
 "C2": ["Tasks shift within roles","Redeployment and reskilling","New roles","none reported"],
 "C4": ["Dedicated AI unit","Cross-functional or partner team","Governance rules","Training and enablement","Data and system foundation","Changed performance criteria and incentives","none reported"],
}
MULTI = {"U4","C2","C4"}
OUT = ["cost and efficiency","revenue and sales","customer engagement and experience","availability and forecast quality","waste and sustainability","employee productivity","not reported"]
PROFILE = {
 "data_basis_origin": ["own","partner","third-party","not reported"], "genai": ["yes","no","not reported"],
 "segment": None, "country": None, "scale_outlook": None,
 "trigger_type": ["volume or capacity pressure","manual effort","customer experience gap","technology limitation","cost or loss","strategic pressure","not reported"],
 "intended_outcome": OUT, "reported_impact": OUT,
 "main_challenge": ["data quality and integration","privacy, regulation and trust","accuracy and reliability","employee acceptance and skills","cost, ROI and scalability","vendor dependence","bias and appropriateness","silos and coordination","strain and monitoring of staff","none reported"],
 "customer_role": ["takes over tasks","co-creates or customizes","unchanged or no customer part","not reported"],
 "workforce_effect": ["fewer jobs, hires or working hours","kept, staff redeployed","more jobs","not reported"],
 "direction_of_work_change": ["toward judgment, empathy and advice","toward technical and data work","toward narrower, paced or monitored work","in several directions","not reported"],
}

def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("\u00ad", "")
    s = re.sub(r"[-\u2010\u2011]\s*\n\s*", "", s)
    s = re.sub(r"[^\w%&€$.,]+", " ", s.lower())
    return re.sub(r"[\s.,]+", " ", s).strip()

@functools.lru_cache(None)
def pages(path):
    res = []
    for opt in ([], ["-layout"]):
        t = subprocess.run(["pdftotext", *opt, path, "-"], capture_output=True, text=True).stdout
        res.append([norm(p) for p in t.split("\f")])
    return res

def find(path, page, quote):
    q = norm(quote)
    parts = [p for p in (norm(x) for x in re.split(r"\[?(?:\.\.\.|…)\]?", quote)) if p]
    variants = pages(path)
    for v in variants:
        if 0 < page <= len(v) and all(p in v[page-1] for p in parts): return "ok"
    for v in variants:
        for i, t in enumerate(v):
            if all(p in t for p in parts): return f"on page {i+1}, not {page}"
    best = 0
    for v in variants:
        for t in v:
            w = t.split(); n = len(q.split())
            for i in range(max(1, len(w)-n+1)):
                r = difflib.SequenceMatcher(None, " ".join(w[i:i+n]), q).ratio()
                best = max(best, r)
    return f"not found (best match {best:.2f})"

def main(jf, folder):
    d = json.load(open(jf, encoding="utf-8")); err, warn, ok = [], [], 0
    ev = []
    for k, allowed in ALLOWED.items():
        x = d.get("dimensions", {}).get(k)
        if not x: err.append(f"{k}: missing"); continue
        v = x.get("value")
        if not isinstance(v, list) or not v: err.append(f"{k}: value must be a non-empty list"); continue
        for a in v:
            if a not in allowed: err.append(f"{k}: value not allowed: {a!r}")
        if k not in MULTI and len(v) != 1: err.append(f"{k}: exclusive, needs exactly one value")
        gap = any(a in ("not reported", "none reported") for a in v)
        if gap and len(v) > 1: err.append(f"{k}: gap value cannot be combined")
        if not gap and not x.get("evidence"): err.append(f"{k}: value without evidence")
        ev += [(k, e) for e in x.get("evidence", [])]
    if "profile" in d:
        for k, allowed in PROFILE.items():
            x = d["profile"].get(k)
            if not x: err.append(f"profile {k}: missing"); continue
            if allowed:
                v = x.get("value"); v = v if isinstance(v, list) else [v]
                for a in v:
                    if a not in allowed: err.append(f"profile {k}: value not allowed: {a!r}")
            ev += [(k, e) for e in x.get("evidence", []) or []]
        pdfs = {f for f in os.listdir(folder) if f.lower().endswith(".pdf")}
        listed = {s.get("pdf") for s in d.get("sources", [])}
        for f in pdfs - listed: err.append(f"sources: PDF not listed: {f}")
    for k, e in ev:
        p = os.path.join(folder, e.get("pdf", ""))
        if not os.path.isfile(p): err.append(f"{k}: PDF not found: {e.get('pdf')}"); continue
        q = e.get("quote", "")
        if not q: continue
        if len(q.split()) > 12: warn.append(f"{k}: quote longer than 10 words: {q!r}")
        if e.get("image_only"): warn.append(f"{k}: image-only quote, check by eye: {q!r} (p. {e.get('page')})"); continue
        r = find(p, int(e.get("page", 0)), q)
        if r == "ok": ok += 1
        elif r.startswith("on page"): err.append(f"{k}: quote {q!r} stands {r}")
        else: err.append(f"{k}: quote {q!r} {r} in {e.get('pdf')}")
    for w in warn: print("WARNING", w)
    for e in err: print("ERROR", e)
    print(f"{os.path.basename(jf)}: {ok} quotes verified, {len(err)} errors, {len(warn)} warnings")
    return 1 if err else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
