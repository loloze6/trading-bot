def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    col = "debug_info.components.scaled_fall.post_pipeline_value"
    rows, allrows = [], []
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
            c = b["close"].values.astype(float)
            n = len(c)
            ret = pd.Series(c).pct_change()
            std20 = ret.rolling(20).std()
            vol = b["volume"].astype(float)
            vr = vol / vol.shift(1).rolling(20).mean()
            f = b["forecast"].fillna(0).values.astype(float)
            ppv = b[col].values.astype(float) if col in b.columns else f
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").astype(str).values
            trend = b["regime_trend"].values
            agit = b["regime_agitation"].values
            seen = set()
            for i in range(1, n):
                fut = {H: (c[i + H] / c[i] - 1 - drift[(coin, H)]) if i + H < n else np.nan for H in (1, 2, 3, 5)}
                if f[i] - f[i - 1] >= 2 and (i // 2) not in seen:
                    seen.add(i // 2)
                    x = ppv[i] if not np.isnan(ppv[i]) else f[i]
                    rows.append(dict(coin=coin, w=w, day=day[i], x=x, ex2=fut[2], ex1=fut[1], ex3=fut[3], ex5=fut[5],
                                     agit=agit[i], vr=vr.iloc[i], z=-ret.iloc[i] / std20.iloc[i]))
                if ret.iloc[i] < 0 and i % 2 == 0:
                    allrows.append(dict(coin=coin, w=w, day=day[i], trend=trend[i], z=-ret.iloc[i] / std20.iloc[i], vr=vr.iloc[i],
                                        ex2=fut[2], ex1=fut[1], ex3=fut[3], ex5=fut[5], agit=agit[i]))
    cs = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan)
    al = pd.DataFrame(allrows).replace([np.inf, -np.inf], np.nan)

    def creg(df, y, xcols):
        d = df.dropna(subset=[y] + xcols)
        if len(d) < 10:
            return pd.Series({"n": len(d)})
        X = np.column_stack([np.ones(len(d))] + [d[c].values.astype(float) for c in xcols])
        Y = d[y].values.astype(float)
        beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
        e = Y - X @ beta
        XtX = np.linalg.pinv(X.T @ X)
        meat = np.zeros((X.shape[1],) * 2)
        G = 0
        for _, idx in d.groupby("day").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
            G += 1
        V = XtX @ meat @ XtX * G / max(G - 1, 1)
        se = np.sqrt(np.diag(V))
        out = {"n": len(d), "days": G}
        for k, nm in enumerate(["const"] + xcols):
            out["b_" + nm] = beta[k]
            out["t_" + nm] = beta[k] / se[k]
        return pd.Series(out)

    def mt(df, y="ex2"):
        d = df.dropna(subset=[y])
        if len(d) < 3:
            return pd.Series({"n": len(d)})
        g = d[y].mean()
        dev = (d[y] - g).groupby(d["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(d)
        return pd.Series({"n": len(d), "days": d["day"].nunique(), "mean": g, "t": g / se if se else np.nan})

    res = {}
    res["cases: slope on forecast by horizon"] = pd.DataFrame({h: creg(cs, h, ["x"]) for h in ["ex1", "ex2", "ex3", "ex5"]}).T
    res["cases: mean excess by horizon"] = pd.DataFrame({h: mt(cs, h) for h in ["ex1", "ex2", "ex3", "ex5"]}).T
    res["cases: slope by agitation"] = pd.DataFrame({k: creg(g, "ex2", ["x"]) for k, g in cs.groupby("agit")}).T
    res["cases: mean by agitation"] = pd.DataFrame({k: mt(g) for k, g in cs.groupby("agit")}).T
    cs["xq"] = pd.qcut(cs["x"].rank(method="first"), 4, labels=False)
    res["cases: by forecast quartile"] = pd.DataFrame({k: mt(g) for k, g in cs.groupby("xq")}).T
    res["cases: mean by coin"] = pd.DataFrame({k: mt(g) for k, g in cs.groupby("coin")}).T
    cs["half"] = cs["w"].str[1:].astype(int).map(lambda v: "w1-9" if v <= 9 else "w10-18")
    res["cases: slope by half"] = pd.DataFrame({k: creg(g, "ex2", ["x"]) for k, g in cs.groupby("half")}).T
    res["cases: slope on raw z, on vr, both"] = pd.DataFrame({"z": creg(cs, "ex2", ["z"]), "vr": creg(cs, "ex2", ["vr"]),
                                                             "z+vr": creg(cs, "ex2", ["z", "vr"])}).T
    ch = al[al["trend"] == "choppy"].dropna(subset=["z", "vr"]).copy()
    ch["zv"] = ch["z"] * ch["vr"]
    res["choppy falls (grid): z, vr, z*vr"] = creg(ch, "ex2", ["z", "vr", "zv"])
    ch["heavy"] = (ch["vr"] >= 1.5).astype(int)
    ch["zq"] = pd.qcut(ch["z"].rank(method="first"), 3, labels=["small", "mid", "large"])
    res["choppy falls: by size x heavy"] = pd.DataFrame({f"{a}-{h}": mt(g) for (a, h), g in ch.groupby(["zq", "heavy"])}).T
    res["choppy falls: slope z by heavy"] = pd.DataFrame({h: creg(g, "ex2", ["z"]) for h, g in ch.groupby("heavy")}).T
    al2 = al.dropna(subset=["z", "vr"]).copy()
    al2["heavy"] = (al2["vr"] >= 1.5).astype(int)
    res["heavy falls by trend: mean ex2"] = pd.DataFrame({t: mt(g) for t, g in al2[al2["heavy"] == 1].groupby("trend")}).T
    res["heavy falls by trend: slope z"] = pd.DataFrame({t: creg(g, "ex2", ["z"]) for t, g in al2[al2["heavy"] == 1].groupby("trend")}).T
    return res
