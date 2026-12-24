"""Do the stand-in market's minutes fill the same orders as Kraken Futures' own? (the one exception to rule 2: 2022-03-24 to 2022-12-31, fills only, NO gain computed or shown)
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/fills_check.py
  ... fills_check.py fills26      the same questions on 2026-06-01 to 2026-08-31 (the study session's yes of 2026-12-24, fills only)
  ... add `fresh`: without the trades older than the order (first_minute.py)
Orders, the same on both markets: every hour, one purchase and one sale at 0 (the best price on our side), 0.25, 0.5, 1, 2, 3 usual hourly moves (30 days) from each market's own last price, 60 minutes, filled through by a tick.
Written before the result: Binance spot may stand in if (a) at every distance from 0.5 on, Kraken fills at least 85 % of the orders Binance fills, and (b) the share filled differs by less than 5 points.
If Kraken fills fewer, results are also read with the stricter rule (through by N bps) whose share filled on Binance is no more than Kraken's.
AFTER THE FIRST RUN (2026-12-24): (a) FAILED: Kraken fills 59 to 70 % of Binance's fills (BTC and ETH about 90 %). Looked at next: the level taken from Kraken's MARK price (its last trade is old on a thin coin), wider `through` readings,
by coin; a second reading of Kraken's fill, `or quotes beyond`: a trade through, or the mark price (the middle of its quotes, tied to the index) beyond our limit by 5 bps: nobody traded in 48 % (BTC) to 99 % (ZEC) of
Kraken's minutes of 2022, but a seller whose quote goes under our waiting purchase trades with it: the truth lies between the two readings; and how the chance that Kraken fills grows with how far Binance went beyond the limit (the table `beyond`: used to 2021 as a stricter fill).
Why this can't leak: no return is computed; the code keeps only filled / not filled."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim
from sim import HERE
import fast
W = sys.argv[1] if len(sys.argv) > 1 else "fills"      # fills: 2022; fills26: 2026-06 to 08
FRESH = "fresh" in sys.argv      # Kraken's trade candles open at the close before (direction 11): a low or high counts only beyond its candle's open, in every minute
K, TH = (0, .25, .5, 1, 2, 3), (0, 2, 10, 20, 30, 50)
def walk_(*q): return sim._walk(*q[:14], np.zeros(len(q[6])) + q[14], np.zeros(len(q[6])) + q[14], q[15])
def one(c):
    try: b, k = sim.load(c, W + "_binance"), sim.load(c, W + "_kraken")
    except FileNotFoundError: return [], None
    if FRESH:
        m_ = sim.load(c, W + "_kraken_mark"); q_ = np.clip(np.arange(len(k["l"])) + k["t0"] - m_["t0"], 0, len(m_["o"]) - 1); k["near l"], k["near h"] = k["l"], k["h"]
        k["l"], k["h"] = np.where(k["l"] < k["o"] * (1 - 1e-12), k["l"], np.inf), np.where(k["h"] > k["o"] * (1 + 1e-12), k["h"], -np.inf); k["o"] = m_["o"][q_]      # already beyond when it arrives: said by the mark price, not by an old trade
    out = []; R = {}; mark = sim.load(c, W + "_kraken_mark") if (sim.CACHE / f"{W}_kraken_mark/{c}.npz").exists() else None; far = []
    for n, a in (("b", b), ("k", k), ("m", k)):
        if n == "m" and mark is None: continue
        B = sim.bars(a)
        if n == "m":
            M = sim.bars(mark); q = pd.Series(M["c"], index=M["i"] + mark["t0"]).reindex(B["i"] + a["t0"]).to_numpy(); B = B | {"c": np.where(np.isfinite(q), q, B["c"])}
        T = B["i"] + a["t0"]; r = pd.Series(np.log(B["c"])).diff(); s = r.rolling(720, min_periods=600).std().to_numpy()
        for d in K:
            for w in (1, -1):
                lim = sim.near(a | ({"l": a["near l"], "h": a["near h"]} if "near l" in a else {}), B["i"], np.full(len(T), w)) if d == 0 else B["c"] * (1 - w * d * s)
                if n == "b" and d >= .5:
                    H, L_ = (np.concatenate([B[q_][1:], [np.nan]]) for q_ in ("h", "l")); far.append(pd.DataFrame({"d": d, "w": w, "far": 1e4 * ((lim - L_) if w > 0 else (H - lim)) / lim}, index=T))
                for th in TH:
                    m = np.isfinite(s) & (np.arange(len(T)) < len(T) - 2); e = walk_(a["o"], a["h"], a["l"], a["c"], a["tick"], a["nxt"], B["i"], np.full(len(T), float(w)), lim, np.full(len(T), 60), B["i"] + 120, np.full(len(T), np.nan), np.full(len(T), np.nan), np.zeros(len(T), int), th * 1e-4, 1)[0]
                    if n == "m" and th == 0: R["q", d, w, 0] = pd.Series(np.maximum(e >= 0, walk_(mark["o"], mark["h"], mark["l"], mark["c"], mark["tick"], mark["nxt"], B["i"] + a["t0"] - mark["t0"], np.full(len(T), float(w)), lim, np.full(len(T), 60), B["i"] + a["t0"] - mark["t0"] + 120, np.full(len(T), np.nan), np.full(len(T), np.nan), np.zeros(len(T), int), 5e-4, 1)[0] >= 0) * 1.0, index=T)[m]
                    R[n, d, w, th] = pd.Series((e >= 0) * 1.0, index=T)[m]
    empty = float((k["v"] == 0).mean()); two = [n for n in ("k", "m", "q") if (n, 1, 1, 0) in R]
    for f in far: f["k"] = R[two[-1], f.d.iloc[0], f.w.iloc[0], 0].reindex(f.index); f["coin"] = c
    for d in K:
        for th in TH:
          for n in two:
            z = pd.concat([pd.concat({"b": R["b", d, w, th], "k": R[n, d, w, 0]}, axis=1).dropna() for w in (1, -1)]); out.append({"coin": c, "level from": {"k": "last trade", "m": "mark price", "q": "mark price, or quotes beyond"}[n], "d": d, "th": th, "n": len(z), "b": z.b.sum(), "k": z.k.sum(), "both": (z.b * z.k).sum(), "empty": empty})
    return out, pd.concat(far)
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: got = list(ex.map(one, fast.COINS)); T = pd.DataFrame([r for x, _ in got for r in x]); far = pd.concat([f for _, f in got if f is not None]).dropna()
    f = lambda g: pd.Series({"orders": int(g.n.sum()), "filled on Binance %": 100 * g.b.sum() / g.n.sum(), "on Kraken %": 100 * g.k.sum() / g.n.sum(), "of Binance's, Kraken fills %": 100 * g.both.sum() / g.b.sum(), "of Kraken's, Binance fills %": 100 * g.both.sum() / g.k.sum()})
    S = T.groupby(["level from", "d", "th"])[["n", "b", "k", "both"]].apply(f).round(1); C = T[(T.d == 1) & (T.th == 0) & (T["level from"] == T["level from"].max())].set_index("coin").assign(b=lambda x: 100 * x.b / x.n, both=lambda x: 100 * x.both / (x.b * x.n / 100), k=lambda x: 100 * x.k / x.n, empty=lambda x: 100 * x["empty"])[["b", "k", "both", "empty"]].astype(float).round(1)
    print(S.to_string()); print("at 1 usual move, by coin: filled on Binance, on Kraken, share of Binance's that Kraken fills, Kraken minutes without a trade"); print(C.to_string())
    far = far[far.far > 0]; big = far.coin.isin(["BTC", "ETH"]); far["beyond, bps"] = pd.cut(far.far, [0, 2, 5, 10, 20, 30, 50, 100, 1e5]); Y = pd.concat({"all": far.groupby("beyond, bps", observed=True).k.mean(), "BTC, ETH": far[big].groupby("beyond, bps", observed=True).k.mean(), "others": far[~big].groupby("beyond, bps", observed=True).k.mean(), "share of Binance's": far.groupby("beyond, bps", observed=True).size() / len(far)}, axis=1).mul(100).round(1); print("how often Kraken fills, by how far Binance went beyond the limit in the hour, %"); print(Y.to_string())
    (HERE / f"{W}_check{'_fresh' if FRESH else ''}.json").write_text(json.dumps({"by distance and through (bps, Binance only)": S.reset_index().to_dict("records"), "by coin at 1": C.reset_index().to_dict("records"), "beyond": Y.reset_index().astype({"beyond, bps": str}).to_dict("records")}, indent=0) + "\n")
