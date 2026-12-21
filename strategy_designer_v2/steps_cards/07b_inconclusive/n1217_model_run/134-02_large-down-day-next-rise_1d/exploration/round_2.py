def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=20).std()
            df = pd.DataFrame({"coin": coin, "w": w,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "z": r / sd, "n1": c.shift(-1) / c - 1,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "pos": b["postRebalance_current_allocation"].astype(float),
                               "fc": b["forecast"].astype(float)})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["x1"] = d["n1"] - d.groupby("coin")["n1"].transform("mean")
    d = d.dropna(subset=["z", "x1"])
    def ct(g, col):
        x = g[col].dropna(); m = x.mean()
        dev = (x - m).groupby(g.loc[x.index, "day"]).sum()
        D = len(dev)
        se = np.sqrt((dev ** 2).sum() * D / max(D - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "days": D, "mean%": 100 * m, "t_day": m / se if se > 0 else np.nan})
    d["pg"] = d["pos"] * d["x1"]
    act = d[d["fc"] > 0]
    out = {}
    out["main: all forecast>0"] = ct(act, "pg")
    out["main by agit"] = act.groupby("agit").apply(lambda g: ct(g, "pg"))
    out["main by trend"] = act.groupby("trend").apply(lambda g: ct(g, "pg"))
    act = act.assign(db=pd.cut(-act["z"], [0, 1, 1.5, 2.5, 99]))
    out["main by depth"] = act.groupby("db").apply(lambda g: ct(g, "pg"))
    dn = d[d["z"] < -1]
    out["raw excess z<-1 by agit (day t)"] = dn.groupby("agit").apply(lambda g: ct(g, "x1"))
    out["raw excess z<-1 all (day t)"] = ct(dn, "x1")
    wn = d["w"].str[1:].astype(int)
    out["main: first vs second half windows"] = act.groupby(np.where(wn.loc[act.index] <= 9, "w1-9", "w10-18")).apply(lambda g: ct(g, "pg"))
    out["pos share on depth<1 days"] = float((act["db"] == pd.Interval(0, 1)).mean())
    return out
