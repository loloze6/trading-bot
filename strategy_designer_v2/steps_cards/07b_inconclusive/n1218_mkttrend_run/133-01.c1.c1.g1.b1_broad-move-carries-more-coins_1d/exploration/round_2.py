def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            oc = [col for col in b.columns if col.startswith("other_close_")]
            lr = np.log(b[oc].astype(float)).diff()
            own = np.log(pd.Series(c)).diff()
            allr = pd.concat([lr, own.rename("own")], axis=1)
            mkt3 = allr.mean(axis=1).rolling(3).sum()
            own3 = own.rolling(3).sum()
            n = len(b)
            for i in range(0, n, 3):
                rec = dict(coin=coin, w=w, fc=b["forecast"].iloc[i], tr=b["regime_trend"].iloc[i],
                           ag=b["regime_agitation"].iloc[i], day=str(b["timestamp"].iloc[i])[:10],
                           year=str(b["timestamp"].iloc[i])[:4], mkt3=mkt3.iloc[i], own3=own3.iloc[i])
                for h in (3, 5, 10):
                    rec[f"r{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    for h in (3, 5, 10):
        df[f"u{h}"] = df[f"r{h}"] - df.groupby("coin")[f"r{h}"].transform("mean")
    cs = df[(df.tr == "rising") & (df.fc != 0) & df.r3.notna()].copy()
    cs["gap"] = cs.mkt3 - cs.own3
    cs["lag"] = np.where(np.sign(cs.gap) == np.sign(cs.mkt3), "lagged", "led")
    for h in (3, 5, 10):
        cs[f"v{h}"] = cs.fc / 10 * cs[f"u{h}"]
        cs[f"t{h}"] = cs.fc / 10 * cs[f"r{h}"]

    def ct(g, col="v3"):
        g = g.dropna(subset=[col])
        if len(g) < 5: return pd.Series(dict(n=len(g), days=np.nan, mean=np.nan, t=np.nan))
        m = g[col].mean(); n = len(g)
        d = g.groupby("day")[col].agg(["sum", "count"])
        G = len(d)
        se = np.sqrt(G / (G - 1) * ((d["sum"] - d["count"] * m) ** 2).sum()) / n
        return pd.Series(dict(n=n, days=G, mean=m, t=m / se))
    out = {}
    lg = cs[cs.lag == "lagged"].copy()
    out["lagged by horizon (unusual)"] = pd.DataFrame({h: ct(lg, f"v{h}") for h in (3, 5, 10)}).T
    out["lagged by horizon (total)"] = pd.DataFrame({h: ct(lg, f"t{h}") for h in (3, 5, 10)}).T
    out["led by horizon"] = pd.DataFrame({h: ct(cs[cs.lag == "led"], f"v{h}") for h in (3, 5, 10)}).T
    lg["side"] = np.where(lg.fc > 0, "long", "short")
    out["lagged by side 3d"] = lg.groupby("side").apply(ct)
    out["lagged by side 5d"] = lg.groupby("side").apply(lambda g: ct(g, "v5"))
    out["lagged by agitation 3d"] = lg.groupby("ag").apply(ct)
    out["lagged by year 3d"] = lg.groupby("year").apply(ct)
    out["lagged by year 5d"] = lg.groupby("year").apply(lambda g: ct(g, "v5"))
    lg["fq"] = pd.qcut(lg.fc.abs(), 3, labels=False, duplicates="drop")
    out["lagged by |fc| tercile 3d"] = lg.groupby("fq").apply(ct)
    lg["gq"] = pd.qcut(lg.gap.abs() / lg.mkt3.abs(), 3, labels=False, duplicates="drop")
    out["lagged by relative gap tercile 3d"] = lg.groupby("gq").apply(ct)
    out["lagged by relative gap tercile 5d"] = lg.groupby("gq").apply(lambda g: ct(g, "v5"))
    # unweighted direction: does the coin move market's way
    lg["s3"] = np.sign(lg.fc) * lg.u3
    out["lagged unweighted 3d"] = ct(lg, "s3").to_frame().T
    out["lagged share of coin-cases"] = len(lg) / len(cs)
    return out
