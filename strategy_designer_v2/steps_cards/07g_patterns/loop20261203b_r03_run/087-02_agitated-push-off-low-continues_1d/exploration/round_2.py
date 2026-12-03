def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            rng = (b["high"] - b["low"]).astype(float)
            wid = rng / c / sd30
            wid3 = (b["high"].rolling(3).max() - b["low"].rolling(3).min()) / c / sd30
            clv = (c - b["low"]) / rng.replace(0, np.nan)
            body = (c - b["open"]) / b["open"] / sd30
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            pos = np.arange(len(b))
            rows.append(pd.DataFrame(dict(coin=coin, win=w, ts=pd.to_datetime(b["timestamp"]), wid=wid, wid3=wid3,
                                          clv=clv, body=body, r1=r1 / sd30, fwd=fwd, fwd1=fwd1, ra=ra, pos=pos,
                                          alloc=b["postRebalance_current_allocation"].astype(float))))
    A = pd.concat(rows, ignore_index=True)
    out = {}
    drift = {}
    for off in range(3):
        g = A[(A.pos % H) == off]
        drift[off] = g[g.fwd.notna()].groupby("coin").fwd.mean()
    res = []
    for off in range(3):
        G = A[((A.pos % H) == off) & A.ra & A.fwd.notna()].copy()
        G["ex"] = G.fwd - G.coin.map(drift[off])
        for f in ["wid", "wid3", "body"]:
            d = G[[f, "ex", "ts"]].dropna()
            rho, p = stats.spearmanr(d[f], d.ex)
            q = pd.qcut(d[f], 4, labels=False)
            m = d.groupby(q).ex.mean()
            res.append(dict(off=off, feat=f, n=len(d), rho=round(rho, 3), p=round(p, 4),
                            q1=round(m.iloc[0]*100, 2), q4=round(m.iloc[-1]*100, 2),
                            t=round(stats.ttest_ind(d.ex[q == 3], d.ex[q == 0], equal_var=False).statistic, 2)))
    out["grid_offsets"] = pd.DataFrame(res)
    G = A[((A.pos % H) == 0) & A.ra & A.fwd.notna()].copy()
    G["ex"] = G.fwd - G.coin.map(drift[0])
    G = G.dropna(subset=["wid"])
    G["wq"] = pd.qcut(G.wid, 2, labels=["narrow", "wide"])
    G["yr"] = G.ts.dt.year
    out["wid_half_by_coin"] = G.groupby(["coin", "wq"]).ex.agg(["count", "mean"]).unstack()
    out["wid_half_by_year"] = G.groupby(["yr", "wq"]).ex.agg(["count", "mean"]).unstack()
    out["wid_half_by_win"] = G.groupby(["win", "wq"]).ex.mean().unstack()
    G["dir"] = np.where(G.r1 > 0, "upday", "downday")
    out["wid_half_by_dir"] = G.groupby(["dir", "wq"]).ex.agg(["count", "mean"]).unstack()
    G["clvh"] = np.where(G.clv > 0.5, "closehigh", "closelow")
    out["wid_half_by_clv"] = G.groupby(["clvh", "wq"]).ex.agg(["count", "mean"]).unstack()
    # graded: linear slope of ex on wid with per-day clustering approx
    sl = stats.linregress(G.wid, G.ex)
    out["wid_slope"] = f"slope {sl.slope:.4f} t {sl.slope/sl.stderr:.2f} n {len(G)} days {G.ts.dt.normalize().nunique()}"
    # wide day: does the rise continue in book positions? share of cases strategy in position
    out["wid_q_in_position"] = G.groupby("wq").alloc.apply(lambda s: (s.abs() > 0).mean())
    # all-days daily fwd1 by wid quintile in RA (overlap ok for picture)
    R = A[A.ra & A.fwd1.notna()].dropna(subset=["wid"]).copy()
    R["q"] = pd.qcut(R.wid, 5, labels=False)
    out["fwd1_by_wid_quintile_all_days"] = R.groupby("q").fwd1.agg(["count", "mean"])
    return out
