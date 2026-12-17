def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            mr = b["market_return"].astype(float)
            gap = lr - mr
            z = (gap - gap.rolling(60, min_periods=20).mean()) / gap.rolling(60, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": b["timestamp"], "ret1": c.shift(-1) / c - 1,
                "ret3": c.shift(-3) / c - 1, "ret5": c.shift(-5) / c - 1,
                "own": c / c.shift(1) - 1, "mr": mr, "gap": gap, "z": z,
                "own20": c / c.shift(20) - 1,
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"], "pos": np.arange(len(b))})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    cm = d.groupby("coin")["ret1"].mean()
    d["ex1"] = d["ret1"] - d["coin"].map(cm)
    out["market_return check: corr with mean coin log ret"] = float(d.groupby("day").apply(lambda g: np.corrcoef(np.log(1+g["own"].fillna(0)), g["mr"])[0,1] if len(g)>2 else np.nan).mean())

    def summ(g, col="ex1"):
        g = g.dropna(subset=[col])
        if len(g) < 5: return pd.Series({"n": len(g)})
        dd = g.groupby("day")[col].sum()
        dn = g.groupby("day")[col].count()
        m = dd.sum() / dn.sum()
        dev = g.groupby("day")[col].apply(lambda x: (x - m).sum())
        se = np.sqrt((dev**2).sum()) / dn.sum()
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_%": 100*m, "t": m/se, "raw_mean_%": 100*g[col.replace("ex","ret")].mean() if col.startswith("ex") else np.nan})

    lag = d[d["gap"] < 0].copy()
    lag["zbin"] = pd.qcut(-lag["z"], 5, labels=["q1 small", "q2", "q3", "q4", "q5 large"])
    out["lag days by size of lag (z)"] = lag.groupby("zbin").apply(summ)
    d["state"] = np.where(d["gap"] < 0, "lag", "lead")
    d["mkt"] = np.where(d["mr"] > 0, "mkt up", "mkt down")
    d["ownsign"] = np.where(d["own"] > 0, "coin up", "coin down")
    out["by gap side x market sign"] = d.groupby(["state", "mkt"]).apply(summ)
    out["lag days by coin sign x market sign"] = lag.assign(mkt=np.where(lag["mr"]>0,"mkt up","mkt down"), ownsign=np.where(lag["own"]>0,"coin up","coin down")).groupby(["mkt","ownsign"]).apply(summ)
    out["by gap side x trend"] = d.groupby(["state", "trend"]).apply(summ)
    out["by gap side x agitation"] = d.groupby(["state", "agit"]).apply(summ)
    big = d[d["z"] < -1]
    out["strong lag z<-1 by trend"] = big.groupby("trend").apply(summ)
    # horizons, non-overlapping grid
    for h in [3, 5]:
        g = d[(d["pos"] % h == 0)].copy()
        g["ex"] = g[f"ret{h}"] - g["coin"].map(d[d["pos"] % h == 0].groupby("coin")[f"ret{h}"].mean())
        g["ret"] = g[f"ret{h}"]
        g = g.rename(columns={"ex": f"ex{h}x"})
        g["zb"] = pd.cut(g["z"], [-99, -1, 0, 1, 99])
        out[f"h{h} grid: excess by z bin"] = g.groupby("zb").apply(lambda x: summ(x.rename(columns={f"ex{h}x": "exh", "ret": "reth"}), "exh"))
    # book decomposition
    out["mean alloc on lag days / all"] = pd.Series({"lag": d.loc[d.gap<0, "alloc"].mean(), "all": d["alloc"].mean(), "share in pos": (d["alloc"].abs() > 1e-6).mean()})
    out["alloc vs z bin"] = lag.groupby("zbin")["alloc"].mean()
    # gain before costs per bar by trend and agit
    d["gain"] = d["alloc"] * d["ret1"]
    d["timing"] = d["alloc"] * d["ex1"]
    out["gain before cost by trend (bps)"] = d.groupby("trend")[["gain", "timing"]].mean() * 1e4
    out["gain by year (bps)"] = d.groupby("year")[["gain", "timing", "ret1"]].mean() * 1e4
    # book daily drawdown
    days = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            days.append(t.assign(coin=coin, win=w))
    D = pd.concat(days)
    bk = D.groupby(["win", "day"]).agg(b=("book_return", "mean"), h=("coin_return", "mean")).dropna().reset_index()
    bk["wn"] = bk["win"].str[1:].astype(int)
    bk = bk.sort_values(["wn", "day"]).reset_index(drop=True)
    v = (1 + bk["b"]).cumprod(); dd = v / v.cummax() - 1
    bk["dd"] = dd
    i = dd.idxmin(); j = v[:i+1].idxmax()
    seg = bk.iloc[j:i+1]
    out["deepest fall"] = pd.Series({"depth_%": 100*dd.min(), "days": i-j, "coins' mean daily ret in fall %": 100*seg["h"].mean(), "book mean %": 100*seg["b"].mean(), "window": seg["win"].iloc[0]})
    out["book vs hold by window"] = bk.groupby("wn")[["b", "h"]].agg(["mean", "std"]) * 100
    return out
