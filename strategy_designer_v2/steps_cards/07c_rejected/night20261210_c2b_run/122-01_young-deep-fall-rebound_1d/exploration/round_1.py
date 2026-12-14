def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    # drift per coin per horizon: non-overlapping grid over all windows
    for coin, ws in data["bars"].items():
        for h in H:
            rr = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rr) if rr else np.nan
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            hi = c.rolling(90, min_periods=20).max()
            # days since the high
            age = np.full(len(c), np.nan)
            vals = c.values
            for i in range(len(c)):
                lo = max(0, i - 89)
                seg = vals[lo:i + 1]
                j = int(np.argmax(seg[::-1] == seg.max()))
                age[i] = j
            depth = (1 - c / hi) / sd30
            ret3 = c / c.shift(3) - 1
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    rows.append(dict(coin=coin, w=w, h=h, fa=bool(fa.iloc[i]), fc=b["forecast"].iloc[i],
                                     depth=depth.iloc[i], age=age[i], r3=ret3.iloc[i] / sd30.iloc[i] if sd30.iloc[i] else np.nan,
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     ex=vals[i + h] / vals[i] - 1 - drift[(coin, h)],
                                     tot=vals[i + h] / vals[i] - 1, day=str(b["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows)
    out = {}
    def summ(g):
        n = len(g); m = g["ex"].mean()
        t = m / (g["ex"].std() / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"n": n, "mean_ex": m, "t": t, "mean_tot": g["tot"].mean()})
    fa = d[d.fa]
    out["fa_vs_not_by_h"] = d.groupby(["h", "fa"]).apply(summ)
    f = fa.dropna(subset=["depth", "age"]).copy()
    f["dq"] = f.groupby("h")["depth"].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=["shallow", "mid", "deep"]))
    f["ag"] = pd.cut(f["age"], [-1, 5, 15, 40, 100], labels=["0-5", "6-15", "16-40", "41+"])
    out["fa_depth_by_h"] = f.groupby(["h", "dq"]).apply(summ)
    out["fa_age_by_h"] = f.groupby(["h", "ag"]).apply(summ)
    f5 = f[f.h.isin([3, 5])]
    out["fa_depth_x_age_h3h5"] = f5.groupby(["h", "dq", "ag"]).apply(summ)
    f["r3q"] = f.groupby("h")["r3"].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=["fell3d", "mid", "rose3d"]))
    out["fa_3day_move_by_h"] = f.groupby(["h", "r3q"]).apply(summ)
    out["fa_h5_by_coin"] = f[f.h == 5].groupby("coin").apply(summ)
    out["fa_h5_by_year"] = f[f.h == 5].groupby("year").apply(summ)
    g = f[f.h == 5]
    out["fa_h5_spearman_depth_age_r3"] = pd.Series({k: stats.spearmanr(g[k], g["ex"], nan_policy="omit")[0] for k in ["depth", "age", "r3", "fc"]})
    return out
