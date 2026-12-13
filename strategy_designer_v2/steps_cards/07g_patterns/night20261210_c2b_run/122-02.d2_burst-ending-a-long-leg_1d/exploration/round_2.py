def explore(data):
    import numpy as np, pandas as pd
    out = {}
    def ct(s, d):
        x = s.groupby(d).sum(); n = len(s)
        if n < 5 or x.std() == 0: return np.nan
        return s.mean() / (x.std(ddof=1) * np.sqrt(len(x)) / n)
    for H in [1, 2, 5, 10]:
        allg = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float); r1 = c.pct_change()
                vol = r1.rolling(20, min_periods=10).std()
                f = pd.DataFrame({"coin": coin,
                    "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                    "fwd": c.shift(-H) / c - 1,
                    "vlvl": vol / vol.rolling(60, min_periods=20).median(),
                    "age": c.rolling(60, min_periods=20).apply(lambda x: len(x)-1-np.argmax(x), raw=True),
                    "z1": r1 / vol,
                    "dd60": c / c.rolling(60, min_periods=20).max() - 1,
                    "fa": (b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")})
                allg.append(f.iloc[::H])
        G = pd.concat(allg).dropna(subset=["fwd"])
        G["ex"] = G["fwd"] - G["coin"].map(G.groupby("coin")["fwd"].mean())
        F = G[G["fa"]]
        rows = []
        for feat in ["vlvl", "age", "z1", "dd60"]:
            d = F.dropna(subset=[feat])
            q = pd.qcut(d[feat].rank(method="first"), 3, labels=["lo","mid","hi"])
            for lab in ["lo","mid","hi"]:
                s = d[q==lab]
                rows.append({"feat": feat, "grp": lab, "n": len(s), "days": s["day"].nunique(),
                             "mean_ex": s["ex"].mean(), "t": ct(s["ex"], s["day"])})
            lo = d[q=="lo"]["ex"]; hi = d[q=="hi"]["ex"]
            rows.append({"feat": feat, "grp": "hi-lo", "n": len(d), "days": d["day"].nunique(),
                         "mean_ex": hi.mean()-lo.mean(), "t": np.nan})
        out[f"H{H}"] = pd.DataFrame(rows)
    # book: largest days, and the book on regime days
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; dd.append(t)
    D = pd.concat(dd).dropna(subset=["book_return"])
    out["book_ret_quantiles"] = D["book_return"].describe()
    out["book_nonzero_share"] = (D["book_return"].abs() > 1e-9).mean()
    return out
