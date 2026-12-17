"""Iteration 7: where does the gap between the 9 replay coins and the tested coins sit?

On the same days (from 2023-09-02, when all 9 have a record, to 2026-08-31):
(1) v8's Sharpe before costs per coin; the mean of each group; the luck figure: the gap's percentile among 2,000 random
    splits of the 28 coins into groups of 9 and 19.
(2) by book: each book's return on the coin (its weighted return, before costs), averaged over the group's coins day by
    day, its Sharpe; for the tested and the new coins.
(3) by data source of the new coins (Kraken archive: ALICE ARB BAT ICP PAXG QNT; Binance spot: AXS CFX; Kraken futures:
    APT), and by the coin's Kraken spot traded value (thin or not) and its age at 2023-09.
(4) by side: the long and the short positions' returns (position at the previous close x the coin's move, as the
    records carry it), per group.

Coins read: the pool (28). Records: build_coin_days.py's sources, by book. Days 2023-09-02 to 2026-08-31.
Why this cannot leak: a description of finished records on one span; it chooses nothing.
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import iter2_traits as it

frm, to = pd.Timestamp("2023-09-02"), pd.Timestamp("2026-09-01")
T = it.T
G = T["gross"]
G = G[(G.index >= frm) & (G.index < to)][lib.POOL]
sh = lambda x: float(x.mean() / x.std() * np.sqrt(365))
per = {c: sh(G[c].dropna()) for c in lib.POOL}
S = pd.Series(per)
gap = S[lib.POOL_TESTED].mean() - S[lib.NEW].mean()
rng = np.random.default_rng(7)
null = []
for _ in range(2000):
    p = rng.permutation(lib.POOL)
    null.append(S[p[:19]].mean() - S[p[19:]].mean())
out = {"per_coin_sharpe_before_costs": S.round(2).sort_values().to_dict(),
       "tested_mean": round(S[lib.POOL_TESTED].mean(), 3), "new_mean": round(S[lib.NEW].mean(), 3),
       "gap": round(gap, 3), "luck_share_random_splits_at_or_above": round(float((np.array(null) >= gap).mean()), 4)}

# (2) by book, from the raw coin-days
sys_path = lib.HERE.parents[4] / "live_preparation/coin_choice/helper"
import sys
sys.path.insert(0, str(sys_path))
import backtest as bt  # noqa: E402
cd, weights = bt.coin_days("v8", lib.POOL_TESTED)
tool = pd.read_csv(lib.HERE.parent.parent / "coin_choice_replay/coin_days_tool_records.csv.gz")
tool = tool[tool.coin.isin([c + "USD" for c in lib.NEW]) & tool.book.isin(weights)]
cd = pd.concat([cd.drop(columns="source"), tool.drop(columns="source")], ignore_index=True)
cd["day"] = pd.to_datetime(cd.day)
cd = cd[(cd.day >= frm) & (cd.day < to)]
cd["c"] = cd.coin.str[:-3]
cd["grp"] = np.where(cd.c.isin(lib.NEW), "new", "tested")
cd["g"] = cd.book.map(weights) * (cd.ret + cd.turn * cd.c.map(lambda c: bt.engine_cost(c)))
books = {}
for b, x in cd.groupby("book"):
    row = {}
    for grp, y in x.groupby("grp"):
        d = y.groupby("day").g.mean()
        row[grp] = round(sh(d), 2) if d.std() > 0 else np.nan
        row[grp + "_points"] = round(float(y.groupby("c").g.sum().mean() * 100), 2)
    books[bt.cb.FUNC.name if False else b.split("__", 1)[1][:40]] = row
out["by_book"] = books
# (3) by source
src = {"Kraken archive": ["ALICE", "ARB", "BAT", "ICP", "PAXG", "QNT"], "Binance spot": ["AXS", "CFX"], "Kraken futures": ["APT"]}
out["by_source_mean_sharpe"] = {k: round(S[v].mean(), 3) for k, v in src.items()}
tr = it.traits_at(frm)
out["traits_at_2023_09"] = tr[["follow", "vol", "volume", "age", "costS"]].round(3).to_dict(orient="index")
z = pd.DataFrame({"sharpe": S, "volume": tr.volume, "age": tr.age, "follow": tr.follow})
out["new_vs_tested_traits_mean"] = {g: z.loc[cs].mean().round(3).to_dict() for g, cs in (("tested", lib.POOL_TESTED), ("new", lib.NEW))}
# (4) by side (the record's own: prev_pos sign)
cd["side"] = np.where(cd.prev_pos > 0, "long", np.where(cd.prev_pos < 0, "short", "flat"))
sides = {}
for (grp, side), y in cd[cd.side != "flat"].groupby(["grp", "side"]):
    sides[f"{grp} {side}"] = round(float(y.groupby("c").g.sum().mean() * 100), 2)
out["points_per_coin_by_side"] = sides
(lib.HERE / "iter7_gap.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps({k: v for k, v in out.items() if k not in ("traits_at_2023_09",)}, indent=1))
