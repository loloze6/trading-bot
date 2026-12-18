def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            if len(b) < 200: continue
            lc = np.log(b["close"].astype(float))
            lmr = np.log1p(b["market_return"].astype(float))
            r1 = lc.diff()
            rel1 = r1 - lmr
            rel3 = rel1.rolling(3).sum()
            rel24 = rel1.rolling(24).sum()
            mk = lmr.cumsum()
            vol = rel1.rolling(24*7).std()
            d = {"coin": coin, "w": w}
            idx = np.arange(0, len(b), 6)
            ts = pd.to_datetime(b["timestamp"])
            d["day"] = ts.dt.floor("D").values[idx]
            d["rel1"] = rel1.values[idx]; d["rel3"] = rel3.values[idx]; d["rel24"] = rel24.values[idx]
            d["z1"] = (rel1 / vol).values[idx]
            d["z24"] = (rel24 / (vol*np.sqrt(24))).values[idx]
            for h in [1, 3, 6, 12, 24]:
                d["frel%d" % h] = ((lc.shift(-h) - lc) - (mk.shift(-h) - mk)).values[idx]
                d["fabs%d" % h] = (lc.shift(-h) - lc).values[idx]
            d["trend"] = b["regime_trend"].values[idx]; d["agit"] = b["regime_agitation"].values[idx]
            rows.append(pd.DataFrame(d))
    df = pd.concat(rows).dropna(subset=["rel1", "frel6", "z1", "z24"])
    for c in [c for c in df.columns if c.startswith("f")]:
        df[c + "x"] = df[c] - df.groupby("coin")[c].transform("mean")
    def tcl(x, days):
        x = pd.Series(np.asarray(x)); dd = pd.Series(np.asarray(days))
        dev = x - x.mean(); s = dev.groupby(dd).sum(); D = len(s)
        se = np.sqrt(D/(D-1)*(s**2).sum())/len(x)
        return x.mean()/se
    g = pd.qcut(df["z1"], 10, labels=False)
    r = {}
    for k in range(10):
        m = g == k; sub = df[m]
        row = {"z1_lo": sub["z1"].min(), "z1_hi": sub["z1"].max(), "n": m.sum()}
        for h in [1, 3, 6, 12, 24]:
            row["rel%d_bps" % h] = sub["frel%dx" % h].mean()*1e4
        row["t_rel6"] = tcl(sub["frel6x"], sub["day"])
        row["abs6_bps"] = sub["fabs6x"].mean()*1e4
        row["t_abs6"] = tcl(sub["fabs6x"], sub["day"])
        r[k] = row
    out["deciles z1 (last hour vs market, scaled)"] = pd.DataFrame(r).T
    # signed (contrarian) move in z1 extreme deciles: sign = -sign(z1), by regime/window
    ext = df[(g == 0) | (g == 9)].copy()
    ext["s6"] = -np.sign(ext["z1"]) * ext["frel6x"]
    ext["sa6"] = -np.sign(ext["z1"]) * ext["fabs6x"]
    def agg(key):
        return ext.groupby(key).apply(lambda x: pd.Series({"n": len(x), "rel6_bps": x["s6"].mean()*1e4,
            "t": tcl(x["s6"], x["day"]) if len(x) > 30 else np.nan, "abs6_bps": x["sa6"].mean()*1e4,
            "t_abs": tcl(x["sa6"], x["day"]) if len(x) > 30 else np.nan}))
    out["extreme z1 contrarian by trend"] = agg("trend")
    out["extreme z1 contrarian by agit"] = agg("agit")
    out["extreme z1 contrarian by window"] = agg("w")
    out["extreme z1 contrarian by coin"] = agg("coin")
    # by side
    ext["side"] = np.where(ext["z1"] < 0, "lag_hour(long)", "lead_hour(short)")
    out["extreme z1 by side"] = agg("side")
    # 24h relative momentum graded by z24, by trend
    g24 = pd.qcut(df["z24"], 5, labels=False)
    df["g24"] = g24
    out["z24 quintile x trend rel6 bps"] = df.groupby(["trend", "g24"])["frel6x"].mean().unstack()*1e4
    out["z24 quintile rel24 bps"] = df.groupby("g24")["frel24x"].mean()*1e4
    return out
