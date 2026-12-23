"""FALLS IN AGITATION on coins that died, and its worst coin (asked by the study session). A reading of the figures of once.py's list (a quantity bought once, 25 most traded at the time), no variant.   VENV_PYTHON size/dead.py   -> size/dead.json
Dead = no Binance price in the last month of 2021 (removed), or under a tenth of its highest price at the end of 2021. A coin removed while held is sold at its last price: shown apart, at half that price instead."""
import json, sys
import numpy as np, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import minutes, fast, once; from breaks import HERE
sys.path.insert(0, str(HERE.parent / "scales")); import at_the_time as L
px = L.merged("1h"); M = L.members(px, "1h"); C = px["close"]; x, k = once.pieces(C, M); C4 = C.resample("4h").last(); x = x.reindex(C4.index).fillna(0); k = k.reindex(C4.index).fillna(False).astype(bool); N = k.sum(axis=1).replace(0, np.nan); g, c, f = (z.div(N, axis=0)[L.A:] for z in once.units(x, C4)); net = (g - c - f).sum() * 100
last = C.apply(lambda s: s.last_valid_index()); gone = last < pd.Timestamp("2021-12-01"); deep = (C.ffill().iloc[-1] / C.max() < .1) & ~gone; on = c.sum() > 0; R = {}
for n, m in {"all": on, "removed from Binance by 2021-12": on & gone, "still listed, under a tenth of its highest": on & deep, "the others": on & ~gone & ~deep}.items(): R[n] = {"coins": int(m.sum()), "up": int((net[m] > 0).sum()), "gain, % of the account": round(float(net[m].sum()), 1), "bps a dollar": round(1e4 * float(g.loc[:, m].sum().sum() / (c.loc[:, m].sum().sum() / fast.COST)), 1)}
R["worst coins, % of the account"] = {i: round(float(v), 2) for i, v in net[on].nsmallest(5).items()}; R["best coins"] = {i: round(float(v), 2) for i, v in net[on].nlargest(5).items()}
U = (x / C4.ffill()).fillna(0).rolling(6, min_periods=1).sum(); R["held when removed: coins, loss if sold at half price, % of the account"] = [sum(1 for i in C4 if on[i] and gone[i] and U[i][last[i].floor("4h")] > 0), round(100 * sum(float(U[i][last[i].floor("4h")] * C4[i].ffill()[last[i].floor("4h")] / N[last[i].floor("4h")] / 2) for i in C4 if on[i] and gone[i] and U[i][last[i].floor("4h")] > 0 and N[last[i].floor("4h")] > 0), 2)]
T = ((C4.ffill().shift(-6) / C4 - 1).where(x > 0))[L.A:]; w = T.stack().nsmallest(5); R["worst pieces, % of the piece in its 24 h"] = {f"{b.date()} {i}": round(100 * float(v), 1) for (b, i), v in w.items()}
for a, b in R.items(): print(a, b)
(HERE / "dead.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
