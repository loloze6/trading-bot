def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c / c.shift(1) - 1
            vol = r1.rolling(20, min_periods=15).std()
            z = r1 / vol
            rng = (b["high"] - b["low"]).astype(float)
            cl = ((c - b["low"]) / rng.replace(0, np.nan))
            ts = pd.to_datetime(b["timestamp"])
            for h in (1, 2, 5):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({
                    "coin": coin, "win": w, "h": h, "pos": idx,
                    "day": ts.iloc[idx].dt.floor("D").values,
                    "wd": ts.iloc[idx].dt.weekday.values,
                    "z": z.iloc[idx].values, "cl": cl.iloc[idx].values,
                    "fwd": fwd.iloc[idx].values,
                    "tr": b["regime_trend"].iloc[idx].values,
                    "ag": b["regime_agitation"].iloc[idx].values,
                    "fc": b["forecast"].iloc[idx].values,
                })
                rows.append(d)
    D = pd.concat(rows)
    D = D.dropna(subset=["fwd"])
    D["drift"] = D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]
    D["reg"] = D["tr"] + " " + D["ag"]
    D = D[(D["tr"] != "unknown") & (D["ag"] != "unknown")]
    D = D.dropna(subset=["z"])
    D["zb"] = pd.cut(D["z"], [-99, -2, -1, 0, 1, 2, 99], labels=["<-2", "-2..-1", "-1..0", "0..1", "1..2", ">2"])

    def ct(g):
        s = g.groupby("day")["ex"].sum()
        n = len(g); nd = len(s)
        m = g["ex"].mean()
        se = s.std(ddof=1) * np.sqrt(nd) / n if nd > 1 else np.nan
        return pd.Series({"n": n, "days": nd, "mean_ex%": 100 * m, "t": m / se if se else np.nan})

    out = {}
    D2 = D[D.h == 2]
    out["h2 by regime x z bucket"] = D2.groupby(["reg", "zb"], observed=True).apply(ct).round(3)

    def slope(g):
        g = g.dropna(subset=["z", "ex"])
        x = g["z"].values; y = g["ex"].values
        if len(g) < 20: return pd.Series({"n": len(g)})
        X = np.c_[np.ones(len(x)), x]
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        sc = pd.DataFrame(X * e[:, None]).groupby(g["day"].values).sum().values
        V = XtXi @ (sc.T @ sc) @ XtXi
        return pd.Series({"n": len(g), "slope%perz": 100 * beta[1], "t": beta[1] / np.sqrt(V[1, 1])})

    out["h2 slope ex on z, falls only (z<0) by regime"] = D2[D2.z < 0].groupby("reg").apply(slope).round(3)
    out["h2 slope ex on z, rises only (z>0) by regime"] = D2[D2.z > 0].groupby("reg").apply(slope).round(3)
    ca = D[(D.reg == "choppy agitated")]
    ca["dir"] = np.where(ca.z <= -1, "fall>1sd", np.where(ca.z >= 1, "rise>1sd", "mid"))
    out["choppy agitated by horizon x dir"] = ca.groupby(["h", "dir"]).apply(ct).round(3)
    fl = D2[(D2.z <= -1)].copy()
    fl["clb"] = pd.cut(fl["cl"], [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
    out["h2 falls<-1sd by trend x close loc"] = fl.groupby(["tr", "clb"], observed=True).apply(ct).round(3)
    out["h2 falls<-1sd by agitation x weekday"] = fl.groupby(["ag", "wd"]).apply(ct).round(3)
    out["h2 falls<-1sd choppy agit by coin"] = fl[fl.reg == "choppy agitated"].groupby("coin").apply(ct).round(3)
    return out
