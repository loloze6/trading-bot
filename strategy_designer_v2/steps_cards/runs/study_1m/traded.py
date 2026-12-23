"""The honest figure on the prices the bot trades: the replay without hindsight from 2022, its strategies rerun on joined prices
(joined_replay.py), beside the same strategies and windows on spot; in all, by year and by the strategies' bar.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/traded.py [partial]      partial: only the strategies already rerun, on both sides (a check, not a result)
Rules (2026-12-23, before the result): 25 research coins; weights and holdings are the replay's own (made on spot, on the windows before);
a trade costs 9.5 bps x the share the bot really sends (netting.json: 0.82), funding as in capacity.py; one size, giving a 20 % worst fall
on the days shown (each series its own), and the spot size kept, to see what a size chosen on spot gives on the traded prices.
Expected: 33 to 38 % a year against spot's 56 to 60. Hourly strategies earn less than half of their spot result (test 3 found half).
Why this can't leak: only past windows are rerun; who is held in a window was decided on the windows before it."""
import gzip, json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import replay_days as rd, capacity as cp, cross_section as cs
from replay_days import jr, bt, STEPS
import joined_replay as jo
CACHE = Path(os.environ.get("STUDY_CACHE", "/tmp")); SENT = .82; COST = 9.5
def parts(partial=False):
    """{series: frame (day, coin, bar) -> r, p, t}, weighted by the replay's own weights."""
    f = CACHE / "traded.pkl"
    if f.exists() and not partial: return pd.read_pickle(f)
    held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]
    J = {x: (ws, r) for x, ws, r in jo.jobs()}; have = [x for x in J if (jo.OUT / f"{jo.name(x)}.csv.gz").exists()]
    assert partial or len(have) == len(J), f"{len(have)} of {len(J)} strategies rerun"
    with ProcessPoolExecutor(2) as ex: spot = dict(ex.map(rd.one, have))
    D = {"spot": spot, "joined": {x: pd.read_csv(jo.OUT / f"{jo.name(x)}.csv.gz", parse_dates=["day"]).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]] for x in have}}
    for x in have: D["spot"][x].index = D["spot"][x].index.set_names(["day", "coin"])
    alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r))
    W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text())
    jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); out = {"spot": [], "joined": []}
    for k, hs in held.items():
        k = int(k)
        if k < 18: continue
        w = jr.weights(hs, None, "erc", frozenset(range(1, k + 1)), alls); a, z = W[k]["test"]["start"], W[k]["test"]["end"]
        for s in out:
            for h, v in w.items():
                if h not in D[s]: continue
                d = D[s][h]; d = d[(d.index.get_level_values(0) >= a) & (d.index.get_level_values(0) <= z)].fillna(0) * v
                out[s].append(d.assign(bar=J[h][1]["bar"]).reset_index())
    res = {}
    for s, l in out.items():
        x = pd.concat(l); x.columns = ["day", "coin", "r", "p", "t", "bar"]; res[s] = x.groupby(["day", "coin", "bar"])[["r", "p", "t"]].sum().sort_index()
    if not partial: pd.to_pickle(res, f)
    return res
def priced(x, bps=COST * SENT, fund=True):
    """Daily return of the account at size 1: gross - trades - funding, equal shares over the day's coins."""
    x = x.groupby(level=["day", "coin"]).sum(); c = x.index.get_level_values("coin"); c = c.str.removesuffix("USD"); day = x.index.get_level_values("day")
    g = x.r + x.t * c.map({k: bt.engine_cost(k) for k in c.unique()}).to_numpy()
    F = cs.funding(pd.date_range(day.min(), day.max()), sorted(c.unique())).stack(); f = F.reindex(pd.MultiIndex.from_arrays([day, c])).to_numpy()
    f = np.where(np.isnan(f), .000237, f); return (g - x.t * bps / 1e4 - (x.p * f if fund else 0)).groupby(level="day").mean()
def line(d):
    sh = lambda z: round(float(z.mean() / z.std() * 365 ** .5), 2); y = lambda z: round(100 * float((1 + z).prod() ** (365 / len(z)) - 1), 1)
    s = cp.at20(lambda m: d * m); e = d * s
    return {"size": round(s, 2), "yearly": y(e), "sharpe": sh(d), "error": round((365 / len(d)) ** .5, 2), "by year": {int(k): [y(v), sh(v)] for k, v in e.groupby(e.index.year)}, "sharpe from 2025": sh(d["2025":])}
if __name__ == "__main__":
    partial = "partial" in sys.argv; P = parts(partial); out = {}
    for s, x in P.items():
        for n, kw in (("engine costs", None), ("paid", {}), ("paid, no netting", dict(bps=COST))):
            d = x.groupby(level=["day", "coin"]).sum().r.groupby(level="day").mean() if kw is None else priced(x, **kw)
            out[f"{s}, {n}"] = line(d); print(s, n, out[f"{s}, {n}"])
        for b in ("1d", "4h", "1h"):
            if b in x.index.get_level_values("bar"): out[f"{s}, {b} only"] = line(priced(x.xs(b, level="bar", drop_level=False))); print(s, b, out[f"{s}, {b} only"])
    d = priced(P["joined"]) * out["spot, paid"]["size"]; out["joined at the spot size"] = cp.show(d); print("joined at the spot size", out["joined at the spot size"])
    if not partial: (HERE / "traded.json").write_text(json.dumps(out, indent=1) + "\n")
