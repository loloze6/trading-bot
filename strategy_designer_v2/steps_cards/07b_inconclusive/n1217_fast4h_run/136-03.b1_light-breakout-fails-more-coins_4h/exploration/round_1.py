def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        rets = []
        for w, b in wins.items():
            c = b["close"].values
            for h in (1,2,3,6,12):
                pass
            r3 = c[3::3] / c[:-3:3][:len(c[3::3])] - 1
            rets.extend(list(r3))
        drift[coin] = np.nanmean(rets); usual[coin] = np.nanstd(rets)
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; v = b["volume"].values
            n = len(b)
            prevhi = pd.Series(hi).shift(1).rolling(6).max().values
            vm = pd.Series(v).shift(1).rolling(30).mean().values
            vr = v / vm
            brk = (c > prevhi)
            ts = pd.to_datetime(b["timestamp"])
            for t in range(n):
                if not brk[t] or np.isnan(vr[t]): continue
                d = {"coin": coin, "win": w, "t": t, "cell3": t // 3, "vr": vr[t],
                     "dist": c[t]/prevhi[t]-1,
                     "trend": b["regime_trend"].iat[t], "agit": b["regime_agitation"].iat[t],
                     "day": ts.iat[t].floor("D"), "year": ts.iat[t].year, "hour": ts.iat[t].hour,
                     "fc": b["forecast"].iat[t]}
                for h in (1,2,3,6,12):
                    d[f"r{h}"] = c[t+h]/c[t]-1 if t+h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    df["dr"] = df["coin"].map(drift)
    # one case per 3-bar cell
    df = df.sort_values(["coin","win","t"])
    one = df.groupby(["coin","win","cell3"]).head(1).copy()
    one["u3"] = -(one["r3"] - one["dr"])  # short-signed unusual move
    def tday(s, days):
        g = pd.DataFrame({"x": s.values, "d": days.values}).dropna()
        m = g["x"].mean(); dev = (g["x"]-m).groupby(g["d"]).sum()
        G = len(dev); se = np.sqrt((dev**2).sum()*G/(G-1))/len(g)
        return pd.Series({"n": len(g), "days": G, "mean_pct": m*100, "t": m/se})
    out = {}
    light = one[one["vr"] < 1]; heavy = one[one["vr"] >= 1]
    out["light vs heavy (short-signed 3bar unusual)"] = pd.DataFrame({"light": tday(light["u3"], light["day"]), "heavy": tday(heavy["u3"], heavy["day"])}).T
    one["vrq"] = pd.qcut(one["vr"], 8, labels=False)
    out["by vr octile (all breakouts)"] = one.groupby("vrq").apply(lambda g: pd.concat([tday(g["u3"], g["day"]), pd.Series({"vr_med": g["vr"].median()})]))
    for h in (1,2,6,12):
        light_h = light.copy()
        light_h["u"] = -(light_h[f"r{h}"] - light_h["dr"]*h/3)
        out[f"light horizon {h} bars"] = tday(light_h["u"], light_h["day"])
    out["light by trend"] = light.groupby("trend").apply(lambda g: tday(g["u3"], g["day"]))
    out["light by agit"] = light.groupby("agit").apply(lambda g: tday(g["u3"], g["day"]))
    out["light by trend x agit"] = light.groupby(["trend","agit"]).apply(lambda g: tday(g["u3"], g["day"]))
    out["light by coin"] = light.groupby("coin").apply(lambda g: tday(g["u3"], g["day"]))
    out["light by year"] = light.groupby("year").apply(lambda g: tday(g["u3"], g["day"]))
    light = light.copy(); light["dq"] = pd.qcut(light["dist"], 4, labels=False)
    out["light by breakout distance quartile"] = light.groupby("dq").apply(lambda g: pd.concat([tday(g["u3"], g["day"]), pd.Series({"dist_med_pct": g["dist"].median()*100})]))
    out["light by hour"] = light.groupby("hour").apply(lambda g: tday(g["u3"], g["day"]))
    return out
