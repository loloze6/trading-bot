def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift = np.mean(allr); usual = np.std(allr, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; lo = b["low"]; hi = b["high"]; v = b["volume"]
            low30 = lo.shift(1).rolling(30).min()
            # volume of the day that made the prior 30-day low
            lowvol = pd.Series(np.nan, index=b.index)
            for i in range(30, len(b)):
                seg = lo.iloc[i-30:i]
                j = seg.values.argmin() + i - 30
                lowvol.iloc[i] = v.iloc[j]
            f = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(w[1:]),
                "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "fwd": c.shift(-H) / c - 1,
                "r20": c / c.shift(20) - 1,
                "dhigh30": c / hi.shift(1).rolling(30).max() - 1,
                "dlow30": c / low30 - 1,
                "light": v < lowvol,
            })
            f["ex"] = f["fwd"] - drift
            rows.append(f)
    d0 = pd.concat(rows)
    out = {}
    # stability across grid offsets
    res = []
    for off in range(H):
        d = d0[(d0["pos"] % H == off) & d0["ca"]].dropna(subset=["ex"])
        for col in ["r20", "dhigh30"]:
            x = d.dropna(subset=[col])
            r = stats.spearmanr(x[col], x["ex"])
            top = x[x[col] >= x[col].median()]["ex"]; bot = x[x[col] < x[col].median()]["ex"]
            tt = stats.ttest_ind(top, bot, equal_var=False)
            res.append([off, col, len(x), r.correlation, r.pvalue, top.mean() - bot.mean(), tt.statistic])
    out["offsets"] = pd.DataFrame(res, columns=["off", "col", "n", "rho", "p", "top_minus_bot", "welch_t"])
    d = d0[(d0["pos"] % H == 0) & d0["ca"]].dropna(subset=["ex"])
    # day-clustered t for top-half dhigh30 and r20
    def clus(s):
        g = s.groupby(level=0).sum() if False else None
    for col in ["r20", "dhigh30"]:
        x = d.dropna(subset=[col]).copy()
        x["half"] = np.where(x[col] >= x[col].median(), "top", "bot")
        x["era"] = np.where(x["wn"] <= 14, "early", "late")
        out["byera_" + col] = x.groupby(["era", "half"])["ex"].agg(["count", "mean"])
        out["bycoin_" + col] = x.groupby(["coin", "half"])["ex"].agg(["count", "mean"]).unstack()
        top = x[x["half"] == "top"]
        dsum = top.groupby("ts")["ex"].sum()
        D = len(dsum)
        se = np.sqrt((dsum**2).sum() - (dsum.sum()**2)/D) if D>1 else np.nan
        out["top_clustered_" + col] = pd.Series({"days": D, "mean": top["ex"].mean(),
                                                "t": top["ex"].sum() / np.sqrt(((dsum - dsum.mean())**2).sum() * D/(D-1))})
    # tested situation broadly: near prior low, light volume, vs other CA days
    x = d.dropna(subset=["dlow30"]).copy()
    x["near_light"] = (x["dlow30"].between(-0.02, 0.02)) & x["light"]
    x["near"] = x["dlow30"].between(-0.02, 0.05)
    out["situation"] = x.groupby(["near", "near_light"])["ex"].agg(["count", "mean", "std"])
    return out
