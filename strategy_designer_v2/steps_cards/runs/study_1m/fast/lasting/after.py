"""Lasting, seen AFTER the reading (not written before; decides nothing).   VENV_PYTHON -W ignore lasting/after.py   -> tables/after.json
(i) the year's link beside the year's market, then with the market taken out of both the past and the year (b read on the days before the date); (ii) is the bottom third a loser before costs; (iii) does the link rank the books whose past Sharpe is above 0; (iv) question 4: what more plans would and would not settle."""
import sys, io, json, contextlib; from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()): exec(open(Path(__file__).resolve().parent / "read.py").read().split("# 2\n")[0])
exec("def cut" + open(H / "read.py").read().split("def cut")[1].split("def money")[0]); r2 = lambda v: None if v != v else round(float(v), 2); A = {}
def ysh(M, d): return sh(M[d])
idx = np.arange(len(S)); fs = fams(ALL); R = {}; keep = {}
for y in P:
    mo = V - np.outer(np.nan_to_num(mk), BE[y]); pas = np.where(np.isnan(P[y]), np.nan, sh(mo[year <= y])); d = year == y + 1; ym = mon[d]; nx = sh(mo[d]); g = mk[d]; B, C = [], []
    for _ in range(300):
        ix = np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))]); B.append(link(pas[ix], nx[ix], w0[ix])); u = np.unique(ym); C.append(link(pas, sh(np.concatenate([mo[d][ym == q] for q in rg.choice(u, len(u))])), w0))
    pos = P[y] > 0; R[y + 1] = {"market of the year, % (average coin, days added)": round(float(np.nansum(g) * 100)), "link": r2(link(P[y], sh(V[d]), w0)), "link, market out": f"{link(pas, nx, w0):+.2f} ({max(np.nanstd(B), np.nanstd(C)):.2f})", "link, books above 0 so far": r2(link(P[y][pos], sh(V[d])[pos], w0[pos])), "the same, market out": r2(link(pas[pos], nx[pos], w0[pos])), "long share with past Sharpe": r2(link(P[y], at(f"{y}-12-31", "long"), w0))}; keep[y] = (np.array(B), np.array(C), link(pas, nx, w0))
A["i, iii"] = R; for_ = lambda ys: f"{np.mean([keep[y][2] for y in ys]):+.2f} ({max(np.nanstd(np.mean([keep[y][0] for y in ys], 0)), np.nanstd(np.mean([keep[y][1] for y in ys], 0))):.2f})"
A["market out: average of the seven; 2022, 2025, 2026; 2025 and 2026"] = [for_(list(P)), for_([2021, 2024, 2025]), for_([2024, 2025])]
VN, VG = V, Z["gross"][S.index].to_numpy(); BB = {}
for nm, M in (("net", VN), ("before costs", VG)):
    V = M; G = daily(idx, "equal money"); BB[nm] = {t: [round(float(np.nanmean(G[q, j]) * 1e4), 1) for j in range(3)] for t, q in (("2020-26", np.isin(year, YS)), ("2022, 2025, 2026", np.isin(year, (2022, 2025, 2026))))}
A["ii, bps a day at equal money: top, middle, bottom"] = BB; V = VN
d = pd.read_csv(H / "tables/drawn_2021.csv", index_col=0); g = np.select([d.conf & d.pay, d.pay, d.conf], ["both", "paying only", "confirmed only"], "neither"); s = float(np.sqrt(d.later.groupby(g).var().mul(pd.Series(g).value_counts() - 1).sum() / (len(d) - 4))); pb, pp = (g == "both").mean(), (g == "paying only").mean(); need = lambda e: int(round(s * s * (1 / pb + 1 / pp) / e ** 2)); sec = pd.concat([pd.read_csv(f) for f in Path("/root/lasting/twins_step5/later/made").glob("*.csv") if f.stem in ("limits", "patterns", "premium", "checkerc")])
A["iv"] = {"swing of the later Sharpe inside a group": r2(s), "error of paying only less both, by the count of books alone": r2(s * (1 / (pb * len(d)) + 1 / (pp * len(d))) ** .5), "readable plans for an error of 0.15 by the count": need(.15), "for 0.10": need(.10), "minutes a plan, middle and mean": [r2(sec.seconds.median() / 60), r2(sec.seconds.mean() / 60)], "plans timed": len(sec), "paying only above 0 in the hard years, books of": [int(((x := sh_m(yr[2022] + yr[2025] + yr[2026])[DR][g == "paying only"]) > 0).sum()), len(x)], "paying, link with past Sharpe thirds: paying books in the top third by past": [int((d.past[d.pay] >= d.past.quantile(2 / 3)).sum()), int(d.pay.sum())]}
top = d.past >= d.past.quantile(2 / 3); A["iv"]["top third by past Sharpe: paying, not paying, later Sharpe"] = [r2(d.later[top & d.pay].mean()), r2(d.later[top & ~d.pay].mean()), int((top & d.pay).sum()), int((top & ~d.pay).sum())]
GR = Z["gross"][S.index].to_numpy(); Q = {}
def mlink(Mp, Mn, y, zs=(), i=idx, dm=None):
    a = Mp - np.outer(np.nan_to_num(mk), BE[y]); b = Mn - np.outer(np.nan_to_num(mk), BE[y]); d = year == y + 1; n = sh(b[d]) if dm is None else sh(np.concatenate([b[d][mon[d] == q] for q in dm[y]])); p = np.where(np.isnan(P[y]), np.nan, sh(a[year <= y])); return link(p[i], n[i], w0[i], [z(y)[i] for z in zs])
cost_ = lambda y: at(f"{y}-12-31", "cost") / SW[y]; tr_ = lambda y: at(f"{y}-12-31", "trades"); lo_ = lambda y: at(f"{y}-12-31", "long")
for nm, (Mp, Mn, zs) in {"net": (V, V, ()), "before costs on both sides": (GR, GR, ()), "net, past cost for its swing out": (V, V, (cost_,)), "net, cost and trading out": (V, V, (cost_, tr_)), "net, cost and long side out": (V, V, (cost_, lo_))}.items():
    v = [mlink(Mp, Mn, y, zs) for y in P]; B, C = [], []
    for _ in range(120): ix = np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))]); B.append(np.mean([mlink(Mp, Mn, y, zs, ix) for y in P])); C.append(np.mean([mlink(Mp, Mn, y, zs, idx, {q: rg.choice(yr[q + 1], len(yr[q + 1])) for q in P}) for y in P]))
    Q[nm] = [f"{np.mean(v):+.2f} ({max(np.std(B), np.std(C)):.2f})", {y + 1: r2(q) for y, q in zip(P, v)}]
A["v, market out, average of the seven links: what is the steady part made of"] = Q
(H / "tables/after.json").write_text(json.dumps(A, indent=1, default=str) + "\n"); print(json.dumps(A, indent=1, default=str))
