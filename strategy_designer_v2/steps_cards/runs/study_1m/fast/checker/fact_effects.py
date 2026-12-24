"""C16, table 1's two lines on the 106 small effects netted, made again from their positions (price/tables/effects_positions.npz, taken as given) with my own account; then looked at for a hidden YES.
  CACHE=DIR VENV_PYTHON -W ignore fact_effects.py    -> fact_effects.json     (needs fact_learn.py's files, effects_positions.npz in CACHE)
Position known at an hour's end, held from then; Binance's perpetuals, their funding; each coin's own cost by year; shares of the account = position / coins priced. HOLDS if bps before cost and % a day come back within one error.
WHERE A YES COULD HIDE (written before: all shown, 14 readings; it is one only if above 0 by 2 errors at Kraken's own cost AND in 2025-26 above 0): slower (average over 48, 72, 168 h); orders only when the wanted change is large (bands of 0.1, 0.2, 0.3, 0.5 of a full position, on the hourly and on the 24 h book); only in the state where learning pays (moves of 13 times the cost, large coins); its largest positions only (half a full position or more).
Why this can't leak: finished positions; bands and averages look back; to 2026-08-31, read before for this figure."""
import json; from pathlib import Path
import numpy as np, pandas as pd
import fact_learn as L; from fact_shared import C, theirs
z = np.load(C / "effects_positions.npz"); P = pd.DataFrame(np.cumsum(z["change"].T.astype(int), axis=0) / 1000, pd.date_range(str(z["first"]), periods=int(z["hours"]), freq="h"), list(z["coins"])); col = [c if c in P else {"PEPE": "1000PEPE", "1000PEPE": "PEPE"}[c] for c in L.cols]; P = P[col].set_axis(L.cols, axis=1); ok = L.P.notna().reindex(P.index)[L.cols].fillna(False)
def acc(p, cost=None):
    h = p.where(ok, 0).div(ok.sum(axis=1).clip(lower=1), axis=0).shift(1).reindex(L.IX).fillna(0).to_numpy(); t = np.abs(np.diff(h, axis=0, prepend=np.zeros((1, h.shape[1])))); g = h * L.RB - h * L.FU; c = L.COST if cost is None else np.full_like(L.COST, cost * 1e-4); return pd.DataFrame({"net": (g - t * c).sum(1), "g": g.sum(1), "t": t.sum(1)}, L.IX).resample("D").sum()
pc = lambda v: [round(100 * float(v.mean()), 3), round(100 * float(v.std() / len(v) ** .5), 3)]
def show(p):
    a = acc(p); r = a.g.sum() / a.t.sum(); return {"before cost, bps a dollar, error": [round(1e4 * float(r), 1), round(1e4 * float(((a.g - r * a.t) ** 2).sum() ** .5 / a.t.sum()), 1)], "accounts a day": round(float(a.t.mean()), 2), "by year, bps": {int(y): round(1e4 * float(v.g.sum() / v.t.sum()), 1) for y, v in a.groupby(a.index.year)}, "% a day, own cost": pc(a.net), "own cost, 2025-26": pc(a.net["2025":]), "5 bps": pc(acc(p, 5).net), "2 bps": pc(acc(p, 2).net)}
def band(p, b):
    x = p.to_numpy(); o = np.zeros_like(x); h = np.zeros(x.shape[1])
    for i in range(len(x)): m = np.abs(x[i] - h) > b; h = np.where(m, x[i], h); o[i] = h
    return pd.DataFrame(o, p.index, p.columns)
if __name__ == "__main__":
    A = P.rolling(24, min_periods=1).mean(); O = {"netted, hourly": show(P), "averaged over 24 h": show(A)}
    for h in (48, 72, 168): O[f"averaged over {h} h"] = show(P.rolling(h, min_periods=1).mean())
    for n, q in (("hourly", P), ("24 h", A)):
        for b in (.1, .2, .3, .5): O[f"{n}, orders of {b} or more"] = show(band(q, b))
    m, big, *_ = theirs(L.H_); S = ((m >= 13) & big).reindex(P.index)[L.cols].fillna(False); O["only in learning's state"] = show(P.where(S, 0)); O["24 h, only in learning's state"] = show(A.where(S, 0)); O["only half a full position or more"] = show(P.where(P.abs() >= .5, 0))
    for k, v in O.items(): print(k, json.dumps(v))
    Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
