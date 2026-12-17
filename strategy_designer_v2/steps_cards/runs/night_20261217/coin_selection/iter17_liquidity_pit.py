"""Iteration 17: the universe's liquidity rule, point in time, on every coin with v8's daily books (the tested 19, the
replay's 9, the 7 illiquid, the 18 venue coins): does "a coin is traded once its Kraken market is liquid enough"
choose better coins than the present choice and than all coins, on coins most of which no step had used?

v8's 11 daily books for every coin (like for like), after the measured costs (coins without one are left out).
At every window start from 2022, a coin is eligible with 365 days of record before; the rule keeps it when the median
daily traded value of its Kraken spot market over the 365 days before is at least L USD (coins.md: 100,000; band
50,000, 100,000, 200,000). Coins whose files are not Kraken spot (Binance: CFX, AXS and the venue coins the source rule
took from Binance; the venue's futures: APT, OP) have no Kraken spot volume in our files: left out of the rule's pool
and of its references (said, not guessed). References: the present choice (tested coins eligible then), all eligible
coins of the same pool, 300 random lists of the rule's size from that pool.

Coins read: as iteration 16 (no final coin). Judged 2022-01 to 2026-08.
Why this cannot leak: volumes and coin factors from the 365 days before each review; judged after.
"""
import json
import sys
import numpy as np
import pandas as pd
import cslib as lib
import iter16_outside as o

HERE = lib.HERE
STEPS = HERE.parents[2]
DATA = STEPS.parents[1] / "trading-bot/local_data"
src = {json.loads(l)["coin"]: json.loads(l)["source"] for l in open(HERE / "fetch/prices.jsonl")}
NOT_KRAKEN_SPOT = {"CFX", "AXS", "APT"} | {c for c, s in src.items() if s != "kraken_spot"}
x = o.ALL[o.ALL.day >= "2021-01-01"]
full = [c for c, n in o.books_per_coin.items() if n == len(o.daily)]
coins = [c for c in full if c not in NOT_KRAKEN_SPOT and not np.isnan(o.cost.get(c, np.nan))]
N = x[x.c.isin(coins)].groupby(["day", "c"]).n.sum(min_count=1).unstack()
G = x[x.c.isin(coins)].groupby(["day", "c"]).g.sum(min_count=1).unstack()
A = G.notna()
V = {}
for c in coins:
    d = pd.read_csv(DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "quote_asset_volume"])
    d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    V[c] = d.drop_duplicates("day").set_index("day").quote_asset_volume.sort_index()
wins = [pd.Timestamp(w["test"]["start"]) for w in json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text())]
wins = [d for d in wins if d >= pd.Timestamp("2022-01-01")] + [pd.Timestamp("2026-09-01")]
rng = np.random.default_rng(17)
res = {"pool": coins, "left_out_not_kraken_spot": sorted(set(full) & NOT_KRAKEN_SPOT)}
for L in (50_000, 100_000, 200_000):
    parts = {"rule": [], "tested": [], "all": []}
    rand = [[] for _ in range(300)]
    picks = {}
    for d0, d1 in zip(wins[:-1], wins[1:]):
        el = [c for c in coins if N[c][N.index < d0].notna().sum() >= 365 and N[c][(N.index >= d0) & (N.index < d1)].notna().sum() > 0]
        cf = lib.coin_factors(G, A, d0)
        liq = {c: V[c][(V[c].index >= d0 - pd.Timedelta(days=365)) & (V[c].index < d0)].median() for c in el}
        keep = [c for c in el if liq[c] >= L]
        picks[str(d0.date())] = keep
        parts["rule"].append(lib.portfolio(N, keep, cf, d0, d1))
        parts["tested"].append(lib.portfolio(N, [c for c in el if c in lib.POOL_TESTED], cf, d0, d1))
        parts["all"].append(lib.portfolio(N, el, cf, d0, d1))
        for i in range(300):
            rand[i].append(lib.portfolio(N, list(rng.choice(el, len(keep), replace=False)), cf, d0, d1))
    m = {k: lib.measures(lib.chain(v)) for k, v in parts.items()}
    rm = [lib.measures(lib.chain(r)) for r in rand]
    m["random, median"] = {k: round(float(np.nanmedian([q[k] for q in rm])), 4) for k in ("sharpe", "at20")}
    m["luck"] = {k: round(lib.percentile(m["rule"][k], [q[k] for q in rm]), 3) for k in ("sharpe", "at20")}
    n = np.mean([len(v) for v in picks.values()])
    outside_in = np.mean([len([c for c in v if c not in lib.POOL_TESTED]) for v in picks.values()])
    tested_out = np.mean([len([c for c in lib.POOL_TESTED if c in coins and c not in v]) for v in picks.values()])
    res[f"liquid >= {L:,}"] = {"m": m, "picks": picks, "coins": round(float(n), 1), "outside_kept": round(float(outside_in), 1)}
    print(f"liquid >= {L:>7,}: coins {n:4.1f} (outside kept {outside_in:3.1f}, tested left out {tested_out:3.1f})  rule {m['rule']['sharpe']:.2f} / {m['rule']['at20']:.3f}  "
          f"tested {m['tested']['sharpe']:.2f} / {m['tested']['at20']:.3f}  all {m['all']['sharpe']:.2f} / {m['all']['at20']:.3f}  "
          f"random {m['random, median']['sharpe']:.2f} / {m['random, median']['at20']:.3f}  luck {m['luck']['sharpe']:.3f} / {m['luck']['at20']:.3f}", flush=True)
(HERE / "iter17_liquidity_pit.json").write_text(json.dumps(res, indent=1, default=str))
