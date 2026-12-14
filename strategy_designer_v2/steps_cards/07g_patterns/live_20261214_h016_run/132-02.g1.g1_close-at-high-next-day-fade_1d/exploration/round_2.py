def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        allret = []
        for w, b in ws.items():
            allret.append(pd.Series(b["close"].values).pct_change().dropna())
        mu1 = pd.concat(allret).mean()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=10).std()
            vr = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "z1": r1 / sd, "vr": vr, "lvr": np.log(vr),
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "alloc": b["postRebalance_current_allocation"],
                "nx": c.shift(-1) / c - 1,
            })
            for h in (1, 2, 3, 5):
                df[f"f{h}"] = (c.shift(-h) / c - 1 - mu1 * h) / (sd * np.sqrt(h))
                df[f"r{h}"] = c.shift(-h) / c - 1 - mu1 * h
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    A = D[D.ca].copy()
    out = {}
    U = A[A.z1 > 0].copy()
    U["s"] = U.z1 * U.lvr
    res = {}
    for h in (1, 2, 3, 5):
        for col in ["lvr", "s", "z1"]:
            X = U.dropna(subset=[col, f"f{h}"])
            X = X[X.pos % h == 0]
            rr = stats.spearmanr(X[col], X[f"f{h}"])
            sl = stats.linregress(X[col], X[f"f{h}"])
            res[(h, col)] = {"n": len(X), "rho": rr.correlation, "p_rho": rr.pvalue,
                             "slope": sl.slope, "t_slope": sl.slope / sl.stderr}
    out["up_days_graded"] = pd.DataFrame(res).T.round(4)
    # up days: volume terciles, raw forward return, h=1..5
    g = {}
    for h in (1, 2, 3, 5):
        X = U.dropna(subset=["lvr", f"r{h}"]); X = X[X.pos % h == 0]
        X = X.assign(q=pd.qcut(X.lvr.rank(method="first"), 3, labels=False))
        m = X.groupby("q")[f"r{h}"].agg(["mean", "count"])
        for q in m.index:
            g[(h, q)] = m.loc[q].to_dict()
        top = X[X.q == 2][f"r{h}"]; bot = X[X.q == 0][f"r{h}"]
        g[(h, "t_top_bot")] = {"mean": stats.ttest_ind(top, bot, equal_var=False).statistic, "count": np.nan}
    out["up_days_vol_terciles_raw"] = pd.DataFrame(g).T.round(4)
    # strong up days (top half of z1>0) by volume half, by coin group and window
    S = U[U.z1 > U.z1.median()].dropna(subset=["lvr", "r1", "r3"])
    S = S.assign(hv=S.lvr > S.lvr.median())
    out["strong_up_hv_by_coin_r3"] = S.groupby(["coin", "hv"])["r3"].agg(["mean", "count"]).round(4)
    out["strong_up_hv_by_window_r3"] = S.groupby(["win", "hv"])["r3"].agg(["mean", "count"]).round(4)
    # down days next day rebound by volume
    Dn = A[A.z1 < 0].dropna(subset=["lvr", "r1"])
    Dn = Dn.assign(q=pd.qcut(Dn.lvr.rank(method="first"), 3, labels=False))
    out["down_days_vol_r1"] = Dn.groupby("q")["r1"].agg(["mean", "count"]).round(4)
    # book: largest loss/gain days
    bk = A.dropna(subset=["nx", "alloc"]).copy()
    bk["pnl"] = bk.alloc * bk.nx
    bk = bk.assign(pq=pd.qcut(bk.pnl.rank(method="first"), 10, labels=False))
    out["book_pnl_deciles_state"] = bk.groupby("pq")[["pnl", "z1", "clv", "vr"]].mean().round(4)
    return out
