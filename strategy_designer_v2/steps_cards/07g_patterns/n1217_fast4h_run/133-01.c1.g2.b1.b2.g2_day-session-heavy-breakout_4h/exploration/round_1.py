def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        rets = []
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            idx = np.arange(0, len(b) - H, H)
            rets.append(c[idx + H] / c[idx] - 1)
        r = np.concatenate(rets) if rets else np.array([])
        drift[coin] = (np.nanmean(r), np.nanstd(r))
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            ts = pd.to_datetime(b["timestamp"])
            ph = b["high"].shift(1).rolling(6).max()
            pl = b["low"].shift(1).rolling(6).min()
            vm = b["volume"].shift(1).rolling(30).mean()
            b["vr"] = b["volume"] / vm
            b["up_close"] = (b["close"] / ph - 1)
            b["dn_close"] = (b["close"] / pl - 1)
            b["up_pierce"] = b["high"] / ph - 1
            b["dn_pierce"] = b["low"] / pl - 1
            b["fwd"] = b["close"].shift(-H) / b["close"] - 1
            b["hour"] = ts.dt.hour
            b["day"] = ts.dt.floor("D")
            b["year"] = ts.dt.year
            b["ret1"] = b["close"] / b["close"].shift(1) - 1
            b["coin"] = coin; b["win"] = w
            g = b.iloc[np.arange(0, len(b), H)]
            rows.append(g[["coin","win","hour","day","year","vr","up_close","dn_close","up_pierce","dn_pierce","fwd","ret1","regime_trend","regime_agitation","forecast"]])
    d = pd.concat(rows).dropna(subset=["fwd","vr","up_close","dn_close"])
    d["mu"] = d["coin"].map(lambda c: drift[c][0]); d["sd"] = d["coin"].map(lambda c: drift[c][1])
    d["ex"] = d["fwd"] - d["mu"]
    d["reg"] = d["regime_trend"] + " " + d["regime_agitation"]

    def summ(sub, sign=1):
        if len(sub) < 10: return pd.Series({"n": len(sub), "mean%": np.nan, "t": np.nan, "days": 0})
        x = sign * sub["ex"]
        s = x.groupby(sub["day"]).sum()
        G = len(s); m = x.mean()
        dev = (sign*sub["ex"] - m).groupby(sub["day"]).sum()
        se = np.sqrt((dev**2).sum() * G/(G-1)) / len(x)
        return pd.Series({"n": len(x), "mean%": 100*m, "t": m/se, "days": G})

    out = {}
    heavy = d["vr"] > 1
    ev = {
     "up break heavy": (d["up_close"] > 0) & heavy,
     "up break light": (d["up_close"] > 0) & ~heavy,
     "dn break heavy": (d["dn_close"] < 0) & heavy,
     "dn break light": (d["dn_close"] < 0) & ~heavy,
     "up sweep reclaim heavy": (d["up_pierce"] > 0) & (d["up_close"] <= 0) & heavy,
     "up sweep reclaim light": (d["up_pierce"] > 0) & (d["up_close"] <= 0) & ~heavy,
     "dn sweep reclaim heavy": (d["dn_pierce"] < 0) & (d["dn_close"] >= 0) & heavy,
     "dn sweep reclaim light": (d["dn_pierce"] < 0) & (d["dn_close"] >= 0) & ~heavy,
     "all": d["vr"] > 0,
    }
    out["events (long sign, ex%)"] = pd.DataFrame({k: summ(d[m]) for k, m in ev.items()}).T
    # by hour
    for k in ["up break heavy","dn break heavy","dn sweep reclaim heavy","up sweep reclaim heavy"]:
        sub = d[ev[k]]
        out[k+" by hour"] = sub.groupby("hour").apply(summ)
    # by regime
    for k in ["up break heavy","dn break heavy","dn sweep reclaim heavy","up sweep reclaim heavy"]:
        sub = d[ev[k]]
        out[k+" by regime"] = sub.groupby("reg").apply(summ)
    # graded: dn break heavy by vr quintile and depth quintile
    sub = d[ev["dn break heavy"]].copy()
    sub["vq"] = pd.qcut(sub["vr"], 4, labels=False, duplicates="drop")
    sub["dq"] = pd.qcut(sub["dn_close"]/sub["sd"], 4, labels=False, duplicates="drop")
    out["dn break heavy by vol quartile"] = sub.groupby("vq").apply(summ)
    out["dn break heavy by depth quartile (0 deepest)"] = sub.groupby("dq").apply(summ)
    # large 1-bar moves scaled
    d["z1"] = d["ret1"] / (d["sd"]/np.sqrt(3))
    d["zq"] = pd.qcut(d["z1"], 10, labels=False, duplicates="drop")
    out["after 1-bar move decile"] = d.groupby("zq").apply(summ)
    out["by year all"] = d.groupby("year").apply(summ)
    return out
