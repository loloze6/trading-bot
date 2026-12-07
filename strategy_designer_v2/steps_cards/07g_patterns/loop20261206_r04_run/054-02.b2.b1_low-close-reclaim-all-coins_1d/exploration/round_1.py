def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float); op = b["open"].astype(float)
            n = len(b)
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            r1 = c / c.shift(1) - 1
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            low30 = lo.shift(1).rolling(30, min_periods=30).min()
            pierce = (lo < low30) & (c >= low30)
            broke = c < low30
            rng = (hi - lo)
            cl = (c - lo) / rng.replace(0, np.nan)
            vol20 = r1.rolling(20).std()
            rngrel = rng / c / vol20
            dist30 = c / low30 - 1
            hi30 = hi.rolling(30).max()
            dd30 = c / hi30 - 1
            wd = pd.to_datetime(b["timestamp"]).dt.weekday
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            pos = np.arange(n)
            grid = (pos % H == 0)
            df = pd.DataFrame(dict(coin=coin, win=w, fwd=fwd, fwd1=fwd1, r1=r1, r5=r5, r20=r20, pierce=pierce, broke=broke,
                                   cl=cl, rngrel=rngrel, dist30=dist30, dd30=dd30, vol20=vol20, wd=wd, fa=fa, grid=grid,
                                   alloc=b["postRebalance_current_allocation"]))
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows, grid
    G = A[A.grid & A.fwd.notna()]
    drift = G.groupby("coin")["fwd"].mean()
    usual = G.groupby("coin")["fwd"].std()
    A["unus"] = A.fwd - A.coin.map(drift)
    A["str"] = A.unus / A.coin.map(usual)
    F = A[A.fa & A.grid & A.fwd.notna()].copy()
    out = {}
    out["n_fa_grid_cases"] = len(F)
    out["fa_unusual_mean_t"] = f"{F.unus.mean():.4f} t={stats.ttest_1samp(F.unus,0).statistic:.2f}"
    def grp(col, q=5):
        x = F.dropna(subset=[col]).copy()
        x["g"] = pd.qcut(x[col].rank(method="first"), q, labels=False)
        return x.groupby("g").agg(lo=(col, "min"), hi=(col, "max"), n=("unus", "size"), unus=("unus", "mean"),
                                  t=("unus", lambda s: s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan),
                                  strength=("str", "mean"))
    for col in ["r1", "r5", "r20", "cl", "rngrel", "dist30", "dd30", "vol20"]:
        out["q_" + col] = grp(col)
    out["by_weekday"] = F.groupby("wd").agg(n=("unus", "size"), unus=("unus", "mean"))
    out["pierce_vs_broke_vs_other"] = F.assign(k=np.where(F.pierce, "pierce", np.where(F.broke, "closed_below", "other"))).groupby("k").agg(n=("unus", "size"), unus=("unus", "mean"), sd=("unus", "std"))
    out["by_coin"] = F.groupby("coin").agg(n=("unus", "size"), unus=("unus", "mean"))
    out["by_window"] = F.groupby("win").agg(n=("unus", "size"), unus=("unus", "mean"))
    # 1-day horizon on all fa bars (H=1 grid is every bar)
    A1 = A[A.fa & A.fwd1.notna()].copy()
    d1 = A[A.fwd1.notna()].groupby("coin")["fwd1"].mean()
    A1["u1"] = A1.fwd1 - A1.coin.map(d1)
    A1["g"] = pd.qcut(A1.r1.rank(method="first"), 5, labels=False)
    out["fa_1d_after_r1_quintile"] = A1.groupby("g").agg(lo=("r1", "min"), hi=("r1", "max"), n=("u1", "size"), u1=("u1", "mean"),
                                                         t=("u1", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
    A1["gc"] = pd.qcut(A1.cl.rank(method="first"), 5, labels=False)
    out["fa_1d_after_closeloc_quintile"] = A1.groupby("gc").agg(n=("u1", "size"), u1=("u1", "mean"),
                                                         t=("u1", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
    return out
