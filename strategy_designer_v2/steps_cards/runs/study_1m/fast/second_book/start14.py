"""Diagnosis of variant 14's first years (after its reading; decides nothing): the short-fall line's scale of 21.8 in early 1994.   /root/venv/bin/python -W ignore second_book/start14.py -> start14.json
Prices to 2021-12-31 only."""
import json, book14 as B, second_book as S, pandas as pd, numpy as np
P, rf = S.prices(); assert rf.index.max() <= pd.Timestamp("2021-12-31"); A, ac, sw, cal, E = B.setup(P, rf, S.fed(), S.rates_()); K = json.loads((B.H / "book14.json").read_text()); cs, fu = K["cost a side, bps"], K["funding less the bill, a year"]
C = {"no cost": ({m: 0. for m in S.ALL}, None), "(a) 9 bps": ({m: 9. for m in S.ALL}, None), "(b) 2,500 USD": ({m: cs[m][1] if m in cs else 9. for m in S.ALL}, fu)}; fz = {y: B.TRUE for y in set(cal.year)}; tw = B.picks(ac, cal); r = lambda x: round(float(x), 2); out = {}
for nm, z in (("as frozen", sw), ("scale never over 8", sw.clip(upper=8.))):
    for c, (k, f) in C.items():
        d, W = B.book(A, z, cal, E, P, rf, fz, k, f); L = B.alone(A, W, P, rf, k, f)[[1, 3, 5, 6, 8, 11]].loc[d.index]; o = {"largest size": r(d["size"].max())}
        for a in ("1993", "1996", "2004"):
            l = L[a:]; s = float(np.mean([S.sh(l[n]) for n in l])); q = float(l.corr().to_numpy()[np.triu_indices(6, 1)].mean()); n = .86 ** 2 * (1 - q) / (s * s - .86 ** 2 * q); o[f"from {a}"] = {"sharpe": r(S.sh(d.net[a:])), "mean sharpe, link": [r(s), r(q)], "ideas needed": round(n, 1) if n > 0 else None, "most any number gives": r(s / q ** .5)}
        out[f"{nm}, {c}"] = o
for c, (k, f) in C.items(): d = B.book(A, sw, cal, E, P, rf, tw, k, f)[0]; out[f"twin, {c}"] = {"from 2004": r(S.sh(d.net["2004":]))}
(B.H / "start14.json").write_text(json.dumps(out, indent=1) + "\n"); [print(k, json.dumps(v)) for k, v in out.items()]
