#!/usr/bin/env python3
"""Search the Game & Product Design Skills (AI Kit Edition) catalogs.

Usage:
  python3 search.py "<query>" [--domain tactics|psychology|economy|polish|maps|3d|garment] [-n 3] [--json] [--full]
  python3 search.py --list-domains [--json]
  python3 search.py --domain polish --list

Standard library only. Ranks rows with BM25 over every text column.
"""
import argparse
import csv
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

DOMAINS = {
    "tactics": ("product-game-tactics.csv", "Product & Game Tactics", "Tactic Name", "product-strategy"),
    "psychology": ("product-psychology-principles.csv", "Product Psychology Principles", "Principle Name", "product-strategy"),
    "economy": ("game-economy-mechanics.csv", "Game Economy Mechanics", "Mechanic Name", "game-design"),
    "polish": ("game-polish-feel.csv", "Game Polish & Feel", "Trick Name", "game-design"),
    "maps": ("game-design-maps.csv", "Game Design Maps", "Map Name", "game-design"),
    "3d": ("realistic-3d-prompting.csv", "Realistic 3D Studio Prompting", "Step Name", "motion-3d"),
    "garment": ("garment-cloth-pipeline.csv", "Garment & Cloth Simulation Pipeline", "Step Name", "motion-3d"),
}
SUMMARY_COLS = ["Slide Summary", "Guide Summary", "What It Does", "Keywords"]


def tokens(text):
    return re.findall(r"[a-z0-9]+", (text or "").lower())


def load(domain):
    fn = DOMAINS[domain][0]
    with open(os.path.join(DATA, fn), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def bm25(query, docs, k1=1.5, b=0.75):
    q = tokens(query)
    toks = [tokens(d) for d in docs]
    n = len(docs)
    avg = sum(len(t) for t in toks) / max(n, 1)
    df = {}
    for t in toks:
        for w in set(t):
            df[w] = df.get(w, 0) + 1
    scores = []
    for t in toks:
        s = 0.0
        for w in q:
            if w not in df:
                continue
            tf = t.count(w)
            idf = math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5))
            s += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * len(t) / max(avg, 1)))
        scores.append(s)
    return scores


def detect_domain(query):
    best, best_score = None, -1.0
    for d in DOMAINS:
        rows = load(d)
        sc = max(bm25(query, [" ".join(r.values()) for r in rows]) or [0])
        if sc > best_score:
            best, best_score = d, sc
    return best


def summary(row):
    for c in SUMMARY_COLS:
        if row.get(c):
            return row[c]
    return ""


def main():
    ap = argparse.ArgumentParser(description="Search game and product design catalogs.")
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--domain", "-d", choices=sorted(DOMAINS))
    ap.add_argument("-n", "--max-results", type=int, default=3)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--full", action="store_true", help="print every column of each match")
    ap.add_argument("--list", action="store_true", help="list all entries of --domain")
    ap.add_argument("--list-domains", action="store_true")
    a = ap.parse_args()

    if a.list_domains:
        out = [{"domain": d, "title": v[1], "entries": len(load(d)), "category": v[3]} for d, v in DOMAINS.items()]
        if a.json:
            print(json.dumps(out, indent=2))
        else:
            for o in out:
                print(f"{o['domain']:<11} {o['entries']:>3}  {o['title']}  ({o['category']})")
        return

    if a.list:
        if not a.domain:
            sys.exit("--list needs --domain")
        rows = load(a.domain)
        name = DOMAINS[a.domain][2]
        if a.json:
            print(json.dumps([{ "name": r.get(name), "summary": summary(r)} for r in rows], indent=2))
        else:
            for r in rows:
                print(f"{r.get('No', ''):>3}. {r.get(name)}")
        return

    if not a.query:
        ap.print_help()
        return

    domain = a.domain or detect_domain(a.query)
    rows = load(domain)
    scores = bm25(a.query, [" ".join(r.values()) for r in rows])
    ranked = sorted(zip(scores, rows), key=lambda x: -x[0])
    hits = [(s, r) for s, r in ranked if s > 0][: max(1, a.max_results)]
    name = DOMAINS[domain][2]

    if a.json:
        res = []
        for s, r in hits:
            item = dict(r) if a.full else {"name": r.get(name), "summary": summary(r),
                                           "how_to_build": r.get("How To Build", ""),
                                           "common_mistake": r.get("Common Mistake", ""),
                                           "ethical_guardrail": r.get("Ethical Guardrail", r.get("Ethical Guardrail (Synthesis)", ""))}
            item["score"] = round(s, 3)
            res.append(item)
        print(json.dumps({"domain": domain, "query": a.query, "results": res}, indent=2, ensure_ascii=False))
        return

    print(f"Domain: {domain} ({DOMAINS[domain][1]}) | Query: {a.query}" + ("" if a.domain else " | domain auto-detected"))
    if not hits:
        print("No match. Try fewer or different words, or --list-domains.")
        return
    for i, (s, r) in enumerate(hits, 1):
        print(f"\n[{i}] {r.get(name)}")
        if a.full:
            for k, v in r.items():
                if v:
                    print(f"  {k}: {v}")
        else:
            print(f"  Summary: {summary(r)}")
            for label, col in [("How to build", "How To Build"), ("Common mistake", "Common Mistake")]:
                if r.get(col):
                    print(f"  {label}: {r[col]}")
            g = r.get("Ethical Guardrail") or r.get("Ethical Guardrail (Synthesis)")
            if g:
                print(f"  Ethical guardrail: {g}")


if __name__ == "__main__":
    main()
