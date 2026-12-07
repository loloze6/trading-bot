"""Stage 4 (04_hosting.md, D10): stage 3's parameters/rounding.py at small account sizes. Rounding to Kraken's steps (today's step x today's price) on v8's net position per coin-day, by account size."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path("/home/user/trading-bot"); STEPS = ROOT / "strategy_designer_v2" / "steps_cards"
sys.path.insert(0, str(STEPS / "orchestration/combine/helper")); sys.path.insert(0, str(STEPS / "common"))
import combine as cb, update as up
S = json.load(open(Path("/home/user/trading-bot/live_preparation/parameters/steps_2026-12-03.json")))
p = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
w = {b["key"]: b["weight"] for b in p["books"]}
def net(records):
    parts = []
    for k, wk in w.items():
        cr = cb.coin_returns(rows[k], records)
        cr = cr[~cr.index.duplicated()]
        parts.append(cr.position.fillna(0).rename(k) * wk)
    return pd.concat(parts, axis=1).sum(axis=1)
pos = pd.concat([net(up.COMMON), net("final_XLM-SOL-DASH-UNI-LINK-FET-SHIB")])
part = ["ALGOUSD","ATOMUSD","BCHUSD","CRVUSD","DOTUSD","FILUSD","GRTUSD","LDOUSD","PEPEUSD","ONDOUSD","TAOUSD"]
coins_all = sorted(pos.index.get_level_values(1).unique())
sets = {"21 (B)": [c for c in coins_all if c not in part], "25 (A)": [c for c in coins_all if c not in ("XLMUSD","SOLUSD","DASHUSD","UNIUSD","LINKUSD","FETUSD","SHIBUSD")]}
for name, cs in sets.items():
    x = pos[pos.index.get_level_values(1).isin(cs)]
    N = len(cs); day = x.index.get_level_values(0); coin = x.index.get_level_values(1)
    gross = x.abs().groupby(day).sum() / N
    print(f"== {name}: N={N}; gross exposure (share of account) mean {gross.mean():.3f} p99 {gross.quantile(.99):.3f} max {gross.max():.3f}")
    step = pd.Series([S[c[:-3]]["step"] * S[c[:-3]]["price"] for c in coin], index=x.index)
    print("   account  slice  |rounding error| / |target|   targets never traded")
    for A in [100, 250, 500, 1000, 2000]:
        t = x * A / N; r = np.round(t / step) * step; nz = t.abs() > 1e-12
        print(f"   {A:6d} {A/N:6.0f}   {(r-t).abs()[nz].sum()/t.abs()[nz].sum():6.3f}   {((r==0)&nz).sum()/nz.sum():6.3f}")
    worst = sorted(((S[c[:-3]]["step"]*S[c[:-3]]["price"], c) for c in cs), reverse=True)[:4]
    print("   largest steps USD:", [(c, round(v, 2)) for v, c in worst])
