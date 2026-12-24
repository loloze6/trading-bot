"""One strategy that trades live (074-01.b1.d2, "first up day in a fall, sold"; v8 and v28): direction 1 found, to 2021, that it hangs on midnight. What did it do from 2022, and what is it worth in the book?
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/one_live.py
The replay without hindsight, traded prices, 2022 to 2026-08, 9.5 bps x 0.82 on trades, funding. It chooses nothing: one strategy, named by another study on other years. Not a proposal to remove it by hand."""
import gzip, json
from pathlib import Path
import pandas as pd, traded as T, joined_replay as jo, capacity as cp
H = Path(__file__).resolve().parent; jr, STEPS = T.jr, T.STEPS; J = {x: r for x, ws, r in jo.jobs()}; KEY = next(x for x in J if "074-01.b1.d2" in x)
held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text())
jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); f = pd.read_csv(jo.OUT / f"{jo.name(KEY)}.csv.gz", parse_dates=["day"]).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]; l, ws = [], []
for k, hs in held.items():
    if int(k) < 18 or KEY not in hs: continue
    w = jr.weights(hs, None, "erc", frozenset(range(1, int(k) + 1)), alls); ws.append(w[KEY] / sum(w.values())); a, z = W[int(k)]["test"]["start"], W[int(k)]["test"]["end"]; d = f.index.get_level_values(0); l.append(f[(d >= a) & (d <= z)].fillna(0) * w[KEY])
x = pd.concat(l); x.columns = ["r", "p", "t"]; P = T.parts()["joined"].groupby(level=["day", "coin"]).sum(); less = P.sub(x.reindex(P.index).fillna(0)); own = P * 0 + x.reindex(P.index).fillna(0); L = lambda y: T.line(T.priced(y.assign(bar="x").set_index("bar", append=True)))
o = {"strategy": KEY, "share of the book's weights, by window": [round(100 * v, 1) for v in ws], "the book": L(P), "the book without it (its money left idle)": L(less)}; d = T.priced(own.assign(bar="x").set_index("bar", append=True)); b = T.priced(P.assign(bar="x").set_index("bar", append=True))
o["alone"] = {"sharpe": round(d.mean() / d.std() * 365 ** .5, 2), "by year": {int(y): round(v.mean() / v.std() * 365 ** .5, 2) for y, v in d.groupby(d.index.year)}, "held long, short: money, share": [round(float(own.p.clip(lower=0).sum() / own.p.abs().sum()), 2), round(float(-own.p.clip(upper=0).sum() / own.p.abs().sum()), 2)], "correlation with the rest of the book": round(float(d.corr(b - d)), 2), "on the rest's 20 worst days, in its usual days": round(float(d[(b - d).nsmallest(20).index].mean() / d.std()), 2)}
print(json.dumps(o, indent=1)); (H / "one_live.json").write_text(json.dumps(o, indent=1) + "\n")
