def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ret1": c / c.shift(1) - 1,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "width": (h - l) / c,
                "fwd3": c.shift(-3) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "wd": ts.dt.weekday, "yr": ts.dt.year,
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "alloc": b["postRebalance_current_allocation"],
            })
            d["width_rel"] = d["width"] / d["width"].rolling(20, min_periods=10).mean().shift(1)
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    drift3 = A[A.pos % 3 == 0].groupby("coin")["fwd3"].mean()
    A["ex3"] = A["fwd3"] - A["coin"].map(drift3)
    drift1 = A.groupby("coin")["fwd1"].mean()
    A["ex1"] = A["fwd1"] - A["coin"].map(drift1)
    out = {}
    def tt(s):
        s = s.dropna()
        return pd.Series({"n": len(s), "mean": s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    # robustness across grid offsets: down-day low-close, weekday
    res = []
    for off in range(3):
        G = A[(A.pos % 3 == off) & A.ca & A.ex3.notna()]
        dn = G[G.ret1 < 0]
        lowc = dn[dn.clv <= dn.clv.quantile(0.25)]
        r = tt(lowc.ex3); r["what"] = "down low-close q1"; r["off"] = off; res.append(r)
        r = tt(dn[dn.clv > dn.clv.quantile(0.25)].ex3); r["what"] = "down other"; r["off"] = off; res.append(r)
        for wd in [0, 4, 5]:
            r = tt(G[G.wd == wd].ex3); r["what"] = f"wd{wd}"; r["off"] = off; res.append(r)
        # wide down day (width_rel) graded
        r = tt(dn[dn.width_rel >= dn.width_rel.quantile(0.75)].ex3); r["what"] = "down wide q4"; r["off"] = off; res.append(r)
        r = tt(dn[dn.width_rel < dn.width_rel.quantile(0.25)].ex3); r["what"] = "down narrow q1"; r["off"] = off; res.append(r)
    out["offsets"] = pd.DataFrame(res).round(4)
    # 1-day horizon all CA bars: weekday and down/clv
    C = A[A.ca & A.ex1.notna()]
    out["1d by weekday"] = C.groupby("wd").ex1.apply(tt).unstack().round(4)
    dn1 = C[C.ret1 < 0].copy()
    dn1["qc"] = pd.qcut(dn1.clv.rank(method="first"), 4, labels=False)
    out["1d down by clv q"] = dn1.groupby("qc").ex1.apply(tt).unstack().round(4)
    up1 = C[C.ret1 > 0].copy()
    up1["qc"] = pd.qcut(up1.clv.rank(method="first"), 4, labels=False)
    out["1d up by clv q"] = up1.groupby("qc").ex1.apply(tt).unstack().round(4)
    # book: daily returns in CA days, largest gains/losses context
    dd = []
    for coin, wins in data["days"].items():
        for w, dy in wins.items():
            x = dy.copy(); x["coin"] = coin; dd.append(x)
    D = pd.concat(dd, ignore_index=True)
    out["book daily mean/sd"] = f"{D.book_return.mean():.5f} / {D.book_return.std():.5f}, n {D.book_return.notna().sum()}"
    out["book by weekday"] = D.assign(wd=pd.to_datetime(D["day"]).dt.weekday).groupby("wd").book_return.apply(tt).unstack().round(5)
    return out
