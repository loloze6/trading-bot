def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    bars = data["bars"]
    tcol = "debug_info.components.touches.last_history_value"
    drift = {}
    for coin, wins in bars.items():
        g = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            g += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(g) if g else np.nan
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; lo = b["low"].values; hi = b["high"].values
            f = b["forecast"].fillna(0).values
            df = np.r_[0, np.diff(f)]
            sig = (df <= -2) & (f < 0)
            n = len(c); cell = np.arange(n) // H; seen = set()
            for i in np.where(sig)[0]:
                if cell[i] in seen or i + H >= n:
                    continue
                seen.add(cell[i])
                ts = pd.Timestamp(b["timestamp"].iloc[i])
                # swing lows (side 2) in prior 90 bars, nearest above close
                lows = []
                for j in range(max(2, i-90), i-2):
                    if lo[j] <= lo[j-2:j+3].min():
                        lows.append(lo[j])
                lows = np.array(lows)
                above = lows[lows > c[i]]
                lvl = above.min() if len(above) else np.nan
                atr = np.mean(hi[max(0,i-20):i] - lo[max(0,i-20):i]) / c[i] if i > 0 else np.nan
                lo20 = lo[max(0, i-20):i].min() if i > 0 else np.nan
                r = c[i+H] / c[i] - 1
                rows.append({"coin": coin, "year": ts.year, "day": str(ts.date()),
                             "touch": b[tcol].iloc[i], "dlvl": lvl / c[i] - 1,
                             "d20": lo20 / c[i] - 1, "d20atr": (lo20 / c[i] - 1) / atr if atr else np.nan,
                             "ret5": c[i]/c[i-5]-1 if i >= 5 else np.nan,
                             "ex10": -(r - drift[coin]), "raw10": -r})
    d = pd.DataFrame(rows)
    def summ(x, col="ex10"):
        x = x.dropna(subset=[col]); m = x[col].mean()
        dev = x.assign(dv=x[col]-m).groupby("day")["dv"].sum(); G = len(dev)
        se = np.sqrt((dev**2).sum() * G/(G-1)) / len(x) if G > 1 else np.nan
        return pd.Series({"n": len(x), "mean": m, "t": m/se if se else np.nan, "days": G})
    out = {}
    res = {}
    for v in ["touch", "dlvl", "d20", "d20atr", "ret5"]:
        x = d.dropna(subset=[v, "ex10"])
        s = stats.linregress(x[v], x["ex10"])
        sr = stats.spearmanr(x[v], x["ex10"])
        res[v] = {"n": len(x), "slope": s.slope, "t_slope": s.slope/s.stderr, "spearman": sr.correlation, "sp_p": sr.pvalue}
    out["slopes_ex10"] = pd.DataFrame(res).T
    d["dlq"] = pd.qcut(d["dlvl"], 4, labels=False, duplicates="drop")
    out["by_depth_below_level"] = d.groupby("dlq").apply(summ)
    out["dlvl_edges"] = d.groupby("dlq")["dlvl"].agg(["min", "max"])
    d["d20q"] = pd.qcut(d["d20"], 4, labels=False, duplicates="drop")
    out["by_d20_q_raw"] = d.groupby("d20q").apply(lambda x: summ(x, "raw10"))
    d["half"] = np.where(d["year"] <= 2018, "early", "late")
    out["d20_by_half"] = d.groupby(["half", "d20q"]).apply(summ)
    out["touch_vs_d20_corr"] = d[["touch", "d20", "dlvl"]].corr()
    return out
