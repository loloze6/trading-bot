"""Dig 2, calm, sixth look: large days begun in calm go the way of the last day a little more often (55 +- 3 % in 2018-21, 56 +- 2 % in 2022-26, look5). Can it be used once the day shows itself?   VENV_PYTHON calm/look6.py old|new   -> calm/tables/cross_*.csv
Written before looking. State, last day's move and the coin's usual day (middle |daily move| of its 30 days before) read at midnight UTC. First hourly close of the day at which the coin has moved by k = 0.5 or 1 usual day from midnight: enter ONE HOUR LATER, leave at midnight or 24 hours after entry. Gain in the way of the crossing, bps, before costs; crossings WITH the last day apart from AGAINST it.
Years 2018-21 (research panel, hourly) and 2022-26 (perpetuals), errors from weeks. 2 eras x 3 states x 2 ways x 2 k x 2 exits = 48 cells: 2 or 3 pass 2 errors by luck.
A FACT only if, in calm, WITH beats 0 by 2 errors in both eras for the same k and exit. Expected: no, since size/ found nothing after breaks out of quiet: the part known at midnight is spent by the time the day shows itself.
And the plain reading from midnight on: a unit in the way of the last day, by state, kept to the next midnight: average, middle, and how much comes from large days and from the others."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look1 as L
from look1 import T, N
from look4 import save
def ev(H, a, b):
    S, _ = L.states(H); at = S[S.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize() + pd.Timedelta("1D"))); D = H[H.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize() + pd.Timedelta("1D"))); m = D.pct_change(fill_method=None); us = m.abs().rolling(30, min_periods=20).median(); O = []; days = D.index[(D.index >= a) & (D.index <= b)]
    for c in H:
        G = H[c].to_numpy(); pos = H.index.get_indexer(days)     # pos = bar opening at midnight; its close is one hour later
        for d, p, p0, s, m1, u in zip(days, pos, D[c].reindex(days), at[c].reindex(days), m[c].reindex(days), us[c].reindex(days)):
            if p < 0 or p + 50 > len(G) or not np.isfinite([p0, s, m1, u]).all(): continue
            r = G[p:p + 24] / p0 - 1; w1 = np.sign(m1); O.append((d, c, s, "midnight", 0, w1 * r[-1], np.nan, abs(r[-1]) > 2 * u))
            for k in (.5, 1.):
                h = np.flatnonzero(np.abs(r) >= k * u)
                if len(h) and h[0] < 22: i = h[0]; w = np.sign(r[i]); e = G[p + i + 1]; O.append((d, c, s, "with" if w == w1 else "against", k, w * (G[p + 23] / e - 1), w * (G[p + i + 25] / e - 1), np.nan))
    return pd.DataFrame(O, columns=["day", "coin", "st", "way", "k", "end", "h24", "large"])
def mean(z, c, wk): v = z[c].dropna(); d = pd.DataFrame({"v": v, "n": 1}).groupby(wk.reindex(v.index)).sum(); u = d.v.sum() / d.n.sum(); e = float(((d.v - u * d.n) ** 2).sum() ** .5 / d.n.sum()); return f"{1e4 * u:.0f} ({u / e:+.1f})"
def run(n):
    if n == "old": import fast; H, a, b = fast.panel("1h")["close"], "2018-06", "2021-12-30"
    else: C = L.closes(); H = C[C.index.minute == 45]; H.index = H.index - pd.Timedelta("45min"); a, b = "2022-01-01", "2026-08-29"
    E = ev(H, a, b); wk = E.day.dt.to_period("W"); R = []
    for j in range(3):
        z = E[(E.st == j) & (E.way == "midnight")]; big = z.large.astype(bool); R.append({"state": N[j], "way": "from midnight, with the last day", "k": 0, "number": len(z), "to midnight": mean(z, "end", wk), "after 24 h": "", "middle": round(1e4 * z.end.median()), "from large days": round(1e4 * z.end[big].sum() / len(z), 1), "from the others": round(1e4 * z.end[~big].sum() / len(z), 1)})
        for w in ("with", "against"):
            for k in (.5, 1.): z = E[(E.st == j) & (E.way == w) & (E.k == k)]; R.append({"state": N[j], "way": f"crossing {w} the last day", "k": k, "number": len(z), "to midnight": mean(z, "end", wk), "after 24 h": mean(z, "h24", wk)} | {str(y): mean(q, "h24", wk) for y, q in z.groupby(z.day.dt.year)})
    save(R, f"cross_{n}")
if __name__ == "__main__": run(sys.argv[1])
