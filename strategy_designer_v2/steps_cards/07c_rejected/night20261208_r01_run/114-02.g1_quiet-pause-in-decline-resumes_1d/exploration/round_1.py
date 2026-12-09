def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for H in (5, 10, 20):
        for coin, wins in bars.items():
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(allr) if allr else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            tr = df["regime_trend"].values
            ag = df["regime_agitation"].values
            q = df.get("debug_info.components.quiet_week.last_history_value")
            q = q.values if q is not None else np.full(len(df), np.nan)
            # age of falling run within window
            age = np.zeros(len(df)); run = 0
            for i in range(len(df)):
                run = run + 1 if tr[i] == "falling" else 0
                age[i] = run
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            r5p = np.r_[[np.nan] * 5, c[5:] / c[:-5] - 1]
            for i in range(0, len(df), 10):
                if tr[i] != "falling":
                    continue
                rec = dict(coin=coin, w=w, year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                           ag=ag[i], age=age[i], q=q[i], r5p=r5p[i])
                for H in (5, 10, 20):
                    if i + H < len(c):
                        rec[f"f{H}"] = c[i + H] / c[i] - 1
                        rec[f"x{H}"] = rec[f"f{H}"] - drift[(coin, H)]
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    def summ(g, col="x10"):
        s = g[col].dropna()
        return pd.Series({"n": len(s), "mean": s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    d["qq"] = pd.qcut(d["q"], 5, labels=False, duplicates="drop")
    out["by quietness quintile (4=quietest) x10"] = d.groupby("qq").apply(summ)
    out["by quietness quintile f10 raw"] = d.groupby("qq").apply(lambda g: summ(g, "f10"))
    d["agebin"] = pd.cut(d["age"], [0, 40, 80, 150, 300, 3000])
    out["by falling age (bars in window) x10"] = d.groupby("agebin").apply(summ)
    out["by falling age f20 raw"] = d.groupby("agebin").apply(lambda g: summ(g, "f20"))
    out["by agitation x10"] = d.groupby("ag").apply(summ)
    out["by coin x10"] = d.groupby("coin").apply(summ)
    out["by year x10"] = d.groupby("year").apply(summ)
    d["r5bin"] = pd.qcut(d["r5p"], 5, labels=False, duplicates="drop")
    out["by past 5d return quintile x10"] = d.groupby("r5bin").apply(summ)
    out["by past 5d return quintile x5"] = d.groupby("r5bin").apply(lambda g: summ(g, "x5"))
    for H in (5, 10, 20):
        s = d[["q", f"x{H}"]].dropna()
        r = stats.spearmanr(s["q"], s[f"x{H}"])
        out[f"spearman quiet vs x{H}"] = f"rho {r.correlation:.3f} p {r.pvalue:.3f} n {len(s)}"
    return out
