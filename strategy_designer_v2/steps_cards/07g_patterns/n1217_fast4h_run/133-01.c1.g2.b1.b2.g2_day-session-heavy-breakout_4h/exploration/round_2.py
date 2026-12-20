def explore(data):
    import numpy as np, pandas as pd
    H = 3
    drift = {}
    for coin, ws in data["bars"].items():
        rets = []
        for w, b in ws.items():
            c = b["close"].values
            idx = np.arange(0, len(b) - H, H)
            rets.append(c[idx + H] / c[idx] - 1)
        r = np.concatenate(rets)
        drift[coin] = (np.nanmean(r), np.nanstd(r))
    allrows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            ts = pd.to_datetime(b["timestamp"])
            ph = b["high"].shift(1).rolling(6).max()
            pl = b["low"].shift(1).rolling(6).min()
            vm = b["volume"].shift(1).rolling(30).mean()
            b["vr"] = b["volume"] / vm
            b["up_close"] = b["close"] / ph - 1
            b["dn_close"] = b["close"] / pl - 1
            b["fwd"] = b["close"].shift(-H) / b["close"] - 1
            b["ret1"] = b["close"] / b["close"].shift(1) - 1
            b["hour"] = ts.dt.hour; b["day"] = ts.dt.floor("D"); b["year"] = ts.dt.year
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            allrows.append(b[["coin","win","pos","hour","day","year","vr","up_close","dn_close","fwd","ret1","regime_trend","regime_agitation"]])
    D = pd.concat(allrows).dropna(subset=["fwd","vr","up_close","dn_close"])
    D["mu"] = D["coin"].map(lambda c: drift[c][0]); D["sd"] = D["coin"].map(lambda c: drift[c][1])
    D["ex"] = D["fwd"] - D["mu"]
    D["exs"] = D["ex"] / D["sd"]

    def summ(sub, sign=1):
        if len(sub) < 10: return pd.Series({"n": len(sub), "mean%": np.nan, "t": np.nan, "days": 0})
        x = sign * sub["ex"]; m = x.mean()
        dev = (x - m).groupby(sub["day"]).sum(); G = len(dev)
        se = np.sqrt((dev**2).sum() * G/(G-1)) / len(x)
        return pd.Series({"n": len(x), "mean%": 100*m, "t": m/se, "days": G})

    out = {}
    res = {}
    for off in range(3):
        d = D[(D["pos"] - off) % H == 0]
        dn = d[(d["dn_close"] < 0) & (d["vr"] > 1)].copy()
        dn["vq"] = pd.qcut(dn["vr"], 4, labels=False, duplicates="drop")
        for q, g in dn.groupby("vq"):
            res[(off, q)] = summ(g)
        # slope of ex on log vr within dn heavy
        x = np.log(dn["vr"]); y = dn["ex"]
        out[f"off{off} dn heavy slope ex on log vr (x1000)"] = float(1000*np.polyfit(x, y, 1)[0])
    out["dn break heavy vol quartile by grid offset"] = pd.DataFrame(res).T
    # pooled across offsets (overlapping, for hour/regime shape only)
    d = D[(D["pos"]) % H == 0]
    dn = d[(d["dn_close"] < 0) & (d["vr"] > 1)].copy()
    dn["vq"] = pd.qcut(dn["vr"], 4, labels=False, duplicates="drop")
    top = dn[dn["vq"] == 3]
    out["dn heavy top vol quartile by trend"] = top.groupby("regime_trend").apply(summ)
    out["dn heavy top vol quartile by agitation"] = top.groupby("regime_agitation").apply(summ)
    out["dn heavy top vol quartile by year"] = top.groupby("year").apply(summ)
    out["dn heavy top vol quartile by coin"] = top.groupby("coin").apply(summ)
    # all bars: heavy-volume down bars (no break needed) graded by vr
    dd = d[(d["ret1"] < 0)].copy()
    dd["vq"] = pd.qcut(dd["vr"], 5, labels=False, duplicates="drop")
    out["down bars by vol quintile"] = dd.groupby("vq").apply(summ)
    uu = d[(d["ret1"] > 0)].copy()
    uu["vq"] = pd.qcut(uu["vr"], 5, labels=False, duplicates="drop")
    out["up bars by vol quintile"] = uu.groupby("vq").apply(summ)
    return out
