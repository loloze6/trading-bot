"""Checker, "our coins against coins that looked the same at the time" (later/choice), taken apart. The engine's coin-days are the author's, taken as given (no engine run here); the match, the gap, its error and the placebos are mine.
  CACHE=DIR VENV_PYTHON fact_choice.py born     first day of every spot pair, Binance's archive -> CACHE/spot_born.json
  CACHE=DIR VENV_PYTHON fact_choice.py match    my match beside theirs (their match.json in CACHE/choice)     -> fact_choice_match.json
  CACHE=DIR VENV_PYTHON fact_choice.py          the gap                                                      -> fact_choice.json
MATCH, from their words: at a quarter's first day, a perpetual in USDT listed 90 days and traded the day before; money traded the quarter before and days since the first price (perpetual or spot, 3 years at most) within a factor of 2; the 3 nearest by squared log distance, not ours.
WRITTEN BEFORE ANY GAP OF MINE (24 December, 17:35 Paris):
 HOLDS          the gap of 2022-24 on my match is within one error of 25, is 2 errors above 0 when coins and quarters are both redrawn, and at most 5 of 100 random sets of as many coins do as well against THEIR alike coins, those sets being centred within 5 euros of 0.
 MORE WEAKLY    the sign stays but one of these fails.
 BROKEN         random sets show half of the gap or more (the method makes it), or no reading keeps 1 error.
 Broken down: other factors 1.5 and 3; 1 and 5 nearest; money only; without ZEC; without our 3 best (and, fairly, without the 3 best AND 3 worst); one vote a quarter; sets drawn among coins STILL TRADED in August 2026 (what choosing among the living gives by itself).
Why this can't leak: the lists read the quarter before; sets of living coins use the future on purpose, to measure what that is worth; no day after 2026-08-31."""
import json, os, re, sys, io, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import fetch_all_15m as A
from moving_lists import FINAL, NOT, base, V
C = Path(os.environ["CACHE"]); D1 = pd.Timedelta("1D"); QS = pd.date_range("2022-01-01", "2026-07-01", freq="QS")
OURS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE 1000PEPE".split()
def born():
    P = [k.split("/")[-2] for k in A.ls("data/spot/monthly/klines/", "Prefix")]; P = [p for p in P if re.fullmatch(r"[A-Z0-9]+USDT", p) and base(p) not in FINAL]
    def one(p):
        k = [k for k in A.ls(f"data/spot/monthly/klines/{p}/1d/", "Key") if k.endswith(".zip")]
        if not k: return p, None
        z = zipfile.ZipFile(io.BytesIO(A.get(V + k[0]))); t = float(z.open(z.namelist()[0]).readline().split(b",")[0]); return p, str(pd.to_datetime(t, unit="us" if t > 1e14 else "ms").date())
    with ThreadPoolExecutor(32) as ex: (C / "spot_born.json").write_text(json.dumps(dict(ex.map(one, P))))
def raw():
    f = C / "choice_raw.pkl"
    if f.exists(): return pd.read_pickle(f)
    X = {}
    for p in sorted({f.stem for f in (C / "perp1d").glob("*USDT.pkl")} | {f.stem[:-8] for f in (C / "fd").glob("*_2025-01.pkl")}):
        if base(p) in FINAL | NOT: continue
        x = [pd.read_pickle(C / "perp1d" / f"{p}.pkl") if (C / "perp1d" / f"{p}.pkl").exists() else None, pd.read_pickle(C / "fd" / f"{p}_2025-01.pkl") if (C / "fd" / f"{p}_2025-01.pkl").exists() else None]; x = [v[["close", "dollars"]] for v in x if v is not None and len(v)]
        if x: x = pd.concat(x).sort_index(); X[p[:-4]] = x[~x.index.duplicated()]
    out = tuple(pd.DataFrame({c: x[k] for c, x in X.items()}).asfreq("D")[:"2026-08-31"] for k in ("close", "dollars")); pd.to_pickle(out, f); return out
def table():
    P, M = raw(); M = M.where(M > 0); first = M.apply(pd.Series.first_valid_index); sb = {}
    for p, d in json.loads((C / "spot_born.json").read_text()).items():
        if d: b = base(p); sb[b] = min(sb.get(b, pd.Timestamp(d)), pd.Timestamp(d))
    R = []
    for q in QS:
        a = M[q - pd.DateOffset(months=3):q - D1]; s = a.sum(); ok = [c for c in M if pd.notna(first[c]) and first[c] <= q - 90 * D1 and pd.notna(M.at[q - D1, c]) and c not in STOCKS]; s = s[ok].sort_values(ascending=False)
        R += [(str(q.date()), c, m, k, (q - min(first[c], sb.get(base(c + "USDT"), first[c]))).days) for k, (c, m) in enumerate(s.items())]
    return pd.DataFrame(R, columns=["q", "coin", "money", "place", "age"])
STOCKS = {"PAXG", "XAUT"} | {p[:-4] if p.endswith("USDT") else p for v in [json.loads(Path(__file__).with_name("not_coins.json").read_text())] for p in (v if isinstance(v, list) else sum((x if isinstance(x, list) else [x] for x in v.values()), [])) if isinstance(p, str)}
def alike(t, S, out, near=3, f=2., age=True, money_only=False):
    """t: one quarter's table by coin; S: the coins to match; out: coins that may not serve."""
    c = t[~t.index.isin(out)]; lm, la = np.log(c.money.to_numpy()), np.log(np.clip(c.age.to_numpy(), 1, 1095)); r = {}
    for s in S:
        if s not in t.index: continue
        a, b = np.abs(lm - np.log(t.money[s])), np.abs(la - np.log(min(t.age[s], 1095))); ok = (a <= np.log(f) + 1e-12) & ((b <= np.log(f) + 1e-12) | money_only); d = np.where(ok, a ** 2 + (0 if money_only else b ** 2), np.inf); k = np.argsort(d, kind="stable")[:near]; r[s] = [c.index[i] for i in k if np.isfinite(d[i])]
    return r
if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else ""
    if w == "born": born(); sys.exit()
    T = table()
    if w == "match":
        TH = json.loads((C / "choice/match.json").read_text())["match"]; o = {"coin-quarters of ours: theirs, mine": [sum(len(v) for v in TH.values()), 0], "same 3": 0, "alike coins shared, of 100": [], "mine missing in theirs": {}, "theirs missing in mine": {}}; n = 0
        for q, t in T.groupby("q"):
            m = alike(t.set_index("coin"), OURS, OURS); h = TH[q]; o["coin-quarters of ours: theirs, mine"][1] += len(m)
            for c in m:
                a, b = set(m[c]), set(h.get(c, [])); o["same 3"] += a == b; n += 1; o["alike coins shared, of 100"].append(len(a & b) / max(len(a | b), 1) if a | b else 1.)
                for x in a - b: o["mine missing in theirs"][x] = o["mine missing in theirs"].get(x, 0) + 1
                for x in b - a: o["theirs missing in mine"][x] = o["theirs missing in mine"].get(x, 0) + 1
        o["of coin-quarters"] = n; o["alike coins shared, of 100"] = round(100 * float(np.mean(o["alike coins shared, of 100"]))); print(json.dumps(o, indent=1)); Path(__file__).with_name("fact_choice_match.json").write_text(json.dumps(o, indent=1) + "\n")
    if w == "match": sys.exit()
    import warnings; warnings.filterwarnings("ignore"); g = np.random.default_rng(1); O = {}; K = pd.read_csv(C / "choice/all_coins_quarters.csv.gz"); K = K[K.state != "not finished"]; Gr = K.pivot(index="q", columns="coin", values="gross"); Nt = K.pivot(index="q", columns="coin", values="net"); DQ = K.groupby("q").days_of_quarter.max(); TQ = {q: t.set_index("coin") for q, t in T.groupby("q")}
    P2 = {"2022-24": lambda q: q < "2025", "2025-26": lambda q: q >= "2025"}; Y5 = {str(y): (lambda q, y=y: q[:4] == str(y)) for y in range(2022, 2027)}; ALL = P2 | Y5 | {"all": lambda q: True}
    def rows(S, out, E=Gr, only=True, **k):
        """one row a coin-quarter: ours, its alike coins' mean, days. only: nearest coins picked before looking whether the engine ran them (then those it did not are left out and counted)."""
        r = []
        for q in E.index:
            h = E.loc[q].dropna(); t = TQ[q] if only else TQ[q][TQ[q].index.isin(h.index)]
            for c, al in alike(t, [s for s in S if s in h.index], out, **k).items():
                a = [x for x in al if x in h.index]
                if al: r.append((q, c, h[c], h[a].mean() if a else np.nan, DQ[q], len(al) - len(a), len(al)))
        return pd.DataFrame(r, columns=["q", "coin", "o", "a", "days", "out", "n"])
    e3 = lambda d, v: 365e3 * float((d[v] if isinstance(v, str) else v).sum() / d.days.sum())
    def gap(d): d = d.dropna(subset=["a"]); return e3(d, d.o - d.a) if len(d) else np.nan
    def both(d, n=600):
        """error with coins AND quarters redrawn together: our coins move together inside a quarter"""
        d = d.dropna(subset=["a"]); W = pd.DataFrame({"q": d.q, "c": d.coin, "x": d.o - d.a, "d": d.days}); X = W.pivot(index="q", columns="c", values="x"); Dd = W.pivot(index="q", columns="c", values="d").fillna(0).to_numpy(); X = X.fillna(0).to_numpy(); v = []
        for _ in range(n): i, j = g.integers(0, len(X), len(X)), g.integers(0, X.shape[1], X.shape[1]); v.append(365e3 * X[np.ix_(i, j)].sum() / Dd[np.ix_(i, j)].sum())
        return float(np.std(v))
    def say(d, per=P2): return {p: [round(gap(z), 1), round(both(z), 1)] for p, f in per.items() for z in [d[d.q.map(f)]]}
    B = rows(OURS, OURS); Bn = rows(OURS, OURS, Nt); sel = lambda d, p: d[d.q.map(ALL[p])].dropna(subset=["a"])
    O["1-2. my match: ours, alike, gap, error (coins and quarters redrawn together)"] = {n: {p: [round(e3(z, "o"), 1), round(e3(z, "a"), 1), round(gap(z), 1), round(both(z), 1)] for p in ALL for z in [sel(d, p)]} for n, d in (("prices alone", B), ("net, their cost scale", Bn))}; O["my alike coins the engine never ran, of 100"] = round(100 * float(B.out.sum() / B.n.sum()), 1)
    qv = B.dropna(subset=["a"]).groupby("q").apply(lambda z: 365e3 * float((z.o - z.a).sum() / z.days.sum())); O["one vote a quarter: mean, error, quarters above 0"] = {p: [round(float(v.mean()), 1), round(float(v.std() / len(v) ** .5), 1), f"{int((v > 0).sum())} of {len(v)}"] for p, f in P2.items() for v in [qv[[f(q) for q in qv.index]]]}; O["gap by quarter"] = {q: round(v) for q, v in qv.items()}
    # one vote a day, blocks of 30 days
    x = pd.read_csv(C / "choice/all_coins.csv.gz", parse_dates=["day"]); x = x.groupby(["day", "coin"]).gross.sum().unstack().reindex(pd.date_range("2022-01-01", "2026-08-31")).fillna(0); Wt = pd.DataFrame(0., x.index, x.columns); Wa = Wt.copy()
    for q in Gr.index:
        s = slice(q, str((pd.Timestamp(q) + pd.Timedelta(days=int(DQ[q]) - 1)).date())); m = {c: [a for a in v if a in Gr.columns and pd.notna(Gr.at[q, a])] for c, v in alike(TQ[q], OURS, OURS).items()}; m = {c: v for c, v in m.items() if v and pd.notna(Gr.at[q, c]) if c in Gr.columns}
        for c, v in m.items():
            if c in x: Wt.loc[s, c] += 1 / len(m)
            for a in v:
                if a in x: Wa.loc[s, a] += 1 / len(m) / len(v)
    do, da = (x * Wt).sum(axis=1), (x * Wa).sum(axis=1); dd = 365e3 * (do - da); sh = lambda v: float(v.mean() / v.std() * 365 ** .5)
    def blocks(v, n=2000, L=30): k = len(v) // L; u = v.to_numpy()[:k * L].reshape(k, L); return float(np.std([u[g.integers(0, k, k)].mean() for _ in range(n)]))
    O["one vote a day: gap, error (blocks of 30 days); Sharpe ours, alike, prices alone"] = {p: [round(float(v.mean()), 1), round(blocks(v), 1), round(sh(do[v.index]), 2), round(sh(da[v.index]), 2)] for p, v in (("2022-24", dd[:"2024"]), ("2025-26", dd["2025":]))}; O["2022-24 without its 10 best days; 10 best and 10 worst"] = [round(float(dd[:"2024"].sort_values()[a:b].mean()), 1) for a, b in ((0, -10), (10, -10))]
    # 3. break it
    con = {p: B[B.q.map(P2[p])].dropna(subset=["a"]).groupby("coin").apply(lambda z: float((z.o - z.a).sum())).sort_values() for p in P2}; V = {}
    for n, k in {"factor 1.5": dict(f=1.5), "factor 3": dict(f=3.), "1 nearest": dict(near=1), "5 nearest": dict(near=5), "money only": dict(money_only=True), "money only, factor 1.25": dict(money_only=True, f=1.25)}.items(): d = rows(OURS, OURS, **k); dn = rows(OURS, OURS, Nt, **k); V[n] = say(d) | {"net 2022-24": round(gap(sel(dn, "2022-24")), 1), "not run, of 100": round(100 * float(d.out.sum() / d.n.sum()))}
    V["without ZEC"] = say(B[B.coin != "ZEC"]); V["without 2024"] = {"2022-23": [round(gap(z), 1), round(both(z), 1)] for z in [B[B.q < "2024"]]}
    for p in P2: v = con[p]; V[f"without our 3 best of {p} ({', '.join(v.index[-3:])}); 3 best and 3 worst"] = [round(gap(z[~z.coin.isin(s)]), 1) for z in [sel(B, p)] for s in (v.index[-3:], list(v.index[-3:]) + list(v.index[:3]))]; V[f"our coins above their alike, {p}"] = f"{int((v > 0).sum())} of {len(v)}"
    O["3. broken down (prices alone; gap, error)"] = V
    # why: the coins' own rise
    Px = raw()[0].ffill(limit=5); ret = pd.DataFrame({q: Px.loc[:pd.Timestamp(q) + pd.Timedelta(days=int(DQ[q]) - 1)].iloc[-1] / Px.loc[pd.Timestamp(q) - D1] - 1 for q in Gr.index}).T; last = raw()[1].where(lambda v: v > 0).apply(pd.Series.last_valid_index)
    for q in Gr.index:
        for c in ret: 
            if pd.isna(ret.at[q, c]) and pd.notna(last[c]) and pd.Timestamp(q) <= last[c]: ret.at[q, c] = raw()[0][c][:last[c]].iloc[-1] / Px.at[pd.Timestamp(q) - D1, c] - 1
    R = rows(OURS, OURS, ret.where(Gr.reindex(columns=ret.columns).notna())); J = B.merge(R[["q", "coin", "o", "a"]], on=["q", "coin"], suffixes=("", "r")).dropna(); O["ours rose more a quarter, %; gap when both rose the same (line through the cases), error by coin"] = {}
    for p in P2:
        z = J[J.q.map(P2[p])]; dx, dy = (z["or"] - z.ar).to_numpy(), 365e3 * ((z.o - z.a) / z.days).to_numpy(); b = np.polyfit(dx, dy, 1); cs = [np.flatnonzero(z.coin.to_numpy() == c) for c in z.coin.unique()]; bb = [np.polyfit(dx[i], dy[i], 1)[1] for _ in range(1000) for i in [np.concatenate([cs[j] for j in g.integers(0, len(cs), len(cs))])]]; O["ours rose more a quarter, %; gap when both rose the same (line through the cases), error by coin"][p] = [round(100 * float(dx.mean()), 1), round(float(b[1]), 1), round(float(np.std(bb)), 1)]
    # 4. random sets, inside what the engine ran
    alive = {c for c in last.index if pd.notna(last[c]) and last[c] >= pd.Timestamp("2026-08-30")}; PO = {}
    def sets(pool, E, n=400, size=23, ours_in=False):
        X = {p: [] for p in P2}; cq = []
        for _ in range(n):
            S = list(g.choice(pool, size, replace=False)); d = rows(S, S if ours_in else S + OURS, E, only=False); cq.append(len(d))
            for p in P2: X[p].append(gap(d[d.q.map(P2[p])]))
        return {p: np.array(v, float) for p, v in X.items()}, float(np.mean(cq))
    real = {p: gap(sel(B, p)) for p in P2}; realin = rows(OURS, OURS, only=False); un = [c for c in Gr if c not in OURS]
    for n, pool, kw in (("any coin the engine ran", un, {}), ("the same, our coins may serve as alike", un, dict(ours_in=True)), ("coins still traded in August 2026", [c for c in un if c in alive], {}), ("coins stopped since", [c for c in un if c not in alive], {})):
        X, cq = sets(pool, Gr, **kw); PO[n] = {"pool": len(pool), "coin-quarters a set": round(cq)} | {p: {"middle, mean": [round(float(np.nanmedian(v)), 1), round(float(np.nanmean(v)), 1)], "spread": round(float(np.nanstd(v)), 1), "5 and 95 of 100": [round(float(np.nanquantile(v, a)), 1) for a in (.05, .95)], "as large as ours, of 100": round(100 * float(np.nanmean(v >= real[p])), 1)} for p, v in X.items()}
    O["4. random sets of 23, each against its alike coins"] = PO
    # swap: in each of our coin's groups (it and its alike), one at random plays our coin, the same place all along a coin's life is not kept
    X = {p: [] for p in P2}; L = [(q, c, [Gr.at[q, a] for a in [c] + v if a in Gr and pd.notna(Gr.at[q, a])], DQ[q]) for q in Gr.index for c, v in alike(TQ[q], OURS, OURS).items() if v and c in Gr and pd.notna(Gr.at[q, c])]; L = [l for l in L if len(l[2]) > 1]
    for _ in range(2000):
        for p, f in P2.items(): s = d = 0.; Z = [l for l in L if f(l[0])]; k = g.random(len(Z)); s = sum(v[i] - (sum(v) - v[i]) / (len(v) - 1) for (q, c, v, _), u in zip(Z, k) for i in [int(u * len(v))]); X[p].append(365e3 * s / sum(l[3] for l in Z))
    O["one of the group plays our coin, at random each quarter: as large, of 100"] = {p: round(100 * float(np.mean(np.array(v) >= real[p])), 2) for p, v in X.items()}
    # 5. choice without fit: rules never fitted to any coin, on every perpetual
    cl = raw()[0]; r1 = cl.pct_change(fill_method=None); vol = r1.rolling(30, min_periods=20).std(); size = (.02 / vol).clip(upper=1); Q5 = {}
    TR = {"above its 20-day mean": (cl > cl.rolling(20).mean()).astype(float), "above its 50-day mean": (cl > cl.rolling(50).mean()).astype(float), "above 30 days ago": (cl > cl.shift(30)).astype(float), "above or below 30 days ago (both ways)": np.sign(cl / cl.shift(30) - 1), "always held": cl.notna().astype(float)}
    for n, s in TR.items():
        gdn = ((s * size).shift(1) * r1.clip(-.99, 5)).fillna(0); E = pd.DataFrame({q: gdn.loc[q:str((pd.Timestamp(q) + pd.Timedelta(days=int(DQ[q]) - 1)).date())].sum() for q in Gr.index}).T; E = E.where(pd.DataFrame({q: pd.Series(1., TQ[q].index) for q in Gr.index}).T.reindex(columns=E.columns).notna()); d = rows(OURS, OURS, E); Q5[n] = {p: [round(e3(z, "o"), 1), round(e3(z, "a"), 1), round(gap(z), 1), round(both(z), 1)] for p in P2 for z in [sel(d, p)]}
        if n.startswith("above its 20"):
            for m, pool in (("random sets of 23 of all perpetuals", [c for c in E if E[c].notna().any() and c not in OURS]), ("among those still traded in August 2026", [c for c in E if E[c].notna().any() and c not in OURS and c in alive]), ("still traded, and on the list by 2023", [c for c in E if E[c][E.index < "2023"].notna().any() and c not in OURS and c in alive])):
                X, cq = sets(pool, E, 100); Q5[f"{n}: {m}"] = {"pool": len(pool), "coin-quarters": round(cq)} | {p: {"mean, spread": [round(float(np.nanmean(v)), 1), round(float(np.nanstd(v)), 1)], "as large as ours, of 100": round(100 * float(np.nanmean(v >= Q5[n][p][2])))} for p, v in X.items()}
    O["5. rules fitted to nothing, all perpetuals: ours, alike, gap, error"] = Q5
    # share of ours' gain that is gap
    S5 = {}
    for nme, d in (("prices alone", B), ("net", Bn)):
        z = sel(d, "2022-24"); X = z.pivot(index="q", columns="coin", values="o").fillna(0).to_numpy(); Y = z.pivot(index="q", columns="coin", values="a").fillna(0).to_numpy(); v = []
        for _ in range(2000): i, j = g.integers(0, len(X), len(X)), g.integers(0, X.shape[1], X.shape[1]); a, b = X[np.ix_(i, j)].sum(), Y[np.ix_(i, j)].sum(); v.append(1 - b / a if a > 0 else np.nan)
        S5[nme] = {"share": round(1 - float(z.a.sum() / z.o.sum()), 2), "16, 84 of 100": [round(float(np.nanquantile(v, a)), 2) for a in (.16, .84)], "5, 95": [round(float(np.nanquantile(v, a)), 2) for a in (.05, .95)]}
    O["share of ours' 2022-24 gain that alike coins did not bring"] = S5
    print(json.dumps(O, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
