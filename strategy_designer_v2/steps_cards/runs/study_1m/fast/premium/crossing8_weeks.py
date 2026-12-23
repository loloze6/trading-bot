"""Does the difference of crossing 8 (gap) hang on a few crashes? The measure of crossing8.py without its 1, 2, 3, 5 weeks that make most of the cheap half's gain, and the same number of the other
half's best weeks taken out too (fair to both). Shown, no pass mark; written after the result, to attack it.  VENV_PYTHON crossing8_weeks.py -> crossing8_weeks.json"""
import json, pandas as pd, crossing8 as c, wave1 as w
px = c.fast.panel("1h"); x, D, f = c.pieces(px); b = w.load("binance"); P = (sum(b["premium", k] for k in ("open", "high", "low", "close")) / 4).reindex(index=px["close"].index, columns=px["close"].columns).rolling(4, min_periods=3).mean()
T = pd.DataFrame({"s": x.stack(), "z": f(P).reindex(x.index).stack(), "g": D["gain"].reindex(index=x.index, columns=x.columns).stack()}).dropna(); T = T[T.s > 0]; T["g"] *= T.s; T["cheap"] = T.z < 0; T["wk"] = T.index.get_level_values(0).to_period("W")
W = T.groupby(["cheap", "wk"])[["s", "g"]].sum(); R = {}; m = lambda v: round(1e4 * float(v.g.sum() / v.s.sum()), 1)
for n in (0, 1, 2, 3, 5): a, o = (W.loc[k].sort_values("g", ascending=False).iloc[n:] for k in (True, False)); R[f"without the {n} best weeks of each half"] = {"cheap": m(a), "not": m(o), "difference": round(m(a) - m(o), 1)}
q = W.loc[True].sort_values("g", ascending=False); R["cheap half: share of its gain in its best weeks, %"] = {str(k.start_time.date()): round(100 * float(v / q.g.sum())) for k, v in q.g.head(5).items()}; R["cheap half: weeks up"] = f"{int((q.g > 0).sum())} of {len(q)}"; o = W.loc[False]; R["other half: weeks up"] = f"{int((o.g > 0).sum())} of {len(o)}"
for k, v in R.items(): print(k, v)
(w.HERE / "crossing8_weeks.json").write_text(json.dumps(R, indent=0) + "\n")
