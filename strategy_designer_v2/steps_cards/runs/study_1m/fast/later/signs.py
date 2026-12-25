"""Are the signs of time_coins.py more than "this coin swings much"? (RUN.md, second look)   VENV_PYTHON -W ignore later/signs.py   -> later/tables/signs.json
Why this can't leak: swing and answer to the average use the 90 days before the quarter; the gain is the quarter's own."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; D1 = pd.Timedelta("1D"); R = pd.read_csv(HERE / "tables/rows.csv.gz", parse_dates=["q"]); sys.path.insert(0, str(HERE)); import exchanges as EX; C = EX.read("perp")["close"]; r = C.pct_change(fill_method=None).clip(-.95, 3); GOOD = {"age": 1, "new supply 12 m": -1, "share out": 1, "perp part": -1, "open to worth": -1, "funding 90 d": 1, "gain on BTC 365 d": 1, "under its top": 1, "traded to worth": -1, "swing": -1, "answer": -1}
sw, an = [], []
for q, x in R.groupby("q"): z = r.loc[q - 90 * D1:q - D1, x.coin]; m = z.mean(axis=1); sw += list(z.std()); an += [z[c].cov(m) / m.var() for c in z]
R = R.sort_values("q", kind="stable"); R["swing"], R["answer"] = sw, an; X = R[R.coin != "BTCUSDT"].copy(); Y = X.q.dt.year; mk = X.groupby("q").gain.mean(); out = {}; ts = lambda k: round(float(k.mean() / (k.std() / k.notna().sum() ** .5)), 1)
def resid(a, Z): Z = np.column_stack([np.ones(len(a)), Z]); return a - Z @ np.linalg.lstsq(Z, a, rcond=None)[0]
def left(x, s):
    z = x[[s, "gain", "swing", "answer"]].dropna().rank().to_numpy(float); return np.corrcoef(resid(z[:, 0], z[:, 2:]), resid(z[:, 1], z[:, 2:]))[0, 1] if len(z) >= 20 else np.nan
def money(x, s):
    z = x[[s, "gain"]].dropna(); n = len(z) // 3; z = z.sort_values(s, ascending=GOOD[s] < 0); return z.gain[:n].mean() - z.gain[-n:].mean() if n >= 6 else np.nan
def inside(x, s):
    z = x[[s, "gain", "swing"]].dropna().copy()
    if len(z) < 20: return np.nan
    z["g"] = pd.qcut(z.swing, 5, labels=False); z["hi"] = z.groupby("g")[s].rank(pct=True) > .5; d = z.groupby(["g", "hi"]).gain.mean().unstack(); return GOOD[s] * float((d[True] - d[False]).mean())
by = lambda k: {**{str(y): round(float(v.mean()), 2) for y, v in k.groupby(k.index.year)}, "all": round(float(k.mean()), 2), "t": ts(k), "above 0": f"{int((k > 0).sum())} of {int(k.notna().sum())}"}
for s in GOOD:
    g = X.groupby("q"); a = g.apply(lambda x: x[[s, "gain"]].dropna().rank().corr().iloc[0, 1]) * GOOD[s]; o = {"link": by(a)}
    if s not in ("swing", "answer"): o["link, swing and answer out"] = by(g.apply(lambda x: left(x, s)) * GOOD[s])
    m = 100 * g.apply(lambda x: money(x, s)); o["good third less bad third, % a quarter"] = by(m) | {"rising quarters": round(float(m[mk > 0].mean()), 1), "falling quarters": round(float(m[mk <= 0].mean()), 1)}; o["good half less bad half among coins of like swing, % a quarter"] = by(100 * g.apply(lambda x: inside(x, s))) if s != "swing" else None; out[s] = o
for t in ("link", "link, swing and answer out", "good third less bad third, % a quarter", "good half less bad half among coins of like swing, % a quarter"): print("\n" + t + "  (signed: above 0 = the good end did better)\n", pd.DataFrame({s: o[t] for s, o in out.items() if o.get(t)}).T.to_string())
(HERE / "tables/signs.json").write_text(json.dumps(out, indent=1) + "\n"); print("rising quarters", int((mk > 0).sum()), "falling", int((mk <= 0).sum()))
