"""Second part of RUN.md: who leads before a season; the doublings one by one.   VENV_PYTHON -W ignore later/double/cases.py   -> later/double/tables/cases.json, cases.csv
Why this can't leak: ranks use the evening before the month; "after" starts at a known close; openings elsewhere only describe. Nothing after 2026-08-31 is on disk or asked for."""
import json, sys, time, urllib.error, urllib.request
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "held"), str(H.parent)]; import held as h, time_coins_lib as TL
PC, PV, SC, SV, F = h.tables(); D1 = pd.Timedelta("1D"); B = "BTCUSDT"; out = {}
def show(n, t): t = pd.DataFrame(t); print("\n" + n + "\n", t.to_string()); out[n] = json.loads(t.to_json(orient="index"))
born = PC.apply(pd.Series.first_valid_index)
def coins(m, lo, hi, spot=False):
    C, V = (SC, SV) if spot else (PC, PV); d = m - D1; v = V[d - 89 * D1:d].sum().sort_values(ascending=False); return [p for p in [p for p in v.index if pd.notna(C.at[d - 89 * D1, p] if spot else born[p]) and (spot or born[p] <= d - 89 * D1) and pd.notna(C.at[d, p])][lo:hi] if p != B]
# A
M = pd.read_csv(H / "tables/months.csv", index_col=0, parse_dates=True); lead = M["BTC 30 d"] - M["average coin 30 d"]; old = M.index.year <= 2021; lk = lambda a, b: round(a.rank().corr(b.rank()), 2); print("A. BTC less the average coin, 30 days before; link with the share that soars: 2018-21", lk(lead[old], M.soar[old]), "| 2022-26", lk(lead[~old], M.soar[~old])); up = ~old & (M.btc > .05).to_numpy(); s = M.soar >= .1
A = {"link 2018-21": lk(lead[old], M.soar[old]), "link 2022-26": lk(lead[~old], M.soar[~old])}
for n, k in (("BTC rose, season", up & s.to_numpy()), ("BTC rose, none", up & ~s.to_numpy())): A[n] = {"months": int(k.sum()), "BTC less coins 30 d before, %": f"{100 * lead[k].mean():.1f} ({100 * lead[k].std() / k.sum() ** .5:.1f}), above 0: {int((lead[k] > 0).sum())}", "BTC that month, %": round(100 * M.btc[k].mean(), 1), "BTC less coins that month, %": round(100 * (M.btc - M.avg)[k].mean(), 1)}
cd = []
for m in M.index[s]:
    C = SC if m.year <= 2021 else PC; L = coins(m, 0, 60, m.year <= 2021); X = C.loc[m - 45 * D1:m + pd.offsets.MonthEnd(0), L + [B]].ffill(); X = X.loc[:, X.iloc[0].notna()]; r = X.pct_change(fill_method=None); g = X.iloc[-1] / X.loc[m - D1] - 1; q = r.loc[m:, [p for p in X if p != B and g[p] >= .5]]; c = pd.Series(q.apply(lambda x: x.nlargest(3).index).to_numpy().ravel()).value_counts().index[0]; o = [p for p in X if p != B]; f = lambda k: X.at[c - D1, B] / X.at[c - (k + 1) * D1, B] - (X.loc[c - D1, o] / X.loc[c - (k + 1) * D1, o]).mean(); cd.append({"season": str(m.date())[:7], "central day": str(c.date()), "BTC less coins, 10 d before": round(100 * f(10), 1), "30 d before": round(100 * f(30), 1), "that day, coins": round(100 * r.loc[c, o].mean(), 1), "that day, BTC": round(100 * r.at[c, B], 1)})
print(json.dumps(A, indent=1)); print(pd.DataFrame(cd).to_string()); T = pd.DataFrame(cd); T["old"] = T.season < "2022"; A["central day"] = {f"{'2018-21' if a else '2022-26'}": {k: f"{x[k].mean():.1f} ({x[k].std() / len(x) ** .5:.1f}), above 0: {int((x[k] > 0).sum())} of {len(x)}" for k in ("BTC less coins, 10 d before", "30 d before")} for a, x in T.groupby("old")}; print(A["central day"]); out["A"] = A | {"seasons": cd}
# B
def first_day(*k):
    n = "|".join(map(str, k))
    if n not in KEEP: KEEP[n] = ask(*k); CF.write_text(json.dumps(KEEP))
    return KEEP[n]
def ask(kind, c, a, z):
    """True if the coin's first day there falls in [a, z]; None if it is not there or does not answer."""
    u = f"https://api.upbit.com/v1/candles/days?market=KRW-{c}&count=200&to={(z + D1):%Y-%m-%d}T00:00:00Z" if kind == "Upbit" else f"https://api.exchange.coinbase.com/products/{c}-USD/candles?granularity=86400&start={a - 100 * D1:%Y-%m-%d}&end={z:%Y-%m-%d}"
    for i in range(4):
        try: x = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=30)); break
        except urllib.error.HTTPError as e:
            if e.code in (400, 404): return None
            time.sleep(1 + i)
        except Exception: time.sleep(1 + i)
    else: return "failed"
    time.sleep(.12)
    if not isinstance(x, list) or not x: return None
    t = [pd.Timestamp(y["candle_date_time_utc"]).normalize() for y in x] if kind == "Upbit" else [pd.Timestamp(y[0], unit="s") for y in x]; return bool(min(t) >= a)
pages = sorted(TL.pages); rng = np.random.default_rng(0); names = ["age", "money traded", "worth", "swing 90 d", "open to worth", "funding 30 d", "gain 30 d", "under its top", "largest day of 30", "money 7 d on 90 d"]; allc, cover = [], []; CF = Path('/root/later/openings.json'); KEEP = json.loads(CF.read_text()) if CF.exists() else {}
for nm, lo, hi in (("the 60", 0, 60), ("judge, 101 to 160", 100, 160)):
    E, prox = [], []
    for m in pd.date_range("2022-01-01", "2026-08-01", freq="MS"):
        L = coins(m, lo, hi); d = m - D1; e = m + pd.offsets.MonthEnd(0)
        if len(L) < 15: continue
        P = PC.loc[:d, L]; X = PC.loc[d:e, L].ffill(); r = P.iloc[-91:].pct_change(fill_method=None); dp = max(x for x in pages if x < m); w = pd.Series({p: next((c["worth"] for c in TL.pages[dp] if c["symbol"].upper() == h.base(p) and c["price"] and any(abs(c["price"] * k / PC[p].get(dp, np.nan) - 1) < .1 for k in (1, 1e3, 1e6))), np.nan) for p in L}, dtype=float); cover.append((nm, w.notna().mean())); m1 = m - pd.DateOffset(months=1); oi = TL.OI.reindex(columns=L).loc[m1]
        t = pd.DataFrame({"age": {p: -h.first[p].toordinal() if hasattr(h, "first") else -min(x for x in (born[p], SC[p].first_valid_index() if p in SC else None) if x is not None).toordinal() for p in L}, "money traded": PV.loc[d - 89 * D1:d, L].sum(), "worth": w, "swing 90 d": r.std(), "open to worth": oi / w, "funding 30 d": F.reindex(columns=L).loc[d - 29 * D1:d].sum(min_count=20), "gain 30 d": P.iloc[-1] / P.iloc[-31] - 1, "under its top": P.iloc[-1] / P.iloc[-365:].max() - 1, "largest day of 30": r.iloc[-30:].max(), "money 7 d on 90 d": PV.loc[d - 6 * D1:d, L].mean() / PV.loc[d - 89 * D1:d, L].mean()}); k = 100 * (t.rank() - .5) / t.notna().sum()
        dbl = [p for p in L if X[p].max() >= 2 * X[p].iloc[0]]; other = [p for p in L if p not in dbl]
        for p in dbl:
            z = X.index[(X[p] >= 2 * X[p].iloc[0]).to_numpy().argmax()]; l = np.log(X.loc[:z, p]).diff().dropna(); ot = [q for q in L if q != p]; mk = float((X.loc[z, ot] / X.iloc[0][ot]).mean() - 1); sh = np.log1p(mk) / l.sum(); C2 = PC[p].ffill(); aft = {f"after {n} d": float(C2[z + n * D1] / C2[z] - 1) if z + n * D1 <= h.END else np.nan for n in (5, 10, 30)}
            E.append({"list": nm, "m": m, "coin": p, "doubled on": z, "days": (z - d).days, "best day, part": float(l.max() / l.sum()), "best 3 days, part": float(l.nlargest(3).sum() / l.sum()), "largest day, %": 100 * float(np.expm1(l.max())), "others, %": 100 * mk, "alone": bool(sh < 1 / 3), **aft, **{n: float(k.at[p, n]) for n in names}})
        prox += [(m, q) for q in rng.choice(other, len(dbl), replace=False)] if dbl else []
    E = pd.DataFrame(E); allc.append(E); E["y"] = E.m.dt.year
    med = lambda x: {"cases": len(x), "months": x.m.nunique(), "days to double, middle": x.days.median(), "in 3 days or less, of 100": round(100 * (x.days <= 3).mean()), "best day, % of the gain": round(100 * x["best day, part"].median()), "best 3 days, %": round(100 * x["best 3 days, part"].median()), "largest day, %, middle": round(x["largest day, %"].median()), "others meanwhile, %, middle": round(x["others, %"].median(), 1), **{f"{a}, mean; middle; above 0 of 100": f"{100 * x[a].mean():.0f}; {100 * x[a].median():.0f}; {100 * (x[a].dropna() > 0).mean():.0f}" for a in ("after 5 d", "after 10 d", "after 30 d")}}
    show(f"B. {nm}: how a coin doubles", {n: med(E[k]) for n, k in (("all", E.alone | ~E.alone), ("with the market", ~E.alone), ("alone", E.alone))}); show(f"B. {nm}: by year", {n: E[k].groupby("y").size() for n, k in (("with the market", ~E.alone), ("alone", E.alone))})
    G = {}
    for n in names:
        for a, k in (("with the market", ~E.alone), ("alone", E.alone)): x = E[k].groupby("m")[n].mean().dropna(); G[f"{n}, {a}"] = {"mean rank": round(x.mean()), "error": round(x.std() / len(x) ** .5, 1), "errors from 50": round((x.mean() - 50) / (x.std() / len(x) ** .5), 1), "months": len(x)}
    show(f"B. {nm}: rank among the month's coins the evening before (50 = like the others)", pd.DataFrame(G).T)
    O = {}
    for ex in ("Upbit", "Coinbase"):
        a = [first_day(ex, h.base(c), m - 10 * D1, z) for m, c, z in zip(E.m, E.coin, E["doubled on"])]; md = int(E.days.median()); b = [first_day(ex, h.base(c), m - 10 * D1, m + md * D1) for m, c in prox]; E[ex] = a; O[ex] = {"doubled: opened there just then": f"{sum(x is True for x in a)} of {len(a)}", "of which alone": int(sum(x is True and y for x, y in zip(a, E.alone))), "did not double": f"{sum(x is True for x in b)} of {len(b)}", "no answer": sum(x == "failed" for x in a + b)}
    show(f"B. {nm}: an opening elsewhere between 10 days before and the double", pd.DataFrame(O).T)
print("worth known, share of coins:", pd.DataFrame(cover).groupby(0)[1].mean().round(2).to_dict()); pd.concat(allc).drop(columns=["y"]).to_csv(H / "tables/cases.csv", index=False, float_format="%.4g")
# first jump
J, base_ = [], []
for m in pd.date_range("2022-01-01", "2026-08-01", freq="MS"):
    L = coins(m, 0, 60); X = PC.loc[m - 25 * D1:min(m + 60 * D1, h.END), L].ffill(); r = X.pct_change(fill_method=None); av = r.mean(axis=1); jp = r.ge(.2) & (av.to_numpy()[:, None] < .05); one = jp & (jp.shift(1).rolling(20, min_periods=1).sum().fillna(0) == 0)
    for t in pd.date_range(m, m + pd.offsets.MonthEnd(0)):
        if t + 20 * D1 > h.END: continue
        f = {n: X.loc[t + n * D1] / X.loc[t] - 1 for n in (5, 10, 20)}; pk = X.loc[t + D1:t + 20 * D1].max() / X.loc[t] - 1; base_.append({"y": t.year, "big": float((pk >= .5).mean())})
        for p in one.columns[one.loc[t]]: J.append({"t": t, "y": t.year, "p": p, "big": bool(pk[p] >= .5), **{n: float(f[n][p] - f[n].mean()) for n in f}})
J, base_ = pd.DataFrame(J), pd.DataFrame(base_); K = {}
for y, x in [*J.groupby("y"), ("all", J)]: b = base_ if y == "all" else base_[base_.y == y]; mo = x.groupby(x.t.dt.to_period("M"))[[5, 10, 20]].mean(); K[y] = {"jumps": len(x), "50 % more within 20 days, of 100": round(100 * x.big.mean(), 1), "any coin any day": round(100 * b.big.mean(), 1), **{f"next {n} days beside the average coin, % (error)": f"{100 * mo[n].mean():.1f} ({100 * mo[n].std() / len(mo) ** .5:.1f})" for n in (5, 10, 20)}, "above it after 5 days, of 100": round(100 * (x[5] > 0).mean())}
show("B. After a first jump of 20 % alone", pd.DataFrame(K).T); (H / "tables/cases.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
