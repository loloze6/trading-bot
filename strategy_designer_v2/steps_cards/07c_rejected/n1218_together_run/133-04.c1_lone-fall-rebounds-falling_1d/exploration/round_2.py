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
            valid = o3.notna().sum(axis=1)
            vz = valid.replace(0, np.nan)
            down = (o3 < 0).sum(axis=1) / vz
            omean = o3.mean(axis=1)
            for h in [5, 10]:
                fwd = close.shift(-h) / close - 1
                for i in range(0, len(df), h):
                    f = fwd.iloc[i]
                    if pd.isna(f):
                        continue
                    rows.append((coin, w, h, df["timestamp"].iloc[i], f, r3.iloc[i], down.iloc[i], valid.iloc[i],
                                 omean.iloc[i], df["regime_trend"].iloc[i], df["regime_agitation"].iloc[i],
                                 df["forecast"].iloc[i], df["timestamp"].iloc[i].year))
    R = pd.DataFrame(rows, columns=["coin","w","h","ts","fwd","r3","down","valid","omean","trend","agit","fc","year"])
    g = R.groupby(["coin","h"])["fwd"]
    R["drift"] = g.transform("mean"); R["usual"] = g.transform("std")
    R["ex"] = R["fwd"] - R["drift"]
    R["str"] = R["ex"] / R["usual"]

    def summ(sub):
        sub = sub.dropna(subset=["ex"])
        n = len(sub)
        if n < 3: return pd.Series({"n": n, "days": sub["ts"].nunique(), "mean_ex": np.nan, "strength": np.nan, "t": np.nan})
        m = sub["ex"].mean()
        d = (sub["ex"] - m).groupby(sub["ts"]).sum()
        D = len(d)
        se = np.sqrt((d**2).sum() * D / max(D-1,1)) / n
        return pd.Series({"n": n, "days": D, "mean_ex": m, "strength": sub["str"].mean(), "t": m/se if se>0 else np.nan})

    out = {}
    h5 = R[R.h == 5].copy()
    fal = h5[h5.trend == "falling"].copy()
    out["falling h5: forecast>0 cases vs not"] = fal.assign(fcpos=fal.fc > 0).groupby("fcpos").apply(summ)
    out["falling h5 valid-others count bins"] = fal.assign(vb=pd.cut(fal.valid, [-1, 0, 2, 5, 11])).groupby("vb", observed=True).size()
    ff = fal[(fal.r3 < 0)].copy()
    ff["vb"] = np.where(ff.valid >= 3, "others>=3", "others<3")
    ff["bin"] = pd.cut(ff["down"], [-0.01, 0.34, 0.5, 0.67, 1.01], labels=["d<=1/3","d<=1/2","d<=2/3","d>2/3"])
    out["falling fall h5: valid x downbin"] = ff.groupby(["vb","bin"], observed=True).apply(summ)
    ff3 = ff[ff.valid >= 3].copy()
    ff3["lone"] = np.where(ff3.down <= 0.5, "fewfell", "manyfell")
    out["falling fall h5 others>=3: lone by agit"] = ff3.groupby(["lone","agit"]).apply(summ)
    out["falling fall h5 others>=3: lone by year"] = ff3.groupby(["lone","year"]).apply(summ)
    # depth grading within lone falls
    lf = ff3[ff3.lone == "fewfell"].copy()
    if len(lf) > 6:
        lf["depth"] = pd.qcut(lf["r3"], 2, labels=["deep","shallow"])
        out["lone falls others>=3: depth halves"] = lf.groupby("depth", observed=True).apply(summ)
        x = -lf["r3"]; y = lf["ex"]
        r = np.corrcoef(x, y)[0, 1]
        out["lone falls: corr(depth, ex)"] = pd.Series({"n": len(lf), "corr": r})
    # relative move: coin 3d return minus others mean, falling regime, h5 and h10
    for h in [5, 10]:
        s = R[(R.h == h) & (R.trend == "falling") & (R.valid >= 3)].copy()
        s["rel"] = s["r3"] - s["omean"]
        s["rq"] = pd.qcut(s["rel"], 4, labels=["q1 under others","q2","q3","q4 over others"])
        out[f"falling h{h}: rel 3d move quartile"] = s.groupby("rq", observed=True).apply(summ)
    # all regimes, lone falls with others>=3, h5 by trend
    a = h5[(h5.r3 < 0) & (h5.valid >= 3)].copy()
    a["lone"] = np.where(a.down <= 0.5, "fewfell", "manyfell")
    out["all trends fall h5 others>=3: trend x lone"] = a.groupby(["trend","lone"]).apply(summ)
    return out
