def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    # --- book on regime days: decomposition ---
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            d = b.groupby("day").last().reset_index()
            d["bk_next"] = d["postRebalance_total_value"].shift(-1) / d["postRebalance_total_value"] - 1
            d["cn_next"] = d["close"].shift(-1) / d["close"] - 1
            d["pos"] = d["postRebalance_current_allocation"]
            d["rc"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            d["coin"] = c; d["win"] = w; d["year"] = d["day"].dt.year
            rows.append(d[["day","coin","win","year","bk_next","cn_next","pos","rc","forecast","close"]])
    D = pd.concat(rows)
    mean_daily = D.groupby("coin")["cn_next"].mean()
    D["drift"] = D["pos"] * D["coin"].map(mean_daily)
    R = D[D["rc"]].dropna(subset=["bk_next"])
    daily = R.groupby("day").agg(bk=("bk_next","mean"), drift=("drift","mean"), hold=("cn_next","mean"))
    out["book decomposition (bps/day)"] = pd.Series({
        "book mean": daily.bk.mean()*1e4, "drift part": daily.drift.mean()*1e4,
        "timing part": (daily.bk-daily.drift).mean()*1e4, "hold mean": daily.hold.mean()*1e4,
        "n days": len(daily), "t book": daily.bk.mean()/daily.bk.std()*np.sqrt(len(daily)),
        "t timing": (daily.bk-daily.drift).mean()/(daily.bk-daily.drift).std()*np.sqrt(len(daily))})
    # by coin: sum of contributions (bk_next per coin-day / n coins that day)
    R = R.copy()
    R["n"] = R.groupby("day")["coin"].transform("count")
    R["contrib"] = R["bk_next"] / R["n"]
    g = R.groupby("coin").agg(days=("bk_next","size"), contrib_sum=("contrib","sum"), mean_bk=("bk_next","mean"), mean_coin=("cn_next","mean"), mean_pos=("pos","mean"))
    g["share_of_total"] = g.contrib_sum / R.contrib.sum()
    out["by coin"] = g
    gy = R.groupby("year").agg(days=("bk_next","size"), contrib_sum=("contrib","sum"), mean_coin=("cn_next","mean"), mean_pos=("pos","mean"))
    out["by year"] = gy
    # top day concentration
    s = daily.bk.sort_values(ascending=False)
    out["concentration"] = pd.Series({"sum all": s.sum(), "sum top 10 days": s.head(10).sum(), "sum top 20": s.head(20).sum(), "sum excl top20": s.iloc[20:].sum()})
    # in position vs not: coin returns on rc days
    R["inpos"] = R["pos"] > 0.01
    out["coin next-day ret by in-position (bps)"] = R.groupby("inpos")["cn_next"].agg(["mean","count"]) * pd.Series({"mean":1e4,"count":1})
    # --- forward returns on grids, various horizons, various signals ---
    res = []
    for h in [1, 3, 5, 10, 20]:
        recs = []
        for c in bars:
            for w, b in bars[c].items():
                cl = b["close"].values
                r1 = pd.Series(cl).pct_change()
                ret20 = pd.Series(cl).pct_change(20)
                vol20 = r1.rolling(20).std() * np.sqrt(20)
                up20 = (r1 > 0).astype(float).rolling(20).mean()
                rc = ((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
                for i in range(0, len(cl)-h, h):
                    recs.append((c, pd.to_datetime(b["timestamp"].iloc[i]).floor("D"), cl[i+h]/cl[i]-1, rc[i], b["forecast"].iloc[i], ret20.iloc[i], ret20.iloc[i]/vol20.iloc[i] if vol20.iloc[i]>0 else np.nan, up20.iloc[i]))
        G = pd.DataFrame(recs, columns=["coin","day","fr","rc","fc","r20","ratio","up20"])
        G["ab"] = G["fr"] - G.groupby("coin")["fr"].transform("mean")
        Gr = G[G.rc].dropna()
        for sig in ["fc","ratio","r20","up20"]:
            x = Gr[sig]; y = Gr["ab"]
            sl, ic, rr, p, se = stats.linregress(x, y)
            q = pd.qcut(x.rank(method="first"), 3, labels=False)
            m = y.groupby(q).mean()
            res.append({"h": h, "signal": sig, "n": len(Gr), "slope_t": sl/se, "corr": rr,
                        "ab_low%": m.iloc[0]*100, "ab_mid%": m.iloc[1]*100, "ab_high%": m.iloc[2]*100,
                        "raw_rc_mean%": Gr["fr"].mean()*100, "raw_all_mean%": G["fr"].mean()*100})
        # partial: up20 controlling r20
        import numpy.linalg as la
        X = np.column_stack([np.ones(len(Gr)), Gr["r20"], Gr["up20"]])
        beta, *_ = la.lstsq(X, Gr["ab"].values, rcond=None)
        resid = Gr["ab"].values - X @ beta
        cov = np.var(resid, ddof=3) * la.inv(X.T @ X)
        res.append({"h": h, "signal": "up20|r20", "n": len(Gr), "slope_t": beta[2]/np.sqrt(cov[2,2])})
    out["signals in rising calm, abnormal fwd"] = pd.DataFrame(res)
    return out
