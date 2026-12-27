#!/usr/bin/env python3
"""Split a red-team sample (work/redteam-r<N>.json) into audit parts.

Usage: python3 work/split_redteam.py work/redteam-r2.json work/redteam-r2-parts
Writes PATH.md (human list) and PATH.json ({part: [unit lines]}). Order inside a
type is the sample's own order (sorted by path), so parts are contiguous slices.
"""
import json, math, sys

SIZE = {"source-note": 20, "model-card": 7, "claim": 6, "case": 2}
PREFIX = {"source-note": "L", "model-card": "C", "claim": "K", "case": "S"}

def line(u):
    s = f"`{u['path']}`"
    if u.get("id"):
        s += f" {u['id']}"
    if u.get("label"):
        s += f": {u['label']}"
    return s

def main(src, out):
    data = json.load(open(src))
    by = {}
    for u in data["sample"]:
        by.setdefault(u["type"], []).append(u)
    parts = {}
    for t, pre in PREFIX.items():
        us = by.get(t, [])
        n = max(1, math.ceil(len(us) / SIZE[t]))
        per = math.ceil(len(us) / n)
        for i in range(n):
            parts[f"{pre}{i+1}"] = [line(u) for u in us[i*per:(i+1)*per]]
    fr = by.get("frontier", [])
    parts["F1"] = ["`synthesis/unified-model.md`"]
    parts["F2"] = ["`frontier/review.md`"]
    rest = [u for u in fr if u["path"] != "frontier/review.md"]
    half = math.ceil(len(rest) / 2)
    parts["F3"] = [line(u) for u in rest[:half]]
    parts["F4"] = [line(u) for u in rest[half:]]
    mm = by.get("mind", []) + by.get("playbook", []) + by.get("methods", [])
    half = math.ceil(len(mm) / 2)
    parts["M1"] = [line(u) for u in mm[:half]]
    parts["M2"] = [line(u) for u in mm[half:]]
    ar = by.get("application-row", [])
    parts["A1"] = [line(u) for u in ar]
    eq = by.get("exam-question", [])
    half = math.ceil(len(eq) / 2)
    parts["A2"] = [line(u) for u in eq[:half]]
    parts["A3"] = [line(u) for u in eq[half:]]
    parts = {k: v for k, v in parts.items() if v}
    total = sum(len(v) for v in parts.values())
    assert total == len(data["sample"]), (total, len(data["sample"]))
    md = [f"# Red-team round parts", "", f"Sample: `{src}`, seed {data['seed']}, {total} units, {len(parts)} parts. One skeptic per part.", ""]
    for k, v in parts.items():
        md += [f"## {k} ({len(v)})", ""] + [f"- {x}" for x in v] + [""]
    open(out + ".md", "w").write("\n".join(md))
    json.dump(parts, open(out + ".json", "w"), indent=1)
    print(f"{total} units in {len(parts)} parts: " + ", ".join(f"{k}={len(v)}" for k, v in parts.items()))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
