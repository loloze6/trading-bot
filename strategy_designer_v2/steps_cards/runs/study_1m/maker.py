"""F12: what would the bot's trades cost with resting (maker) orders, the misses and the price running away included?
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/maker.py
Rules, written before the result (2026-12-23):
- Trades: v28's own net change of position per coin-day (research coins), from 2022-03 to 2026-08-31, where Kraken Futures' hourly candles exist;
  each decided at the day's close (00:00 UTC), as 1/2 of its trades are; side = the sign of the change; weight = its size.
- Taker (today): paid at once: 5 bps + half the spread (the coin's median, depth.jsonl at 25 USD).
- Maker: an order at the best price on our side (close -/+ half the spread) rests N hours (N = 1, 2, 4). FILLED only if the market trades
  THROUGH it (the low under it by more than half the spread, the high over it for a sale): cost = 2 bps - half the spread.
  NOT FILLED: a taker order at the close of hour N: 5 bps + half the spread + the distance the price ran since the decision.
- Cost is against the decision price, so a run-away is paid. Fees: Kraken Futures' first level, maker 2, taker 5 bps.
- Worth going on if the best N costs at least 2 bps less than taker, with an error under a third of the gain. 3 variants.
Not seen here: our place in the queue (hence the through rule), hours finer than one, the first minutes after 00:00.
Why this can't leak: trades are the records'; the fill reads the hours after the decision, as an order would."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import capacity as cap, cross_section as cs, v28_days
def trades():
    v = v28_days.load("v28"); w = v["w"][v["R"].columns]; p = (v["P"] * w).sum(axis=1).unstack("coin").sort_index()
    return p.shift(-1) - p          # P at row d is the position held from d-1's close: the change decided at d's close
if __name__ == "__main__":
    D, _ = cap.depth(); dp = trades(); out = {}; rows = []
    for c in dp.columns:
        f = cs.LOCAL / f"krakenfutures_{c}_price_1h.csv"
        if not f.exists() or c[:-3] not in D.index: continue
        h = pd.read_csv(f); h.index = pd.to_datetime(h.iloc[:, 0]); h = h[h.index < "2026-09-01"]; h = h[~h.index.duplicated()].asfreq("h")
        half = D.loc[c[:-3]].iloc[0] / 1e4; close = h.close
        for d, x in dp[c].dropna().items():
            if abs(x) < 1e-3: continue
            t = d + pd.Timedelta("1D"); t0 = t - pd.Timedelta("1h")
            if t0 not in close.index or t + pd.Timedelta("3h") not in close.index: continue
            p0 = close[t0]; g = h.loc[t:t + pd.Timedelta("3h")]
            if not np.isfinite(p0) or g.close.isna().any(): continue
            s = np.sign(x); r = {"day": d, "coin": c, "w": abs(x), "taker": 5 + half * 1e4}
            for n in (1, 2, 4):
                lo, hi = g.low.iloc[:n].min(), g.high.iloc[:n].max(); fill = lo < p0 * (1 - 2 * half) if s > 0 else hi > p0 * (1 + 2 * half)
                r[f"fill{n}"] = fill; r[f"maker{n}"] = 2 - half * 1e4 if fill else 5 + half * 1e4 + s * (g.close.iloc[n - 1] / p0 - 1) * 1e4
            rows.append(r)
    T = pd.DataFrame(rows); print("trades", len(T), "coins", T.coin.nunique(), T.day.min().date(), T.day.max().date())
    for a in ("2022", "2024"):
        Y = T[T.day >= a]; day = Y.groupby("day")
        for k in ("taker", "maker1", "maker2", "maker4"):
            m = float((Y[k] * Y.w).sum() / Y.w.sum()); res = (Y[k] - Y.taker) * Y.w; e = float(np.sqrt((res.groupby(Y.day).sum() - (m - (Y.taker * Y.w).sum() / Y.w.sum()) * day.w.sum()).pow(2).sum()) / Y.w.sum())
            out[f"{a} {k}"] = {"bps": round(m, 2), "gain": round(float((Y.taker * Y.w).sum() / Y.w.sum()) - m, 2), "error": round(e, 2)} | ({"filled": round(float((Y[f"fill{k[-1]}"] * Y.w).sum() / Y.w.sum()), 2)} if k != "taker" else {})
            print(a, k, out[f"{a} {k}"])
    (HERE / "maker.json").write_text(json.dumps(out, indent=1) + "\n")
