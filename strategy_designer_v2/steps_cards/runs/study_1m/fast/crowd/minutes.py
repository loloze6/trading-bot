"""How many minutes does panic_worst's gain last, and does the rule pay when it is read every 15 minutes?
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/minutes.py       (after fetch_hours.py 15m)
Written before the result (2026-12-24). Binance spot's 15-minute closes, 20 coins, 2017-08 to 2021.
 1. A measure, no new variant: the hourly rule as it is (signal on Binance's hourly closes), entered 0, 15, 30, 45, 60, 120 minutes after the bar's close.
 2. Variant 21, panic_worst15: the same rule read every 15 minutes: the average coin fell 3 of its swings over 4 h (16 bars; usual swing over the past 30 days of 15-minute bars); LONG the coins that
    fell most against their own swing, SHORT those that fell least, ranked at each bar of panic, held 24 h after the last one. Bar: t 2.9, one bar late (15 minutes) still earns, 3 years of 4 above 0,
    and random times as good under 5 of 100.
Expected: the gain fades within the hour (it is gone at 60 minutes); if most of it is gone at 15 minutes it is the bounce of the last trades and the idea stops here as a market order.
Why this can't leak: an hourly position decided at the close of the hour is placed on the 15-minute bar that closes at the same time and earns from the next one; swings and ranks use closed bars only."""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
import crowd as K; fast = K.fast
def worst(px, H, hold=True, fell=4, deep=3, keep=24, usual=720):
    """H bars an hour"""
    C = px["close"].ffill(limit=24 * H); lr = np.log(C).diff(); mn = usual * 2 // 3 * H; s = lr.rolling(usual * H, min_periods=mn).std(); N = round(fell * H); m = lr.mean(axis=1)
    e = m.rolling(N).sum() / (m.rolling(usual * H, min_periods=mn).std() * N ** .5) <= -deep; k = -(np.log(C / C.shift(N)) / (s * N ** .5)).where(e, np.nan).where(C.notna())
    n = k.notna().sum(axis=1); w = k.rank(axis=1); w = w.sub(w.mean(axis=1), axis=0); w = w.div(w.abs().max(axis=1).replace(0, np.nan), axis=0); w = w.where(n >= 4, np.nan); return w.ffill(limit=keep * H - 1).fillna(0) if hold else w.fillna(0)
def first(px, H):
    """variant 22: the ranks of the FIRST bar of a panic, kept 24 h without a change; a panic still on after that starts a new 24 h"""
    w = worst(px, H, hold=False); on = w.abs().sum(axis=1).to_numpy() > 0; keep = np.full(len(w), -1); i, n = 0, len(w)
    while i < n:
        if on[i]: keep[i:i + 24 * H] = i; i += 24 * H
        else: i += 1
    a = w.to_numpy()[np.maximum(keep, 0)]; a[keep < 0] = 0; return pd.DataFrame(a, w.index, w.columns)
def ends(px, H):
    """variant 23: only the quarter of the coins that fell most (LONG) and the quarter that fell least (SHORT), full size, new ranks at each bar of panic as in worst"""
    w = worst(px, H, hold=False); w = w.where(w.abs().sum(axis=1) > 0); r = w.rank(axis=1, pct=True); return ((r > .75) * 1.0 - (r <= .25) * 1.0).where(w.notna().any(axis=1)).ffill(limit=24 * H - 1).fillna(0)
def turned(pos, px):
    h, r, g, c, f, t, n = fast.run(pos, px); R = r.div(n, axis=0).fillna(0).to_numpy(); P = h.to_numpy(); y = h.index.year.to_numpy(); rng = np.random.default_rng(1); d = np.zeros(1000)
    for a in np.unique(y):
        p, q = P[y == a], R[y == a]; N = len(p); L = np.fft.irfft((np.conj(np.fft.rfft(p, axis=0)) * np.fft.rfft(q, axis=0)).sum(axis=1), N); d += L[rng.integers(0, N, 1000)]
    return round(100 * float((d >= (P * R).sum()).mean()), 1)
if __name__ == "__main__":
    q = pd.read_pickle(Path(os.environ["STUDY_CACHE"]) / "quarters.pkl")["close"].reindex(columns=fast.COINS).dropna(axis=1, how="all"); px = fast.panel_from(q, "15min"); C = px["close"]; out = {}
    hp = fast.panel_from(K.extra()["close"].reindex(columns=C.columns), "1h"); a = worst(hp, 1); assert np.allclose(a, K.signal("panic_worst", hp, K.extra()))      # the same rule as crowd.py's
    a.index = a.index + pd.Timedelta("45min"); a = a.reindex(C.index).ffill().fillna(0); D = (0, 1, 2, 3, 4, 8); j = fast.judge(a, px, "m", save=False, verbose=False, delays=D)
    for k in D: o = j["as decided" if k == 0 else f"{k} bar late"]; out[f"hourly rule, {15 * k} min late"] = {x: o[x] for x in ("sharpe", "t", "sharpe before costs", "after costs", "sharpe by year")}
    b = worst(px, 4); cut = C.index.get_loc(pd.Timestamp("2021-05-19 13:00")); part = worst({"close": C.iloc[:cut + 1]}, 4); assert np.allclose(part, b.iloc[:cut + 1], atol=1e-9)
    out["panic_worst15"] = fast.judge(b, px, "crowd_panic_worst15", save=False, verbose=False); out["panic_worst15"]["random as good, of 100"] = turned(b, px)
    for k, v in out.items():
        if k != "panic_worst15": print(k, v)
    print(K.line("worst15", out["panic_worst15"]), "| random", out["panic_worst15"]["random as good, of 100"]); (K.HERE / "minutes.json").write_text(json.dumps(out, indent=1) + "\n")
