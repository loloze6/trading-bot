"""A23, part 2: what a trade cost at those very hours, and Kraken's mark one minute after each order.   CACHE=DIR VENV_PYTHON falls_costs.py fetch|read   -> falls_costs.json     (needs falls_moments.py)
COST: Kraken Futures' book rebuilt from its order events (spread_check.py's book), 20 seconds after the hour, at the buying hour and at the selling hour of every moment from 2022-04, 2 coins drawn a moment (seed 7) among those with a year's figure in
the study's by_coin.csv; its ratio to that figure, by orders of 250 and 2,500 USD. MARK: the 1-minute mark candle's close one minute after the buying and the selling hour, 19 coins.
NET: the gain less the year's cost of each coin x that ratio, in and out; plus a day's funding (Kraken's rate).  Why this can't leak: finished moments; costs and prices as they stood then."""
import json, os, random, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
from candle_check import get
from falls_moments import C, LIVE, gains, h, kraken, st
from spread_check import B, book, num
from rebuild_traded import rates
t, tt = pd.read_pickle(C / "falls_moments.pkl"); t = t[t >= "2022-04"]; HAVE = [c for c in LIVE if c in B.index]; D = C / "fc"; D.mkdir(exist_ok=True); sym = lambda c: "XBT" if c == "BTC" else c
def cost(a):
    c, T = a; f = D / f"{c}_{T}.json"
    if f.exists(): return json.loads(f.read_text())
    try: r = book(c, T)
    except RuntimeError: r = None
    f.write_text(json.dumps({str(k): v for k, v in r.items()} if r else None)); return r
def mark(a):
    c, s = a; k = get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{sym(c)}USD/1m?from={s}&to={s + 59}")["candles"]; return float(k[0]["close"]) if k else np.nan
rnd = random.Random(7); J = []
for u in t:
    y = u.year; ok = [c for c in HAVE if num(B[str(y)])[c] > 0]
    for w, dt in (("in", 2), ("out", 26)): J += [(u, w, c, int((u + h(dt)).timestamp() + 20) * 1000) for c in rnd.sample(ok, 2)]
if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        with ThreadPoolExecutor(16) as ex: M = list(ex.map(mark, [(c, int((u + h(dt)).timestamp()) + 0) for u in t for c in HAVE for dt in (2, 26)]))
        pd.to_pickle(np.array(M).reshape(len(t), len(HAVE), 2), C / "falls_mark1m.pkl"); print("mark", flush=True)
        with ThreadPoolExecutor(8) as ex: list(ex.map(cost, [(c, T) for _, _, c, T in J]))
        print("books")
    else:
        r = [(u, w, c, u.year, cost((c, T))) for u, w, c, T in J if (D / f"{c}_{T}.json").exists()]; d = pd.DataFrame([dict(u=u, w=w, c=c, y=y, a=q["250"], b=q["2500"], ya=num(B[str(y)])[c], yb=num(B[f"{y}, 2,500"])[c]) for u, w, c, y, q in r if q]); d = d[d.a.notna()]; out = {"books asked, answered": [len(J), len(d)]}
        for n, x, yx in (("250 USD", "a", "ya"), ("2,500 USD", "b", "yb")):
            z = d[d[x].notna()]; q = z.groupby("u").agg(m=(x, "mean"), s=(yx, "mean")); out[n] = {w: {"then, the year's, bps": [round(float(g[x].mean()), 1), round(float(g[yx].mean()), 1)], "ratio of the means": round(float(g[x].mean() / g[yx].mean()), 2), "middle then": round(float(g[x].median()), 1), "1 in 10 above": round(float(g[x].quantile(.9)), 1)} for w, g in z.groupby("w")}; out[n]["difference, error (by moment)"] = [round(float((q.m - q.s).mean()), 1), round(float((q.m - q.s).std() / len(q) ** .5), 1)]; out[n]["too thin to fill"] = int(d[x].isna().sum())
        out["ratio by year, 250 USD"] = {int(y): [round(float(g.a.mean() / g.ya.mean()), 2), len(g)] for y, g in d.groupby("y")}
        M = pd.read_pickle(C / "falls_mark1m.pkl"); m1 = pd.DataFrame(M[:, :, 1] / M[:, :, 0] - 1, t, HAVE); K = gains(kraken()[HAVE], t).where(m1.notna()); out["Kraken's mark a minute after; last trades, same coins"] = [st(m1.mean(axis=1)), st(K.mean(axis=1))]; days = pd.date_range("2022-01-01", "2026-08-31"); F = pd.DataFrame({c: rates(c, days) for c in HAVE})
        for n, col, x in (("250 USD", "{}", "a"), ("2,500 USD", "{}, 2,500", "b")):
            k = {w: d[(d.w == w) & d[x].notna()] for w in ("in", "out")}; ra = sum(float(g[x].mean() / g["y" + x].mean()) for g in k.values()); Y = pd.DataFrame({c: [num(B[col.format(u.year)])[c] for u in t] for c in HAVE}, t); Y = Y.where(m1.notna()); cst = 1e-4 * ra * Y; fu = pd.DataFrame({c: F[c].reindex((t + h(2)).normalize()).to_numpy() for c in HAVE}, t).where(m1.notna()); net = (m1 - cst - fu).mean(axis=1); e = net[net.notna()]
            out[f"NET of those hours' costs and funding, {n}"] = {"all": st(net), "cost in and out, %": round(100 * float(cst.mean(axis=1).mean()), 2), "funding, %": round(100 * float(fu.mean(axis=1).mean()), 3), "without its 5 best; 5 best and 5 worst": [st(e.sort_values()[:-5]), st(e.sort_values()[5:-5])], "by year": {int(y): st(g)[:2] for y, g in net.groupby(t.year)}, "% a day of an account wholly in it": round(100 * float(e.sum()) / len(pd.date_range("2022-04-01", "2026-08-31")), 3), "worst": round(100 * float(e.min()), 1), "worst fall of that account, %": round(100 * float(1 - ((1 + e).cumprod() / (1 + e).cumprod().cummax()).min()), 1)}
        print(json.dumps(out, indent=1)); __import__("pathlib").Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
