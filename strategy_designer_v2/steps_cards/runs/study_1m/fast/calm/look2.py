"""Dig 2, calm, second look: how long calm lasts, what ends it, can its end be seen; and does ANYTHING say the way in calm?   VENV_PYTHON calm/look2.py spells|burst|way   -> calm/tables/
Written before looking. States and data of look1.py (25 perpetuals, 2022 to 2026-08, each year apart).
SPELLS: a spell of calm of a coin = its hours in calm, breaks under 12 hours joined. Length; chance that it ends in the next 24 hours by its age; how many coins are calm together (share of hours by the number of calm coins; if independent: a bell around 20 %).
BURST, what ends it: the first hour whose |move| is 3 times the coin's usual hourly move (30 days) or more, the coin calm at the hour before and no such hour in the 24 before. When (hour UTC, weekday); alone or with others (share of the other coins that burst within the same hour or the one
 before); up or down; and then, from 15 minutes after its close: does it go on (+) over 1 h, 4 h, 1 d, 3 d: up and down apart, alone (under a quarter of the others) and together apart; beside bursts out of calm.
SEEN BEFORE? in every calm hour, the chance of a burst in the next 24 hours, by fifths (cut on all years: it describes) of: age of the calm; its depth (the ratio); dollars traded in the last 6 hours against the last 30 days; |takers' imbalance| of the last 6 hours; width of the last 3 days'
 range in usual moves; number of other coins calm; BTC's own ratio. LINK = the rank link by year.
WAY: in calm, and beside in agitation, the rank link between a signal known at the hour and the coin's next 4 h and next 1 d (15 minutes late): last 4 h, last 1 d, last 7 d, last 30 d move; place in the last 30 days' range; takers' imbalance 6 h and 24 h; dollars traded 24 h against 30 days; BTC's last 1 h and 4 h;
 the average coin's last 1 d; the coin's last 1 d less the average coin's. Read every 4 hours; error from weeks. 12 signals x 2 horizons x 2 states x 5 years = 240 cells; luck: each week's sign at random, 200 times. A FACT needs the same sign in at least 4 of the 5 years and 3 errors pooled.
EXPECTED: spells of 1 to 3 days, together; bursts come together, at US hours, slightly more down; go on little; the age says nothing, the depth and the volume a little; in calm no signal of way but the 30-day move."""
import json, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look1 as L
from look1 import T, YS, N
from pathlib import Path
def hourly():
    C = L.closes(); H = C[C.index.minute == 45]; H.index = H.index - pd.Timedelta("45min"); S, q = L.states(H); V, K = (L.closes(x).resample("h").sum(min_count=1) for x in ("value", "taker")); return C, H, S, q, V, K
def wk(x, c, w): s, n = np.bincount(w, np.where(np.isfinite(x) & c, x, 0)), np.bincount(w, (np.isfinite(x) & c).astype(float)); u = s.sum() / n.sum(); return u, (((s - u * n) ** 2).sum()) ** .5 / n.sum()
def spellage(S):
    A, sp = {}, []
    for c in S:
        z = (S[c] == 0); g = (z != z.shift()).cumsum(); n = z.groupby(g).transform("size"); f = z | (~z & (n < 12) & S[c].notna() & (g > 1)); g = (f != f.shift()).cumsum(); a = f.groupby(g).cumcount() + 1; A[c] = a.where(f); e = f & ~f.shift(-1, fill_value=False); sp += [(c, t, int(a[t])) for t in e.index[e] if t < e.index[-1]]
    return pd.DataFrame(A), pd.DataFrame(sp, columns=["coin", "end", "hours"])
def spells():
    C, H, S, q, V, K = hourly(); A, sp = spellage(S); sp = sp[sp.end >= "2022"]; R = {"spells by year: number, middle hours, 1 in 10 longer than": {int(y): [len(z), int(z.hours.median()), int(z.hours.quantile(.9))] for y, z in sp.groupby(sp.end.dt.year)}}
    a = A["2022":].stack(); F = A.notna(); end = pd.concat([~F.shift(-k, fill_value=False) for k in range(1, 25)]).groupby(level=0).max()["2022":].stack().reindex(a.index); b = pd.cut(a, [0, 12, 24, 48, 96, 168, 1e9], labels=["0-12 h", "12-24", "24-48", "2-4 d", "4-7 d", "over 7 d"]); R["chance to end within 24 h by age, %, share of calm hours"] = {str(k): [round(100 * float(v.mean())), round(100 * len(v) / len(a))] for k, v in end.groupby(b)}
    n = (S["2022":] == 0).sum(axis=1) / S["2022":].notna().sum(axis=1); R["share of hours when: none calm; under 10 %; 10 to 30; 30 to 60; over 60 % of the coins calm"] = {int(y): [round(100 * float(v)) for v in ((z == 0).mean(), ((z > 0) & (z < .1)).mean(), ((z >= .1) & (z < .3)).mean(), ((z >= .3) & (z < .6)).mean(), (z >= .6).mean())] for y, z in n.groupby(n.index.year)}
    for k, v in R.items(): print(k, v)
    (T / "spells.json").write_text(json.dumps(R, indent=1) + "\n")
def burst():
    C, H, S, q, V, K = hourly(); r = H.pct_change(fill_method=None); u = r.abs().rolling(720, min_periods=600).mean().shift(1); big = r.abs() >= 3 * u; fresh = big & (big.shift(1).rolling(24, min_periods=1).max() == 0); st = S.shift(1); oth = (big | big.shift(1, fill_value=False)); share = oth.sum(axis=1).to_frame().to_numpy() - oth.to_numpy(); live = H.notna().sum(axis=1).to_numpy()[:, None] - 1; share = pd.DataFrame(share / live, H.index, H.columns); R = {}
    E = (fresh & (st == 0))["2022":]; e = E.stack(); e = e[e]; t = e.index.get_level_values(0); R["bursts in calm: number a coin a year"] = {int(y): round(float(z.sum().sum() / z.shape[1] * 8766 / len(z)), 1) for y, z in E.groupby(E.index.year)}
    hh = pd.Series(t.hour).value_counts(normalize=True).sort_index(); al = (st["2022":] == 0).sum(axis=1); ba = al.groupby(al.index.hour).sum() / al.sum(); R["hour UTC: how many times its share of calm hours"] = {int(h): round(float(hh.get(h, 0) / ba[h]), 1) for h in range(24)}; wd = pd.Series(t.dayofweek).value_counts(normalize=True).sort_index(); bw = al.groupby(al.index.dayofweek).sum() / al.sum(); R["weekday, 0 = Monday"] = {int(d): round(float(wd[d] / bw[d]), 1) for d in range(7)}
    s = share["2022":].stack().reindex(e.index); up = (r["2022":].stack().reindex(e.index) > 0); R["with others: middle share of the other coins; alone (under 25 %), of 100; up, of 100, by year"] = {int(y): [round(float(s[t.year == y].median()), 2), round(100 * float((s[t.year == y] < .25).mean())), round(100 * float(up[t.year == y].mean()))] for y in YS}; md = ["| After the burst: goes on (+), comes back (-), bps | " + " | ".join(f"{h}: {y}" for h in ("1 h", "4 h", "1 d", "3 d") for y in ("all",)) + " | 1 d by year 2022-26 | bursts |", "|---" * 7 + "|"]; C15 = C.shift(-1); cells = 0; two = 0
    pos = C.index.get_indexer(H.index + pd.Timedelta("45min")); W0 = pd.factorize(H.index.to_period("W"))[0]
    for lab, stt in (("calm", 0), ("between", 1), ("agitated", 2)):
        Ex = (fresh & (st == stt)); Ex[:"2021"] = False
        for dn, dm in (("up", r > 0), ("down", r < 0)):
            for gn, gm in (("alone", share < .25), ("together", share >= .25)):
                m = (Ex & dm & gm).to_numpy(); row = []; yr = []
                for h, k in (("1 h", 4), ("4 h", 16), ("1 d", 96), ("3 d", 288)):
                    x = (C.shift(-(k + 1)) / C15 - 1).to_numpy()[pos] * (1 if dn == "up" else -1); W = np.broadcast_to(W0[:, None], x.shape); a, b = wk((1e4 * x)[m], np.ones(m.sum(), bool), W[m] - W[m].min()); row.append(f"{a:.0f} ({a / b:+.1f})"); cells += 1; two += abs(a / b) >= 2
                    if h == "1 d": yr = [f"{np.nanmean((1e4 * x)[(m & (H.index.year == y)[:, None])]):.0f}" for y in YS]
                md.append(f"| out of {lab}, {dn}, {gn} | " + " | ".join(row) + " | " + ", ".join(yr) + f" | {int(m.sum())} |")
    R["cells, at 2 errors"] = [cells, two]; print("\n".join(md)); (T / "burst.md").write_text("\n".join(md) + "\n")
    nx = big[::-1].rolling(24, min_periods=1).max()[::-1].shift(-1); A, _ = spellage(S); v6 = V.rolling(6).mean() / V.rolling(720, min_periods=600).mean(); im = (2 * K.rolling(6).sum() / V.rolling(6).sum() - 1).abs(); w3 = (H.rolling(72).max() / H.rolling(72).min() - 1) / (u * 72 ** .5); nc = (S == 0).sum(axis=1); Fe = {"age": A, "depth (the ratio)": q, "dollars traded 6 h / 30 d": v6, "|takers' imbalance| 6 h": im, "width of 3 days": w3, "other coins calm": pd.DataFrame({c: nc for c in H}), "BTC's ratio": pd.DataFrame({c: q.BTC for c in H}), "hour before 13 UTC (0 to 23)": pd.DataFrame({c: pd.Series((13 - H.index.hour) % 24, H.index) for c in H})}
    calm = (S == 0)["2022":]; y0 = nx["2022":].where(calm).stack(); R["chance of a burst in the next 24 h, all calm hours, %, by year; between; agitated"] = {int(y): [round(100 * float(nx.loc[str(y)].where(S.loc[str(y)] == j).stack().mean())) for j in range(3)] for y in YS}
    for n, f in Fe.items(): z = f["2022":].where(calm).stack().reindex(y0.index); ok = z.notna(); z, yy = z[ok], y0[ok]; b = pd.qcut(z.rank(method="first"), 5, labels=False); R[f"seen before? {n}: chance by fifth, %; link by year"] = [[round(100 * float(v)) for v in yy.groupby(b).mean()], [round(float(z[z.index.get_level_values(0).year == y].corr(yy[yy.index.get_level_values(0).year == y], method="spearman")), 2) for y in YS]]
    for k, v in R.items(): print(k, v)
    (T / "burst.json").write_text(json.dumps(R, indent=1, default=str) + "\n")
def way():
    C, H, S, q, V, K = hourly(); m = lambda n: H / H.shift(n) - 1; one = lambda s: pd.DataFrame({c: s for c in H}); F = {"last 4 h": m(4), "last 1 d": m(24), "last 7 d": m(168), "last 30 d": m(720), "place in 30 days' range": (H - H.rolling(720, min_periods=600).min()) / (H.rolling(720, min_periods=600).max() - H.rolling(720, min_periods=600).min()), "takers 6 h": 2 * K.rolling(6).sum() / V.rolling(6).sum() - 1, "takers 24 h": 2 * K.rolling(24).sum() / V.rolling(24).sum() - 1, "dollars 24 h / 30 d": V.rolling(24).mean() / V.rolling(720, min_periods=600).mean(), "BTC last 1 h": one(m(1).BTC), "BTC last 4 h": one(m(4).BTC), "average coin last 1 d": one(m(24).mean(axis=1)), "last 1 d less the average coin": m(24).sub(m(24).mean(axis=1), axis=0)}
    pos = C.index.get_indexer(H.index + pd.Timedelta("45min")); ev = (H.index.hour % 4 == 3) & (H.index >= "2022"); W = pd.factorize(H.index[ev].to_period("W"))[0]; yr = H.index[ev].year.to_numpy(); u = H.pct_change(fill_method=None).abs().rolling(720, min_periods=600).mean(); out = {}; keep = {}
    for h, k in (("4 h", 16), ("1 d", 96)):
        x = pd.DataFrame((C.shift(-(k + 1)) / C.shift(-1) - 1).to_numpy()[pos], H.index, H.columns) / u; x = x.clip(-15 * (k / 4) ** .5, 15 * (k / 4) ** .5)[ev]
        for j in (0, 2):
            on = (S[ev] == j) & x.notna()
            for n, f in F.items():
                g = f[ev].where(on); rk = g.rank(pct=True) if n.startswith(("BTC", "average")) else g.rank(pct=True); rk = (rk - .5) * 12 ** .5; xr = x.where(on); xr = xr / xr.stack().std(); v = (rk * xr).to_numpy(); ok = np.isfinite(v)
                for y in (*YS, "all"): mm = ok & ((yr == y)[:, None] if y != "all" else True); s, c = np.bincount(W, np.where(mm, v, 0).sum(1)), np.bincount(W, mm.sum(1)); a = s.sum() / c.sum(); e = ((s - a * c) ** 2).sum() ** .5 / c.sum(); out[n, h, N[j], y] = (a, a / e); keep[n, h, N[j], y] = (s, c)
    rng = np.random.default_rng(0); yrs = [k for k in out if k[3] != "all"]; seen = sum(abs(out[k][1]) >= 2 for k in yrs); lk = [sum(abs((lambda s, c: s.sum() / ((s - s.sum() / c.sum() * c) ** 2).sum() ** .5)(keep[k][0] * rng.choice([-1, 1], len(keep[k][0])), keep[k][1])) >= 2 for k in yrs) for _ in range(200)]
    print("cells at 2 errors: seen, luck middle, 95th, of", seen, np.median(lk), np.quantile(lk, .95), len(yrs)); md = ["| Signal | Next | State | " + " | ".join(map(str, YS)) + " | All years | Same sign, of 5 | A fact |", "|---" * 11 + "|"]
    for n in F:
        for h in ("4 h", "1 d"):
            for j in (0, 2): v = [out[n, h, N[j], y] for y in YS]; a = out[n, h, N[j], "all"]; same = max(sum(x[0] > 0 for x in v), sum(x[0] < 0 for x in v)); md.append(f"| {n} | {h} | {N[j]} | " + " | ".join(f"{x[0]:+.3f} ({x[1]:+.1f})" for x in v) + f" | {a[0]:+.3f} ({a[1]:+.1f}) | {same} | {'YES' if same >= 4 and abs(a[1]) >= 3 else ''} |")
    print("\n".join(md)); (T / "way.md").write_text("\n".join(md) + "\n"); (T / "way.json").write_text(json.dumps({"seen, luck middle, 95th, of": [int(seen), float(np.median(lk)), float(np.quantile(lk, .95)), len(yrs)]}) + "\n")
if __name__ == "__main__": globals()[sys.argv[1]]()
