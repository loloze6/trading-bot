def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            r3 = close / close.shift(3) - 1
            cols = [c for c in df.columns if c.startswith("other_close_")]
            oc = df[cols].astype(float)
            o3 = oc / oc.shift(3) - 1
            valid = o3.notna().sum(axis=1).replace(0, np.nan)
            down = (o3 < 0).sum(axis=1) / valid
            omean = o3.mean(axis=1)
            for h in [1, 3, 5, 10, 20]:
                fwd = close.shift(-h) / close - 1
                for i in range(0, len(df), h):
                    f = fwd.iloc[i]
                    if pd.isna(f) or pd.isna(r3.iloc[i]) or pd.isna(down.iloc[i]):
                        continue
                    rows.append((coin, w, h, df["timestamp"].iloc[i], f, r3.iloc[i], down.iloc[i],
                                 omean.iloc[i], df["regime_trend"].iloc[i], df["regime_agitation"].iloc[i],
                                 df["forecast"].iloc[i]))
    R = pd.DataFrame(rows, columns=["coin","w","h","ts","fwd","r3","down","omean","trend","agit","fc"])
    # drift and usual move over all grid samples (all regimes) per coin, h
    g = R.groupby(["coin","h"])["fwd"]
    R["drift"] = g.transform("mean"); R["usual"] = g.transform("std")
    R["ex"] = R["fwd"] - R["drift"]
    R["idio"] = R["r3"] - R["omean"]
    R["sgn"] = np.where(R["r3"] < 0, "fall", "rise")
    R["bin"] = pd.cut(R["down"], [-0.01, 0.34, 0.5, 0.67, 1.01], labels=["d<=1/3","d<=1/2","d<=2/3","d>2/3"])
    R["lone"] = np.where(R["down"] <= 0.5, "fewfell", "manyfell")

    def summ(sub):
        n = len(sub)
        if n < 3: return pd.Series({"n": n, "days": sub["ts"].nunique(), "mean_ex": np.nan, "t": np.nan})
        m = sub["ex"].mean()
        d = (sub["ex"] - m).groupby(sub["ts"]).sum()
        D = len(d)
        se = np.sqrt((d**2).sum() * D / max(D-1,1)) / n
        return pd.Series({"n": n, "days": D, "mean_ex": m, "t": m/se if se>0 else np.nan})

    out = {}
    h5 = R[R.h == 5]
    out["h5 trend x sign x downbin"] = h5.groupby(["trend","sgn","bin"], observed=True).apply(summ)
    fal = R[R.trend == "falling"]
    out["falling: h x sign x lone"] = fal.groupby(["h","sgn","lone"]).apply(summ)
    allr = R[R.trend != "unknown"]
    out["all known regimes: h x sign x lone"] = allr.groupby(["h","sgn","lone"]).apply(summ)
    # graded: slope/corr of ex on idio move, per trend, per h
    def sl(sub):
        x = sub["idio"]; y = sub["ex"]
        ok = x.notna()
        x, y = x[ok], y[ok]
        r = np.corrcoef(x, y)[0,1] if len(x) > 5 else np.nan
        return pd.Series({"n": len(x), "corr_ex_idio3": r, "t_approx": r*np.sqrt(len(x)-2)/np.sqrt(1-r**2) if len(x)>5 else np.nan})
    out["corr ex fwd vs idiosyncratic 3d move, by trend,h"] = R.groupby(["trend","h"]).apply(sl)
    lf = h5[(h5.trend=="falling") & (h5.sgn=="fall") & (h5.lone=="fewfell")]
    out["falling lone fall h5 by agitation"] = lf.groupby("agit").apply(summ)
    out["falling lone fall h5 by coin"] = lf.groupby("coin").apply(summ)
    lf2 = lf.copy(); lf2["depth"] = pd.qcut(lf2["r3"], 3, labels=["deep","mid","shallow"])
    out["falling lone fall h5 by depth tercile"] = lf2.groupby("depth", observed=True).apply(summ)
    return out
