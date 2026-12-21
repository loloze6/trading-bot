"""Iteration 38: what C2 would hold if built today (all 32 windows, the register's kinds: today every verdict is read on
years before the live ones), against v8 (live) and v24, by name; and one rebuild showing why both changes are needed:
today's rules, the pool alone (A2's books, brief order), the largest set alone (paying pool), C2.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter38_today.py

Descriptive (nothing judged). Why this cannot leak: it reads finished common records; the final coins are never read.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter8_four_splits as I8, iter12_min_degree as I12, iter37_lookahead_solid as I37  # noqa: E402
import combine as cb  # noqa: E402

HERE = Path(__file__).resolve().parent
W = F.W_ALL
ALL = F.pool(("paying", "confirmed")); PAY = set(F.pool(("paying",))); WIDE = set(ALL)
if __name__ == "__main__":
    aP, bP = I37.admitted(ALL, W, PAY); aW, bW = I37.admitted(ALL, W, WIDE)
    sets = {"today's rules (brief, paying)": I8.chosen_of(aP, bP, W), "pool alone (A2 added, brief)": I8.chosen_of(aW, bW, W),
            "largest set alone (paying)": I37.largest_set(aP, bP, W), "C2 (A2 added, largest set)": I37.largest_set(aW, bW, W)}
    v8 = {b["key"]: b["weight"] for b in json.loads((F.up.PORTFOLIOS / "v8" / "portfolio.json").read_text())["books"]}
    v24 = {b["key"]: b["weight"] for b in json.loads((F.up.PORTFOLIOS / "v24" / "portfolio.json").read_text())["books"]}
    c2 = sets["C2 (A2 added, largest set)"]
    w5 = I8.weights(c2, bW, "R5", W); we = I8.weights(c2, bW, "ERC", W)
    rows = [{"book": F.short(k), "kind": F.ROWS[k]["kind"], "side": F.ROWS[k].get("side"), "rule 5": round(w5[k], 4),
             "ERC share": round(we[k], 4), "in v8": k in v8, "in v24": k in v24,
             "in today's rules": k in sets["today's rules (brief, paying)"], "in the pool alone": k in sets["pool alone (A2 added, brief)"]} for k in sorted(c2, key=lambda x: -we[x])]
    pd.DataFrame(rows).to_csv(HERE / "iter38_c2_today_books.csv", index=False)
    res = {"set sizes": {n: len(s) for n, s in sets.items()},
           "C2 against v8": {"enter": sorted(F.short(k) for k in c2 if k not in v8), "leave": sorted(F.short(k) for k in v8 if k not in c2), "kept": len(set(c2) & set(v8))},
           "C2 against v24": {"enter": sorted(F.short(k) for k in c2 if k not in v24), "leave": sorted(F.short(k) for k in v24 if k not in c2), "kept": len(set(c2) & set(v24))},
           "v8 books no longer in the register": [F.short(k) for k in v8 if k not in F.ROWS]}
    T, PA, C = set(sets["today's rules (brief, paying)"]), set(sets["pool alone (A2 added, brief)"]), set(c2)
    res["pool alone: A2 books that take the place of a paying book held by today's rules"] = sorted(F.short(k) for k in PA - T if F.ROWS[k]["kind"] == "confirmed")
    res["pool alone: today's books it loses"] = sorted(F.short(k) for k in T - PA)
    res["C2: A2 books held"] = sorted(F.short(k) for k in C if F.ROWS[k]["kind"] == "confirmed")
    res["C2: A2 books held that are related to none of today's books (new bets)"] = sorted(F.short(k) for k in C if F.ROWS[k]["kind"] == "confirmed" and not any(
        (sh := set(bW[o]) & set(bW[k])) and F.related(o, k, {p for p, _ in sh}, W) for o in T))
    res["C2: today's books it does not keep"] = sorted(F.short(k) for k in T - C)
    print(json.dumps(res, indent=1)); (HERE / "iter38_today.json").write_text(json.dumps(res, indent=1))
