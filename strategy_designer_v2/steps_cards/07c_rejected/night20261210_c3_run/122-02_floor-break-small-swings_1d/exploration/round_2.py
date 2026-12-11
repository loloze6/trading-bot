def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    res = []
    det = []
    for L in [10, 20, 40]:
        for h in [1, 2, 5, 10, 20]:
            rows = []
            for coin, wins in data["bars"].items():
                for w, b in wins.items():
                    b = b.reset_index(drop=True)
                    c = b["close"].values; lo = b["low"].values; hi = b["high"].values
                    n = len(b)
                    lowL = pd.Series(lo).shift(1).rolling(L).min().values
                    rr = pd.Series((hi - lo) / c)
                    q = (rr.rolling(120, min_periods=60).mean() / rr.rolling(20).mean()).values
                    rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
                    brk = (c < lowL) & rc
                    for cell in range(0, n - h, h):
                        idx = [i for i in range(cell, cell + h) if i + h < n and brk[i]]
                        if idx:
                            i = idx[0]; isb = 1
                        else:
                            i = cell; isb = 0
                            if not rc[i]:
                                continue
                        rows.append(dict(coin=coin, w=w, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                         brk=isb, r=c[i + h] / c[i] - 1, depth=c[i] / lowL[i] - 1 if isb else np.nan,
                                         quiet=q[i] if isb else np.nan,
                                         minpath=(np.min(c[i + 1:i + h + 1]) / c[i] - 1) if isb else np.nan))
            d = pd.DataFrame(rows)
            a = d[d.brk == 1]; o = d[d.brk == 0]
            if len(a) < 2:
                continue
            tt = stats.ttest_ind(a.r, o.r, equal_var=False)
            res.append(dict(L=L, h=h, n_brk=len(a), mean_brk=a.r.mean(), median_brk=a.r.median(),
                            n_oth=len(o), mean_oth=o.r.mean(), diff=a.r.mean() - o.r.mean(), welch_t=tt.statistic,
                            share_down=(a.r < 0).mean(), rho_depth=stats.spearmanr(a.depth, a.r).correlation if len(a) > 3 else np.nan,
                            rho_quiet=stats.spearmanr(a.quiet, a.r, nan_policy="omit").correlation if len(a) > 3 else np.nan,
                            mean_minpath=a.minpath.mean()))
            if h in (5, 20):
                a = a.copy(); a["ex"] = a.r - o.r.mean()
                g = a.groupby("coin").ex.agg(["count", "mean"]); g["L"] = L; g["h"] = h
                det.append(g.reset_index())
                gy = a.groupby("year").ex.agg(["count", "mean"]); gy["L"] = L; gy["h"] = h
                det.append(gy.reset_index().rename(columns={"year": "coin"}).assign(coin=lambda x: x.coin.astype(str)))
    out["grid"] = pd.DataFrame(res)
    out["by_coin_year_h5_h20"] = pd.concat(det).reset_index(drop=True)
    return out
