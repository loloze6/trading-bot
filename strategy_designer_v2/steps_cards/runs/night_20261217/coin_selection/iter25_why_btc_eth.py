"""Iteration 25: why does v8 earn more on BTC and ETH? Book by book, by side, and in the market's falls.

From 2022 and on 2016-2021 (the explore half), v8's 15 books on BTC and ETH against the 17 other tested coins:
(1) per book: the book's Sharpe on the coins of each group (each coin's weighted book return, before costs, averaged
    over the group's coins day by day), and its points per coin;
(2) by side: points per coin from long and from short positions;
(3) on the days the market (the mean of the readable coins) fell more than 3 %: points per coin per group.

Coins read: the tested 19 (non-final). Years: 2016-2026-08.
Why this cannot leak: a description of finished records; chooses nothing.
"""
import json
import sys
import numpy as np
import pandas as pd
import cslib as lib
import iter2_traits as it

sys.path.insert(0, str(lib.HERE.parents[4] / "live_preparation/coin_choice/helper"))
import backtest as bt  # noqa: E402

cd, weights = bt.coin_days("v8", lib.POOL_TESTED)
cd["day"] = pd.to_datetime(cd.day)
cd["c"] = cd.coin.str[:-3]
cd["grp"] = np.where(cd.c.isin(["BTC", "ETH"]), "BTC+ETH", "other 17")
cd["g"] = cd.book.map(weights) * (cd.ret + cd.turn * cd.c.map(bt.engine_cost))
M = it.M
cd["mkt"] = cd.day.map(M)
sh = lambda s: round(float(s.mean() / s.std() * np.sqrt(365)), 2) if s.std() > 0 and len(s) > 60 else None
out = {}
for part, q in (("2016-2021", cd.day < "2022-01-01"), ("from 2022", cd.day >= "2022-01-01")):
    x = cd[q]
    books = {}
    for b, y in x.groupby("book"):
        row = {}
        for grp, z in y.groupby("grp"):
            d = z.groupby("day").g.mean()
            row[grp] = sh(d)
            row[grp + " pts/coin/yr"] = round(float(z.groupby("c").g.sum().mean() / (z.day.nunique() / 365) * 100), 2)
        books[b.split("__", 1)[1][:45] + " " + b.rsplit("_", 1)[1]] = row
    side = {}
    for (grp, s), z in x[x.prev_pos.fillna(0) != 0].assign(s=lambda t: np.where(t.prev_pos > 0, "long", "short")).groupby(["grp", "s"]):
        side[f"{grp} {s}"] = round(float(z.groupby("c").g.sum().mean() / (x.day.nunique() / 365) * 100), 2)
    falls = {}
    for grp, z in x[x.mkt < -0.03].groupby("grp"):
        falls[grp] = round(float(z.groupby("c").g.sum().mean() / (x.day.nunique() / 365) * 100), 2)
    tot = {grp: sh(z.groupby("day").g.mean()) for grp, z in x.groupby("grp")}
    out[part] = {"sharpe_by_group": tot, "by_book": books, "points_per_coin_per_year_by_side": side,
                 "points_per_coin_per_year_on_market_falls_over_3pct": falls}
    print(part, "Sharpe", tot, "| side", side, "| falls", falls)
    print(pd.DataFrame(books).T.to_string())
(lib.HERE / "iter25_why_btc_eth.json").write_text(json.dumps(out, indent=1, default=str))
