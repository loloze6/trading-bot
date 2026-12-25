"""Part 1 of RUN.md, the addition: the highest price of each day, for every coin-month sold in the perpetual lists.   VENV_PYTHON -W ignore opposites/highs.py   -> opposites/tables/highs.json, highs_worst.csv
Why this can't leak: a day's high is only used to say what a short lost at the worst moment of that day; it chooses nothing."""
import io, json, urllib.request, zipfile; from concurrent.futures import ThreadPoolExecutor; import numpy as np, pandas as pd, one_coin as o
from pathlib import Path
D, PC, SC = o.lists(); HI = o.h.EX.read("perp")["high"]; HI = pd.concat([o.h.EX.read("perp", "/root/later/before")["high"], HI]).groupby(level=0).last(); A = pd.concat([d.assign(list=n) for n, d in D.items() if "spot" not in n]); need = A[["coin", "month"]].drop_duplicates(); K = Path("/root/opposites/highs.pkl")
def get(a):
    p, m = a; q = o.real(p); u = f"https://data.binance.vision/data/futures/um/monthly/klines/{q}/1d/{q}-1d-{str(m)[:7]}.zip"
    for k in range(4):
        try: b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return p, m, None
        except Exception: pass
    else: return p, m, "failed"
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype({0: float, 2: float, 4: float}); return p, m, pd.DataFrame({"h": d[2].to_numpy(float), "c": d[4].to_numpy(float)}, index=pd.to_datetime(d[0].astype("int64"), unit="ms"))
if not K.exists() or {(p, m) for p, m, _ in pd.read_pickle(K)} != set(need.itertuples(index=False, name=None)):
    with ThreadPoolExecutor(24) as ex: G = list(ex.map(get, need.itertuples(index=False, name=None)))
    pd.to_pickle(G, K)
G = pd.read_pickle(K); none = [(p, str(m)[:7]) for p, m, x in G if x is None]; bad = [(p, str(m)[:7]) for p, m, x in G if isinstance(x, str)]; print(len(G), "coin-months,", len(none), "no file,", len(bad), "failed", none[:5], bad[:5]); assert not bad; X = {}
for p, m, x in G:
    if x is None: continue
    if p in o.SPLIT["perp"]: x = x.copy(); x.loc[:pd.Timestamp(o.SPLIT["perp"][p][0]) - o.D1] *= o.SPLIT["perp"][p][1]
    v = HI[p][m:m + pd.offsets.MonthEnd(0)].dropna(); lost = v.index.difference(x.index); x = pd.concat([x, pd.DataFrame({"h": v[lost], "c": PC[p][lost]})]).sort_index()      # days the monthly files miss
    x = x[~x.index.duplicated()].sort_index()[:o.END]; c0 = PC[p].ffill().at[m - o.D1]; prev = np.r_[c0, x.c.to_numpy()[:-1]]; hi = x.h.to_numpy() / prev - 1; r = x.c.to_numpy() / prev - 1; lost = np.r_[0, np.cumsum(r)[:-1]]; j = int(np.argmax(hi)); gap = abs(x.c.iloc[-1] / PC[p].ffill().at[x.index[-1]] - 1)
    X[p, m] = (float(x.c.max() / c0 - 1), float(x.h.max() / c0 - 1), float((lost + hi).max()), float(hi.max()), str(x.index[j].date()), float(r.sum()), gap)
c = ["month way, worst close", "month way, worst moment", "day way, worst moment", "day way, worst day at its high", "that day", "sum", "gap"]; A[c] = [X.get((p, m), (np.nan,) * 7) for p, m in zip(A.coin, A.month)]; print("closes against the tables, largest gap:", A.gap.max(), "sum of moves:", float((A["sum"] + A.day_way).abs().max())); out = {}; A[c[:4]] = A[c[:4]].astype(float)
for n, d in A.groupby("list", sort=False):
    for per, z in (("2022 to 2026-08", d[d.month >= "2022"]), ("2020-21", d[d.month < "2022"])):
        if not len(z): continue
        w = lambda k, m=4: [f"{o.h.base(p)} {str(t)[:7]} {v:.1f}" for p, t, v in z.assign(v=100 * z.s * z[k]).nlargest(m, "v")[["coin", "month", "v"]].itertuples(index=False)]; q = z.groupby("month").apply(lambda g: pd.Series({"m": (g.s * g.month_way).sum(), "d": (g.s * g.day_way).sum(), "f": (g.s * g.turn * g.rate).sum()})); r = np.random.default_rng(0); B = q.to_numpy()[r.integers(0, len(q), (2000, len(q)))].mean(1) * 1200; e = lambda v: round(float(v.std()), 1); M = q.mean() * 1200
        out[f"{n}, {per}"] = {"coins a month, middle": int(z.groupby("month").size().median()), **{k: w(k) for k in c[:4]}, "coin-months over 3 points: " + ", ".join(c[:4]): [int((z.s * z[k] > .03).sum()) for k in c[:4]], "months with a coin over 3 points at the worst moment, day way": int(z[z.s * z["day way, worst moment"] > .03].month.nunique()), "of months": len(q), "sold side, points a year (error): month way": f"{M.m:.1f} ({e(B[:, 0])})", "day way": f"{M.d:.1f} ({e(B[:, 1])})", "day way less month way": f"{M.d - M.m:.1f} ({e(B[:, 1] - B[:, 0])})", "and less its fees": f"{M.d - M.m - M.f:.1f} ({e(B[:, 1] - B[:, 0] - B[:, 2])})"}
(o.H / "tables/highs.json").write_text(json.dumps(out, indent=1) + "\n")
for n, v in out.items(): print("\n##", n); [print("  ", k, ":", x) for k, x in v.items()]
W = A.drop_duplicates(["coin", "month"]).copy(); W = pd.concat([W.nlargest(12, k) for k in c[:4]]).drop_duplicates(["coin", "month"]); W[[*c[:4], "month way, end", "day way, end"]] = (100 / 60 * W[[*c[:4]]].assign(a=-W.month_way, b=-W.day_way)).round(1); W["month"] = W.month.astype(str).str[:7]; W["coin"] = W.coin.map(o.h.base); W[["coin", "month", "place", "move", "month way, end", *c[:2], "day way, end", *c[2:5]]].round(2).to_csv(o.H / "tables/highs_worst.csv", index=False); print(W[["coin", "month", "place", "move", "month way, end", *c[:2], "day way, end", *c[2:5]]].round(2).to_string(index=False))
