"""Do the stand-in market's minutes fill the same orders as Kraken Futures' own? (the one exception to rule 2: 2022-03-24 to 2022-12-31, fills only, NO gain computed or shown)
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/fills_check.py
Orders, the same on both markets: every hour, one purchase and one sale at 0 (the best price on our side), 0.25, 0.5, 1, 2, 3 usual hourly moves (30 days) from each market's own last price, 60 minutes, filled through by a tick.
Written before the result: Binance spot may stand in if (a) at every distance from 0.5 on, Kraken fills at least 85 % of the orders Binance fills, and (b) the share filled differs by less than 5 points.
If Kraken fills fewer, results are also read with the stricter rule (through by N bps) whose share filled on Binance is no more than Kraken's.
Why this can't leak: no return is computed; the code keeps only filled / not filled."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim
from sim import HERE
import fast
K, TH = (0, .25, .5, 1, 2, 3), (0, 2, 5, 10)
def one(c):
    try: b, k = sim.load(c, "fills_binance"), sim.load(c, "fills_kraken")
    except FileNotFoundError: return []
    out = []; R = {}
    for n, a in (("b", b), ("k", k)):
        B = sim.bars(a); T = B["i"] + a["t0"]; r = pd.Series(np.log(B["c"])).diff(); s = r.rolling(720, min_periods=600).std().to_numpy()
        for d in K:
            for w in (1, -1):
                lim = sim.near(a, B["i"], np.full(len(T), w)) if d == 0 else B["c"] * (1 - w * d * s)
                for th in TH:
                    m = np.isfinite(s) & (np.arange(len(T)) < len(T) - 2); e = sim._walk(a["o"], a["h"], a["l"], a["c"], a["tick"], a["nxt"], B["i"], np.full(len(T), float(w)), lim, np.full(len(T), 60), B["i"] + 120, np.full(len(T), np.nan), np.full(len(T), np.nan), np.zeros(len(T), int), th * 1e-4, 1)[0]
                    R[n, d, w, th] = pd.Series((e >= 0) * 1.0, index=T)[m]
    empty = float((k["v"] == 0).mean())
    for d in K:
        for th in TH:
            z = pd.concat([pd.concat({"b": R["b", d, w, th], "k": R["k", d, w, 0]}, axis=1).dropna() for w in (1, -1)]); out.append({"coin": c, "d": d, "th": th, "n": len(z), "b": z.b.sum(), "k": z.k.sum(), "both": (z.b * z.k).sum(), "empty": empty})
    return out
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: T = pd.DataFrame([r for x in ex.map(one, fast.COINS) for r in x])
    f = lambda g: pd.Series({"orders": int(g.n.sum()), "filled on Binance %": 100 * g.b.sum() / g.n.sum(), "on Kraken %": 100 * g.k.sum() / g.n.sum(), "of Binance's, Kraken fills %": 100 * g.both.sum() / g.b.sum(), "of Kraken's, Binance fills %": 100 * g.both.sum() / g.k.sum()})
    S = T.groupby(["d", "th"])[["n", "b", "k", "both"]].apply(f).round(1); C = T[(T.d == 1) & (T.th == 0)].set_index("coin").assign(b=lambda x: 100 * x.b / x.n, both=lambda x: 100 * x.both / (x.b * x.n / 100), k=lambda x: 100 * x.k / x.n, empty=lambda x: 100 * x.empty)[["b", "k", "both", "empty"]].astype(float).round(1)
    print(S.to_string()); print("at 1 usual move, by coin: filled on Binance, on Kraken, share of Binance's that Kraken fills, Kraken minutes without a trade"); print(C.to_string())
    (HERE / "fills_check.json").write_text(json.dumps({"by distance and through (bps, Binance only)": S.reset_index().to_dict("records"), "by coin at 1": C.reset_index().to_dict("records")}, indent=0) + "\n")
