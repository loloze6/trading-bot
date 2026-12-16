def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [2, 3, 5]
    rows = []
    for coin, wins in bars.items():
        drift = {}
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[h] = np.mean(rs)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; v = df["volume"]
            vr = np.log(v / v.shift(1).rolling(30, min_periods=30).mean())
            r1 = c / c.shift(1) - 1
            sw = r1.rolling(20, min_periods=20).std()
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            wn = int(w[1:])
            for i in range(len(df)):
                if not rc.iloc[i] or not (r1.iloc[i] > 0) or pd.isna(vr.iloc[i]): continue
                d = dict(coin=coin, w=w, half="w1-9" if wn <= 9 else "w10-18", i=i, ts=df["timestamp"].iloc[i],
                         vr=vr.iloc[i], z=r1.iloc[i] / sw.iloc[i] if sw.iloc[i] > 0 else np.nan)
                for h in H:
                    d[f"f{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[h]) if i + h < len(df) else np.nan
                rows.append(d)
    U = pd.DataFrame(rows)
    def cases(sub, h):
        sub = sub[sub[f"f{h}"].notna()].copy(); sub["cell"] = sub.i // h
        return sub.sort_values("i").groupby(["coin", "w", "cell"]).head(1)
    def tday(s, col):
        d = s.groupby("ts")[col].mean()
        return pd.Series(dict(n=len(s), days=len(d), mean_pct=100 * d.mean(), t=d.mean() / (d.std() / np.sqrt(len(d)))))
    out = {}
    # slope of f on vr, day-pooled: per-day mean of (vr - mean vr)*f
    tab = []
    for h in H:
        s = cases(U, h)
        s["xc"] = s.vr - s.vr.mean()
        s["p"] = s.xc * s[f"f{h}"]
        r = tday(s, "p"); r["slope"] = (s.xc * s[f"f{h}"]).sum() / (s.xc ** 2).sum(); r["h"] = h; tab.append(r)
    out["slope of long unusual move on log vol ratio, up days (t of cov, day-pooled)"] = pd.DataFrame(tab).set_index("h")
    # terciles of vr, thin side only, 2/3/5 days, by half
    tab = []
    for h in H:
        s = cases(U, h)
        s["vt"] = pd.qcut(s.vr, 3, labels=["thin", "mid", "heavy"])
        for half in ["w1-9", "w10-18", "all"]:
            ss = s if half == "all" else s[s.half == half]
            for g in ["thin", "mid", "heavy"]:
                r = tday(ss[ss.vt == g], f"f{h}"); r["h"] = h; r["half"] = half; r["g"] = g; tab.append(r)
    out["up days, vol tercile x window half (long dir)"] = pd.DataFrame(tab).set_index(["h", "half", "g"])
    # thin and small rise combined
    tab = []
    for h in H:
        s = cases(U, h)
        s["thinsmall"] = (s.vr < s.vr.median()) & (s.z < s.z.median())
        for g in [True, False]:
            r = tday(s[s.thinsmall == g], f"f{h}"); r["h"] = h; r["thin&small"] = g; tab.append(r)
    out["thin&small up days vs rest"] = pd.DataFrame(tab).set_index(["h", "thin&small"])
    return out
