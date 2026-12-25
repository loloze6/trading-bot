"""One rule at the 12th hour after a fall shared by nearly all coins: STAY or LEAVE. Judged once, on coins not used to find it.
  STUDY_CACHE=DIR VENV_PYTHON falls/wait/stay.py fetch     free public files (data.binance.vision), outside git: STUDY_CACHE/stay
  ... stay.py                                              -> stay.json, stay_moments.csv
FROZEN BEFORE ANY FIGURE (2026-12-24, 12:20 Paris). Seen before: who.py and who_after.py, the same moments on my 25 coins: the more dollars traded in hours 1-12, the larger the return of hours 13-24 (link 0.34; by third -48, +76, +252 bps).
- THE RULE. Bought at D = T + 1 h, as fact A23. At T + 12 h, V = perpetual dollars traded in hours 1 to 12 (logarithm, hour by hour, less the coin's own average over the 30 days before T, average of the group's coins). STAY to T + 25 h if V is at least the MIDDLE of V over all EARLIER moments
  of the same group (from 2020; 10 of them at least, else the moment is not judged); else LEAVE: sold at the price of T + 12 h. Nothing else, no other threshold.
- COINS, two groups, none of my 25: FIVE = SOL, XLM, UNI, LINK, SHIB. TIME = the 30 perpetuals most traded over the 30 days before T, dead ones in, without my 25, the five, and the 4 final coins; listed 30 days. Binance perpetuals, hourly closes; a coin whose candles stop keeps its last price.
  Taken out after seeing the list of names and before any figure (12:25 Paris): shares, share indices, oil, gold and silver, traded there from 2025 (21 names in NOT).
- IT JUDGES THE COINS, NOT THE MOMENTS: the same weeks as the find. Coins move together (about two thirds of a day's move is common), so a success here repeats the find for a large part. Only moments to come can prove it.
- COST: 9.5 bps a side for all; one purchase and one sale in both branches, so the difference between them owes nothing to cost.
- SHOWN, a moment one vote, 2022-26, by year, 2020-21 beside: always stay; the rule; the rule minus always stay (THE FIGURE); each branch: its moments' return of hours 13 to 25 and whole; bought only at T + 12 h when V says stay; one hour later for the sale and that purchase.
- IT HOLDS IF, on TIME in 2022-26: the rule minus always stay is above 2 errors, above 0 in 4 of 5 years, reached by at most 5 of 100 shuffles (V dealt again among the moments, 5,000 times); and above 0 on FIVE. Only the difference between the two branches told (2 errors, 5 of 100 shuffles), with the rule not better: "the sign
  is there, the rule is not worth it".
- WHAT LUCK DOES WITH SO FEW: about 50 of 109 moments would be left; the return of 12 hours spreads by about 3.9 % between moments; so the figure's error is about 390 x sqrt(50) / 109 = 25 bps a moment: the moments left must have lost 110 bps on average for it to be told. On my coins the lowest third lost 48 (63).
  So the rule will most probably NOT be told even if the sign is true: a "no" says little about the sign, the branches' difference (error about 75 bps, against some 200 expected) says more.
- EXPECTED: the rule equal to always stay within 25 bps, with less time in the market; the difference of the branches +150 to +250 bps on TIME.
MENDED 2026-12-25 (told by the events session): Binance's monthly files miss whole days (2022-02-26 to 28, 2022-04-01 and 02, for 48 coins); the daily files have them. `fetch` now puts them in, wherever a day or an hour is missing between a coin's first and last, before the 30-day average and before hours.pkl. Rule, coins and conditions as frozen; first figures in git (ede45d2dcef).
Why this can't leak: a filled day holds its own trades, at its own date; V uses hours that ended by T + 12 h and the 30 days before T; the middle is of earlier moments, all over by then (72 h apart); the coins of the time are chosen on days before T's."""
import json, os, sys, warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
os.environ.setdefault("STUDY_CACHE", "/root/study_cache"); D = Path(os.environ["STUDY_CACHE"]) / "stay"; os.environ["LATER_DIR"] = str(D); D.mkdir(exist_ok=True)
import numpy as np, pandas as pd, wait, sim
sys.path[:0] = [str(wait.FAST / "later")]; warnings.filterwarnings("ignore")
FIVE = ["SOLUSDT", "XLMUSDT", "UNIUSDT", "LINKUSDT", "1000SHIBUSDT"]; NOT = {"BTCDOMUSDT", "DEFIUSDT", "BLUEBIRDUSDT", "FOOTBALLUSDT", "USDCUSDT"} | {x + "USDT" for x in "BZ CL CRCL DRAM EWY INTC KORU MRVL MU MUU QQQ SAMSUNG SKHYNIX SKHY SNDK SNXX SOXL SOXS SPCX XAG XAU".split()}; ROOT = "data/futures/um/monthly/klines/"; HOUR = 3600000; SIDE = 9.5e-4
def times(): M = wait.moments(); return pd.DatetimeIndex(M["T"]), (M["T"].astype("datetime64[s]").astype("int64") // 3600).to_numpy()
def one_day(L, p, bar, day):
    """the DAILY file of a day the monthly file misses; None if Binance has none (the coin did not trade)"""
    import io, zipfile
    b = L.P._z(f"{L.U}data/futures/um/daily/klines/{p}/{bar}/{p}-{bar}-{day}.zip")
    if not b: return None
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); return d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float).to_numpy()
def told(what, J, got):
    n = pd.Series([d for (_, d), x in zip(J, got) if x is not None and len(x)], dtype=object).value_counts().sort_index(); print(what, len(J), "coin-days missing in the monthly files;", int(n.sum()), "filled from the daily files, coins by day:", n.to_dict(), flush=True)
def fetch():
    import data as L
    mine = {c for c in wait.COINS} | {L.base(p) for p in FIVE}; ps = [p for p in L.pairs(ROOT) if p not in NOT and L.base(p) not in mine]; ks = dict(zip(ps, L.EX.map(lambda p: [k for k in L.ls(f"{ROOT}{p}/1d/") if k.endswith(".zip") and "2020-01" <= k[-11:-4] <= "2026-08"], ps))); J = [(p, k) for p in ps for k in ks[p]]; print(len(ps), "pairs", len(J), "daily files", flush=True); R = {}
    for (p, _), x in zip(J, L.EX.map(lambda a: L.table(a[1]), J)): R.setdefault(p, []).append(x)
    V = pd.DataFrame({p: (lambda x: pd.Series(x[:, 7], L.when(x[:, 0]).normalize()))(np.concatenate(x)).groupby(level=0).last() for p, x in R.items()}).asfreq("D")
    J = [(p, str(d.date())) for p in V for g in [V[p][V[p].first_valid_index():V[p].last_valid_index()]] for d in g.index[g.isna()]]; X = list(L.EX.map(lambda a: one_day(L, a[0], "1d", a[1]), J)); told("days:", J, X)
    for (p, d), x in zip(J, X):
        if x is not None and len(x): V.at[pd.Timestamp(d), p] = x[-1, 7]
    V = V.where(V > 0); assert V.index.max() <= pd.Timestamp("2026-08-31"); m = V.rolling(30, min_periods=30).mean().shift(1); T, _ = times(); G = {}
    for t in T[T >= "2020-02-15"]: r = m.loc[t.normalize()].dropna().nlargest(30); G[str(t)] = list(r.index)
    (D / "members.json").write_text(json.dumps(G)); need = sorted({(p, str(q)) for t, l in G.items() for p in l + FIVE for q in pd.period_range(pd.Timestamp(t) - pd.Timedelta(days=31), pd.Timestamp(t) + pd.Timedelta(hours=26), freq="M")}); print(len(need), "hourly files", flush=True); R = {}
    def one(a):
        b = L.P._z(f"{L.U}{ROOT}{a[0]}/1h/{a[0]}-1h-{a[1]}.zip")
        if not b: return None
        import io, zipfile
        z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); return d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float).to_numpy()[:, [0, 4, 7]]
    for (p, _), x in zip(need, L.EX.map(one, need)):
        if x is not None: R.setdefault(p, []).append(x)
    for p in R: x = np.concatenate(R[p]); x[:, 0] = np.where(x[:, 0] > 1e14, x[:, 0] // 1000, x[:, 0]) // HOUR + 1; R[p] = pd.DataFrame(x[:, 1:], x[:, 0].astype("int64"), ["c", "usd"]).groupby(level=0).last()
    J = []
    for p, q in need:       # the hours of the needed months, between the coin's first and last, that the monthly file misses (an hour is named by its end)
        if p not in R: continue
        a = pd.Period(q, "M"); a, z = (int(t.timestamp()) // 3600 for t in (a.start_time, (a + 1).start_time)); i = R[p].index; m = np.setdiff1d(np.arange(max(a + 1, i[0]), min(z, i[-1]) + 1), i); J += [(p, str(d)) for d in sorted({pd.Timestamp((int(h) - 1) * 3600, unit="s").date() for h in m})]
    X = list(L.EX.map(lambda a: one_day(L, a[0], "1h", a[1]), J)); told("hours:", J, X)
    for (p, _), x in zip(J, X):
        if x is not None and len(x): x = pd.DataFrame(x[:, [4, 7]], (np.where(x[:, 0] > 1e14, x[:, 0] // 1000, x[:, 0]) // HOUR + 1).astype("int64"), ["c", "usd"]); R[p] = pd.concat([R[p], x[~x.index.isin(R[p].index)]]).sort_index()
    pd.to_pickle(R, D / "hours.pkl"); print(len(R), "coins", flush=True)
def group(R, G, T, h):
    """-> a row a moment: V, returns D to T+12, to T+13, to T+25, T+12 to T+25, T+13 to T+25 (average of the coins), coins"""
    out = []
    for t, u in zip(T, h):
        q = []
        for p in G(t):
            d = R.get(p)
            if d is None: continue
            w = d.reindex(range(u - 720, u + 26)); 
            if w.usd.iloc[:720].notna().sum() < 500 or not np.isfinite(w.c.iloc[721]): continue
            c = w.c.ffill().to_numpy(); l = np.log(w.usd.where(w.usd > 0)).to_numpy(); v = np.nanmean(l[721:733]) - np.nanmean(l[1:721]); a, b, b1, z = c[721], c[732], c[733], c[745]; q.append((v, b / a - 1, b1 / a - 1, z / a - 1, z / b - 1, z / b1 - 1))
        out.append((*np.nanmean(q, 0), len(q)) if len(q) >= 3 else (*[np.nan] * 6, len(q)))
    return pd.DataFrame(out, index=T, columns=["V", "a12", "a13", "a25", "r12", "r13", "coins"])
def past(v): return np.array([np.median(p) if len(p := v[:i][np.isfinite(v[:i])]) >= 10 else np.nan for i in range(len(v))])
def judge(X, late=False, shuffles=5000):
    v = X.V.to_numpy(); m = past(v); ok = np.isfinite(m) & np.isfinite(v) & np.isfinite(X.a25.to_numpy()); stay = v >= m; y = X.index.year; a, r = (X.a13, X.r13) if late else (X.a12, X.r12); a, r, z = a.to_numpy(), r.to_numpy(), X.a25.to_numpy(); c = 2 * SIDE; d = np.where(stay, 0, a - z); e = wait.err; o = {}
    for n, w in (("2022-26", ok & (y >= 2022)), ("2020-21", ok & (y < 2022))):
        s, l = w & stay, w & ~stay; b = lambda q: (r[q & s].mean() - r[q & l].mean()) if (q & s).any() and (q & l).any() else np.nan; p = {"moments": int(w.sum()), "stay": int(s.sum()), "leave": int(l.sum()), "always stay, net": e(z[w] - c), "the rule, net": e(np.where(stay, z, a)[w] - c), "THE FIGURE, rule minus always stay": e(d[w]), "by year": {str(Y): e(d[w & (y == Y)])[0] for Y in np.unique(y[w])},
            "hours 13-25, stay": e(r[s]), "hours 13-25, leave": e(r[l]), "branches' difference": (round(1e4 * float(b(w))), round(1e4 * float((r[s].var(ddof=1) / s.sum() + r[l].var(ddof=1) / l.sum()) ** .5))), "difference by year": {str(Y): round(1e4 * float(b(w & (y == Y)))) for Y in np.unique(y[w])}, "whole, net, stay": e(z[s] - c), "whole, net, leave (sold at the 12th hour)": e(a[l] - c), "whole, net, leave (had it stayed)": e(z[l] - c), "bought only at the 12th hour, on stay, net a moment kept": e(r[s] - c)}
        if shuffles and n == "2022-26":
            rng = np.random.default_rng(7); i = np.where(np.isfinite(v))[0]; F, B = [], []
            for _ in range(shuffles):
                u = v.copy(); u[i] = v[rng.permutation(i)]; mm = np.array([np.median(u[i][i < k]) if (i < k).sum() >= 10 else np.nan for k in range(len(v))]); st = u >= mm; F.append(np.where(st, 0, a - z)[w].mean()); B.append(r[w & st].mean() - r[w & ~st].mean())
            p["shuffles as good, of 100"] = {"the figure": round(100 * float((np.array(F) >= d[w].mean()).mean()), 1), "branches' difference": round(100 * float((np.array(B) >= b(w)).mean()), 1)}
        o[n] = p
    return o
if __name__ == "__main__":
    if sys.argv[1:] == ["fetch"]: sys.exit(fetch())
    T, h = times(); k = T >= "2020-02-15"; T, h = T[k], h[k]; R = pd.read_pickle(D / "hours.pkl"); G = json.loads((D / "members.json").read_text()); X = {"TIME": group(R, lambda t: G[str(t)], T, h), "FIVE": group(R, lambda t: FIVE, T, h)}
    out = {n: {"as frozen": judge(x), "one hour later": judge(x, True, 0)} for n, x in X.items()}; out["coins of the time"] = {"different": len({p for l in G.values() for p in l}), "a moment, middle": float(X["TIME"].coins.median()), "names": sorted({p for l in G.values() for p in l})}; q = out["TIME"]["as frozen"]["2022-26"]; f = q["THE FIGURE, rule minus always stay"]
    out["holds"] = bool(f[0] > 2 * f[1] and sum(v > 0 for v in q["by year"].values()) >= 4 and q["shuffles as good, of 100"]["the figure"] <= 5 and out["FIVE"]["as frozen"]["2022-26"]["THE FIGURE, rule minus always stay"][0] > 0)
    pd.concat(X, axis=1).round(5).to_csv(wait.HERE / "stay_moments.csv"); (wait.HERE / "stay.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    for n in X: [print("##", n, w, e, *[f"\n  {a}: {b}" for a, b in out[n][w][e].items()]) for w in out[n] for e in out[n][w]]
    print("HOLDS", out["holds"], out["coins of the time"])
