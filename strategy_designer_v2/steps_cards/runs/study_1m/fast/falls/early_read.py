"""Reading of early.py's full result (3 h, way A): error of the change of Sharpe, what one day weighs, both factors of the gain.   VENV_PYTHON falls/early_read.py   (after the result: describes it, does not judge it; the mark is judged on early_3h.csv with every fall in)
Why this can't leak: only reads early_falls_3h.csv and bot_daily."""
import numpy as np, pandas as pd
from pathlib import Path
H = Path(__file__).resolve().parent; d = pd.read_csv(H / "tables/early_falls_3h.csv", index_col=0, parse_dates=True); bd = 1e4 * pd.read_csv(H.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; sh = lambda x: x.mean() / x.std() * 365 ** .5; rng = np.random.default_rng(0)
for p, a, b in (("2018-21", "2018-09-02", "2021-12-31"), ("2022-26", "2022-01-02", "2026-08-30")):
    base = bd[a:b]; x = d[d.years == p]; march = x.index.normalize() == pd.Timestamp("2020-03-12")
    for name, y in (("all falls", x), ("without 12 March 2020", x[~march]), ("clock within 1 h", x[x.wait <= 1]), ("within 1 h, without 12 March 2020", x[(x.wait <= 1) & ~march]), ("later than 1 h", x[x.wait > 1])):
        if p == "2022-26" and "without" in name: continue
        add = y.net.groupby(y.index.normalize()).sum().reindex(base.index).fillna(0); n = len(base) // 28; B, A = base.to_numpy()[:n * 28].reshape(n, 28), add.to_numpy()[:n * 28].reshape(n, 28); s = []
        for _ in range(2000): k = rng.integers(0, n, n); s.append(sh(pd.Series((B[k] + A[k]).ravel())) - sh(pd.Series(B[k].ravel())))
        ex = (y["at the hour"] - y.before).mean(); print(p, "|", name, "|", len(y), "falls | net a fall", round(y.net.mean(), 1), "bps | change of Sharpe", f"{sh(base + add) - sh(base):+.2f} (error {np.std(s):.2f}, 5-95 % {np.quantile(s, .05):+.2f} to {np.quantile(s, .95):+.2f})", "| added side, % of account", round(ex, 2), "| gain on the added side, %", round(y.gain.sum() / 100 / (y["at the hour"] - y.before).sum() * 100, 2), "| falls a year", round(len(y) / (len(base) / 365), 1), "| bps a day", round(add.mean(), 3))
