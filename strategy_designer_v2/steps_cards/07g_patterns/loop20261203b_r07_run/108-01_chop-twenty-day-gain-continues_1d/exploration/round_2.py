def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]), "pos": np.arange(len(b)),
                "fwd5": c.shift(-5) / c - 1, "fwd1": c.shift(-1) / c - 1, "fwd10": c.shift(-10) / c - 1,
                "ret20": c / c.shift(20) - 1,
                "dd30": c / hi.rolling(30).max() - 1,
                "pos30": (c - lo.rolling(30).min()) / (hi.rolling(30).max() - lo.rolling(30).min()),
                "clv": (c - lo) / (hi - lo),
                "ret1": r1,
                "vrel": b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean(),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "inreg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
            })
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A.ts.dt.floor("D")
    out = {}
    def tday(x, col):
        m = x[col].mean(); dev = (x[col] - m).groupby(x.day).sum()
        se = np.sqrt((dev**2).sum()) / len(x)
        return m / se if se > 0 else np.nan
    res = []
    for H, col in [(1, "fwd1"), (5, "fwd5"), (10, "fwd10")]:
        drift = A[(A.pos % H == 0) & A[col].notna()].groupby("coin")[col].mean()
        A["ex"] = A[col] - A.coin.map(drift)
        for off in range(H if H <= 5 else 1):
            S = A[((A.pos - off) % H == 0) & A.inreg & A.ex.notna()]
            for ft in ["ret20", "dd30", "pos30", "clv", "vrel", "ret1"]:
                x = S[[ft, "ex", "day"]].dropna()
                if len(x) < 30: continue
                q = pd.qcut(x[ft].rank(method="first"), 3, labels=["lo", "mid", "hi"])
                hiS = x[q == "hi"]; loS = x[q == "lo"]
                res.append({"H": H, "off": off, "feat": ft, "n": len(x),
                            "spear": stats.spearmanr(x[ft], x.ex)[0],
                            "ex_hi": hiS.ex.mean(), "t_hi": tday(hiS, "ex"),
                            "ex_lo": loS.ex.mean(), "t_lo": tday(loS, "ex"),
                            "welch_hi_lo": stats.ttest_ind(hiS.ex, loS.ex, equal_var=False)[0]})
    R = pd.DataFrame(res)
    out["H1_all_bars"] = R[R.H == 1].set_index("feat").drop(columns=["H", "off"]).round(4)
    out["H5_offsets_mean"] = R[R.H == 5].groupby("feat")[["n", "spear", "ex_hi", "t_hi", "ex_lo", "t_lo", "welch_hi_lo"]].mean().round(4)
    out["H5_offsets_min_welch"] = R[R.H == 5].groupby("feat")["welch_hi_lo"].agg(["min", "max"]).round(3)
    out["H10"] = R[R.H == 10].set_index("feat").drop(columns=["H", "off"]).round(4)
    # book days
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; D.append(d)
    D = pd.concat(D)
    out["book_ret_top_share"] = pd.Series({
        "n_days_nonzero": int((D.book_return.abs() > 1e-9).sum()),
        "sum_all": D.book_return.sum(),
        "sum_top5": D.book_return.nlargest(5).sum(),
        "sum_bottom5": D.book_return.nsmallest(5).sum(),
        "n_gt_20pct": int((D.book_return > 0.2).sum())}).round(4)
    return out
