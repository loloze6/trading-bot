def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z = r1 / sd.shift(1)
            df = pd.DataFrame({"coin": coin, "win": w, "wn": int(w[1:]), "pos": np.arange(len(b)),
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
                               "r1": r1, "z": z, "sd": sd,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values})
            for h in (5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["zfall2"] = z.shift(2)
            fc = c.shift(2); pre = c.shift(3)
            df["rec"] = (c - fc) / (pre - fc)
            df["drop2"] = c / fc - 1          # move since fall close, scaled below
            df["drop2s"] = df["drop2"] / sd.shift(2)
            df["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    g10 = d[d["pos"] % 10 == 0].dropna(subset=["f10"])
    drift = g10.groupby("coin")["f10"].mean(); usual = g10.groupby("coin")["f10"].std()
    d["x10"] = d["f10"] - d["coin"].map(drift)
    d["s10"] = d["x10"] / d["coin"].map(usual)
    def thin(sub):
        keep = []; last = {}
        for i, r in sub.sort_values(["coin", "win", "pos"]).iterrows():
            k = (r.coin, r.win)
            if k in last and r.pos - last[k] < 10: continue
            last[k] = r.pos; keep.append(i)
        return sub.loc[keep]
    def dayt(s, dd):
        x = pd.DataFrame({"v": s, "d": dd}).dropna()
        if len(x) < 3: return pd.Series({"n": len(x), "days": x.d.nunique(), "mean": np.nan, "t_day": np.nan})
        per = x.groupby("d")["v"].sum()
        nd = len(per); m = x.v.mean()
        se = np.sqrt(((per - x.groupby("d")["v"].count() * m) ** 2).sum()) / len(x)
        return pd.Series({"n": len(x), "days": nd, "mean": m, "t_day": m / se if se > 0 else np.nan})
    out = {}
    pf = thin(d[d["zfall2"] <= -2].dropna(subset=["rec", "x10"])).copy()
    pf["recq"] = pd.cut(pf["rec"], [-10, 0, 0.5, 1, 10], labels=["<0", "0-.5", ".5-1", ">1"])
    out["fall+2d by share: day t"] = pf.groupby("recq").apply(lambda s: dayt(s["x10"], s["day"]))
    out["fall+2d by trend x share<0"] = pf.groupby(["trend", pf["rec"] < 0]).apply(lambda s: dayt(s["x10"], s["day"]))
    out["fall+2d by agit x share<0"] = pf.groupby(["agit", pf["rec"] < 0]).apply(lambda s: dayt(s["x10"], s["day"]))
    pf["half"] = np.where(pf["wn"] <= 13, "w1-13", "w14-18")
    out["fall+2d share<0 by half"] = pf.groupby(["half", pf["rec"] < 0]).apply(lambda s: dayt(s["x10"], s["day"]))
    out["fall+2d share<0 by coin"] = pf[pf.rec < 0].groupby("coin").apply(lambda s: dayt(s["x10"], s["day"]))
    # graded: regression of strength on scaled move since fall close (drop2s), all and non-rising
    def reg(s):
        s = s.dropna(subset=["drop2s", "s10"])
        if len(s) < 5: return pd.Series({"n": len(s)})
        r = stats.linregress(s["drop2s"], s["s10"])
        return pd.Series({"n": len(s), "slope": r.slope, "t": r.slope / r.stderr, "spearman": stats.spearmanr(s["drop2s"], s["s10"])[0]})
    out["graded: s10 on 2d move after fall (scaled)"] = pd.concat({"all": reg(pf), "not rising": reg(pf[pf.trend != "rising"]), "rising": reg(pf[pf.trend == "rising"])}, axis=1).T
    out["fall+2d 5d excess by share<0"] = pf.groupby(pf["rec"] < 0).apply(lambda s: dayt(s["f5"] - 0, s["day"]))
    # baseline: any day where 2-day move after any bar is negative (no fall) - control
    ctl = d[(d.pos % 10 == 0)].copy()
    ctl["neg2"] = ctl["drop2s"] < -1
    out["control grid: 2d scaled move < -1 (no fall condition)"] = ctl.groupby("neg2").apply(lambda s: dayt(s["x10"], s["day"]))
    # Saturday daily return with day-clustered t, by half
    d["half"] = np.where(d["wn"] <= 13, "w1-13", "w14-18")
    out["daily r1 by weekday, day-clustered"] = d.groupby("wd").apply(lambda s: dayt(s["r1"], s["day"]))
    out["Saturday by half"] = d[d.wd == 5].groupby("half").apply(lambda s: dayt(s["r1"], s["day"]))
    return out
