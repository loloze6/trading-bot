"""The author's coin-days of v8 and v28 are made on Binance's perpetual prices; the bot decides on the joined prices (Kraken's). Same strategies, coins and days in both (joined/ of the replay: windows where a strategy was held): how far apart are they?
  CACHE=DIR TWO=DIR VENV_PYTHON -W ignore two_series.py    -> two_series.json
A DIFFERENCE OF LEVEL if the means differ by 2 errors (paired by day, blocks of 30). Before costs. Why this can't leak: two finished records compared."""
import json, os; from pathlib import Path
import numpy as np, pandas as pd
import rebuild_traded as T
W2 = Path(os.environ["TWO"]); S = pd.read_csv(W2 / "tables/strategies.csv"); D = pd.read_csv(W2 / "tables/by_strategy_bot.csv.gz", parse_dates=["day"]); D["coin"] = D.coin.str.replace("1000", ""); EC = {k.replace("1000", ""): v for k, v in json.loads((W2 / "tables/engine_cost.json").read_text()).items()}; sl = T.COST["slippage_bps"]; g = np.random.default_rng(0); P = []
for r in S.itertuples():
    f = T.ST / "joined" / f"{r.strategy}.csv.gz"
    if not f.exists() or r.strategy not in set(D.strategy): continue
    j = pd.read_csv(f, parse_dates=["day"]).fillna({"ret": 0, "prev_pos": 0, "turn": 0}); j["coin"] = j.coin.str[:-3]; j = j[(j.day >= "2022-01-01") & j.coin.isin(D.coin.unique())]; j["a"] = j.ret + j.turn * j.coin.map(lambda c: (T.COST["fee_bps"] + sl.get(c + "USD", sl["default"])) / 1e4)
    b = D[D.strategy == r.strategy]; b = b.assign(b=b.ret + b.turn * b.coin.map(EC))[["day", "coin", "b", "prev_pos", "turn"]]; m = j.merge(b, on=["day", "coin"], how="left", suffixes=("", "_b")).fillna(0); m["s"] = r.strategy; m["bar"] = r.bar; m["w8"], m["w28"] = r[6], r[7]; P.append(m)
m = pd.concat(P); O = {"strategies": m.s.nunique(), "coin-days": len(m), "held in both, one only, of the days held in either": [round(100 * float(x), 1) for x in (((m.prev_pos != 0) & (m.prev_pos_b != 0)).sum() / ((m.prev_pos != 0) | (m.prev_pos_b != 0)).sum(), ((m.prev_pos != 0) ^ (m.prev_pos_b != 0)).sum() / ((m.prev_pos != 0) | (m.prev_pos_b != 0)).sum())]}
O["traded, Kraken's prices against Binance's"] = round(float(m.turn.sum() / m.turn_b.sum()), 3)
for v in ("w8", "w28"):
    for n, q in (("2022-26", m), ("2022-24", m[m.day < "2025"]), ("2025-26", m[m.day >= "2025"])):
        z = q[q[v] > 0]; z = z.assign(x=z.a * z[v], y=z.b * z[v]).groupby("day")[["x", "y"]].sum() * 1000 / 24; z = z.asfreq("D").fillna(0); d = (z.x - z.y).to_numpy(); k = len(d) // 30; u = d[:k * 30].reshape(k, 30).mean(1); e = float(np.std([u[g.integers(0, k, k)].mean() for _ in range(4000)])); O[f"v{v[1:]}, {n}: euros a year before costs, Kraken's prices, Binance's; difference, error; day link"] = [round(365 * float(z.x.mean()), 1), round(365 * float(z.y.mean()), 1), round(365 * float(d.mean()), 1), round(365 * e, 1), round(float(z.corr().iloc[0, 1]), 3)]
print(json.dumps(O, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
