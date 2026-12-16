def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [2, 5, 10, 20, 30]
    drift = {}
    for c, ws in bars.items():
        for h in H:
            r = []
            for w, b in ws.items():
                cl = b["close"].values
                for i in range(0, len(cl) - h, h):
                    r.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(r) if r else np.nan
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values; lo = b["low"].values; hi = b["high"].values
            n = len(b)
            prevmin = pd.Series(lo).shift(1).rolling(20).min().values
            prevmax = pd.Series(hi).shift(1).rolling(20).max().values
            brk = cl < prevmin
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            fc = b["forecast"].values
            last = -1
            for i in range(n):
                if brk[i]:
                    d = i - last if last >= 0 else np.nan
                    if rc[i]:
                        rec = {"coin": c, "win": w, "i": i, "drought": d,
                               "first_in_run": (last != i - 1),
                               "depth": cl[i] / prevmin[i] - 1,
                               "range20": prevmax[i] / prevmin[i] - 1,
                               "ret20past": cl[i] / cl[i - 20] - 1 if i >= 20 else np.nan,
                               "fc": fc[i],
                               "rc_after20": rc[min(i + 20, n - 1)]}
                        for h in H:
                            rec[f"x{h}"] = -(cl[i + h] / cl[i] - 1 - drift[(c, h)]) if i + h < n else np.nan
                        rows.append(rec)
                    last = i
    df = pd.DataFrame(rows)
    out = {}
    def summ(g):
        res = {}
        for h in H:
            x = g[f"x{h}"].dropna()
            res[f"m{h}"] = x.mean()
            res[f"t{h}"] = stats.ttest_1samp(x, 0).statistic if len(x) > 2 else np.nan
        res["n"] = len(g)
        return pd.Series(res)
    out["all_rc_breaks"] = summ(df)
    out["first_break_of_run"] = summ(df[df.first_in_run])
    out["repeat_break_in_run"] = summ(df[~df.first_in_run])
    out["by_coin_all"] = df.groupby("coin").apply(summ)
    for v in ["drought", "depth", "range20", "ret20past", "fc"]:
        s = df[[v, "x20"]].dropna()
        out[f"spearman_{v}_x20"] = f"{s.corr(method='spearman').iloc[0,1]:.3f} (n {len(s)})"
        s = df[[v, "x30"]].dropna()
        out[f"spearman_{v}_x30"] = f"{s.corr(method='spearman').iloc[0,1]:.3f} (n {len(s)})"
    f = df[df.first_in_run].copy()
    f["dq"] = pd.qcut(f["drought"].rank(method="first"), 2, labels=["short", "long"])
    out["first_by_drought_half"] = f.groupby("dq").apply(summ)
    f["rq"] = pd.qcut(f["range20"].rank(method="first"), 2, labels=["narrow", "wide"])
    out["first_by_range_half"] = f.groupby("rq").apply(summ)
    out["share_fc_nonzero"] = (df.fc != 0).mean()
    return out
