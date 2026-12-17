"""Iteration 27: the 18 venue coins against the tested coins on all of v8's 15 books (iteration 16 used the 11 daily).

Each coin's day = the books' weighted returns, the engine's costs added back, minus the coin's measured cost on the
traded share (as build_coin_days.py). A venue coin counts only when every book has its record. Each venue coin's
Sharpe from 2022 ranked among the 19 tested coins' Sharpes on its own days (percentile); luck: uniform percentiles.

Coins read: the tested 19 (non-final), the 18 venue coins (MANA in the universe; the others outside). 2022-01 to 2026-08.
Why this cannot leak: finished records judged on their own days; chooses nothing.
"""
import json
import sys
import numpy as np
import pandas as pd
import cslib as lib

HERE = lib.HERE
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS.parents[1] / "live_preparation/coin_choice/helper"))
import backtest as bt  # noqa: E402
import iter16_outside as o  # noqa: E402  (its constants and costs)

weights, rows = bt.version_books("v8")
parts = []
for k in weights:
    d = bt.book_days(HERE / "records_venue18" / rows[k]["run"] / rows[k]["id"], o.VENUE18)
    if d is not None:
        parts.append(d.assign(book=k))
x = pd.concat(parts, ignore_index=True)
x["day"] = pd.to_datetime(x.day)
x = x[x.day >= "2022-01-01"]
x["c"] = x.coin.str[:-3]
books = x.groupby("c").book.nunique()
x["w"] = x.book.map(weights)
x["n"] = x.w * (x.ret + x.turn * x.c.map(bt.engine_cost)) - x.w * x.turn * x.c.map(o.cost)
x["g"] = x.w * (x.ret + x.turn * x.c.map(bt.engine_cost))
T = lib.load()
out = {"books_per_coin": books.to_dict()}
sh = lambda s: float(s.mean() / s.std() * np.sqrt(365)) if len(s) > 180 and s.std() > 0 else np.nan
rng = np.random.default_rng(27)
for col, label, ref in (("g", "before costs", T["gross"]), ("n", "after measured costs", T["net"])):
    D = x.groupby(["day", "c"])[col].sum(min_count=1).unstack()
    per = {}
    for c in o.VENUE18:
        if books.get(c, 0) < len(weights) or c not in D.columns:
            continue
        days = D[c].dropna().index
        s_c = sh(D.loc[days, c])
        r = [sh(ref.reindex(days)[t].dropna()) for t in lib.POOL_TESTED]
        r = np.array([v for v in r if not np.isnan(v)])
        per[c] = {"sharpe": round(s_c, 2), "tested_mean": round(float(r.mean()), 2),
                  "percentile": round(float((np.sum(r < s_c) + 0.5 * np.sum(r == s_c)) / len(r)), 2)}
    if per:
        m = float(np.mean([v["percentile"] for v in per.values()]))
        luck = float((rng.random((10000, len(per))).mean(axis=1) <= m).mean())
        out[label] = {"coins": len(per), "mean_percentile": round(m, 3), "luck": round(luck, 4),
                      "mean_gap": round(float(np.mean([v["sharpe"] - v["tested_mean"] for v in per.values()])), 3), "per_coin": per}
        print(label, {k: v for k, v in out[label].items() if k != "per_coin"})
(HERE / "iter27_venue_full.json").write_text(json.dumps(out, indent=1, default=str))
