def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    bookrows = []
    for coin, wins in data["bars"].items():
        # coin mean 3-bar return over all windows (grid)
        grids = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 3, 3)
            grids.append(c[idx + 3] / c[idx] - 1)
        g = np.concatenate(grids) if grids else np.array([])
        drift3 = np.nanmean(g) if len(g) else np.nan
        usual3 = np.nanstd(g, ddof=1) if len(g) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c).diff()
            oth = [k for k in b.columns if k.startswith("other_close_")]
            olr = np.log(b[oth].astype(float)).diff()
            allr = pd.concat([lr.rename("self"), olr], axis=1)
            mkt1 = allr.mean(axis=1, skipna=True)
            breadth = (np.sign(olr).mean(axis=1, skipna=True))
            mkt3 = mkt1.rolling(3).sum()
            own3 = lr.rolling(3).sum()
            oth3 = olr.rolling(3).sum().mean(axis=1, skipna=True)
            gap = oth3 - own3  # positive: market rose more than coin -> coin lags
            br3 = np.sign(olr.rolling(3).sum()).mean(axis=1, skipna=True)
            mkt_s = mkt3 / mkt3.abs().shift(1).rolling(60, min_periods=20).mean()
            gap_s = gap / gap.abs().shift(1).rolling(60, min_periods=20).mean()
            own_s = own3 / own3.abs().shift(1).rolling(60, min_periods=20).mean()
            fwd = c.shift(-3) / c - 1
            fwd_oth = (b[oth].astype(float).shift(-3) / b[oth].astype(float) - 1).mean(axis=1, skipna=True)
            n = len(b)
            idx = np.arange(0, n - 3, 3)
            d = pd.DataFrame({
                "coin": coin, "w": w,
                "ts": pd.to_datetime(b["timestamp"].iloc[idx]).dt.floor("D").values,
                "trend": b["regime_trend"].iloc[idx].values,
                "agit": b["regime_agitation"].iloc[idx].values,
                "mkt_s": mkt_s.iloc[idx].values, "gap_s": gap_s.iloc[idx].values,
                "own_s": own_s.iloc[idx].values, "br3": br3.iloc[idx].values,
                "fwd": fwd.iloc[idx].values, "fwd_oth": fwd_oth.iloc[idx].values,
                "ex": fwd.iloc[idx].values - drift3,
                "usual": usual3,
                "wd": pd.to_datetime(b["timestamp"].iloc[idx]).dt.weekday.values,
            })
            rows.append(d)
        for w, dd in data["days"][coin].items():
            bb = data["bars"][coin][w].copy()
            bb["day"] = pd.to_datetime(bb["timestamp"]).dt.floor("D")
            last = bb.groupby("day").last()[["regime_trend", "regime_agitation", "postRebalance_current_allocation"]]
            x = dd.copy(); x["day"] = pd.to_datetime(x["day"]).dt.floor("D")
            x = x.merge(last, left_on="day", right_index=True, how="left")
            x["trend_prev"] = x["regime_trend"].shift(1)
            x["agit_prev"] = x["regime_agitation"].shift(1)
            x["coin"] = coin
            bookrows.append(x)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["fwd", "mkt_s", "gap_s"])
    D["mkt_s"] = D["mkt_s"].clip(-2, 2); D["gap_s"] = D["gap_s"].clip(-2, 2); D["own_s"] = D["own_s"].clip(-2, 2)
    D["reg"] = D["trend"] + " " + D["agit"]

    def dayt(sub, col):
        v = (sub[col] * sub["ex"]).groupby(sub["ts"]).sum()
        if len(v) < 5: return (np.nan, len(v))
        return (v.mean() / (v.std(ddof=1) / np.sqrt(len(v))), len(v))

    out = {}
    res = []
    for key, sub in [("all", D)] + list(D.groupby("trend")) + list(D.groupby("reg")):
        t1, n1 = dayt(sub, "mkt_s"); t2, _ = dayt(sub, "gap_s"); t3, _ = dayt(sub, "own_s")
        # gap closing by coin vs market: fwd coin - fwd others signed by gap
        rel = (sub["gap_s"] * (sub["fwd"] - sub["fwd_oth"])).groupby(sub["ts"]).sum()
        t4 = rel.mean() / (rel.std(ddof=1) / np.sqrt(len(rel))) if len(rel) > 5 else np.nan
        res.append({"group": key, "cases": len(sub), "days": n1, "t_mkt": t1, "t_gap": t2, "t_own": t3, "t_gap_rel": t4})
    out["t by regime (signal x excess fwd3)"] = pd.DataFrame(res).round(2)
    D["q_mkt"] = pd.qcut(D["mkt_s"], 5, labels=False, duplicates="drop")
    D["q_gap"] = pd.qcut(D["gap_s"], 5, labels=False, duplicates="drop")
    D["q_own"] = pd.qcut(D["own_s"], 5, labels=False, duplicates="drop")
    for q in ["q_mkt", "q_gap", "q_own"]:
        out[q + " x trend mean ex% (n)"] = D.groupby(["trend", q])["ex"].agg(lambda s: round(100 * s.mean(), 2)).unstack()
    # breadth-graded gap: gap * |breadth|
    D["gb"] = D["gap_s"] * D["br3"].abs()
    res = []
    for key, sub in [("all", D)] + list(D.groupby("reg")):
        t, n = dayt(sub, "gb"); res.append({"group": key, "t": t, "days": n})
    out["gap x breadth t"] = pd.DataFrame(res).round(2)
    # book days
    B = pd.concat(bookrows, ignore_index=True)
    Bi = B[B["trend_prev"] == "rising"].dropna(subset=["book_return"])
    out["book in rising by agitation (bps mean, n)"] = Bi.groupby("agit_prev")["book_return"].agg(
        lambda s: f"{1e4*s.mean():.1f} t{s.mean()/(s.std()/np.sqrt(len(s))):.2f} n{len(s)}")
    Bi = Bi.copy(); Bi["wd"] = pd.to_datetime(Bi["day"]).dt.weekday
    out["book in rising by weekday"] = Bi.groupby("wd")["book_return"].agg(
        lambda s: f"{1e4*s.mean():.1f} t{s.mean()/(s.std()/np.sqrt(len(s))):.2f}")
    B["wd"] = pd.to_datetime(B["day"]).dt.weekday
    out["coin return by weekday all"] = B.dropna(subset=["coin_return"]).groupby("wd")["coin_return"].agg(
        lambda s: f"{1e4*s.mean():.1f} t{s.mean()/(s.std()/np.sqrt(len(s))):.2f}")
    return out
