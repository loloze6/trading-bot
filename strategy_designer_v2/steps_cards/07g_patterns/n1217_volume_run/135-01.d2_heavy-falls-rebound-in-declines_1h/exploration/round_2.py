def explore(data):
    import numpy as np, pandas as pd
    out = {}
    def build(offset):
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.sort_values("timestamp").reset_index(drop=True)
                c = b["close"].astype(float); v = b["volume"].astype(float)
                r24 = c / c.shift(24) - 1
                swing = r24.abs().rolling(720, min_periods=360).mean()
                z = r24 / swing
                vr = v.rolling(24).mean() / v.shift(24).rolling(720, min_periods=360).mean()
                lr = np.log(c).diff()
                conc = v.rolling(24).max() / v.rolling(24).sum()
                # share of the 24h log fall made by the worst hour
                dconc = (-lr).rolling(24).max() / (-np.log(c / c.shift(24)))
                # volume share in falling hours over 24h
                vdown = (v * (lr < 0)).rolling(24).sum() / v.rolling(24).sum()
                fwd = c.shift(-48) / c - 1
                ts = pd.to_datetime(b["timestamp"], utc=True)
                df = pd.DataFrame({"coin": coin, "w": w, "z": z, "vr": vr, "conc": conc, "dconc": dconc,
                                   "vdown": vdown, "fwd": fwd,
                                   "tr": b["regime_trend"].astype(str), "ag": b["regime_agitation"].astype(str),
                                   "day": ts.dt.floor("D"), "yr": ts.dt.year})
                rows.append(df.iloc[offset::48])
        g = pd.concat(rows).dropna(subset=["fwd", "z", "vr", "conc"])
        hold = g.groupby("coin")["fwd"].mean()
        g["ex"] = g["fwd"] - g["coin"].map(hold)
        return g
    def ct(s):
        if len(s) < 5: return pd.Series({"n": len(s), "days": np.nan, "mean%": np.nan, "t_day": np.nan})
        d = (s["ex"] - s["ex"].mean()).groupby(s["day"]).sum()
        G = len(d); se = np.sqrt((d**2).sum() * G / (G - 1)) / len(s)
        return pd.Series({"n": len(s), "days": G, "mean%": 100 * s["ex"].mean(), "t_day": s["ex"].mean() / se})
    def slope(s, x):
        s = s.dropna(subset=[x, "ex"])
        if len(s) < 20: return pd.Series({"n": len(s), "slope": np.nan, "t_day": np.nan})
        X = s[x] - s[x].mean(); y = s["ex"] - s["ex"].mean()
        b = (X * y).sum() / (X**2).sum()
        e = y - b * X
        d = (X * e).groupby(s["day"]).sum(); G = len(d)
        se = np.sqrt((d**2).sum() * G / (G - 1)) / (X**2).sum()
        return pd.Series({"n": len(s), "slope": b, "t_day": b / se})
    for off in (0, 24):
        g = build(off)
        f = g[g.z < 0].copy()
        f["conc_r"] = f.groupby("coin")["conc"].rank(pct=True)
        f["neg_z"] = -f["z"]
        f["prod"] = f["neg_z"] * f["vr"]
        f["agit"] = f["ag"] == "agitated"
        res = {}
        for name, sub in {"all falls": f, "agitated falls": f[f.agit], "calm falls": f[f.ag == "calm"],
                          "falling agitated": f[(f.tr == "falling") & f.agit],
                          "choppy agitated": f[(f.tr == "choppy") & f.agit],
                          "rising agitated": f[(f.tr == "rising") & f.agit]}.items():
            for x in ("neg_z", "vr", "prod", "conc_r", "dconc", "vdown"):
                r = slope(sub, x); res[(name, x)] = r
        out[f"slopes_off{off}"] = pd.DataFrame(res).T
        ca = f[(f.tr == "choppy") & f.agit]
        out[f"choppyagit_falls_zbin_off{off}"] = ca.groupby(pd.cut(ca.z, [-99, -2, -1, -0.5, 0]))[["ex", "day"]].apply(ct)
        out[f"choppyagit_falls_year_off{off}"] = ca[ca.z < -0.5].groupby("yr")[["ex", "day"]].apply(ct)
        ag = f[f.agit]
        out[f"agit_falls_concq_off{off}"] = ag.groupby(pd.qcut(ag.conc_r, 4))[["ex", "day"]].apply(ct)
    return out
