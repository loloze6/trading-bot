def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; v = df["volume"]
            vr = np.log(v / v.shift(1).rolling(30, min_periods=30).mean())
            r1 = c / c.shift(1) - 1
            sw = r1.rolling(20, min_periods=20).std()
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            for i in range(len(df)):
                rows.append(dict(coin=coin, w=w, i=i, n=len(df), ts=df["timestamp"].iloc[i],
                                 year=str(df["timestamp"].iloc[i])[:4], rc=bool(rc.iloc[i]),
                                 vr=vr.iloc[i], r1=r1.iloc[i], z=r1.iloc[i] / sw.iloc[i] if sw.iloc[i] > 0 else np.nan,
                                 **{f"f{h}": (c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]) if i + h < len(df) else np.nan for h in H}))
    A = pd.DataFrame(rows)
    A = A[A.rc & A.vr.notna() & A.r1.notna()]
    def cases(sub, h):
        sub = sub[sub[f"f{h}"].notna()].copy()
        sub["cell"] = sub.i // h
        return sub.sort_values("i").groupby(["coin", "w", "cell"]).head(1)
    def summ(sub, h):
        s = cases(sub, h)
        x = s[f"f{h}"]
        d = s.groupby("ts")[f"f{h}"].mean()
        t = d.mean() / (d.std() / np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series(dict(n=len(x), days=len(d), mean_pct=100 * x.mean(), t=t))
    up = A[A.r1 > 0]; dn = A[A.r1 < 0]
    groups = {"all rc": A, "up": up, "up thin": up[up.vr < 0], "up heavy": up[up.vr >= 0],
              "down": dn, "down thin": dn[dn.vr < 0], "down heavy": dn[dn.vr >= 0]}
    out = {}
    tab = []
    for g, s in groups.items():
        for h in H:
            r = summ(s, h); r["group"] = g; r["h"] = h; tab.append(r)
    out["unusual move long-direction by group/horizon"] = pd.DataFrame(tab).set_index(["group", "h"])
    # quintiles of vr among up days, 5d and 10d
    u = up.copy(); u["vq"] = pd.qcut(u.vr, 5, labels=False)
    tab = []
    for q in range(5):
        for h in [3, 5, 10]:
            r = summ(u[u.vq == q], h); r["vq"] = q; r["h"] = h; r["vr_mean"] = u[u.vq == q].vr.mean(); tab.append(r)
    out["up days by volume quintile (0=thinnest)"] = pd.DataFrame(tab).set_index(["vq", "h"])
    u["zq"] = pd.qcut(u.z, 4, labels=False)
    tab = []
    for q in range(4):
        for vt in [True, False]:
            r = summ(u[(u.zq == q) & ((u.vr < 0) == vt)], 5); r["zq"] = q; r["thin"] = vt; tab.append(r)
    out["up days by rise size quartile x thin, 5d"] = pd.DataFrame(tab).set_index(["zq", "thin"])
    th = up[up.vr < 0]
    out["thin up 5d by coin"] = pd.DataFrame({c: summ(th[th.coin == c], 5) for c in th.coin.unique()}).T
    out["thin up 5d by year"] = pd.DataFrame({y: summ(th[th.year == y], 5) for y in sorted(th.year.unique())}).T
    out["corr vr vs f5 up days (spearman)"] = str(stats.spearmanr(up.vr, up.f5, nan_policy="omit"))
    return out
