def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].pct_change().dropna())
        mu = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            oc = b[[f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]]
            oret = oc.pct_change()
            others = oret.mean(axis=1, skipna=True)
            nother = oret.notna().sum(axis=1)
            r1 = c.pct_change()
            df = pd.DataFrame({
                "coin": coin, "window": w,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "pos": b["postRebalance_current_allocation"],
                "fc": b["forecast"],
                "others": others, "nother": nother,
                "gap": r1 - others,
                "f1": c.shift(-1) / c - 1 - mu,
                "f2": c.shift(-2) / c - 1 - 2 * mu,
                "f3": c.shift(-3) / c - 1 - 3 * mu,
                "f5": c.shift(-5) / c - 1 - 5 * mu,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "mu": mu,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    sit = d[(d["others"] < 0) & (d["gap"] < 0) & d["f1"].notna()].copy()
    act = d[(d["fc"] > 0) & d["f1"].notna()].copy()
    act["pe"] = act["pos"] * act["f1"]

    def tday(df, col):
        s = df.groupby("day")[col].sum()
        if len(s) < 3:
            return pd.Series({"n_cases": len(df), "days": len(s), "mean_case": np.nan, "t": np.nan})
        return pd.Series({"n_cases": len(df), "days": len(s),
                          "mean_case": df[col].mean(),
                          "t": s.mean() / (s.std(ddof=1) / np.sqrt(len(s)))})

    out = {}
    out["situation all: unweighted f1"] = tday(sit, "f1").to_frame().T
    out["active position-weighted"] = tday(act, "pe").to_frame().T
    hz = {}
    for h in ["f1", "f2", "f3", "f5"]:
        x = sit[sit[h].notna()]
        hz[h] = tday(x, h)
    out["situation by horizon (overlapping, unweighted)"] = pd.DataFrame(hz).T
    sit["mq"] = pd.qcut(sit["others"], 5, labels=False)
    out["by market fall quintile (0=largest fall)"] = sit.groupby("mq").apply(
        lambda g: pd.concat([tday(g, "f1"), pd.Series({"others_mean": g["others"].mean()})]))
    sit["gq"] = pd.qcut(sit["gap"], 5, labels=False)
    out["by gap quintile (0=furthest behind)"] = sit.groupby("gq").apply(
        lambda g: pd.concat([tday(g, "f1"), pd.Series({"gap_mean": g["gap"].mean()})]))
    out["by trend"] = sit.groupby("trend").apply(lambda g: tday(g, "f1"))
    out["by agitation"] = sit.groupby("agit").apply(lambda g: tday(g, "f1"))
    out["by trend x agit"] = sit.groupby(["trend", "agit"]).apply(lambda g: tday(g, "f1"))
    out["by coin"] = sit.groupby("coin").apply(lambda g: tday(g, "f1"))
    out["by window"] = sit.groupby("window").apply(lambda g: tday(g, "f1"))
    # both quintiles: strongest corner
    sit["strong"] = (sit["mq"] <= 1) & (sit["gq"] <= 1)
    out["strong corner (mkt q0-1 & gap q0-1)"] = sit.groupby("strong").apply(lambda g: tday(g, "f1"))
    # control: coin below market on up days, and above market on down days
    ctrl1 = d[(d["others"] < 0) & (d["gap"] >= 0) & d["f1"].notna()]
    ctrl2 = d[(d["others"] >= 0) & (d["gap"] < 0) & d["f1"].notna()]
    out["control: down day, coin ahead"] = tday(ctrl1, "f1").to_frame().T
    out["control: up day, coin behind"] = tday(ctrl2, "f1").to_frame().T
    out["all days"] = tday(d[d["f1"].notna()], "f1").to_frame().T
    return out
