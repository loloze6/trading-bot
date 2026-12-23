"""Back to the finding itself: the next 24 hours after a day's rise and after a day's fall, by state. A table, no rule.   VENV_PYTHON size/root.py   -> size/root.json
Written before its result, after four.py showed that standing aside in agitation HURTS follow signals on the coins of the time. "In agitation a move comes back" says: after a rise the next day is under the coin's average, after a fall over it.
If only falls come back, the finding was one-sided, and must be said so everywhere. Three places: 25 most traded at the time; our 25 on Binance; our 25 on Kraken from 2016. Read every 4 hours, one bar (4 h) late, in bps, less the place's average next day in all
states; error from 7-day blocks. Why this can't leak: state and move from closed hours; the next day is what is described."""
import json, sys
import four, numpy as np, pandas as pd, minutes, fast, candles, sign2
from breaks import limits, HERE
p1 = four.L.merged("1h"); M = four.L.members(p1, "1h"); B, K = candles.panel("1h")["close"], fast.panel("1h")["close"]; R = {}
for n, (C, m, a) in {"25 most traded at the time": (p1["close"], M, "2018-08-26"), "our 25, Binance": (B, B.notna(), "2018"), "our 25, Kraken": (K, K.notna(), "2016")}.items():
    q = sign2.ratio(C)[0]; ref = q.where(m); hi, lo = limits(ref, .8), limits(ref, .2); ok = hi.notna().to_numpy()[:, None] & q.notna() & m; S = {"calm": q.lt(lo, axis=0) & ok, "agitated": q.gt(hi, axis=0) & ok}; S["between"] = ok & ~S["calm"] & ~S["agitated"]
    P = C.ffill(limit=6); mv = C / C.shift(24) - 1; nx = P.shift(-28) / P.shift(-4) - 1; at = lambda z: z[z.index.hour % 4 == 3][a:]; nx, mv = at(nx), at(mv); base = float(nx.where(at(ok)).stack().mean()); o = R[n] = {"average next day, bps": round(1e4 * base, 1)}
    for s in ("calm", "between", "agitated"):
        for w, g in (("after a rise", mv > 0), ("after a fall", mv < 0)):
            z = (nx - base).where(at(S[s]) & g); x, c = z.sum(axis=1).resample("7D").sum(), z.count(axis=1).resample("7D").sum(); u = x.sum() / c.sum(); o[f"{s}, {w}"] = [round(1e4 * u, 1), "+/-", round(1e4 * float(((x - u * c) ** 2).sum() ** .5 / c.sum()), 1)]
    print(n, json.dumps(o), flush=True)
(HERE / "root.json").write_text(json.dumps(R, indent=1) + "\n")
