"""What would tell "a weak year like the others" from "worn out"?   VENV_PYTHON tell.py   -> tables/tell.json
Written after weak.py's figures and before these: rising months of strong years paid 3 to 5.5 points, those of weak years (2018, 2022, 2025, 2026) 0.3 to 0.7. So rising months of a weak year say nothing; the first LASTING rise does.
LASTING RISE (known at the month's end, so usable live): the 25 coins' index ends the month over its close 6 months before. Shown: the bot's points in months that START in that state, by period; and in the others.
THE TEST PROPOSED: over the first N months that start in a lasting rise, the bot's average; WORN OUT if it earned under half of what such months gave to 2024. N = the smallest where a bot unchanged fails under 10 times in 100 and one that earns nothing passes under 10 in 100 (months drawn from those of 2018-24)."""
import json
import numpy as np, pandas as pd
import weak as W
from by_strategy import T
I = W.I.reindex(W.al).ffill(); e = I.resample("ME").last(); up = (e > e.shift(6)).shift(1); z = pd.DataFrame({"b": 100 * W.mo.b, "up": up.reindex(W.mo.index)})["2018":]; z["up"] = z.up.astype(bool); R = {}
for n, (a, b) in {"2018-24": (2018, 2024), "2025-26": (2025, 2026)}.items(): q = z[str(a):str(b)]; R[n] = {k: [round(float(v.b.mean()), 2), "+/-", round(float(v.b.std() / len(v) ** .5), 2), "months", len(v)] for k, v in (("starts in a lasting rise", q[q.up]), ("does not", q[~q.up]))}
R["by year, months that start in a lasting rise: points a month, months"] = {int(y): [round(float(v.b.mean()), 2), len(v)] for y, v in z[z.up].groupby(z[z.up].index.year)}
g = z[z.up][:"2024"].b.to_numpy(); mu = g.mean(); rng = np.random.default_rng(0); T_ = {}
for N in range(3, 25): a = g[rng.integers(0, len(g), (20000, N))].mean(1); T_[N] = [round(100 * float((a < mu / 2).mean()), 1), round(100 * float((a - mu >= mu / 2).mean()), 1)]
R["N: an unchanged bot called worn out | one that earns nothing passes, of 100"] = {N: v for N, v in T_.items() if N in (3, 6, 9, 12, 18, 24)}; R["smallest N"] = next((N for N, v in T_.items() if max(v) < 10), None)
R["state at the end of 2026-08"] = "lasting rise" if e.iloc[-1] > e.iloc[-7] else "not a lasting rise"
print("=====");  [print(k, "|", v) for k, v in R.items()]; (T / "tell.json").write_text(json.dumps(R, indent=1, default=str) + "\n")
