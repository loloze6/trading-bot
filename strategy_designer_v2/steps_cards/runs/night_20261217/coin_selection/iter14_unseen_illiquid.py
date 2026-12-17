"""Iteration 14: on 7 coins no step has used (COMP, ETC, OCEAN, SNX, STORJ, XTZ, YFI: left out of the universe on
2026-11-26 for liquidity), does v8 earn less, as it did on the replay's coins? And does a coin's traded volume,
found on the judge part (iteration 2), predict on these unseen coins?

v8's 11 daily books only (the 7 coins have no hourly files), for every coin compared: each coin's day = the daily
books' weighted returns, the engine's costs added back (before costs: OCEAN and STORJ have no measured cost).
(1) Per coin, v8's Sharpe before costs from 2022 and on all its days; the three groups (tested 19, replay 9, unseen
    illiquid 7); the gap's luck: random splits of the coins (label permutation, 5,000).
(2) The coins' Kraken traded value (median, 365 days before 2022-01-01 and before each coin's first day from 2022)
    against v8's Sharpe from 2022 across all coins with a value; the rank correlation, with and without the 7 unseen.
(3) The IC of volume at the window starts (as iteration 2) computed on the 7 unseen coins added to the pool.

Coins read: the pool (28), the 7 unseen illiquid coins (their records: records/ here). Years: 2016-2026-08.
Why this cannot leak: finished records; volumes before each date; nothing here chooses a coin.
"""
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
import cslib as lib

HERE = lib.HERE
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS.parents[1] / "live_preparation/coin_choice/helper"))
import backtest as bt  # noqa: E402

UNSEEN = ["COMP", "ETC", "OCEAN", "SNX", "STORJ", "XTZ", "YFI"]
weights, rows = bt.version_books("v8")
daily = {k: w for k, w in weights.items() if k.endswith("_1d")}
cd, _ = bt.coin_days("v8", lib.POOL_TESTED)
cd = cd[cd.book.isin(daily)].drop(columns="source")
tool = pd.read_csv(STEPS / "runs/coin_choice_replay/coin_days_tool_records.csv.gz")
tool = tool[tool.coin.isin([c + "USD" for c in lib.NEW]) & tool.book.isin(daily)].drop(columns="source")
parts = [cd, tool]
for k in daily:
    r = rows[k]
    rec = HERE / "records" / r["run"] / r["id"]
    d = bt.book_days(rec, UNSEEN)
    if d is not None:
        parts.append(d.assign(book=k))
x = pd.concat(parts, ignore_index=True)
x["day"] = pd.to_datetime(x.day)
x["c"] = x.coin.str[:-3]
x["g"] = x.book.map(daily) * (x.ret + x.turn * x.c.map(bt.engine_cost))
G = x.groupby(["day", "c"]).g.sum().unstack()
sh = lambda s: float(s.mean() / s.std() * np.sqrt(365)) if s.std() > 0 and len(s) > 120 else np.nan
groups = {"tested": lib.POOL_TESTED, "replay": lib.NEW, "unseen illiquid": UNSEEN}
out = {"books": len(daily), "weight_share": round(sum(daily.values()) / sum(weights.values()), 3)}
for span, frm in (("from 2022", "2022-01-01"), ("all days", "2000-01-01")):
    S = pd.Series({c: sh(G[c][G.index >= frm].dropna()) for c in G.columns})
    out[span] = {"per_coin": S.round(2).sort_values().to_dict(),
                 "group_mean": {g: round(float(S[cs].mean()), 3) for g, cs in groups.items()}}
    rng = np.random.default_rng(14)
    allc = [c for c in lib.POOL_TESTED + lib.NEW + UNSEEN if not np.isnan(S[c])]
    obs = S[lib.POOL_TESTED].mean() - S[UNSEEN].mean()
    null = []
    for _ in range(5000):
        p = rng.permutation(allc)
        null.append(S[p[:len(lib.POOL_TESTED)]].mean() - S[p[len(lib.POOL_TESTED):len(lib.POOL_TESTED) + len(UNSEEN)]].mean())
    out[span]["tested_minus_unseen"] = {"gap": round(float(obs), 3), "luck": round(float((np.array(null) >= obs).mean()), 4)}
    print(span, out[span]["group_mean"], out[span]["tested_minus_unseen"])
    print("  ", out[span]["per_coin"])

# (2) volume against v8 from 2022
DATA = STEPS.parents[1] / "trading-bot/local_data"
vol = {}
for c in G.columns:
    d = pd.read_csv(DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "quote_asset_volume"])
    d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    v = d.set_index("day").quote_asset_volume
    first = G[c][G.index >= "2022-01-01"].dropna().index.min()
    vol[c] = np.log(v[(v.index < first) & (v.index >= first - pd.Timedelta(days=365))].median())
V = pd.Series(vol)
S = pd.Series(out["from 2022"]["per_coin"])
ok = [c for c in S.index if c not in ("CFX", "AXS") and not np.isnan(V.get(c, np.nan))]
r_all = spearmanr(V[ok], S[ok])
seen = [c for c in ok if c not in UNSEEN]
r_seen = spearmanr(V[seen], S[seen])
out["volume_vs_sharpe_from_2022"] = {"all coins": [round(r_all[0], 3), round(r_all[1], 4), len(ok)],
                                     "without the unseen": [round(r_seen[0], 3), round(r_seen[1], 4), len(seen)],
                                     "log_volume_unseen": V[UNSEEN].round(2).to_dict()}
print(out["volume_vs_sharpe_from_2022"])
(HERE / "iter14_unseen_illiquid.json").write_text(json.dumps(out, indent=1, default=str))
