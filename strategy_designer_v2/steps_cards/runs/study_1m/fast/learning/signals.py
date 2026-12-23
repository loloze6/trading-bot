"""The signals the models weigh: prices and volumes only, one row per hour and coin (set A, 40 signals, fixed 2026-12-24 before any result).
  X, base = signals.build(coins)     X: {name: frame hour x coin, float32};  base: close, s (usual hourly move: spread of the last 30 days' hourly moves), age (hours since the first candle)
Every signal is without unit: a move is divided by the usual move of the coin over that length, so all coins can teach one model.
Why this can't leak: each is made from candles of the hour t and before (rolling windows that look back, no centring, no fill from later); the row t is used for a position that
earns from the hour t+1. `test_learning.py` cuts the data at a date and finds the same signals before it."""
import os
from pathlib import Path
import numpy as np, pandas as pd
CACHE = Path(os.environ.get("LEARN_CACHE", "/root/cache/learning")); END = pd.Timestamp("2021-12-31 23:00")
def load(coins, end=END, folder="hours"):     # another folder only for final.py, after the study's yes
    d = {c: pd.read_pickle(CACHE / folder / f"{c}.pkl") for c in coins if (CACHE / folder / f"{c}.pkl").exists()}; assert folder != "hours" or max(x.index[-1] for x in d.values()) <= END
    ix = pd.date_range("2017-08-17 04:00", end, freq="h"); return {k: pd.DataFrame({c: x[k] for c, x in d.items()}).reindex(ix) for k in ("open", "high", "low", "close", "value", "trades", "taker")}
def build(coins, end=END, p=None, usual=720, among=None):     # usual: hours of the usual move; another value only in neighbours.py; among: which coins make "the others" at each hour (all; the list of the day in at_the_time.py)
    p = p or load(coins, end); C = p["close"].ffill(limit=6); L = np.log(C); r = L.diff(); s = r.rolling(usual, min_periods=usual * 2 // 3).std().clip(lower=1e-4); X = {}
    roll = lambda x, n: x.rolling(n, min_periods=max(1, int(n * .7)))
    mv = {n: ((L - L.shift(n)) / (s * n ** .5)).clip(-5, 5) for n in (1, 2, 4, 8, 24, 72, 168, 720)}
    for n, m in mv.items(): X[f"move{n}"] = m
    for n in (1, 24): X[f"size of move{n}"] = mv[n].abs()
    for n in (6, 24, 168): X[f"swing{n}"] = np.log((roll(r.abs(), n).mean() / s).clip(lower=.02))
    X["swing level"] = np.log(s)
    for n in (24, 168, 720): hi, lo = roll(p["high"], n).max(), roll(p["low"], n).min(); X[f"place{n}"] = ((C - lo) / (hi - lo).replace(0, np.nan) - .5).clip(-.5, .5)
    V, N, B = p["value"], p["trades"], p["taker"]; mV = roll(V, 720).mean()
    for n in (1, 24): X[f"volume{n}"] = np.log((roll(V, n).mean() / mV).clip(lower=.01)); X[f"takers{n}"] = (roll(B, n).sum() / roll(V, n).sum().replace(0, np.nan) - .5).clip(-.5, .5)
    X["trade size"] = np.log(((V / N.replace(0, np.nan)) / (mV / roll(N, 720).mean())).clip(.05, 20))
    h = (p["high"] - p["low"]) / C; X["bar range"] = np.log((h / s).clip(.02, 50)); X["bar close"] = ((C - p["low"]) / (p["high"] - p["low"]).replace(0, np.nan) - .5).fillna(0).where(C.notna())
    one = lambda x: pd.DataFrame(np.repeat(np.asarray(x, "float32")[:, None], C.shape[1], 1), C.index, C.columns)
    mean = lambda n: (mv[n] if among is None else mv[n].where(among)).mean(axis=1)
    for n in (1, 4, 24): X[f"BTC{n}"] = one(mv[n]["BTC"]); m = mean(n); X[f"all{n}"] = one(m)
    for n in (4, 24, 168): X[f"against the others{n}"] = mv[n].sub(mean(n), axis=0)
    a = 2 * np.pi * C.index.hour / 24; w = 2 * np.pi * (C.index.dayofweek + C.index.hour / 24) / 7
    for k, v in {"hour a": np.sin(a), "hour b": np.cos(a), "half day a": np.sin(2 * a), "half day b": np.cos(2 * a), "week a": np.sin(w), "week b": np.cos(w), "weekend": (C.index.dayofweek >= 5) * 1.0}.items(): X[k] = one(v)
    return {k: v.astype("float32") for k, v in X.items()}, {"close": C, "s": s, "age": p["close"].notna().cumsum()}
