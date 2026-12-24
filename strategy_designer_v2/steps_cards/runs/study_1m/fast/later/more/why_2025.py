"""Part 2, main lines again by other code, and why.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/more/why_2025.py   -> later/more/tables/why_2025.json
Why this can't leak: reads finished coin-days of the engine up to 2026-08-31 (asserted); sorts what is over, chooses nothing."""
import gzip, json, os, sys
from collections import defaultdict
from pathlib import Path
import numpy as np, pandas as pd
os.environ["PRICE_SERIES"] = "spot"; H = Path(__file__).resolve().parent; FA = H.parents[1]; sys.path[:0] = [str(H), str(FA), str(FA.parent)]
import run_2025 as R25, replay_days as rd
m, jr = R25.m, rd.jr; OUR = set(m.OURS); LB = m.lists()["b"]; last = json.loads(m.LAST.read_text()); bar = {j["k"]: j["bar"] for j in json.loads(m.JOBS.read_text())}
W = json.loads((m.B.RS / "04_backtest/windows/research_2016.json").read_text()); held = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]
jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r))
rows, seen, tot = [], defaultdict(float), {}
for s in range(27, 32):
    t = W[s]["test"]; ws = {k: w for k, w in jr.weights(held[str(s)], None, "erc", frozenset(range(1, s + 1)), alls).items() if bar[k] == "1d"}; tot[s] = sum(ws.values())
    for k, w in ws.items():
        d = pd.read_csv(m.OUT / f"{m.name(k)}.csv.gz"); d = d[(d.window == f"w{s + 1}") & (d.day >= t["start"]) & (d.day <= t["end"])]
        for c in d.coin.unique(): seen[s, c.removesuffix("USD")] += w
        rows.append(pd.DataFrame({"day": d.day, "coin": d.coin.str.removesuffix("USD"), "s": s, "ret": d.ret.fillna(0) * w, "p": d.prev_pos.fillna(0) * w, "t": d.turn.fillna(0) * w}))
x = pd.concat(rows).groupby(["day", "coin", "s"], as_index=False).sum(); x["day"] = pd.to_datetime(x.day); assert x.day.max() <= pd.Timestamp("2026-08-31")
x["g"] = x.ret + x.t * [rd.bt.engine_cost(c) for c in x.coin]; x["own"] = [c in OUR for c in x.coin]
q = x.day.dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d"); x["rank"] = [LB[a].index(c) if c in LB[a] else -1 for a, c in zip(q, x.coin)]
x = x[(x.own | (x["rank"] >= 0)) & (x.day <= pd.to_datetime(x.coin.map(last)))].sort_values(["coin", "day"]); x["y"] = x.day.dt.year
prev = x.groupby("coin").day.shift(); x["t"] += np.where((x.day - prev).dt.days == 1, 0, x.p.abs())          # a coin that joins the list pays its way in
S = pd.read_csv(FA / "spread/by_coin.csv", index_col=0); S.index = ["1000PEPE" if c == "PEPE" else c for c in S.index]; mine = float(np.mean([float(str(S.at[c, "2025"]).split(" ")[0]) for c in OUR]))
x["bps"] = [.82 * (float(str(S.at[c, str(y)]).split(" ")[0]) if o else 9.5 if r < 12 else 15 if r < 25 else 20) for c, y, o, r in zip(x.coin, x.y, x.own, x["rank"])]
F = pd.read_pickle("/root/later/funding.pkl"); F.columns = [c[:-4] for c in F]; fr = F.stack().rename("fr").rename_axis(["day", "coin"]).reset_index(); x = x.merge(fr, how="left", on=["day", "coin"]); x["f"] = x.p * x.fr.fillna(pd.Series(np.where(x.p > 0, .000237, 0), x.index))
x["cost"] = x.t * x.bps / 1e4; x["net"] = x.g - x.f - x.cost; x["cost_ours"] = x.t * np.where(x.own, x.bps, .82 * mine) / 1e4; x["full"] = [seen[s, c] / tot[s] for s, c in zip(x.s, x.coin)]; out = {}
def show(n, d): d = pd.DataFrame(d); out[n] = json.loads(d.to_json(orient="index")); print("\n" + n + "\n" + d.to_string())
def line(z): y = len(z) / 365; T = z.t.sum(); return {"coin-years": round(y, 1), "net, euros": round(1000 * z.net.sum() / y, 1), "prices alone": round(1000 * z.g.sum() / y, 1), "costs": round(-1000 * z.cost.sum() / y, 1), "net at our coins' cost": round(1000 * (z.g - z.f - z.cost_ours).sum() / y, 1), "prices, bps a dollar": round(1e4 * z.g.sum() / T, 1) if T else 0, "net, bps a dollar": round(1e4 * z.net.sum() / T, 1) if T else 0, "traded a day, % of the share": round(100 * z.t.sum() / len(z), 2), "strategies able to trade, of 100": round(100 * z.full.mean())}
o, a = x[x.own], x[~x.own]; Y = ((2025, 2026))
show("1. Ours and the added", {"ours": line(o), **{f"ours {y}": line(o[o.y == y]) for y in Y}, "added": line(a), **{f"added {y}": line(a[a.y == y]) for y in Y}, "added, places 1-25": line(a[a["rank"] < 25]), "added, places 26-60": line(a[a["rank"] >= 25])})
show("2. By the part of the strategies that had enough history", {f"{n}, {l}": line(z[(z.full >= lo) & (z.full < hi)]) for n, z in (("ours", o), ("added", a)) for l, lo, hi in (("under half", 0, .5), ("half to 9 of 10", .5, .9), ("9 of 10 or more", .9, 2)) if ((z.full >= lo) & (z.full < hi)).sum() > 300})
show("3. Bought, sold short (days by the side held at the start)", {f"{n}, {l}, {y}": line(z[(np.sign(z.p) == k) & (z.y == y)]) for n, z in (("ours", o), ("added", a)) for l, k in (("bought", 1), ("sold", -1)) for y in Y})
px = {c: pd.read_csv(m.B.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], parse_dates=["timestamp"], index_col=0).close for c in set(x.coin)}; ds = []
for (c, mo), z in a.groupby(["coin", a.day.dt.to_period("M")]):
    a0 = mo.start_time; p = px[c].loc[a0 - pd.Timedelta("1D"):mo.end_time]
    if len(p) > 1 and p.index[0] < a0 and p.max() >= 2 * p.iloc[0]: ds.append({"coin": c, "month": str(mo), "times": round(p.max() / p.iloc[0], 2), "end / start": round(p.iloc[-1] / p.iloc[0], 2), "net of its share, %": round(100 * z.net.sum(), 2), "able, of 100": round(100 * z.full.mean()), "mean side held": round(z.p.mean(), 3)})
ds = pd.DataFrame(ds).sort_values("net of its share, %"); show("4. The added coins' doublings", ds.set_index(ds.coin + " " + ds.month).drop(columns=["coin", "month"]))
sh = lambda v: round(float(v.mean() / v.std() * 365 ** .5), 2); D = pd.date_range("2025-01-01", "2026-08-31"); bk = lambda z: z.groupby("day").net.mean().reindex(D).fillna(0); b = {"ours": o, "both": x, "added": a}
show("5. Books, equal shares", {k: {"sharpe": sh(bk(z)), **{str(y): sh(bk(z)[str(y)]) for y in Y}} for k, z in b.items()} | {"both, added at our coins' cost": (lambda v: {"sharpe": sh(v), **{str(y): sh(v[str(y)]) for y in Y}})((x.g - x.f - x.cost_ours).groupby(x.day).mean().reindex(D).fillna(0)), "both, coins with 9 of 10 strategies": {"sharpe": sh(bk(x[x.own | (x.full >= .9)]))}, "ours without ZEC": {"sharpe": sh(bk(o[o.coin != "ZEC"])), **{str(y): sh(bk(o[o.coin != "ZEC"])[str(y)]) for y in Y}}})
def gap(z1, z2, n=4000):          # coins drawn again; a coin keeps all its days
    r = np.random.default_rng(1); t1, t2 = (z.groupby("coin").agg(g=("g", "sum"), net=("net", "sum"), t=("t", "sum"), d=("g", "size")).to_numpy() for z in (z1, z2)); st = lambda v: np.array([1e4 * v[:, 0].sum() / v[:, 2].sum(), 365e3 * v[:, 1].sum() / v[:, 3].sum()])
    X = np.array([st(t1[r.integers(0, len(t1), len(t1))]) - st(t2[r.integers(0, len(t2), len(t2))]) for _ in range(n)]); d = st(t1) - st(t2); e = X.std(0)
    return {"prices, bps a dollar": round(d[0], 1), "its error": round(e[0], 1), "net, euros": round(d[1], 1), "error of it": round(e[1], 1), "coins": f"{len(t1)} and {len(t2)}"}
old, young = a[a.full >= .9], a[a.full < .9]
show("6. Differences, with the error over coins", {"ours less added": gap(o, a), "ours less added with history": gap(o, old), "added: with history less young": gap(old, young), **{f"added: with history less young, {y}": gap(old[old.y == y], young[young.y == y]) for y in Y}})
(H / "tables/why_2025.json").write_text(json.dumps(out, indent=1) + "\n")
