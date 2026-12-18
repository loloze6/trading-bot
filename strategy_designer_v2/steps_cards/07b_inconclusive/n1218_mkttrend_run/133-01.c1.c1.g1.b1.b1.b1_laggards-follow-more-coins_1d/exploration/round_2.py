import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    H = (3, 5)
    def drift(coin, h):
        rs = []
        for w, df in bars[coin].items():
            c = df["close"].values
            idx = np.arange(0, len(c) - h, h)
            rs.extend(c[idx + h] / c[idx] - 1)
        return np.nanmean(rs) if rs else np.nan
    rows = []
    for coin, wins in bars.items():
        d = {h: drift(coin, h) for h in H}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values.astype(float)
            oc = df[[k for k in df.columns if k.startswith("other_close_")]].values.astype(float)
            n = len(c)
            # market 3-day move series for standardisation
            mk = np.full(n, np.nan)
            for i in range(3, n):
                om = np.log(oc[i] / oc[i - 3]); om = om[np.isfinite(om)]
                if len(om): mk[i] = om.mean()
            for i in range(0, n, 3):
                if i < 3 or df["regime_trend"].iloc[i] != "rising" or not np.isfinite(mk[i]) or mk[i] == 0:
                    continue
                s = np.sign(mk[i])
                gap = (np.log(c[i] / c[i - 3]) - mk[i]) * s
                past = np.abs(mk[max(3, i - 60):i]); past = past[np.isfinite(past)]
                z = abs(mk[i]) / past.mean() if len(past) >= 20 else np.nan
                r = {"day": str(df["timestamp"].iloc[i])[:10], "lag": "laggard" if gap < 0 else "leader",
                     "z": z, "agit": df["regime_agitation"].iloc[i], "side": "long" if s > 0 else "short"}
                for h in H:
                    if i + h < n:
                        r[f"u{h}"] = s * (c[i + h] / c[i] - 1 - d[h])
                        fo = np.log(oc[i + h] / oc[i]); fo = fo[np.isfinite(fo)]
                        if len(fo):
                            r[f"mf{h}"] = s * fo.mean()
                            r[f"rel{h}"] = s * np.log(c[i + h] / c[i]) - s * fo.mean()
                rows.append(r)
    X = pd.DataFrame(rows)
    def summ(g, col):
        x = g[["day", col]].dropna()
        if len(x) < 5: return pd.Series({"n": len(x), "days": np.nan, "mean%": np.nan, "t": np.nan})
        m = x[col].mean()
        cnt = x.groupby("day")[col].count(); ds = x.groupby("day")[col].sum()
        D = len(ds)
        se = np.sqrt(((ds - m * cnt) ** 2).sum() * D / (D - 1)) / len(x)
        return pd.Series({"n": len(x), "days": D, "mean%": 100 * m, "t": m / se})
    out = {}
    tab = {}
    for lag, g in X.groupby("lag"):
        for col in ("u3", "u5", "mf3", "rel3", "rel5"):
            tab[(lag, col)] = summ(g, col)
    out["lag_vs_leader"] = pd.DataFrame(tab).T
    X["zq"] = pd.qcut(X["z"], 4, labels=False, duplicates="drop")
    t2 = {}
    for (lag, q), g in X.groupby(["lag", "zq"]):
        t2[(lag, q, "u3")] = summ(g, "u3"); t2[(lag, q, "rel3")] = summ(g, "rel3")
    out["by_z_quartile"] = pd.DataFrame(t2).T
    t3 = {}
    for (lag, a), g in X.groupby(["lag", "agit"]):
        t3[(lag, a, "u3")] = summ(g, "u3"); t3[(lag, a, "u5")] = summ(g, "u5")
    out["by_agit"] = pd.DataFrame(t3).T
    t4 = {}
    for (lag, s), g in X.groupby(["lag", "side"]):
        t4[(lag, s, "u3")] = summ(g, "u3"); t4[(lag, s, "rel3")] = summ(g, "rel3")
    out["by_side"] = pd.DataFrame(t4).T
    return out
