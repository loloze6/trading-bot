def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = {1: [], 2: [], 3: []}
        for w, b in wins.items():
            c = b["close"]
            for h in (1, 2, 3):
                allr[h].append((c.shift(-h)/c-1).iloc[::h].dropna())
        drift = {h: (pd.concat(allr[h]).mean() if allr[h] else 0.0) for h in (1, 2, 3)}
        for w, b in wins.items():
            c, hh, l, o = b["close"], b["high"], b["low"], b["open"]
            r1 = c.pct_change()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "nxt": c.shift(-1)/c-1, "nxt2": c.shift(-2)/c-1, "nxt3": c.shift(-3)/c-1,
                "rr": (hh-l)/c, "s30": r1.rolling(30).std(),
                "clv": (2*c-hh-l)/(hh-l).replace(0, np.nan),
                "upw": (hh-np.maximum(c, o))/(hh-l).replace(0, np.nan),
                "vol": b["volume"], "ret5": c/c.shift(5)-1,
                "tr": b["regime_trend"], "ag": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"]})
            df["wid"] = df["rr"]/df["rr"].rolling(30).mean()
            df["volr"] = np.log(df["vol"]/df["vol"].rolling(30).mean())
            df["r5s"] = df["ret5"]/(df["s30"]*np.sqrt(5))
            df["dr1"], df["dr2"], df["dr3"] = drift[1], drift[2], drift[3]
            rows.append(df)
    d = pd.concat(rows)
    ca = d[(d.tr == "choppy") & (d.ag == "agitated")].dropna(subset=["nxt"]).copy()
    ca["sg"] = -(ca["nxt"]-ca["dr1"])
    out = {}
    def tday(x, col="sg"):
        x = x.dropna(subset=[col])
        g = x.groupby("day")[col].sum()
        t = g.mean()/(g.std(ddof=1)/np.sqrt(len(g))) if len(g) > 2 else np.nan
        return pd.Series({"n": len(x), "days": len(g), "mean": x[col].mean(), "t_day": t})
    # continuous grading: day-summed regression proxy -> correlation of signal with sg
    for f in ["clv", "volr", "r5s", "upw", "wid"]:
        x = ca.dropna(subset=[f, "sg"])
        z = (x[f]-x[f].mean())/x[f].std()
        x = x.assign(p=z*x["sg"])
        out["graded " + f + " (z*shortgain)"] = tday(x, "p")
    # high clv x low volume
    x = ca.dropna(subset=["clv", "volr"]).copy()
    x["hiclose"] = x.clv > 0.5
    x["lowvol"] = x.volr < x.volr.median()
    out["hiclose x lowvol"] = x.groupby(["hiclose", "lowvol"]).apply(tday)
    # high clv, longer horizons (non-overlap grid approximated per coin-window)
    res = {}
    for h in (1, 2, 3):
        y = ca[ca.clv > 0.5].dropna(subset=["nxt%d" % h if h > 1 else "nxt"]).copy()
        col = "nxt" if h == 1 else "nxt%d" % h
        y["s"] = -(y[col]-y["dr%d" % h])
        res["h%d" % h] = tday(y, "s")
    out["hi close by horizon"] = pd.DataFrame(res).T
    # signal x clv quintile within wide/not wide
    out["clv>0.5 by wid tercile"] = ca[ca.clv > 0.5].assign(q=lambda z: pd.qcut(z.wid, 3, labels=False)).groupby("q").apply(tday)
    out["clv>0.5 by window"] = ca[ca.clv > 0.5].groupby("win").apply(tday)
    # book: day of largest losses: clv of signal bar
    act = ca[ca.pos.abs() > 0].copy()
    act["g"] = act.pos*act.nxt
    out["book gain by clv tercile"] = act.assign(q=pd.qcut(act.clv, 3, labels=False)).groupby("q")["g"].agg(["count", "mean", "sum"])
    return out
