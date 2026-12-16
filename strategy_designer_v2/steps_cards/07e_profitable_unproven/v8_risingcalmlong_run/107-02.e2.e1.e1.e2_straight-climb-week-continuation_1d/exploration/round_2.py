def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            v = b["postRebalance_total_value"]
            b["bret_next"] = v.shift(-1) / v - 1
            b["cret_next"] = b["close"].shift(-1) / b["close"] - 1
            b["ret10"] = b["close"] / b["close"].shift(10) - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            d = b["close"].diff().abs().rolling(10).sum()
            b["er"] = (b["close"] - b["close"].shift(10)).abs() / d
            b["upshare"] = (b["close"].diff() > 0).astype(float).rolling(10).mean()
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            for h in [5, 10, 20]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    def clustered(y, X, groups):
        X = np.column_stack([np.ones(len(y))] + [np.asarray(x, float) for x in X]); y = np.asarray(y, float)
        XtX = np.linalg.inv(X.T @ X); beta = XtX @ X.T @ y; e = y - X @ beta
        meat = np.zeros((X.shape[1], X.shape[1]))
        for gname, idx in pd.Series(range(len(y))).groupby(np.asarray(groups)).groups.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        G = len(set(groups)); n = len(y); k = X.shape[1]
        V = XtX @ meat @ XtX * G/(G-1)*(n-1)/(n-k)
        return beta / np.sqrt(np.diag(V))
    res = []
    for h in [5, 10, 20]:
        mh = B[B["i"] % h == 0].groupby("coin")[f"f{h}"].mean()
        g = B[(B["i"] % h == 0) & B["inreg"]].dropna(subset=[f"f{h}", "ret10", "er", "ret20"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(mh)
        up = g[g.ret10 > 0]
        t_er = clustered(up.ex, [up.er], up.timestamp)[1]
        t_r = clustered(up.ex, [up.ret10], up.timestamp)[1]
        tj = clustered(up.ex, [up.er, up.ret10], up.timestamp)
        t_us = clustered(up.ex, [up.upshare], up.timestamp)[1]
        t_r20 = clustered(g.ex, [g.ret20], g.timestamp)[1]
        res.append({"h": h, "n_up": len(up), "days": up.timestamp.nunique(), "t_er": t_er, "t_ret10": t_r,
                    "t_er_joint": tj[1], "t_ret10_joint": tj[2], "t_upshare": t_us, "t_ret20_all": t_r20,
                    "corr_er_ret10": up[["er", "ret10"]].corr().iloc[0, 1]})
        if h == 10:
            up = up.copy(); up["qer"] = pd.qcut(up.er, 4, labels=False)
            out["er_quartile_10d_up"] = up.groupby("qer").agg(n=("ex", "size"), er=("er", "mean"), ret10=("ret10", "mean"), ex_pct=("ex", lambda x: x.mean()*100))
            g = g.copy(); g["q20"] = pd.qcut(g.ret20, 4, labels=False)
            out["ret20_quartile_10d_all"] = g.groupby("q20").agg(n=("ex", "size"), ret20=("ret20", "mean"), ex_pct=("ex", lambda x: x.mean()*100))
    out["regressions_clustered"] = pd.DataFrame(res)
    R = B[B["inreg"]].dropna(subset=["bret_next"]).copy()
    R["fband"] = np.where(R.pos <= 0, "flat", np.where(R.forecast >= R.loc[R.forecast > 0, "forecast"].median(), "high_fc", "low_fc"))
    out["by_forecast_band_nextday"] = R.groupby("fband").agg(n=("cret_next", "size"), coin_next_bps=("cret_next", lambda x: x.mean()*1e4), book_bps=("bret_next", lambda x: x.mean()*1e4))
    loo = {}
    for c in R.coin.unique():
        d = R[R.coin != c].groupby("timestamp").bret_next.mean()
        loo[c] = d.mean()/d.std()*np.sqrt(365)
    out["sharpe_leave_coin_out"] = pd.Series(loo)
    return out
