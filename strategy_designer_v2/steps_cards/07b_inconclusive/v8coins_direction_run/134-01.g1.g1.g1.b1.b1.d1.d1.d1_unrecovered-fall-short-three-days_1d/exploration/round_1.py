def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        r3 = []; r5=[]; r10=[]
        for w, b in wins.items():
            c = b["close"].values.astype(float)
            for h, lst in [(3, r3), (5, r5), (10, r10)]:
                idx = np.arange(0, len(c) - h, h)
                lst.extend(list(c[idx + h] / c[idx] - 1))
        drift[coin] = {3: np.mean(r3), 5: np.mean(r5), 10: np.mean(r10), "sd3": np.std(r3, ddof=1)}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            ret = c.pct_change()
            sd = ret.rolling(20).std()
            z1 = ret / sd
            fallz = z1.shift(2)
            slide = (c / c.shift(2) - 1) / sd
            for i in range(len(b)):
                if not (fallz.iloc[i] <= -2): continue
                rt, ra = b["regime_trend"].iloc[i], b["regime_agitation"].iloc[i]
                d = {"coin": coin, "win": w, "pos": i, "fallz": fallz.iloc[i], "slide": slide.iloc[i],
                     "fc": b["forecast"].iloc[i], "reg": f"{rt} {ra}", "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                for h in (1, 3, 5, 10):
                    d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < len(b) else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    for h in (3, 5, 10):
        df[f"u{h}"] = -(df[f"f{h}"] - df["coin"].map(lambda k: drift[k][h]))
    df["u1"] = -df["f1"]

    def summ(g, col="u3", h=3):
        g = g.dropna(subset=[col]).copy()
        g["cell"] = g["pos"] // h
        g = g.groupby(["coin", "win", "cell"]).first().reset_index()
        if len(g) < 3: return pd.Series({"n": len(g), "mean": g[col].mean() if len(g) else np.nan, "t_day": np.nan, "days": g["day"].nunique()})
        s = g.groupby("day")[col].sum() - 0
        dev = g.groupby("day")[col].apply(lambda x: (x - g[col].mean()).sum())
        se = np.sqrt((dev ** 2).sum()) / len(g)
        return pd.Series({"n": len(g), "mean": g[col].mean(), "t_day": g[col].mean() / se if se > 0 else np.nan, "days": g["day"].nunique()})

    fc = df[(df["reg"] == "falling calm")]
    unrec = fc[fc["slide"] < 0]
    rec = fc[fc["slide"] >= 0]
    out = {}
    out["falling calm unrecovered, by horizon"] = pd.DataFrame({f"u{h}": summ(unrec, f"u{h}", h) for h in (1, 3, 5, 10)}).T
    out["falling calm recovered, by horizon"] = pd.DataFrame({f"u{h}": summ(rec, f"u{h}", h) for h in (1, 3, 5, 10)}).T
    u = unrec.copy()
    u["slide_q"] = pd.qcut(u["slide"], 3, labels=["deep", "mid", "shallow"])
    u["fall_q"] = pd.qcut(u["fallz"], 3, labels=["sharpest", "mid", "least"])
    out["unrec by slide tercile u3"] = u.groupby("slide_q").apply(lambda g: summ(g)).join(u.groupby("slide_q")["slide"].mean())
    out["unrec by slide tercile u10"] = u.groupby("slide_q").apply(lambda g: summ(g, "u10", 10))
    out["unrec by fall tercile u3"] = u.groupby("fall_q").apply(lambda g: summ(g)).join(u.groupby("fall_q")["fallz"].mean())
    out["unrec by coin u3"] = u.groupby("coin").apply(lambda g: summ(g))
    out["unrec by year u3"] = u.groupby("year").apply(lambda g: summ(g))
    a = df[df["slide"] < 0].copy()
    out["unrec all regimes by regime u3"] = a.groupby("reg").apply(lambda g: summ(g))
    g = unrec.dropna(subset=["u3"])
    out["corr slide vs u3 (spearman, n)"] = f"{stats.spearmanr(g['slide'], g['u3'])[0]:.3f}, n={len(g)}"
    out["corr fallz vs u3 (spearman)"] = f"{stats.spearmanr(g['fallz'], g['u3'])[0]:.3f}"
    out["corr fallz+slide vs u3"] = f"{stats.spearmanr(g['fallz']+g['slide'], g['u3'])[0]:.3f}"
    out["sd3 per coin"] = pd.Series({k: v["sd3"] for k, v in drift.items()})
    return out
