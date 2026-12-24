"""B26, when must the market be shaken: 3 or 7 days BEFORE the fall, or over the 24 hours of the fall itself? And the split on the coins of the time, by year from 2018.   CACHE=DIR VENV_PYTHON fall_shaken_when.py   -> fall_shaken_when.json
Moments, gains and state of fall_shaken.py, on today's 24 (Kraken) and on the 25 most traded of the time, dead in (Binance). State read at the sign (24 h of the fall over 30 days), and the same figure 24, 72, 168 hours earlier; each cut at the middle one of all its earlier moments.
Asked before the result: does the gap stay when the state is read before the fall began (72, 168 h)? If only the reading at the sign holds, "already shaken" is the wrong word: it is the fall itself that is violent for its month.
Why this can't leak: every reading ends at or before the sign; bought an hour later; to 2026-08-31."""
import json, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
import fall_shaken as F
from falls_moments import C, h, kraken, member, perps, sign, spot
S, V = spot(); Q = perps(); first = S.apply(pd.Series.first_valid_index); LS = {}; LQ = {q: [p[:-4] for p in v[:25]] for q, v in json.loads((C / "lists_q75.json").read_text()).items()}
for q in pd.date_range("2018-01-01", "2021-10-01", freq="QS"): v = V[q - pd.Timedelta("90D"):q - pd.Timedelta("1D")].sum(); LS[str(q.date())] = list(v[(first <= q - pd.Timedelta("90D")) & (V.loc[q - pd.Timedelta("1D")] > 0)].sort_values(ascending=False).index)[:25]
def full(P, m, a, b): k, _ = sign(P, m, start=a); k = k[(k >= a) & (k <= b)]; d = F.frame(P, k, m); r = F.ratio(P, m); [d.__setitem__(f"{n} h", r.reindex(d.index - h(n)).to_numpy()) for n in (24, 72, 168)]; return d
K = kraken(); D = {"today's 24, Kraken": full(K, None, "2018-01", "2026-08-30"), "coins of the time": pd.concat([full(S, member(S, LS), "2018-01", "2021-12-29"), full(Q, member(Q, LQ), "2022-01", "2026-08-30")])}; out = {"columns": "moments, mean %, error, up"}
for n, d in D.items():
    d["cut"] = d.a.expanding(20).median().shift(1); out[f"{n}: by year, state at the sign"] = {int(y): F.two(x) for y, x in d.groupby(d.index.year)}; o = {}
    for k in ("a", "24 h", "72 h", "168 h"):
        z = d[d[k].notna()].copy(); z["c"] = z[k].expanding(20).median().shift(1); l = F.each(z, lambda x: (lambda r: [round(r, 2), round(r * ((len(x) - 2) / (1 - r * r)) ** .5, 1)])(float(x[k].corr(x.g, method="spearman")))); o["at the sign" if k == "a" else k + " before"] = {e: {**F.two(z[a:b], k, "c"), "link, errors": l[e]} for e, (a, b) in F.ER.items()}
    out[f"{n}: when the state is read"] = o; z = d.copy(); z["was"], z["is"] = z["72 h"] > z["72 h"].expanding(20).median().shift(1), z.a > z.cut; z = z[z.cut.notna()]; f = lambda x: [len(x), round(float(x.mean()), 2), round(float(x.std() / max(len(x), 1) ** .5), 2)] if len(x) > 1 else [len(x)]; out[f"{n}: shaken 3 days before (yes, no) x at the sign (yes, no)"] = {e: [f(z[a:b][(z[a:b].was == u) & (z[a:b]["is"] == w)].g) for u, w in ((True, True), (False, True), (True, False), (False, False))] for e, (a, b) in F.ER.items()}
print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
