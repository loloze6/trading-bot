"""The part left, again by other code, and where it comes from (looked for after the result: observations).   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/choice/why.py   -> later/choice/tables/why.json
Why this can't leak: finished coin-days up to 2026-08-31, sorted after the fact; chooses nothing."""
import gzip, json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
os.environ["PRICE_SERIES"] = "spot"; H = Path(__file__).resolve().parent; FA = H.parents[1]; sys.path[:0] = [str(H.parent / "held"), str(FA), str(FA.parent)]
import replay_days as rd, held as HE, hashlib
jr = rd.jr; MA = json.loads((H / "tables/match.json").read_text()); M = MA["match"]; out = {}; STEPS = rd.STEPS
W = json.loads(next(iter(STEPS.glob("**/research_2016.json"))).read_text()); hd = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); WT = {s: jr.weights(hd[str(s)], None, "erc", frozenset(range(1, s + 1)), alls) for s in range(18, 32)}
G = {}; mv = {}
for old, new, lo, hi in (("/root/moving/days", "/root/choice/22/days_match", 18, 26), ("/root/more/days", "/root/choice/25/days_match", 27, 31)):
    bar = {j["k"]: j["bar"] for j in json.loads(Path(old).with_name("jobs.json").read_text())}
    for k in {k for s in range(lo, hi + 1) for k in WT[s] if bar[k] == "1d"}:
        for f in (old, new):
            d = pd.read_csv(f"{f}/{hashlib.md5(k.encode()).hexdigest()[:12]}.csv.gz").fillna(0)
            for (w, c), z in d.groupby(["window", "coin"]):
                s = int(w[1:]) - 1; wt = WT.get(s, {}).get(k)
                if wt is None or not lo <= s <= hi: continue
                z = z[(z.day >= W[s]["test"]["start"]) & (z.day <= W[s]["test"]["end"])]; g = wt * (z.ret + z.turn * rd.bt.engine_cost(c.removesuffix("USD")))
                for q, v in g.groupby(pd.to_datetime(z.day).dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d")).sum().items(): G[q, c.removesuffix("USD")] = G.get((q, c.removesuffix("USD")), 0.) + v
C = HE.tables()[0]; C.columns = [c[:-4] for c in C]; R = []
for q, m in M.items():
    a = pd.Timestamp(q); z = min(a + pd.DateOffset(months=3) - pd.Timedelta("1D"), pd.Timestamp("2026-08-31")); D = (z - a).days + 1
    def move(c): p = C[c].loc[a - pd.Timedelta("1D"):z].dropna(); return float(p.iloc[-1] / p.iloc[0] - 1), float(p.max() / p.iloc[0] - 1), float(np.log(p).diff().std() * 365 ** .5)
    for c, al in m.items():
        if al: t = np.mean([move(x) for x in al], axis=0); o = move(c); R.append((q, q[:4], c, D, G.get((q, c), 0.), np.mean([G.get((q, x), 0.) for x in al]), *o, *t))
R = pd.DataFrame(R, columns="q y coin days o a o_move o_top o_swing a_move a_top a_swing".split()); R["left"] = R.o - R.a; eu = lambda z, k: round(1000 * 365 * z[k].sum() / z.days.sum(), 1)
def show(n, t): t = pd.DataFrame(t).T; out[n] = json.loads(t.to_json(orient="index")); print("\n" + n + "\n" + t.to_string())
P = {"2022-24": R[R.y < "2025"], "2025-26": R[R.y >= "2025"], **{y: z for y, z in R.groupby("y")}}
show("1. Prices alone, other code: ours, alike, left; and without the coins that make most of it", {p: {"ours": eu(z, "o"), "alike": eu(z, "a"), "left": eu(z, "left"), "coins above their alike": f"{int((z.groupby('coin').left.sum() > 0).sum())} of {z.coin.nunique()}", "largest coins": ", ".join(f"{c} {1000 * 365 * v / z.days.sum():.0f}" for c, v in z.groupby("coin").left.sum().nlargest(4).items()), "lowest": ", ".join(f"{c} {1000 * 365 * v / z.days.sum():.0f}" for c, v in z.groupby("coin").left.sum().nsmallest(3).items()), "left without the 3 largest": eu(z[~z.coin.isin(z.groupby("coin").left.sum().nlargest(3).index)], "left")} for p, z in P.items()})
show("2. What the prices themselves did in a quarter, average of coins, %", {p: {"ours": round(100 * z.o_move.mean(), 1), "alike": round(100 * z.a_move.mean(), 1), "difference": round(100 * (z.o_move - z.a_move).mean(), 1), "its error over coins": round(100 * float((z.o_move - z.a_move).groupby(z.coin).mean().std() / z.coin.nunique() ** .5), 1), "highest point, ours": round(100 * z.o_top.mean(), 1), "highest point, alike": round(100 * z.a_top.mean(), 1), "swing a year, ours": round(100 * z.o_swing.mean()), "swing, alike": round(100 * z.a_swing.mean())} for p, z in P.items()})
u = R.o_move - R.a_move; R["third"] = pd.qcut(u, 3, labels=["ours did worse", "about the same", "ours did better"]).astype(str); show("3. The part left, by how our coin's price did against its alike coins", {f"{p}, {t}": {"coin-quarters": len(v), "left": eu(v, "left")} for p, z in list(P.items())[:2] for t, v in z.loc[z.index].assign(third=R.third).groupby("third")})
e = []; rng = np.random.default_rng(0)
for p in ("2022-24", "2025-26"):
    z = P[p]; dm = (z.o_move - z.a_move).to_numpy(); x = np.c_[np.ones(len(z)), dm]; b = np.linalg.lstsq(x, z.left.to_numpy(), rcond=None)[0]; g = [v for _, v in z.groupby("coin")]; X = []
    for _ in range(1000): v = pd.concat([g[i] for i in rng.integers(0, len(g), len(g))]); X.append(np.linalg.lstsq(np.c_[np.ones(len(v)), (v.o_move - v.a_move)], v.left.to_numpy(), rcond=None)[0][0])
    k = 1000 * 365 / z.days.mean(); e.append((p, {"left": eu(z, "left"), "left when both moved the same (a line)": round(k * b[0], 1), "error": round(k * float(np.std(X)), 1), "euros for 10 % of quarterly rise more": round(k * b[1] * .1, 1)}))
show("4. If our coins had risen as much as their alike coins", dict(e)); (H / "tables/why.json").write_text(json.dumps(out, indent=1) + "\n")
