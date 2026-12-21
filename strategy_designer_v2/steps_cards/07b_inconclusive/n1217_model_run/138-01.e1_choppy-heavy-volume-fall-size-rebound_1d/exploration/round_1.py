def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    allrows = []
    drift = {}
    for coin, wins in bars.items():
        for H in (1, 2, 3, 5):
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    vals.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(vals) if vals else np.nan
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            ret = pd.Series(c).pct_change()
            std20 = ret.rolling(20).std()
            vol = b["volume"]
            vr = vol / vol.shift(1).rolling(20).mean()
            f = b["forecast"].fillna(0).values
            ppv = b["debug_info.components.scaled_fall.post_pipeline_value"].values
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").astype(str).values
            seen = set()
            for i in range(1, n):
                fut = {H: (c[i + H] / c[i] - 1 - drift[(coin, H)]) if i + H < n else np.nan for H in (1, 2, 3, 5)}
                if f[i] - f[i - 1] >= 2 and (i // 2) not in seen:
                    seen.add(i // 2)
                    rows.append(dict(coin=coin, w=w, day=day[i], x=ppv[i], ex2=fut[2], ex1=fut[1], ex3=fut[3], ex5=fut[5],
                                     agit=b["regime_agitation"].iloc[i], vr=vr.iloc[i], z=-ret.iloc[i] / std20.iloc[i]))
                if b["regime_trend"].iloc[i] == "choppy" and ret.iloc[i] < 0 and i % 2 == 0:
                    allrows.append(dict(coin=coin, w=w, day=day[i], z=-ret.iloc[i] / std20.iloc[i], vr=vr.iloc[i],
                                        ex2=fut[2], ex1=fut[1], ex3=fut[3], ex5=fut[5], agit=b["regime_agitation"].iloc[i]))
    cs = pd.DataFrame(rows)
    al = pd.DataFrame(allrows)

    def creg(df, y, xcols):
        d = df.dropna(subset=[y] + xcols)
        if len(d) < 10:
            return pd.Series({"n": len(d)})
        X = np.column_stack([np.ones(len(d))] + [d[c].values for c in xcols])
        Y = d[y].values
        beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
        e = Y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        meat = np.zeros((X.shape[1],) * 2)
        G = 0
        for _, idx in d.groupby("day").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
            G += 1
        V = XtX @ meat @ XtX * G / (G - 1)
        se = np.sqrt(np.diag(V))
        out = {"n": len(d), "days": G}
        for k, nm in enumerate(["const"] + xcols):
            out["b_" + nm] = beta[k]
            out["t_" + nm] = beta[k] / se[k]
        return pd.Series(out)

    def mt(df, y="ex2"):
        d = df.dropna(subset=[y])
        s = d.groupby("day")[y].sum()
        g = d[y].mean()
        dev = (d[y] - g).groupby(d["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(d) if len(d) else np.nan
        return pd.Series({"n": len(d), "mean": g, "t": g / se if se else np.nan})

    res = {}
    res["slope by horizon"] = pd.DataFrame({h: creg(cs, h, ["x"]) for h in ["ex1", "ex2", "ex3", "ex5"]}).T
    res["slope by agitation"] = pd.DataFrame({k: creg(g, "ex2", ["x"]) for k, g in cs.groupby("agit")}).T
    res["mean by agitation"] = pd.DataFrame({k: mt(g) for k, g in cs.groupby("agit")}).T
    cs["xq"] = pd.qcut(cs["x"], 4, labels=False, duplicates="drop")
    res["cases by forecast quartile"] = pd.DataFrame({k: mt(g) for k, g in cs.groupby("xq")}).T
    res["mean by coin"] = pd.DataFrame({k: mt(g) for k, g in cs.groupby("coin")}).T
    cs["half"] = cs["w"].str[1:].astype(int).map(lambda v: "w1-9" if v <= 9 else "w10-18")
    res["slope by half"] = pd.DataFrame({k: creg(g, "ex2", ["x"]) for k, g in cs.groupby("half")}).T
    res["slope on raw z"] = creg(cs, "ex2", ["z"])
    # all choppy down days: compounding test
    al = al.replace([np.inf, -np.inf], np.nan).dropna(subset=["z", "vr"])
    al["zv"] = al["z"] * al["vr"]
    res["all choppy falls: z, vr, z*vr"] = creg(al, "ex2", ["z", "vr", "zv"])
    al["heavy"] = (al["vr"] >= 1.5).astype(int)
    al["zq"] = pd.qcut(al["z"], 3, labels=["small", "mid", "large"])
    res["all choppy falls: mean ex2 by size x heavy"] = al.groupby(["zq", "heavy"])["ex2"].agg(["count", "mean"])
    al["vq"] = pd.qcut(al["vr"], 3, labels=["quiet", "normal", "heavy"])
    res["all choppy falls: by vol tercile"] = pd.DataFrame({k: mt(g) for k, g in al.groupby("vq")}).T
    res["all choppy falls slope z by vol tercile"] = pd.DataFrame({k: creg(g, "ex2", ["z"]) for k, g in al.groupby("vq")}).T
    return res
