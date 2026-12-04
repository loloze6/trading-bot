def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    H = [1, 3, 5, 10, 20]

    def rho(x, y):
        m = (~pd.isna(x)) & (~pd.isna(y))
        x = np.asarray(x)[m]; y = np.asarray(y)[m]
        if len(x) < 8 or np.std(x) == 0 or np.std(y) == 0:
            return np.nan
        return stats.spearmanr(x, y)[0]

    def tmean(x):
        x = pd.Series(x).dropna()
        if len(x) < 3 or x.std() == 0:
            return np.nan
        return x.mean() / (x.std() / np.sqrt(len(x)))

    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            c = df["close"].reset_index(drop=True).astype(float)
            tr = df["regime_trend"].reset_index(drop=True)
            ag = df["regime_agitation"].reset_index(drop=True)
            ts = pd.to_datetime(df["timestamp"].reset_index(drop=True))
            ret1 = c.pct_change()
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            up20 = (ret1 > 0).astype(float).where(ret1.notna()).rolling(20).mean()
            up10 = (ret1 > 0).astype(float).where(ret1.notna()).rolling(10).mean()
            vol20 = ret1.rolling(20).std()
            for h in H:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(c), h):
                    if i + h >= len(c):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, year=ts[i].year, day=ts[i].normalize(),
                                     rc=(tr[i] == "rising" and ag[i] == "calm"),
                                     fwd=fwd[i], r5=r5[i], r20=r20[i], up20=up20[i], up10=up10[i],
                                     vol20=vol20[i]))
    d = pd.DataFrame(rows)
    dr = d.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    d = d.join(dr, on=["coin", "h"])
    d["ex"] = d["fwd"] - d["drift"]
    rc = d[d.rc]

    summ = []
    for h in H:
        s = rc[rc.h == h]
        rec = dict(h=h, n=len(s), days=s.day.nunique(), mean_fwd=s.fwd.mean(), mean_ex=s.ex.mean(), t_ex=tmean(s.ex))
        for f in ["r5", "r20", "up20", "up10"]:
            rec["rho_" + f] = rho(s[f], s.ex)
        ss = s.dropna(subset=["up20", "r20", "ex"])
        if len(ss) > 20:
            X = np.column_stack([np.ones(len(ss)), ss.r20, ss.up20])
            b, *_ = np.linalg.lstsq(X, ss.ex.values, rcond=None)
            res = ss.ex.values - X @ b
            s2 = (res ** 2).sum() / (len(ss) - 3)
            se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
            rec["b_up20|r20"] = b[2]; rec["t_up20|r20"] = b[2] / se[2]
            rec["t_r20|up20"] = b[1] / se[1]
        summ.append(rec)
    out["rc_by_horizon"] = pd.DataFrame(summ).round(4)

    for h in [5, 10, 20]:
        s = rc[rc.h == h]
        for f in ["r5", "up20", "r20"]:
            ss = s.dropna(subset=[f, "ex"]).copy()
            if len(ss) < 12:
                continue
            ss["q"] = pd.qcut(ss[f].rank(method="first"), 4, labels=False)
            g = ss.groupby("q").agg(n=("ex", "size"), fmean=(f, "mean"), fwd=("fwd", "mean"), ex=("ex", "mean"))
            g["t_ex"] = ss.groupby("q")["ex"].apply(tmean)
            out[f"q_{f}_h{h}"] = g.round(4)

    s = rc[rc.h == 10]
    out["coin_h10"] = pd.DataFrame({k: dict(n=len(g), fwd=g.fwd.mean(), ex=g.ex.mean(), t_ex=tmean(g.ex),
                                            rho_r5=rho(g.r5, g.ex), rho_up20=rho(g.up20, g.ex))
                                    for k, g in s.groupby("coin")}).T.round(3)
    out["year_h10"] = pd.DataFrame({k: dict(n=len(g), fwd=g.fwd.mean(), ex=g.ex.mean(), t_ex=tmean(g.ex),
                                            rho_r5=rho(g.r5, g.ex), rho_up20=rho(g.up20, g.ex))
                                    for k, g in s.groupby("year")}).T.round(3)
    # up20 within r20 halves at h=10 and h=20
    for h in [10, 20]:
        s = rc[rc.h == h].dropna(subset=["up20", "r20", "ex"]).copy()
        if len(s) < 20:
            continue
        s["r20hi"] = s.r20 > s.r20.median()
        s["up20hi"] = s.up20 > s.up20.median()
        g = s.groupby(["r20hi", "up20hi"]).agg(n=("ex", "size"), ex=("ex", "mean"), fwd=("fwd", "mean"))
        out[f"r20_x_up20_h{h}"] = g.round(4)
    a = d[d.h == 10]
    out["all_vs_rc_h10"] = a.groupby("rc").agg(n=("ex", "size"), fwd=("fwd", "mean"), ex=("ex", "mean")).round(4)
    return out
