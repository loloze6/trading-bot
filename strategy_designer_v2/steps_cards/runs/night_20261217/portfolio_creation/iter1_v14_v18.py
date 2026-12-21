"""Iteration 1: the v14 -> v18 drop (+80.4 % -> +57.3 % at a 20 % fall), strategy by strategy, on today's common records.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter1_v14_v18.py

Each version's books and weights as stored in its portfolio.json, measured on today's common records (whole, windows
1-18, windows 19-32); then one change at a time between v14 and v18 (047-01.b1 out, 028-04 in, the weights of rule 5);
then each book's own rule-2 inputs (step 5 on the common record, its boxes' t) read on windows 1-18 only.
Why this cannot leak: it reads finished records after the fact and measures stored portfolios; nothing is chosen.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import combine as cb  # noqa: E402

out = {}
P = {v: json.loads((F.up.PORTFOLIOS / v / "portfolio.json").read_text()) for v in ("v12", "v14", "v15", "v16", "v17", "v18", "v24")}
W = {v: {b["key"]: b["weight"] for b in p["books"]} for v, p in P.items()}
base = F.portfolio(W["v24"])
for v in W:
    j = F.judge(F.portfolio(W[v]), base); out[v] = j; print(F.line(v + " as stored", j, len(W[v])))

k047 = next(k for k in W["v14"] if "047-01.b1" in k); k028 = next(k for k in W["v18"] if "028-04" in k)
boxes14 = {b["key"]: [tuple(x.rsplit(" ", 1)) for x in b["boxes"]] for b in P["v14"]["books"]}
boxes18 = {b["key"]: [tuple(x.rsplit(" ", 1)) for x in b["boxes"]] for b in P["v18"]["books"]}
allbox = {**boxes14, **boxes18}
def rw(keys):
    w, _ = cb.rule5({k: allbox[k] for k in keys}); return w
steps = {"v14 books (rule 5 on them)": rw(list(W["v14"])),
         "v14 - 047-01.b1": rw([k for k in W["v14"] if k != k047]),
         "v14 + 028-04": rw(list(W["v14"]) + [k028]),
         "v14 - 047 + 028 (= v18)": rw([k for k in W["v14"] if k != k047] + [k028]),
         "v18 - 028-04": rw([k for k in W["v18"] if k != k028])}
for n, w in steps.items():
    j = F.judge(F.portfolio(w), base); out[n] = j; print(F.line(n, j, len(w)))

print("\nThe two books that differ, each alone (weight 1), and their rule-2 inputs read on windows 1-18 / all:")
for k in (k047, k028):
    for name, ws in (("1-18", F.W_FIRST), ("all", F.W_ALL)):
        r = F.read_book(k, ws)
        print(F.short(k), name, "boxes", [(f"{p} {s}", round(r['cells'][(p, s)]['t'], 2)) for p, s in r["boxes"]])
    print("  step 5 on the common record (whole):", F.step5(k))
    j = F.judge(F.portfolio({k: 1.0})); out["alone " + F.short(k)] = j; print("  ", F.line("alone", j))

print("\nLeave-one-out on v18 (its at-20 % minus without the book, rule 5 on the rest), by half:")
import pandas as pd
contrib = {}
for k in list(W["v18"]):
    w = rw([x for x in W["v18"] if x != k]); j = F.judge(F.portfolio(w))
    contrib[F.short(k)] = {h: round(out["v18"][h]["at_20"] - j[h]["at_20"], 3) for h in ("whole", "first", "second")}
print(pd.DataFrame(contrib).T.sort_values("whole").to_string())
out["v18 leave-one-out (v18 minus without it, at a 20 % fall)"] = contrib
(Path(__file__).resolve().parent / "iter1_v14_v18.json").write_text(json.dumps(out, indent=1, default=str))
