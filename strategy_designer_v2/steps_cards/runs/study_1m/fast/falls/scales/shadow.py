"""Is the 4-hour shared fall the real one, and the 24-hour one its shadow? Written before its figures (2026-12-24). Observation to 2026-08-31, one vote an event.   VENV_PYTHON -W ignore falls/scales/shadow.py -> tables/shadow.json
State and coins of scales.py. IF the 4-hour fall were the real one, 4-hour shared falls would come back whether or not the 24 hours are shared too, and 24-hour ones only when 4 hours are.
Four kinds, at the first hour of the event (48 hours without one of its own sort before): 4 h shared, and 24 h shared at that hour | 4 h shared, 24 h not | 24 h shared, and 4 h shared at that hour | 24 h shared, 4 h not.
Next 24 hours, bought an hour later, before cost; 2018-21 and 2022-26. The first and third are nearly the same moments seen from two sides.
READING: the 4-hour one is real if `4 h shared, 24 h not` is above an ordinary day at 2 errors. EXPECTED: no: it needs both."""
import json
import numpy as np, scales as z
from scales import T, world, share, events, pair
F, M, P, need = world("25"); ix = M.index; a, b = (share(F, M, L, need).to_numpy() for L in (4, 24)); import pandas as pd; A, B = pd.Series(a, ix), pd.Series(b, ix); n = len(P); R = {}; nxt = np.r_[P[25:] / P[1:n - 24] - 1, np.full(25, np.nan)]
for lab, x, y, w in (("4 h shared, and 24 h too", A, B, True), ("4 h shared, 24 h not", A, B, False), ("24 h shared, and 4 h too", B, A, True), ("24 h shared, 4 h not", B, A, False)):
    v = x.where((y >= 2 / 3) == w); k = events(v, 2 / 3, 9, 48); k = k[(ix[k] >= "2018-01-01") & np.isfinite(nxt[k])]; yr = ix[k].year; R[lab] = {"2018-21": pair(nxt[k[yr <= 2021]]), "2022-26": pair(nxt[k[yr >= 2022]]), "all": pair(nxt[k])}
R["any hour: 2018-21, 2022-26"] = [round(1e4 * float(np.nanmean(nxt[(ix.year >= p) & (ix.year <= q)])), 1) for p, q in ((2018, 2021), (2022, 2026))]; (T / "shadow.json").write_text(json.dumps(R, indent=1) + "\n"); [print(k, v) for k, v in R.items()]
