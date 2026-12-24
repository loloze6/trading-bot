"""Facts for the register: each of the 12 patterns BEFORE costs, before and after its publication, to 2021-12-31 only (no mark, no choice; asked by the study session after the readings).   /root/venv/bin/python -W ignore second_book/facts.py   -> facts.json
Why this can't leak: second_book.py's sizes, the raw prices that stop at 2021."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import second_book as S
P, rf = S.prices(); assert rf.index.max() <= pd.Timestamp("2021-12-31"); A = S.ideas(P, rf, S.fed(), S.rates_()); PUB = [2008, 2013, 1988, 2008, 2012, 2017, 2013, 2002, 2013, 2013, 2011, 2013]; out = {}; r = lambda x: None if x != x else round(float(x), 2)
for (k, (W, f, ms)), y in zip(A.items(), PUB):
    d, _ = S.account(W, f, P, rf); g = d.gross; a, b = g[:str(y)], g[str(y + 1):]; h = S.account(S.even(P["close"][ms].notna().astype(float).where(P["close"][ms].notna())), "close", P, rf, 0.)[0].gross.reindex(d.index).fillna(0); X = np.c_[np.ones(len(d)), h]; q = np.linalg.lstsq(X, g.to_numpy(), rcond=None)[0]; e = g.to_numpy() - X @ q; se = (e @ e / (len(g) - 2) * np.linalg.inv(X.T @ X)[0, 0]) ** .5; bp = lambda z: r(1e4 * z.gross.sum() / z.traded.sum()) if z.traded.sum() else None
    out[k] = {"from": str(d.index[0].year), "published": y, "all, before costs: sharpe, t": [r(S.sh(g)), r(S.tt(g))], "t once holding is out": r(q[0] / se), "to its publication": [r(S.sh(a)), r(S.tt(a))], "after": [r(S.sh(b)), r(S.tt(b))], "bps a dollar traded: all, to, after": [bp(d), bp(d[:str(y)]), bp(d[str(y + 1):])], "5-year stretches": {f"{u}-{str(v)[2:]}": r(S.sh(g[str(u):str(v)])) for u, v in ((1993, 2001), (2002, 2007), (2008, 2012), (2013, 2017), (2018, 2021))}}; print(k, "|", *[v for v in out[k].values()], sep=" | ")
(H / "facts.json").write_text(json.dumps(out, indent=1) + "\n")
