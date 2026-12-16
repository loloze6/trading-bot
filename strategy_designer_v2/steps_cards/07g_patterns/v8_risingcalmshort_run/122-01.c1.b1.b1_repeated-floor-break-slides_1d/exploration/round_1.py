def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allret = {5: [], 10: [], 20: []}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            for h in (5, 10, 20):
                for i in range(0, len(c) - h, h):
                    allret[h].append(c[i + h] / c[i] - 1)
        drift[coin] = {h: (np.mean(v) if v else np.nan) for h, v in allret.items()}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; lo = df["low"]; hi = df["high"]
            lr = np.log(c).diff()
            low20 = lo.shift(1).rolling(20).min()
            high20 = hi.shift(1).rolling(20).max()
            vol20 = lr.rolling(20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(df)),
                "rc": (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm"),
                "floor": (c / low20 - 1) / vol20,
                "fromhigh": (c / high20 - 1) / vol20,
                "r1": lr / vol20,
                "r5": (c / c.shift(5) - 1) / (vol20 * np.sqrt(5)),
                "r20": (c / c.shift(20) - 1) / (vol20 * np.sqrt(20)),
                "volratio": vol20 / lr.rolling(90).std(),
                "range": ((hi - lo) / c) / ((hi - lo) / c).rolling(20).mean(),
                "clv": (c - lo) / (hi - lo),
                "volu": df["volume"] / df["volume"].rolling(20).mean(),
                "wd": pd.to_datetime(df["timestamp"]).dt.weekday,
                "alloc": df["postRebalance_current_allocation"],
            })
            for h in (5, 10, 20):
                f = c.shift(-h) / c - 1
                d[f"u{h}"] = -(f - drift[coin][h])  # signed for short
                d[f"g{h}"] = d["pos"] % h == 0
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.rc]
    out = {"rc coin-bars": len(R), "rc by coin": R.groupby("coin").size()}
    res = []
    for feat in ["floor", "fromhigh", "r1", "r5", "r20", "volratio", "range", "clv", "volu"]:
        for h in (5, 10, 20):
            s = R[R[f"g{h}"]][[feat, f"u{h}"]].dropna()
            if len(s) < 30: continue
            q = pd.qcut(s[feat], 5, labels=False, duplicates="drop")
            m = s.groupby(q)[f"u{h}"].mean()
            rho, p = stats.spearmanr(s[feat], s[f"u{h}"])
            lo_ = s[q == q.min()][f"u{h}"]; hi_ = s[q == q.max()][f"u{h}"]
            t = stats.ttest_ind(lo_, hi_, equal_var=False).statistic
            res.append({"feat": feat, "h": h, "n": len(s), "rho": round(rho, 3), "p": round(p, 4),
                        "q1": round(m.iloc[0], 4), "q3": round(m.iloc[len(m)//2], 4), "q5": round(m.iloc[-1], 4), "t_q1_q5": round(t, 2)})
    out["short unusual by feature quintile (rising calm)"] = pd.DataFrame(res)
    for h in (5, 10):
        s = R[R[f"g{h}"]].dropna(subset=[f"u{h}"])
        out[f"by weekday h{h}"] = s.groupby("wd")[f"u{h}"].agg(["mean", "count", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    s = R[R["g20"]].dropna(subset=["u20"])
    out["by window u20"] = s.groupby("win")["u20"].agg(["mean", "count"])
    out["all rc mean short unusual u5,u10,u20"] = str([round(R[R[f"g{h}"]][f"u{h}"].mean(), 4) for h in (5, 10, 20)])
    return out
