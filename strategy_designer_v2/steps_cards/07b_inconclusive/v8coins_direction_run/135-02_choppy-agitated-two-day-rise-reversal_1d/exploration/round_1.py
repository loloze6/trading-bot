def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    def zser(df):
        c = df["close"].astype(float).reset_index(drop=True)
        r = c.pct_change()
        sd = r.rolling(30, min_periods=20).std()
        z = (c / c.shift(2) - 1) / (sd * np.sqrt(2))
        return c, z
    def cases(h):
        rows = []
        for coin, ws in bars.items():
            allr = []
            tmp = []
            for w, df in ws.items():
                df = df.reset_index(drop=True)
                c, z = zser(df)
                ts = pd.to_datetime(df["timestamp"]).dt.floor("D")
                for i in range(0, len(df) - h, h):
                    ret = c[i + h] / c[i] - 1
                    allr.append(ret)
                    tmp.append(dict(coin=coin, w=w, day=ts[i], z=z[i], ret=ret,
                                    tr=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i],
                                    year=ts[i].year))
            m = np.nanmean(allr) if allr else np.nan
            for t in tmp:
                t["ex"] = t["ret"] - m
                rows.append(t)
        return pd.DataFrame(rows).dropna(subset=["z", "ex"])
    def slope(d):
        if len(d) < 8:
            return dict(n=len(d), slope=np.nan, t=np.nan, mean_ex=np.nan)
        x = d["z"].values; y = d["ex"].values
        X = np.column_stack([np.ones(len(x)), x])
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        sc = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
        G = len(sc)
        V = XtXi @ (sc.T @ sc) @ XtXi * G / max(G - 1, 1)
        return dict(n=len(d), days=G, slope=b[1], t=b[1] / np.sqrt(V[1, 1]), mean_ex=y.mean())
    out = {}
    res = []
    for h in [3, 5, 10, 15, 20]:
        d = cases(h)
        ca = d[(d.tr == "choppy") & (d.ag == "agitated")]
        for side, s in [("rise", ca[ca.z > 0]), ("fall", ca[ca.z < 0]), ("both", ca)]:
            r = slope(s); r.update(h=h, set="CA_" + side); res.append(r)
        for side, s in [("rise", d[d.z > 0]), ("both", d)]:
            r = slope(s); r.update(h=h, set="all_" + side); res.append(r)
    out["by_horizon"] = pd.DataFrame(res)
    d = cases(10)
    ca = d[(d.tr == "choppy") & (d.ag == "agitated")]
    out["CA_rise_by_coin"] = pd.DataFrame({k: slope(g[g.z > 0]) for k, g in ca.groupby("coin")}).T
    out["CA_rise_by_year"] = pd.DataFrame({k: slope(g[g.z > 0]) for k, g in ca.groupby("year")}).T
    rise = ca[ca.z > 0].copy()
    rise["q"] = pd.qcut(rise["z"], 3, labels=["low", "mid", "high"])
    out["CA_rise_terciles"] = rise.groupby("q")["ex"].agg(["count", "mean", "median"])
    fall = ca[ca.z < 0].copy()
    fall["q"] = pd.qcut(fall["z"], 3, labels=["big", "mid", "small"])
    out["CA_fall_terciles"] = fall.groupby("q")["ex"].agg(["count", "mean", "median"])
    reg = {}
    for (tr, ag), g in d.groupby(["tr", "ag"]):
        reg[f"{tr}_{ag}_rise"] = slope(g[g.z > 0]); reg[f"{tr}_{ag}_fall"] = slope(g[g.z < 0])
    out["by_regime_h10"] = pd.DataFrame(reg).T
    return out
