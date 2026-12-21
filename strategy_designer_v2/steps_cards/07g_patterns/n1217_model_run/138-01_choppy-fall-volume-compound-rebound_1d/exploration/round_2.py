def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r = c.pct_change(); sd = r.rolling(20).std()
            vr = v / v.rolling(20).mean()
            rows.append(pd.DataFrame({"coin": coin, "pos": np.arange(len(b)), "ret": r, "z": r/sd, "vr": vr,
                "f2": c.shift(-2)/c-1, "f4": c.shift(-4)/c-1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D")}))
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def tday(d, col):
        d = d.dropna(subset=[col]); n = len(d)
        if n < 5: return n, np.nan, np.nan
        m = d[col].mean(); dev = (d[col]-m).groupby(d["day"]).sum()
        se = np.sqrt((dev**2).sum())/n
        return n, m*100, m/se
    def slope_t(d, x, y):
        d = d.dropna(subset=[x, y]); n = len(d)
        if n < 10: return n, np.nan, np.nan
        X = d[x]-d[x].mean(); Y = d[y]-d[y].mean()
        b = (X*Y).sum()/(X**2).sum(); e = Y-b*X
        s = (X*e).groupby(d["day"]).sum()
        se = np.sqrt((s**2).sum())/(X**2).sum()
        return n, b*100, b/se
    for h in [2, 4]:
        g = A[A["pos"] % h == 0].copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(g.groupby("coin")[f"f{h}"].mean())
        g["fall"] = -g["z"]
        res = []
        dn = g[(g["ret"] < 0)].dropna(subset=["z", "vr", "ex"])
        for (tr, ag), d in dn.groupby(["trend", "agit"]):
            n, b, t = slope_t(d, "fall", "ex")
            res.append({"trend": tr, "agit": ag, "n": n, "slope_pct_per_sd": b, "t": t})
        out[f"h{h}: down days, slope of ex on fall z, by regime"] = pd.DataFrame(res)
        ch = dn[dn["trend"] == "choppy"]
        res = []
        for lab, d in [("vr<0.8", ch[ch["vr"] < 0.8]), ("0.8-1.3", ch[(ch["vr"] >= 0.8) & (ch["vr"] < 1.3)]), ("vr>=1.3", ch[ch["vr"] >= 1.3])]:
            n, b, t = slope_t(d, "fall", "ex"); n2, m, t2 = tday(d[d["fall"] > 1.2], "ex")
            res.append({"vol": lab, "n": n, "slope": b, "t": t, "n_big": n2, "mean_big": m, "t_big": t2})
        out[f"h{h}: choppy down days by volume"] = pd.DataFrame(res)
        q = dn[(dn["vr"] < 0.8) & (dn["fall"] > 1.0)]
        res = []
        for tr, d in q.groupby("trend"):
            n, m, t = tday(d, "ex"); res.append({"trend": tr, "n": n, "mean": m, "t": t})
        out[f"h{h}: quiet big falls by trend"] = pd.DataFrame(res)
        cab = dn[(dn["trend"] == "choppy") & (dn["agit"] == "agitated")]
        res = []
        for y, d in cab.groupby("yr"):
            n, b, t = slope_t(d, "fall", "ex"); res.append({"yr": y, "n": n, "slope": b, "t": t})
        out[f"h{h}: choppy agitated fall slope by year"] = pd.DataFrame(res)
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd = d.copy(); dd["wd"] = pd.to_datetime(dd["day"]).dt.weekday; D.append(dd)
    D = pd.concat(D)
    out["book by weekday"] = D.groupby("wd")["book_return"].agg(["count", "mean", "std"]).assign(t=lambda x: x["mean"]/(x["std"]/np.sqrt(x["count"])))
    return out
