"""Direction 17, the addition asked: each rule's book in the weak years apart, when they are the unseen year.   VENV_PYTHON choose/weak_years.py   -> choose/tables/weak_years.json
Written before its figures. Same rules, pool, book as choose.py; nothing new is chosen. The gain is in points of the year for a book sized, on its PAST swing, to 20 % a year (so known before).
2018: its past is 2016-17 only; 2026 (to August; an idea needs 100 days there): both are tried with the ideas whose record covers them; under 30 ideas in the pool, or none kept by a rule, the year is NOT TESTABLE and is said so.
Error of a year's gain: blocks of 30 days drawn again. Weak years pooled = the testable ones."""
import json
import numpy as np, pandas as pd
import choose as c
from pathlib import Path
I = pd.read_pickle(Path.home() / "fade_cache/ideas_clean.pkl"); m, tr = c.prices(); ix = pd.date_range("2016-01-02", "2026-08-31"); Z = pd.DataFrame({k: v.net for k, v in I.items()}).reindex(ix); ON = pd.DataFrame({k: v.on for k, v in I.items()}).reindex(ix).fillna(False).astype(bool); R = {}; rng = np.random.default_rng(0); P = {r: [] for r in c.NAMES}
for y in (2018, 2022, 2025, 2026):
    p, u = Z[:str(y - 1)], Z.loc[str(y)]; ok = [k for k in Z if p[k].dropna().index.year.nunique() >= 2 and ON[k][:str(y - 1)].sum() >= 24 and ON.loc[str(y), k].sum() >= 5 and u[k].notna().sum() >= (100 if y == 2026 else 200)]; R[y] = {"ideas in the pool": len(ok)}
    if len(ok) < 30: R[y]["NOT TESTABLE"] = True; continue
    q = c.keep(p[ok], ON, m, tr)
    for r, ks in c.pick(q).items():
        if not ks: R[y][r] = "none kept"; continue
        d = c.book(ks, q, Z, y) * .2 / 365 ** .5; P[r].append(d) if y != 2018 else None; b = [100 * d.to_numpy()[(rng.integers(0, len(d) - 29, len(d) // 30)[:, None] + np.arange(30)).ravel()].mean() * 365 for _ in range(1000)]; R[y][r] = {"ideas": len(ks), "points a year": round(36500 * float(d.mean()), 1), "5 to 95": [round(float(x), 1) for x in np.percentile(b, [5, 95])], "sharpe": round(c.sh(d), 2)}
for y, v in R.items(): print(y, v)
(c.T / "weak_years.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
