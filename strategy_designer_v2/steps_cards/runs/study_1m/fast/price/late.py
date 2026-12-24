"""Dig 9: learning in the state filled a minute late at the mark, in the two factors, by year (asked by the study session for the 20:00 report, 2026-12-24). mixed.py's fill, unchanged: no new reading, the same days as its line.
  CACHE=DIR VENV_PYTHON -W ignore price/late.py    -> tables/late.json          Why this can't leak: tonight.py's note; finished positions, days to 2026-08-31."""
import contextlib, io, json
from pathlib import Path
import numpy as np, pandas as pd
with contextlib.redirect_stdout(io.StringIO()): import tonight as Z
from tonight import L, HERE, pct
MN = pd.read_pickle(Path(L.C) / "minute.pkl"); slip = (MN[1] / MN[0] - 1).reindex(L.IX)[L.cols].fillna(0).clip(-.2, .2).to_numpy(); p = pd.DataFrame(Z.p, L.P.index, L.cols).where(L.P.notna(), 0); h = p.div(np.maximum(p.abs().sum(axis=1), 5), axis=0).shift(1).reindex(L.IX).fillna(0).to_numpy(); d = np.diff(h, axis=0, prepend=np.zeros((1, h.shape[1]))); lost = pd.Series((d * slip).sum(1), L.IX).resample("D").sum(); R = {}
f = lambda z: {"net bps a dollar": round(1e4 * float(z.net.sum() / z.t.sum()), 1), "accounts a day": round(float(z.t.mean()), 2), "% a day, error": pct(z.net), "sharpe": round(float(z.net.mean() / z.net.std() * 365 ** .5), 2)}
for n, b in (("Kraken's own", None), ("5", 5), ("before trading costs", 0)):
    x = L.account(Z.p, 0, L.RK, Z.flat(b)); R[n] = {}
    for w, l in (("at the hour", 0), ("a minute late", lost)): y = x.assign(net=x.net - l); R[n][w] = {"all": f(y), **{str(k): f(v) for k, v in y.groupby(y.index.year)}, "2025-26": f(y["2025":]), "without its 10 best days, % a day": round(100 * float(y.net.sort_values()[:-10].mean()), 3)}; print(n, w, json.dumps(R[n][w]))
M = json.loads((HERE / "tables/mixed.json").read_text()); assert all(abs(R[k]["a minute late"]["all"]["sharpe"] - M[f"{k} | with learning, a minute late at the mark"]["learning alone, sharpe"]) < .011 for k in ("Kraken's own", "5")), "not mixed.py's line"
(HERE / "tables/late.json").write_text(json.dumps(R, indent=1) + "\n")
