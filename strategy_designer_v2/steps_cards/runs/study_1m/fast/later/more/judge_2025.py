"""Part 2 of RUN.md: ours, the first 25 and the 60, 2025-01 to 2026-08.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/more/judge_2025.py [daily | all] [try]   -> later/more/tables/judge_2025[_daily].json, daily csv
Why this can't leak: finished coin-days of the engine; lists, weights and strategies of each window were decided before it; "doubled" only sorts what is over; nothing after 2026-08-31 (asserted)."""
import gzip, json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
os.environ["PRICE_SERIES"] = "spot"; H = Path(__file__).resolve().parent; FA = H.parents[1]; sys.path[:0] = [str(H), str(FA), str(FA.parent)]
import run_2025 as R25, replay_days as rd
m = R25.m; which = "all" if "all" in sys.argv else "daily"; trial = "try" in sys.argv; out = {"strategies": which}; A0, Z = "2025-01-01", "2026-08-31"; days = pd.date_range(A0, Z); OUR = set(m.OURS); L = m.lists(); jr = rd.jr
W = json.loads((m.B.RS / "04_backtest/windows/research_2016.json").read_text()); held = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); bar = {j["k"]: j["bar"] for j in json.loads(m.JOBS.read_text())}; P, miss, wt = [], [], {}
for s in range(27, 32):
    t = W[s]["test"]; ws = jr.weights(held[str(s)], None, "erc", frozenset(range(1, s + 1)), alls); wt[t["start"]] = [round(sum(w for k, w in ws.items() if bar[k] == "1d"), 2), round(sum(ws.values()), 2)]
    for k, w in ws.items():
        if which == "daily" and bar[k] != "1d": continue
        f = m.OUT / f"{m.name(k)}.csv.gz"
        if not f.exists(): miss.append(k); continue
        d = pd.read_csv(f, parse_dates=["day"]); d = d[d.day.between(t["start"], t["end"]) & (d.window == f"w{s + 1}")].fillna(0); P.append(d.assign(ret=d.ret * w, prev_pos=d.prev_pos * w, turn=d.turn * w))
assert trial or not miss, miss; print("weight of the daily strategies, of all, by window", wt); out["weight daily, all"] = wt
x = pd.concat(P, ignore_index=True); x["coin"] = x.coin.str.removesuffix("USD"); assert x.day.min() >= pd.Timestamp(A0) and x.day.max() <= pd.Timestamp(Z); x["y"] = x.day.dt.year; x["q"] = x.day.dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d"); e = {c: rd.bt.engine_cost(c) for c in x.coin.unique()}; x["g"] = x.ret + x.turn * x.coin.map(e)
F = pd.read_pickle("/root/later/funding.pkl"); F.columns = [p[:-4] for p in F]; x = x.groupby(["day", "coin", "y", "q"], as_index=False)[["g", "prev_pos", "turn"]].sum(); f = F.stack().reindex(pd.MultiIndex.from_frame(x[["day", "coin"]])).to_numpy(); print("coin-days without a funding rate, of 100:", round(100 * float(np.isnan(f).mean()), 2)); x["f"] = x.prev_pos * np.where(np.isnan(f), np.where(x.prev_pos > 0, .000237, 0), f)
S = pd.read_csv(FA / "spread/by_coin.csv", index_col=0)[["2025", "2026"]].map(lambda v: float(str(v).split(" ")[0])); S.index = ["1000PEPE" if c == "PEPE" else c for c in S.index]; rk = {q: {c: i for i, c in enumerate(v)} for q, v in L["b"].items()}
def rate(c, y, q): r = rk[q].get(c, 99); return S.at[c, str(y)] if c in OUR else 9.5 if r < 12 else 15. if r < 25 else 20.
x["c"] = [rate(c, y, q) * .82e-4 for c, y, q in zip(x.coin, x.y, x.q)]; x["c26"] = [a if c in OUR else 26 * .82e-4 for a, c in zip(x.c, x.coin)]; at = pd.MultiIndex.from_frame(x[["day", "coin"]])
cols = sorted({c for v in L["b"].values() for c in v} | OUR); last = json.loads(m.LAST.read_text()); ours = pd.DataFrame({c: c in OUR for c in cols}, days)
def member(k):
    M = pd.DataFrame(False, days, cols)
    for q, v in L[k].items(): M.loc[q:pd.Timestamp(q) + pd.DateOffset(months=3) - pd.Timedelta("1D"), v] = True
    return M
alive = pd.DataFrame({c: days <= pd.Timestamp(last[c]) for c in cols}, days); M25, M60, Mo = member("a") & ~ours & alive, member("b") & ~ours & alive, ours & alive
def cells(M, cost="c"):
    s, w = (k.stack().reindex(at).fillna(False).to_numpy(bool) for k in (M, M.shift(1, fill_value=False))); z = x[s]; t = z.turn + z.prev_pos.abs() * ~w[s]; return pd.DataFrame({"day": z.day, "coin": z.coin, "g": z.g, "f": z.f, "t": t, "cost": t * z[cost]}).set_index(["day", "coin"])
def show(n, t): t = pd.DataFrame(t); out[n] = json.loads(t.to_json(orient="index")); trial or print("\n" + n + "\n", t.to_string())
PX = {c: pd.read_csv(m.B.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], parse_dates=["timestamp"], index_col=0).close for c in sorted(set(x.coin))}
def kind(c, a):
    p = PX[c].loc[a - pd.Timedelta("1D"):a + pd.offsets.MonthEnd(0)]
    if len(p) < 2 or p.index[0] >= a: return "no price before"
    u = p.max() / p.iloc[0]; return "doubled" if u >= 2 else "rose 50 to 100 %" if u >= 1.5 else "the rest"
G = {}
for n, M in (("ours", Mo), ("ours without ZEC", Mo & (np.array(cols) != "ZEC")), ("added, first 25", M25), ("added, the 60", M60)):
    z = cells(M).reset_index(); z["m"] = z.day.dt.to_period("M").dt.start_time; g = z.groupby(["m", "coin"]).agg(g=("g", "sum"), f=("f", "sum"), t=("t", "sum"), cost=("cost", "sum"), days=("g", "size")).reset_index(); g["net"] = g.g - g.f - g.cost; g["kind"] = [kind(c, a) for c, a in zip(g.coin, g.m)]; g["y"] = g.m.dt.year; G[n] = g
KS = ("doubled", "rose 50 to 100 %", "the rest"); show("1. Coin-months", {f"{n}, {k}": {"coin-months": len(q), "of 100": round(100 * len(q) / len(g), 1), "bot above 0": int((q.net > 0).sum()), "net bps a dollar": round(1e4 * q.net.sum() / q.t.sum(), 1), "cost, bps a dollar": round(1e4 * q.cost.sum() / q.t.sum(), 1)} for n, g in G.items() for k in KS for q in [g[g.kind == k]] if len(q)})
def euros(g):
    yr = g.days.sum() / 365; pc = g.groupby("coin").agg(net=("net", "sum"), days=("days", "sum")); r = np.random.default_rng(0); b = [1000 * pc.net.iloc[i].sum() / (pc.days.iloc[i].sum() / 365) for i in (r.integers(0, len(pc), len(pc)) for _ in range(2000))]
    return {"coin-years": round(yr, 1), "coins": len(pc), **{f"from {k}": round(1000 * g[g.kind == k].net.sum() / yr, 1) for k in KS}, "all": round(1000 * g.net.sum() / yr, 1), "error over coins": round(float(np.std(b)), 1), "costs": round(-1000 * g.cost.sum() / yr, 1), "funding": round(-1000 * g.f.sum() / yr, 1), "coins above 0": f"{int((pc.net > 0).sum())} of {len(pc)}"}
show("2. 1,000 euros on one coin for a year", {f"{n}, {y}": euros(g if y == "all" else g[g.y == y]) for n, g in G.items() for y in ("all", 2025, 2026)}); A = G["added, the 60"]; ac = A.groupby("coin").agg(net=("net", "sum"), days=("days", "sum"), dbl=("kind", lambda k: int((k == "doubled").sum()))).sort_values("net"); out["added, coin by coin"] = json.loads(ac.round(4).to_json(orient="index")); trial or print("lowest, highest\n", ac.iloc[[*range(5), *range(-6, 0)]].round(3).to_string())
def book(M, cost="c"): d = cells(M, cost); s = d.groupby(level=0).sum(); n = d.groupby(level=0).size(); s = s.div(n, axis=0).reindex(days).fillna(0); s["net"] = s.g - s.f - s.cost; return s, n.reindex(days).fillna(0)
sh = lambda v: float(v.mean() / v.std() * 365 ** .5); fall = lambda v: float(1 - ((1 + v).cumprod() / (1 + v).cumprod().cummax().clip(lower=1)).min())
B = {"ours": book(Mo), "ours and the first 25": book(Mo | M25), "ours and the 60": book(Mo | M60), "the added of the 60 alone": book(M60), "ours and the 60, added at 26 bps": book(Mo | M60, "c26"), "the 60 by themselves": book(member("b") & alive)}
show("3. Books", {k: {"sharpe": round(sh(s.net), 2), **{str(y): round(sh(v), 2) for y, v in s.net.groupby(s.index.year)}, "% a year": round(36500 * s.net.mean(), 2), "swing %": round(100 * s.net.std() * 365 ** .5, 2), "worst fall %": round(100 * fall(s.net), 1), "net bps a dollar": round(1e4 * s.net.sum() / s.t.sum(), 1), "traded a day / account": round(float(s.t.mean()), 4), "coins a day": round(float(n.mean()), 1)} for k, (s, n) in B.items()}); r = np.random.default_rng(0)
def less(a, b, k=None): v = np.c_[B[a][0].net, B[b][0].net]; v = v if k is None else v[days.year == k]; n = len(v) // 30; v = v[:n * 30].reshape(n, 30, 2); z = lambda q: q.mean(0) / q.std(0) * 365 ** .5; X = [np.subtract(*z(v[r.integers(0, n, n)].reshape(-1, 2))) for _ in range(4000)]; return {"difference": round(float(np.subtract(sh(B[a][0].net if k is None else B[a][0].net[str(k)]), sh(B[b][0].net if k is None else B[b][0].net[str(k)]))), 2), "error": round(float(np.std(X)), 2), "5 of 100": round(float(np.quantile(X, .05)), 2), "95 of 100": round(float(np.quantile(X, .95)), 2)}
show("3. Less ours alone, Sharpe", {f"{a}, {k or 'all'}": less(a, "ours", k) for a in ("ours and the first 25", "ours and the 60") for k in (None, 2025, 2026)}); wk = lambda n: B[n][0].net.resample("7D").sum(); link = round(float(wk("ours").corr(wk("the added of the 60 alone"))), 2)
b = pd.read_csv(FA / "bot_by_strategy_from_2022.csv.gz", parse_dates=["day"]); b = b[(b.day >= A0) & (b.bar.eq("1d") if which == "daily" else True)]; n = pd.read_csv(FA / "bot_positions_from_2022.csv.gz", parse_dates=["day"]).groupby("day").coin.nunique(); rep = (b.groupby("day").gross.sum() / n).reindex(days).fillna(0); chk = {"link of days, before costs, with the bot's replay on its own prices": round(float(rep.corr(B["ours"][0].g)), 3), "sum here, points": round(100 * B["ours"][0].g.sum(), 2), "sum there": round(100 * rep.sum(), 2)}; print("check", {k: v for k, v in chk.items() if not trial or "link" in k}); assert trial or chk[list(chk)[0]] > .8
a, o = ({y: euros(G[k][G[k].y == y])["all"] for y in (2025, 2026)} for k in ("added, the 60", "ours")); d = less("ours and the 60", "ours")["difference"]; out |= {"link of weeks, ours with the added": link, "check": chk, "ANSWER": {"(A) an added coin above one of ours in both years": bool(all(a[y] > o[y] for y in a)), "(B) together +0.1 of Sharpe": bool(d >= .1), "stop after the daily ones": bool(all(a[y] <= o[y] for y in a) and d <= -.1)}}
if trial: print("trial: runs to the end,", len(set(miss)), "strategies missing; no figure shown, nothing written")
else: print("link of weeks", link, "\nANSWER", out["ANSWER"]); t = "" if which == "all" else "_daily"; (H / f"tables/judge_2025{t}.json").write_text(json.dumps(out, indent=1) + "\n"); pd.DataFrame({k: s.net for k, (s, _) in B.items()}).to_csv(H / f"tables/days_2025{t}.csv.gz", float_format="%.6g")
