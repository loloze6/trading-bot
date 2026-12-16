def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    H = [1, 3, 5]
    # drift per coin per horizon: non-overlapping over all windows
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs += list(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            o, hi, lo, cl, v = b["open"], b["high"], b["low"], b["close"], b["volume"]
            r = cl.pct_change()
            sd = r.rolling(20, min_periods=15).std()
            rng = (hi - lo)
            f = pd.DataFrame({
                "pos": np.arange(len(b)),
                "r1s": r / sd,
                "cloc": (cl - lo) / rng.replace(0, np.nan),
                "body": (cl - o) / rng.replace(0, np.nan),
                "r3s": (cl / cl.shift(3) - 1) / (sd * np.sqrt(3)),
                "r10s": (cl / cl.shift(10) - 1) / (sd * np.sqrt(10)),
                "r20s": (cl / cl.shift(20) - 1) / (sd * np.sqrt(20)),
                "hi20": (cl / hi.rolling(20).max() - 1) / sd,
                "rngx": rng / rng.rolling(20).mean(),
                "volx": v / v.rolling(20).mean(),
                "ushadow": (hi - np.maximum(o, cl)) / rng.replace(0, np.nan),
                "ma20": (cl / cl.rolling(20).mean() - 1) / sd,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
            })
            for h in H:
                fr = cl.shift(-h) / cl - 1
                f[f"u{h}"] = fr - drift[(c, h)]
                f[f"g{h}"] = (f["pos"] % h == 0) & fr.notna()
            f["coin"] = c; f["win"] = w; f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    R = A[A.rc]
    out = {"rc_days_by_coin": R.groupby("coin").size()}
    feats = ["r1s", "cloc", "body", "r3s", "r10s", "r20s", "hi20", "rngx", "volx", "ushadow", "ma20"]
    summ = []
    for h in [1, 3]:
        G = R[R[f"g{h}"]]
        for ft in feats:
            d = G[[ft, f"u{h}"]].dropna()
            if len(d) < 30: continue
            rho, p = stats.spearmanr(d[ft], d[f"u{h}"])
            q = pd.qcut(d[ft], 5, labels=False, duplicates="drop")
            m = d.groupby(q)[f"u{h}"].mean()
            lo_, hi_ = d[q == q.min()][f"u{h}"], d[q == q.max()][f"u{h}"]
            t = stats.ttest_ind(hi_, lo_, equal_var=False).statistic
            summ.append({"h": h, "feat": ft, "n": len(d), "rho": round(rho, 3), "p": round(p, 4),
                         "q1": round(m.iloc[0]*100, 2), "q3": round(m.iloc[len(m)//2]*100, 2),
                         "q5": round(m.iloc[-1]*100, 2), "t_q5_q1": round(t, 2)})
    out["feature_screen_rising_calm"] = pd.DataFrame(summ)
    G = R[R["g1"]]
    out["weekday_u1"] = G.groupby("wd")["u1"].agg(["count", "mean", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    G3 = R[R["g3"]]
    out["by_window_u3_mean_pct"] = G3.groupby("win")["u3"].agg(["count", "mean"])
    return out
