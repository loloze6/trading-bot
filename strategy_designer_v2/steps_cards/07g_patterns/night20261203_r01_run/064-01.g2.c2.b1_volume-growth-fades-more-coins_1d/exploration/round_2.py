def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            b["w"] = w; b["coin"] = coin; b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in (5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["r1"] = c / c.shift(1) - 1
            b["r3"] = c / c.shift(3) - 1
            b["nearhi"] = c / b["high"].rolling(20).max() - 1
            lr = np.log(c).diff()
            b["vol20"] = lr.rolling(20).std()
            b["vol20rel"] = b["vol20"] / lr.rolling(90).std()
            b["vlr"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    feats = ["r1", "r3", "nearhi", "vol20", "vol20rel", "vlr"]
    res = []; rob = []
    for reg in ("ra", "rc"):
        for h in (5, 10, 20):
            for f in feats:
                ts = []; ns = []; lows = []
                for off in range(h):
                    sub = df[((df.pos - off) % h == 0)]
                    drift = sub.groupby("coin")[f"f{h}"].mean()
                    g = sub[sub[reg]].copy()
                    g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
                    s = g[[f, "ex", "day", f"f{h}"]].dropna()
                    if len(s) < 15: continue
                    z = (s[f] - s[f].mean()) / s[f].std()
                    s["p"] = z * s["ex"]
                    pdays = s.groupby("day")["p"].sum()
                    t = pdays.mean() / (pdays.std(ddof=1) / np.sqrt(len(pdays)))
                    ts.append(t); ns.append(len(s))
                    q = pd.qcut(s[f].rank(method="first"), 3, labels=False)
                    lows.append(s[q == 0][f"f{h}"].mean())
                if ts:
                    res.append(dict(reg=reg, h=h, feat=f, n_avg=int(np.mean(ns)), t_mean=round(np.mean(ts), 2),
                                    t_min=round(np.min(ts), 2), t_max=round(np.max(ts), 2),
                                    share_pos=round(np.mean(np.array(ts) > 0), 2),
                                    lowTerc_total_pct=round(np.nanmean(lows) * 100, 2)))
    out["day-clustered t of z(feat)*excess, across grid offsets"] = pd.DataFrame(res)
    # robustness of r3 and vol20 at h5 in RA by coin and by window group
    h = 5
    for f in ("r3", "vol20", "nearhi"):
        acc = []
        for off in range(h):
            sub = df[((df.pos - off) % h == 0)]
            drift = sub.groupby("coin")[f"f{h}"].mean()
            g = sub[sub.ra].copy()
            g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
            acc.append(g[[f, "ex", "coin", "w"]].dropna())
        a = pd.concat(acc)
        a["wn"] = a["w"].str[1:].astype(int)
        a["wg"] = pd.cut(a["wn"], [0, 7, 14, 18], labels=["w1-7", "w8-14", "w15-18"])
        bc = a.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "corr": x[f].corr(x["ex"])}))
        bw = a.groupby("wg").apply(lambda x: pd.Series({"n": len(x), "corr": x[f].corr(x["ex"])}))
        out[f"h5 {f} corr by coin (all offsets pooled)"] = bc.round(3)
        out[f"h5 {f} corr by window group"] = bw.round(3)
    return out
