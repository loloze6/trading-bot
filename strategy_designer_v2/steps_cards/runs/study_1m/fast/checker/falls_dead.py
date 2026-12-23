"""falls in agitation: who are the coins that stopped, and are their gains real prices? And the way in and out paid at the next hour's price.  CACHE=DIR VENV_PYTHON falls_dead.py    To 2021 only."""
import json, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import falls as A
X, top = A.hours("TIME25"); w, C = A.pieces(X, top); s, h, n, m = A.run(w, C, top, fund=False, split=True); out = {}
dead = [c for c in C if C[c].last_valid_index() < pd.Timestamp("2021-12-30")]; r = C.ffill().pct_change(fill_method=None)
out["stopped coins: last day, gain %, gain in the last 7 days traded, largest 4 h move held %"] = {c: [str(C[c].last_valid_index().date()), round(100 * float(s[c].sum()), 2), round(100 * float(s[c][C[c].last_valid_index() - pd.Timedelta(days=7):].sum()), 2), round(100 * float(r[c].where(h[c] > 0).abs().max()), 1)] for c in dead}
b = s.drop(columns=dead).sum(axis=1); out["without them"] = A.show(b, m)[0]
hole = {c: 0 for c in C}; g = X.isna() & X.ffill().notna() & X[::-1].ffill()[::-1].notna(); out["hours without a price while the coin is listed, % in all, % while held"] = [round(100 * float(g.sum().sum() / X.notna().sum().sum()), 2), round(100 * float((C.isna() & (h > 0)).sum().sum() / (h > 0).sum().sum()), 2)]
e = pd.DataFrame({"gain": s.sum(axis=1), "at work": h.sum(axis=1) / n}); f = (1 + A.day(e.gain)).cumprod(); out["worst fall %, day it ended"] = [round(100 * float((1 - f / f.cummax()).max()), 1), str((1 - f / f.cummax()).idxmax().date())]; out["worst 5 days %"] = {str(k.date()): round(100 * float(v), 1) for k, v in A.day(e.gain).nsmallest(5).items()}; out["money at work: average, most, %"] = [round(100 * float(e["at work"].mean()), 1), round(100 * float(e["at work"].max()), 1)]
d = A.day(e.gain)["2017-10":]; mk = A.day(m).reindex(d.index); out["market before the day (its last N days, today left out): sharpe, sum %, days after a fall; after a rise"] = {N: [[A.SH(d[q]), round(100 * float(d[q].sum())), int(q.sum())] for q in ((mk.shift(1).rolling(N).sum() < 0), (mk.shift(1).rolling(N).sum() >= 0))] for N in (30, 90)}
A.U.Path(__file__).with_name("falls_dead.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
