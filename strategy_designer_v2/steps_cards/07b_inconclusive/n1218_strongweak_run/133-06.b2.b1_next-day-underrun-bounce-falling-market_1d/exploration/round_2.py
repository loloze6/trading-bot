def explore(data):
    import pandas as pd, numpy as np
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = [b["close"].pct_change().dropna() for b in wins.values()]
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            oc = b[[f"other_close_{k}" for k in range(1, 12)]]
            others = oc.pct_change().mean(axis=1, skipna=True)
            r1 = c.pct_change()
            ts = pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({"coin": coin, "window": w, "year": ts.dt.year,
                "day": ts.dt.floor("D"), "others": others, "gap": r1 - others,
                "f1": c.shift(-1) / c - 1 - mu, "pos": b["postRebalance_current_allocation"],
                "fc": b["forecast"], "agit": b["regime_agitation"]}))
    d = pd.concat(rows, ignore_index=True)
    sit = d[(d["others"] < 0) & (d["gap"] < 0) & d["f1"].notna()].copy()
    def tday(df, col="f1"):
        s = df.groupby("day")[col].sum()
        n = len(s)
        t = s.mean() / (s.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"cases": len(df), "days": n, "mean": df[col].mean(),
                          "median": df[col].median(), "share_up": (df[col] > 0).mean(), "t": t})
    out = {}
    sit["mq"] = pd.qcut(sit["others"], 5, labels=False)
    q0 = sit[sit["mq"] == 0]
    out["q0 by year"] = q0.groupby("year").apply(tday)
    out["q0 by agitation"] = q0.groupby("agit").apply(tday)
    out["q0 by coin"] = q0.groupby("coin").apply(tday)
    # drop the 5 most extreme days by |sum f1|
    s = q0.groupby("day")["f1"].sum()
    drop = s.abs().sort_values().index[-5:]
    out["q0 without 5 most extreme days"] = tday(q0[~q0["day"].isin(drop)]).to_frame().T
    # graded slope: regress f1 on others and gap within situation, day-clustered rough
    from scipy import stats
    lr = stats.linregress(sit["others"], sit["f1"])
    lr2 = stats.linregress(sit["gap"], sit["f1"])
    out["slopes"] = pd.DataFrame({"slope": [lr.slope, lr2.slope], "t": [lr.slope / lr.stderr, lr2.slope / lr2.stderr]},
                                 index=["f1 on others' move", "f1 on gap"])
    # others' fall deciles finer
    sit["md"] = pd.qcut(sit["others"], 10, labels=False)
    out["by market fall decile"] = sit.groupby("md").apply(lambda g: pd.concat([tday(g), pd.Series({"others": g["others"].mean()})]))
    return out
