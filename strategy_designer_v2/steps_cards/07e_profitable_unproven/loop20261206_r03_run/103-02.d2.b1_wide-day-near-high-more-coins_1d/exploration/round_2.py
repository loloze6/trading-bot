def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            g = b.groupby("day").last()
            g["pos"] = g["postRebalance_current_allocation"]
            g["next_ret"] = g["close"].shift(-1) / g["close"] - 1
            g["inreg"] = (g["regime_trend"] == "rising") & (g["regime_agitation"] == "agitated")
            g["coin"] = c; g["w"] = w; g["year"] = g.index.year
            g["ret1"] = g["close"].pct_change()
            g["std20"] = g["ret1"].rolling(20).std()
            g["range_n"] = (g["high"] - g["low"]) / g["close"]
            g["width"] = g["range_n"] / g["std20"]
            g["body"] = (g["close"] - g["open"]) / g["open"] / g["std20"]
            g["r1s"] = g["ret1"] / g["std20"]
            g["r5s"] = (g["close"] / g["close"].shift(5) - 1) / (g["std20"] * np.sqrt(5))
            g["depth"] = g["close"] / g["close"].rolling(20).max() - 1
            g["clv"] = (g["close"] - g["low"]) / (g["high"] - g["low"])
            for h in (3, 5):
                g[f"f{h}"] = g["close"].shift(-h) / g["close"] - 1
            g["pos_idx"] = np.arange(len(g))
            rows.append(g.reset_index())
    df = pd.concat(rows, ignore_index=True)
    # book without 2017
    r = df[df.inreg & df.next_ret.notna()].copy()
    cmean = {c: pd.concat([d["coin_return"] for d in days[c].values()]).dropna().mean() for c in days}
    r["contrib"] = r.pos * r.next_ret; r["drift"] = r.pos * r.coin.map(cmean)
    bd = r.groupby(["day", "year"]).agg(book=("contrib", "mean"), drift=("drift", "mean"), hold=("next_ret", "mean")).reset_index()
    def sh(x): return x.mean() / x.std() * np.sqrt(365)
    out["book by period"] = pd.DataFrame({
        "all": [bd.book.mean()*1e4, bd.drift.mean()*1e4, sh(bd.book), sh(bd.hold), len(bd)],
        "no2017": [bd[bd.year != 2017].book.mean()*1e4, bd[bd.year != 2017].drift.mean()*1e4,
                   sh(bd[bd.year != 2017].book), sh(bd[bd.year != 2017].hold), (bd.year != 2017).sum()]},
        index=["book bps", "drift bps", "sharpe book", "sharpe hold", "days"])
    # graded tests with day clustering, h 3 and 5
    res = []
    for h in (3, 5):
        cm = {c: df[(df.coin == c) & (df.pos_idx % h == 0)][f"f{h}"].dropna().mean() for c in df.coin.unique()}
        q = r[(r.pos_idx % h == 0) & r[f"f{h}"].notna() & r.std20.notna() & r.r5s.notna()].copy()
        q["ex"] = q[f"f{h}"] - q.coin.map(cm)
        for var in ("width", "body", "r1s", "r5s", "depth", "clv"):
            for lab, qq in (("all", q), ("no2017", q[q.year != 2017])):
                x = qq[var] - qq[var].mean(); y = qq.ex - qq.ex.mean()
                b = (x*y).sum() / (x*x).sum()
                e = y - b*x
                s = (pd.DataFrame({"d": qq.day, "s": x*e}).groupby("d").s.sum()**2).sum()
                se = np.sqrt(s) / (x*x).sum()
                res.append({"h": h, "var": var, "sample": lab, "n": len(qq), "days": qq.day.nunique(),
                            "slope": b, "t_clust": b/se})
    out["graded slopes"] = pd.DataFrame(res)
    q = r[(r.pos_idx % 5 == 0) & r.f5.notna() & r.std20.notna()].copy()
    cm5 = {c: df[(df.coin == c) & (df.pos_idx % 5 == 0)].f5.dropna().mean() for c in df.coin.unique()}
    q["ex"] = q.f5 - q.coin.map(cm5)
    q["bq"] = pd.qcut(q.body.rank(method="first"), 4, labels=["b1low", "b2", "b3", "b4high"])
    out["5d excess % by body quartile"] = q.groupby("bq").ex.agg(
        mean=lambda x: x.mean()*100, n="size", t=lambda x: x.mean()/x.std()*np.sqrt(len(x)))
    out["5d excess % body quartile no2017"] = q[q.year != 2017].groupby("bq").ex.agg(
        mean=lambda x: x.mean()*100, n="size")
    q["bodyw"] = q.body / q.width
    q["cq"] = pd.qcut(q.bodyw.rank(method="first"), 3, labels=["c1", "c2", "c3"])
    out["5d excess % by body/range tercile"] = q.groupby("cq").ex.agg(mean=lambda x: x.mean()*100, n="size",
        t=lambda x: x.mean()/x.std()*np.sqrt(len(x)))
    return out
