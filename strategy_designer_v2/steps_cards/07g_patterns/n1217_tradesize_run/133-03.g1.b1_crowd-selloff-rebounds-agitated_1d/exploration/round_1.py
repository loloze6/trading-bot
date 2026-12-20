def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r = c.pct_change()
            vol = r.rolling(30, min_periods=20).std()
            tc = b["trade_count"].astype(float)
            sz = b["volume"] / tc.replace(0, np.nan)
            cr = tc / tc.shift(1).rolling(30, min_periods=20).mean()
            sr = sz / sz.shift(1).rolling(30, min_periods=20).mean()
            z = r / vol.shift(1)
            n = len(b)
            for h in (1, 2, 5):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["z"] = z; b["cr"] = cr; b["sr"] = sr; b["r"] = r
            b["vol"] = vol
            b["r5"] = c / c.shift(5) - 1
            b["z5"] = b["r5"] / (vol.shift(1) * np.sqrt(5))
            b["pos"] = np.arange(n)
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["fc"] = b["forecast"]
            rows.append(b[["coin","win","pos","z","cr","sr","r","vol","z5","f1","f2","f5","wd","fc",
                           "regime_trend","regime_agitation","postRebalance_current_allocation"]])
    d = pd.concat(rows, ignore_index=True)
    # drift per coin, per horizon on grid
    for h in (2, 5):
        g = d[d.pos % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        d[f"u{h}"] = d[f"f{h}"] - d["coin"].map(drift)
    out = {}
    g2 = d[(d.pos % 2 == 0)].dropna(subset=["u2","z","cr","sr"])
    def summ(df, key, col="u2"):
        s = df.groupby(key)[col].agg(["mean","count","std"])
        s["t"] = s["mean"]/(s["std"]/np.sqrt(s["count"]))
        return s.round(4)
    g2 = g2.copy()
    g2["zb"] = pd.cut(g2.z, [-99,-2,-1,-0.3,0.3,1,2,99])
    out["u2 by day move z (all regimes)"] = summ(g2, "zb")
    g2["reg"] = g2.regime_trend + "_" + g2.regime_agitation
    out["u2 by z x agitation"] = summ(g2, ["regime_agitation","zb"])
    g2["crb"] = pd.qcut(g2.cr, 4, labels=False); g2["srb"] = pd.qcut(g2.sr, 4, labels=False)
    out["u2 by count quartile x sign of move"] = summ(g2.assign(dn=g2.z<0), ["dn","crb"])
    out["u2 by size quartile x sign of move"] = summ(g2.assign(dn=g2.z<0), ["dn","srb"])
    out["u2 by regime"] = summ(g2, "reg")
    out["u2 by weekday"] = summ(g2, "wd")
    g5 = d[(d.pos % 5 == 0)].dropna(subset=["u5","z5"]).copy()
    g5["z5b"] = pd.cut(g5.z5, [-99,-1.5,-0.5,0.5,1.5,99])
    out["u5 by 5day move z x agitation"] = summ(g5, ["regime_agitation","z5b"], "u5")
    g5["vb"] = pd.qcut(g5.vol, 3, labels=False)
    out["u5 by vol tercile x 5d move sign"] = summ(g5.assign(dn=g5.z5<0), ["vb","dn"], "u5")
    # forecast buckets on active
    act = g2[g2.fc > 0].copy()
    act["fb"] = pd.qcut(act.fc, 4, labels=False, duplicates="drop")
    out["u2 by forecast quartile (fc>0)"] = summ(act, "fb")
    # down days without crowd condition in agitated
    ag = g2[(g2.regime_agitation=="agitated") & (g2.z < -1)]
    out["agitated z<-1: crowd vs not"] = summ(ag.assign(crowd=(ag.cr>1)&(ag.sr<1)), "crowd")
    out["coins/windows"] = d.groupby("coin").win.nunique()
    return out
