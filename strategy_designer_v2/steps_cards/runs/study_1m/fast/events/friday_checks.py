"""What carries bet 20 (Friday 08:00 to Saturday 08:00 UTC, long)? No choice is made here: the bet stays as written. To 2021-12-31.
  /root/venv/bin/python -W ignore events/friday_checks.py   -> events/results/friday_checks.json
1. Chance: the days of each week shuffled 2,000 times; how often does the best of the 7 days reach Friday's t? 2. Each coin; 3. without the best weeks; 4. expiry or Friday: monthly expiry Fridays
against the others; 5. against holding the same coins all week. Gains of the average coin before costs, bps; Kraken's hourly opens (fast.panel).
Why this can't leak: a description of the past; no decision reads it."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); import fast
O = fast.panel("1h")["open"]; d = O[O.index.hour == 8]; d.index = d.index.normalize(); d = d.asfreq("D"); R = (d.shift(-1) / d - 1)["2016":"2021-12-30"]; r = R.mean(axis=1).dropna(); T = lambda x: x.mean() / x.std() * len(x) ** .5
fr = r[r.index.dayofweek == 4]; out = {"weeks": len(fr), "t of the 7 days, Monday first": [round(float(T(r[r.index.dayofweek == k])), 2) for k in range(7)]}
w = r[r.index >= r.index[r.index.dayofweek == 0][0]].asfreq("D"); print("days without a price:", int(w.isna().sum())); n = len(w) // 7; A = w.values[:7 * n].reshape(n, 7); rng = np.random.default_rng(1); A = A[~np.isnan(A).any(axis=1)]; out["whole weeks shuffled"] = len(A)
best = np.array([max(T(c) for c in rng.permuted(A, axis=1).T) for _ in range(2000)]); out["shuffled weeks: best day's t, middle and highest of 2,000"] = [round(float(np.median(best)), 2), round(float(best.max()), 2)]; out["of 2,000, at least Friday's"] = int((best >= T(fr)).sum())
F = R[R.index.dayofweek == 4]; out["by coin [weeks, bps, t]"] = {c: [int(F[c].count()), round(1e4 * F[c].mean()), round(float(T(F[c].dropna())), 1)] for c in F if F[c].count() > 20}
s = fr.sort_values(ascending=False); out["bps: all, middle, without the 5 best, without the 10 best weeks"] = [round(1e4 * x) for x in (fr.mean(), fr.median(), s[5:].mean(), s[10:].mean())]
last = (fr.index + pd.Timedelta("7D")).month != fr.index.month; out["monthly expiry Fridays, the others: bps [weeks]"] = [[round(1e4 * fr[m].mean()), int(m.sum())] for m in (last, ~last)]
out["Friday, any other day: bps"] = [round(1e4 * fr.mean()), round(1e4 * r[r.index.dayofweek != 4].mean())]; out["by half year, bps"] = {f"{y}H{h}": round(1e4 * v.mean()) for (y, h), v in fr.groupby([fr.index.year, (fr.index.month > 6) + 1])}
(HERE / "results/friday_checks.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
