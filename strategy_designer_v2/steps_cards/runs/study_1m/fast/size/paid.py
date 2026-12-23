"""What the candidate (falls.py, unchanged) would have paid in a panic, on Binance's minutes. An execution measure: no variant, nothing chosen.   VENV_PYTHON paid.py   -> paid.json
Written before its result: the orders leave at the 4-hour bar's end. Read: a) filled at the open one minute, then five minutes later; b) the harshest: each buy at the HIGHEST price of the first minute (then of the first five), each sale at the lowest.
All on top of 9.5 bps a side. The candidate is robust to its execution if b) over one minute keeps a Sharpe over 1. Spot from 2018, and the perpetual (what the bot trades) from 2020 with its own prices.
Why this can't leak: the size is decided on closed hours; the prices read here come after, as fills only."""
import json
import numpy as np, pandas as pd
import minutes, fast, candles, falls, states
from attack import t_
from breaks import HERE
B = candles.panel("1h")["close"]; X = falls.signal(B); R = {}
for kind, a in (("spot", "2018"), ("perp", "2020-04")):
    cs = [c for c in minutes.coins(kind) if c in B]; C, E = {}, {k: {} for k in ("1 minute later", "5 minutes later", "worst price of 1 minute", "worst price of 5 minutes")}; lo = {}
    for c in cs:
        t0, M = minutes.load(c, kind); H = states.hours(t0, M).close; C[c] = H.resample("4h").last(); i = ((C[c].index + pd.Timedelta("4h") - t0) / pd.Timedelta("1min")).astype(int).to_numpy(); n = len(M["open"]); at = lambda v, j: np.where(j < n, v[np.minimum(j, n - 1)], np.nan); s = lambda v: pd.Series(v, C[c].index)
        E["1 minute later"][c] = s(at(M["open"], i + 1)); E["5 minutes later"][c] = s(at(M["open"], i + 5)); E["worst price of 1 minute"][c] = s(at(M["high"], i)); lo[1, c] = s(at(M["low"], i)); hi, l5 = np.array([at(M["high"], i + k) for k in range(5)]), np.array([at(M["low"], i + k) for k in range(5)]); E["worst price of 5 minutes"][c] = s(np.nanmax(hi, 0)); lo[5, c] = s(np.nanmin(l5, 0))
    P = pd.DataFrame(C)[a:"2021"].asfreq("4h"); P = P.where(B.reindex(columns=cs).resample("4h").last().reindex(P.index).notna()); px = {"close": P, "bar": "4h", "from": None}; h, r, g, c_, f, t, n = fast.run(X, px); d = h.diff().fillna(h); day = lambda z: z.sum(axis=1).div(n).fillna(0).resample("D").sum(); base = day(g - c_ - f); R[kind] = o = {"as judged, sharpe, t": [fast.sh(base), t_(base)]}; ref = P.ffill()
    for k, v in E.items():
        up = pd.DataFrame(v).reindex(P.index) / ref - 1; dn = pd.DataFrame({x: lo[1 if "1" in k else 5, x] for x in cs}).reindex(P.index) / ref - 1 if "worst" in k else up
        dd = d.shift(-1).fillna(0); extra = dd.clip(lower=0) * up.fillna(0) + dd.clip(upper=0) * dn.fillna(0); z = base - day(extra); o[k] = {"sharpe": fast.sh(z), "t": t_(z), "paid beyond the close, bps a dollar": round(1e4 * extra.sum().sum() / dd.abs().sum().sum(), 1)}
    print(kind, json.dumps(o, indent=1))
(HERE / "paid.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
