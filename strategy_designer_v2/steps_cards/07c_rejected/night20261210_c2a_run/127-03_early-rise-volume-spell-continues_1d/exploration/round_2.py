def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        g = {5: [], 10: []}
        for w, b in wins.items():
            c = b["close"].values
            for h in (5, 10):
                for i in range(0, len(c) - h, h):
                    g[h].append(c[i + h] / c[i] - 1)
        m = {h: np.mean(g[h]) for h in g}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            lvr = np.log(v.rolling(5).mean() / v.shift(5).rolling(30).mean())
            sma = c.rolling(20).mean(); sd = c.pct_change().rolling(20).std()
            dist = (c / sma - 1) / sd
            n = len(b)
            for i in range(0, n - 5, 5):
                d = dict(coin=coin, w=w, lvr=lvr.iloc[i], dist=dist.iloc[i],
                         trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                         year=pd.Timestamp(b["timestamp"].iloc[i]).year)
                for h in (5, 10):
                    d["x%d" % h] = c.iloc[i + h] / c.iloc[i] - 1 - m[h] if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    r = df[df.trend == "rising"].dropna(subset=["lvr", "dist", "x5"])
    rb = r[r.lvr > 0]
    out = {}
    def reg(s, var, h):
        s = s.dropna(subset=[var, h])
        if len(s) < 8: return {"n": len(s)}
        lr = stats.linregress(s[var], s[h]); sp = stats.spearmanr(s[var], s[h])
        return {"n": len(s), "slope": lr.slope, "t": lr.slope / lr.stderr, "spearman": sp.correlation, "sp_p": sp.pvalue}
    res = {}
    for name, sub in (("burst_all", rb), ("burst_no2017", rb[rb.year != 2017]), ("burst_noDOGE", rb[rb.coin != "DOGEUSD"]),
                      ("burst_clip", rb.assign(x5=rb.x5.clip(-0.3, 0.3), x10=rb.x10.clip(-0.4, 0.4))),
                      ("all_rising", r), ("all_rising_no2017", r[r.year != 2017])):
        for h in ("x5", "x10"):
            res[f"{name}_{h}"] = reg(sub, "dist", h)
    out["dist_regs"] = pd.DataFrame(res).T
    yr = {}
    for y, sub in rb.groupby("year"):
        yr[y] = reg(sub, "dist", "x5")
    out["burst_dist_by_year"] = pd.DataFrame(yr).T
    rb2 = rb.copy(); rb2["dq"] = pd.qcut(rb2.dist, 3, labels=False)
    out["burst_terciles_median"] = rb2.groupby("dq").agg(dist=("dist", "mean"), n=("x5", "count"), mean5=("x5", "mean"), med5=("x5", "median"), pos5=("x5", lambda s: (s > 0).mean()), mean10=("x10", "mean"))
    co = {}
    for cn, sub in rb.groupby("coin"):
        co[cn] = reg(sub, "dist", "x5")
    out["burst_dist_by_coin"] = pd.DataFrame(co).T
    # interaction: does volume add to stretch?
    s = r.dropna(subset=["x5"]).copy()
    X = np.column_stack([np.ones(len(s)), s.dist, s.lvr.clip(lower=0), s.dist * s.lvr.clip(lower=0)])
    beta, *_ = np.linalg.lstsq(X, s.x5.values, rcond=None)
    resid = s.x5.values - X @ beta
    cov = np.linalg.inv(X.T @ X) * resid.var(ddof=4)
    out["joint_x5"] = pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(cov))}, index=["const", "dist", "vol+", "dist*vol+"])
    return out
