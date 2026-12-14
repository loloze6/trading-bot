def explore(data):
    import numpy as np, pandas as pd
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
                "pos_in_win": np.arange(len(b)),
                "nxt": c.shift(-1)/c-1, "nxt2": c.shift(-2)/c-1, "nxt3": c.shift(-3)/c-1,
                "ret1": r1, "s30": r1.rolling(30).std(),
                "clv": (2*c-hh-l)/(hh-l).replace(0, np.nan),
                "vol": b["volume"],
                "tr": b["regime_trend"], "ag": b["regime_agitation"]})
            df["volr"] = np.log(df["vol"]/df["vol"].rolling(30).mean())
            df["vol5"] = np.log(df["vol"].rolling(5).mean()/df["vol"].rolling(30).mean())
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
    # volume: quintiles of volr and vol5, horizons
    for f in ["volr", "vol5"]:
        x = ca.dropna(subset=[f]).copy()
        x["q"] = pd.qcut(x[f], 5, labels=False)
        out["q " + f + " h1"] = x.groupby("q").apply(tday)
        res = {}
        for h in (2, 3):
            y = x[x.pos_in_win % h == 0].dropna(subset=["nxt%d" % h]).copy()
            y["s"] = -(y["nxt%d" % h]-y["dr%d" % h])
            res["h%d" % h] = y.groupby("q").apply(lambda z: tday(z, "s"))["t_day"]
        out["q " + f + " longer horizons t"] = pd.DataFrame(res)
        z = (x[f]-x[f].mean())/x[f].std()
        out["graded -" + f] = tday(x.assign(p=-z*x["sg"]), "p")
    # low volume by window, by coin, by sign of day
    x = ca.dropna(subset=["volr"]).copy()
    x["low"] = x.volr < x.volr.quantile(0.2)
    lo = x[x.low]
    out["lowest volr quintile by window"] = lo.groupby("win").apply(tday)
    out["lowest volr quintile by coin"] = lo.groupby("coin").apply(tday)
    out["lowest volr quintile by day sign"] = lo.assign(up=lo.ret1 > 0).groupby("up").apply(tday)
    # clv graded: short side only (clv>0)
    y = ca[ca.clv > 0].copy()
    zc = (y.clv - y.clv.mean())/y.clv.std()
    out["graded clv on clv>0"] = tday(y.assign(p=zc*y["sg"]), "p")
    out["clv>0 by clv half"] = y.assign(q=y.clv > y.clv.median()).groupby("q").apply(tday)
    return out
