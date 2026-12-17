"""Iteration 16 (with iteration 14's data): do coins outside the research universe earn less for v8 than the tested
coins, or was the replay coins' gap luck (topic 71)? The test was fixed in the record before any fetch.

v8's 11 daily books for every coin (the like-for-like comparison: the outside coins have daily records only), each
coin's day = the books' weighted returns, the engine's costs added back, minus the coin's measured cost (fee + half
the book spread + slippage at 25 USD, the replay's coins.csv) on the traded share; OCEAN and STORJ have no measured
cost: before costs only, left out of the after-cost test.
For every coin outside the tested 19 (the replay's 9, the 7 illiquid, the 18 more venue coins): its Sharpe on its own
days from 2022, and the tested coins' Sharpes on exactly those days (19 values): its rank among the 20, as a
percentile (0 = below every tested coin, 1 = above every one). Under "pure luck", percentiles are uniform: mean 0.5.
Luck figure: the share of 10,000 draws of independent uniform percentiles whose mean is at or below the observed (the
coins share days, so this treats them as more independent than they are: a lower bound on the luck).
Also: the gap (the coin's Sharpe less the tested coins' mean on its days); volume's rank correlation with v8's Sharpe
across every coin (log median Kraken traded value, 365 days before the coin's first day from 2022).

Coins read: the tested 19 (non-final), the replay's 9, the 7 illiquid, the 18 venue coins (MANA in the universe since
2026-11-28; the others outside). No final coin. Years: 2022-01 to 2026-08 (the judge part), and 2016 to 2021 (the choice part) for the coins with records then.
Why this cannot leak: finished records judged on their own days; the costs are the replay's measured ones (applied to
every year alike); nothing here chooses a coin.
"""
import json
import sys
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
import cslib as lib

HERE = lib.HERE
STEPS = HERE.parents[2]
DATA = STEPS.parents[1] / "trading-bot/local_data"
sys.path.insert(0, str(STEPS.parents[1] / "live_preparation/coin_choice/helper"))
import backtest as bt  # noqa: E402

ILLIQUID = ["COMP", "ETC", "OCEAN", "SNX", "STORJ", "XTZ", "YFI"]
VENUE18 = ["OP", "SAND", "DYDX", "QTUM", "JASMY", "FLOW", "GALA", "STX", "MANA", "CHZ", "EGLD", "LPT", "SUSHI", "RUNE",
           "ENS", "IMX", "APE", "CVX"]
GROUPS = {"replay 9": lib.NEW, "illiquid 7": ILLIQUID, "venue 18": VENUE18}
weights, rows = bt.version_books("v8")
daily = {k: w for k, w in weights.items() if k.endswith("_1d")}
cd, _ = bt.coin_days("v8", lib.POOL_TESTED)
parts = [cd[cd.book.isin(daily)].drop(columns="source")]
tool = pd.read_csv(STEPS / "runs/coin_choice_replay/coin_days_tool_records.csv.gz")
parts.append(tool[tool.coin.isin([c + "USD" for c in lib.NEW]) & tool.book.isin(daily)].drop(columns="source"))
for folder, coins in (("records", ILLIQUID), ("records_venue18", VENUE18)):
    for k in daily:
        r = rows[k]
        d = bt.book_days(HERE / folder / r["run"] / r["id"], coins)
        if d is not None:
            parts.append(d.assign(book=k))
x = pd.concat(parts, ignore_index=True)
x["day"] = pd.to_datetime(x.day)
x["c"] = x.coin.str[:-3]
venue = pd.read_csv(STEPS / "runs/coin_choice_replay/coins.csv").set_index("coin")
cost = {c: (venue.loc[c, "fee"] + 0.5 * venue.loc[c, "spread"] + venue.loc[c, "slip25"]) if c in venue.index and pd.notna(venue.loc[c, "spread"]) else np.nan
        for c in x.c.unique()}
x["w"] = x.book.map(daily)
x["g"] = x.w * (x.ret + x.turn * x.c.map(bt.engine_cost))
x["n"] = x.g - x.w * x.turn * x.c.map(cost)
books_per_coin = x.groupby("c").book.nunique()
out = {"daily_books": len(daily), "books_per_coin": books_per_coin.to_dict()}
sh = lambda s: float(s.mean() / s.std() * np.sqrt(365)) if len(s) > 180 and s.std() > 0 else np.nan
rng = np.random.default_rng(16)
ALL = x.copy()
for col, label in [(c, f"{l}, {p}") for p in ("from 2022", "before 2022") for c, l in (("g", "before costs"), ("n", "after measured costs"))]:
    x = ALL[ALL.day >= "2022-01-01"] if label.endswith("from 2022") else ALL[ALL.day < "2022-01-01"]
    D = x.groupby(["day", "c"])[col].sum(min_count=1).unstack()
    res, per = {}, {}
    for gname, coins in GROUPS.items():
        pcts, gaps = [], []
        for c in coins:
            if c not in D.columns or D[c].notna().sum() < 180 or (col == "n" and np.isnan(cost.get(c, np.nan))) \
                    or books_per_coin.get(c, 0) < len(daily):          # like for like: every daily book recorded
                continue
            days = D[c].dropna().index
            s_c = sh(D.loc[days, c])
            ref = [sh(D.loc[days, t].dropna()) for t in lib.POOL_TESTED if t in D.columns]
            ref = [v for v in ref if not np.isnan(v)]
            if len(ref) < 5 or np.isnan(s_c):
                continue
            pct = (np.sum(np.array(ref) < s_c) + 0.5 * np.sum(np.array(ref) == s_c)) / len(ref)
            pcts.append(pct)
            gaps.append(s_c - np.mean(ref))
            per[c] = {"group": gname, "sharpe": round(s_c, 2), "tested_mean_same_days": round(float(np.mean(ref)), 2),
                      "percentile": round(float(pct), 2), "days": len(days), "first_day": str(days.min().date())}
        if pcts:
            m = float(np.mean(pcts))
            null = rng.random((10000, len(pcts))).mean(axis=1)
            res[gname] = {"coins": len(pcts), "mean_percentile": round(m, 3), "luck": round(float((null <= m).mean()), 4),
                          "mean_gap_sharpe": round(float(np.mean(gaps)), 3), "share_below_tested_mean": round(float(np.mean(np.array(gaps) < 0)), 2)}
    allp = [v["percentile"] for v in per.values()]
    if allp:
        m = float(np.mean(allp))
        res["all outside"] = {"coins": len(allp), "mean_percentile": round(m, 3),
                              "luck": round(float((rng.random((10000, len(allp))).mean(axis=1) <= m).mean()), 4)}
    out[label] = {"groups": res, "per_coin": per}
    print(label, json.dumps(res))
    # volume against Sharpe across all coins (tested and outside), from 2022
    S = pd.Series({c: sh(D[c].dropna()) for c in D.columns}).dropna()
    vol = {}
    for c in S.index:
        if c in ("CFX", "AXS"):
            continue
        f = DATA / f"kraken_{c}USD_1d.csv"
        d = pd.read_csv(f, usecols=["timestamp", "quote_asset_volume"])
        d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
        v = d.set_index("day").quote_asset_volume
        first = D[c].dropna().index.min()
        vv = v[(v.index < first) & (v.index >= first - pd.Timedelta(days=365))]
        if len(vv) > 100:
            vol[c] = np.log(vv.median())
    V = pd.Series(vol).replace([np.inf, -np.inf], np.nan).dropna()
    S = S[[c for c in S.index if books_per_coin.get(c, 0) == len(daily)]]
    k = [c for c in V.index if c in S.index]
    found = [c for c in k if c in lib.POOL]
    unseen = [c for c in k if c not in lib.POOL]
    out[label]["volume_vs_sharpe"] = {
        "all": [round(v, 3) for v in spearmanr(V[k], S[k])] + [len(k)],
        "pool coins only (where it was found)": [round(v, 3) for v in spearmanr(V[found], S[found])] + [len(found)],
        "coins not in the pool (unseen)": [round(v, 3) for v in spearmanr(V[unseen], S[unseen])] + [len(unseen)] if len(unseen) > 5 else None}
    print("  volume:", out[label]["volume_vs_sharpe"])
(HERE / "iter16_outside.json").write_text(json.dumps(out, indent=1, default=str))

# Descriptive (hindsight, flagged): the universe measure of 2026-11-28 (Kraken spot, the 12 months before that date;
# years of history then), against v8's Sharpe from 2022 across every coin with all daily books: which part of the
# universe's boundary (liquidity, history) lines up with what v8 earned. Not a predictor (measured at the end).
U = pd.read_csv(STEPS / "common/universe_measure_2026-11-28.csv").drop_duplicates("coin").set_index("coin")
D = ALL[ALL.day >= "2022-01-01"].groupby(["day", "c"]).n.sum(min_count=1).unstack()
S = pd.Series({c: sh(D[c].dropna()) for c in D.columns if books_per_coin.get(c, 0) == len(daily)}).dropna()
k = [c for c in S.index if c in U.index]
desc = {}
for col in ("value_median_12m", "years_history"):
    v = U.loc[k, col].astype(float)
    desc[col] = [round(x, 3) for x in spearmanr(v, S[k])] + [len(k)]
grp = {c: ("tested" if c in lib.POOL_TESTED else "outside") for c in k}
desc["liquid_100k_mean_sharpe"] = {str(b): round(float(S[[c for c in k if (U.loc[c, "value_median_12m"] >= 1e5) == b]].mean()), 3) for b in (True, False)}
desc["per_coin"] = {c: {"sharpe_after_costs_from_2022": round(S[c], 2), "value_median_12m": int(U.loc[c, "value_median_12m"]),
                        "years_history": float(U.loc[c, "years_history"]), "group": grp[c]} for c in k}
out["descriptive_universe_measure"] = desc
print("descriptive:", {kk: v for kk, v in desc.items() if kk != "per_coin"})
(HERE / "iter16_outside.json").write_text(json.dumps(out, indent=1, default=str))
