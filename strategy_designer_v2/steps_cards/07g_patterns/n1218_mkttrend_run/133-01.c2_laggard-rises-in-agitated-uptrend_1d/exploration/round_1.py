def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            others = [k for k in b.columns if k.startswith("other_close_")]
            oc = b[others].astype(float)
            r3c = c / c.shift(3) - 1
            r3o = oc / oc.shift(3) - 1
            allr3 = pd.concat([r3c.rename("self"), r3o], axis=1)
            mkt3 = allr3.mean(axis=1)
            nvalid = allr3.notna().sum(axis=1)
            breadth = (np.sign(allr3).sum(axis=1)) / nvalid
            r1c = c.pct_change()
            vol20 = r1c.rolling(20).std()
            fwd = c.shift(-H) / c - 1
            fwd3 = c.shift(-3) / c - 1
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "r3c": r3c, "mkt3": mkt3, "lag": r3c - mkt3, "breadth": breadth,
                "nvalid": nvalid, "fwd": fwd, "fwd3": fwd3, "r1": r1c, "vol20": vol20,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # coin drift (mean of non-overlapping 10d over all windows)
    grid = d[d["pos"] % H == 0].dropna(subset=["fwd"]).copy()
    drift = grid.groupby("coin")["fwd"].mean()
    usual = grid.groupby("coin")["fwd"].std()
    grid["unus"] = grid["fwd"] - grid["coin"].map(drift)
    grid["strength"] = grid["unus"] / grid["coin"].map(usual)
    grid["reg"] = grid["trend"].astype(str) + "_" + grid["agit"].astype(str)
    mkt_sd = grid.groupby("coin")["mkt3"].transform(lambda s: s.abs().mean())
    out = {}
    def summ(g):
        n = len(g); m = g["unus"].mean(); s = g["unus"].std()
        return pd.Series({"n": n, "mean_unus": m, "t": m / (s / np.sqrt(n)) if n > 2 else np.nan,
                          "strength": g["strength"].mean()})
    out["by_regime_all"] = grid.groupby("reg").apply(summ)
    lagger = grid[(grid["mkt3"] > 0) & (grid["breadth"] > 0) & (grid["lag"] < 0)]
    out["laggard_up_by_regime"] = lagger.groupby("reg").apply(summ)
    leader = grid[(grid["mkt3"] > 0) & (grid["breadth"] > 0) & (grid["lag"] > 0)]
    out["leader_up_by_regime"] = leader.groupby("reg").apply(summ)
    lagdn = grid[(grid["mkt3"] < 0) & (grid["breadth"] < 0) & (grid["lag"] > 0)]
    out["laggard_down_by_regime(unus long)"] = lagdn.groupby("reg").apply(summ)
    # correlation of fwd unus with lag, mkt3, r3c, per regime
    cr = []
    for reg, g in grid.groupby("reg"):
        g = g.dropna(subset=["lag", "mkt3", "r3c"])
        if len(g) < 30: continue
        row = {"reg": reg, "n": len(g)}
        for v in ["lag", "mkt3", "r3c"]:
            r, p = stats.spearmanr(g[v], g["unus"]); row["rho_" + v] = r; row["t_" + v] = r * np.sqrt((len(g)-2)/(1-r*r))
        cr.append(row)
    out["spearman_by_regime"] = pd.DataFrame(cr).set_index("reg")
    # quintiles of mkt3 (all) and lag (all)
    g2 = grid.dropna(subset=["mkt3", "lag"]).copy()
    g2["q_mkt"] = pd.qcut(g2["mkt3"], 5, labels=False)
    g2["q_lag"] = pd.qcut(g2["lag"], 5, labels=False)
    g2["q_vol"] = pd.qcut(g2["vol20"], 5, labels=False)
    out["by_mkt3_quintile"] = g2.groupby("q_mkt").apply(summ)
    out["by_lag_quintile"] = g2.groupby("q_lag").apply(summ)
    out["by_vol_quintile"] = g2.groupby("q_vol").apply(summ)
    out["by_r3c_quintile"] = g2.assign(q=pd.qcut(g2["r3c"], 5, labels=False)).groupby("q").apply(summ)
    # weekday daily returns (all bars)
    dd = d.dropna(subset=["r1"])
    out["weekday_r1"] = dd.groupby("wd")["r1"].agg(["count", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))])
    # book daily
    bk = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["win"] = w; bk.append(x)
    bk = pd.concat(bk)
    bk["day"] = pd.to_datetime(bk["day"])
    daily = bk.groupby("day")[["book_return", "coin_return"]].mean().dropna()
    out["book_by_year"] = daily.groupby(daily.index.year).agg(["mean", "count"])
    out["coins_counts"] = grid.groupby("coin").size()
    return out
