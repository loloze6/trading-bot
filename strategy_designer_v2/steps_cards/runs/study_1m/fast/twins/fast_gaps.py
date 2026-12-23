"""Twins, step back 1: gaps made in HOURS instead of weeks (measure, no strategy).   TWINS_CACHE=DIR VENV_PYTHON -W ignore twins/fast_gaps.py
Why: with the published rule (twins.py, 22 variants, all failed) 47 to 87 gaps in 100 never come back; acting hourly was the least bad, and its gain died one bar late.
Direction 1 found that moves under about 4 hours partly come back and moves of 16 hours and more go on. So the aspect to open is how long the gap took to form.
THE MEASURE, written before its result (2026-12-24): Binance hours, wide list of twins.py (50 most traded coins, dead ones in), renewed on the 1st of each month.
- A coin's TWINS: its 5 closest coins by the distance of twins.py over the 3 months before. Its GAP over L hours = its return over L hours minus the average of its twins'.
- Its usual gap: standard deviation of that L-hour gap over the 30 days before (ending at the bar before). A case: gap of Z usual gaps or more.
- Then over the next H hours: what the COIN gives back (against its move), what the TWINS catch up (their average, in the direction of the coin's move), and both. In bps.
  From the close of the case, and one hour late. t: on the average of each day's cases (days, not cases, are independent; H of 24 and 72 h overlap: t divided by the root of H / 24 when over a day).
- L 1, 4, 24; Z 2, 3; H 1, 4, 24, 72; way out by the coin alone (2 sides, 19 bps) or the two (4 sides, 38 bps) = 48 cells, each COUNTED as a variant: 22 + 48 = 70, bar t 3.3.
A cell goes on to a strategy only if, ONE HOUR LATE, it gives more than its cost with t 3.3 on the gain after cost. Nothing else does.
BESIDE: the same with 5 coins drawn at random as twins (seed 9): if as good, twins add nothing to "a coin against the others".
EXPECTED: 1 and 4 hour gaps give back 5 to 20 bps, under the 38 asked; 24 hour gaps nothing.
Why this can't leak: twins and list from days before the 1st; the usual gap ends the bar before; the case uses closes to its bar; the gain starts at that close or an hour after."""
import json, os, sys
import numpy as np, pandas as pd
from twins import *
def twin_lists(D, V, R, rng=None, top=50):
    out = {}
    for T in R:
        a = T - pd.DateOffset(months=3); L = D[(D.index >= a) & (D.index < T)]; L = L.loc[:, (L.notna().mean() >= .95) & L.iloc[0].notna() & L.iloc[-1].notna()]
        v = V[(V.index >= T - pd.Timedelta("30D")) & (V.index < T)][list(L)].sum(); L = L[v.nlargest(top).index]; X = np.log(L.ffill()).to_numpy(); X = X - X[0]; c = list(L)
        if len(c) < 6: continue
        d = ((X[:, :, None] - X[:, None, :]) ** 2).mean(axis=0); np.fill_diagonal(d, np.inf)
        out[T] = (c, np.argsort(d, axis=1)[:, :5] if rng is None else np.array([rng.choice([k for k in range(len(c)) if k != i], 5, replace=False) for i in range(len(c))]))
    return out
def cases(C, lists):
    F = C.ffill(limit=3); end = F.index[-1]; R = list(lists); res = {}
    for T, T1 in zip(R, R[1:] + [end + pd.Timedelta("1h")]):
        c, tw = lists[T]; X = np.log(F.loc[T - pd.Timedelta("32D"):T1 + pd.Timedelta("80h"), c]); i = X.index; x = X.to_numpy(); m = (i >= T) & (i < T1)
        for L in (1, 4, 24):
            r = np.full_like(x, np.nan); r[L:] = x[L:] - x[:-L]; g = r - r[:, tw].mean(axis=2); s = pd.DataFrame(g).rolling(720, min_periods=600).std().shift(1).to_numpy(); z = g / s
            for late in (0, 1):
                for H in (1, 4, 24, 72):
                    f = np.full_like(x, np.nan); n = len(x) - H - late; f[:n] = np.exp(x[late + H:] - x[late:late + n]) - 1; t = f[:, tw].mean(axis=2); w = np.sign(g)
                    for Z in (2, 3):
                        k = m[:, None] & (np.abs(z) >= Z) & np.isfinite(f) & np.isfinite(t); a, b = np.nonzero(k); res.setdefault((L, Z, H, late), []).append(pd.DataFrame({"day": i[a].normalize(), "coin": (-w * f)[k] * 1e4, "twins": (w * t)[k] * 1e4}))
    return {k: pd.concat(v) for k, v in res.items()}
def tt(x, day, H): d = x.groupby(day).mean(); return round(float(d.mean() / d.std() * len(d) ** .5 / max(1, H / 24) ** .5), 1)
if __name__ == "__main__":
    C, V = data("wide"); D, Vd = C.resample("D").last(), V.resample("D").sum(); R = renewals(C, 3, 1); rows = []
    for kind, rng in (("twins", None), ("random five", np.random.default_rng(9))):
        S = cases(C, twin_lists(D, Vd, R, rng))
        for L in (1, 4, 24):
            for Z in (2, 3):
                for H in (1, 4, 24, 72):
                    a, l = S[L, Z, H, 0], S[L, Z, H, 1]; both = l.coin + l.twins
                    rows.append({"with": kind, "gap over h": L, "usual gaps": Z, "next h": H, "cases": len(a), "coin": a.coin.mean(), "twins": a.twins.mean(), "late: coin": l.coin.mean(), "late: twins": l.twins.mean(), "late both": both.mean(), "t before cost": tt(both, l.day, H), "coin after 19": tt(l.coin - 19, l.day, H), "both after 38": tt(both - 38, l.day, H)})
    T = pd.DataFrame(rows).round(1); T.to_csv(HERE / "fast_gaps.csv", index=False); print(T.to_string(index=False))
