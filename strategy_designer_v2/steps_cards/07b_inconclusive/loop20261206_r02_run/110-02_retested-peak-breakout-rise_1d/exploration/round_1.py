def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = 20
    out = {}
    # drift per coin, non-overlapping 20-bar grid over all windows
    drift = {}; usual = {}
    for c, ws in bars.items():
        r = []
        for w, b in ws.items():
            cl = b["close"].values
            for i in range(0, len(cl) - H, H):
                r.append(cl[i + H] / cl[i] - 1)
        drift[c] = np.mean(r) if r else np.nan
        usual[c] = np.std(r, ddof=1) if len(r) > 1 else np.nan
    rows = []
    rc_rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            n = len(b)
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            f = b["forecast"].fillna(0).values
            f = np.where(rc, f, 0)
            raw = b.get("debug_info.components.peak_clear.last_history_value")
            raw = raw.values if raw is not None else np.full(n, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            # cases: forecast rise >= 2 from low since last bet, first per grid cell
            low = 0.0; used = set()
            for i in range(n):
                if f[i] - low >= 2:
                    cell = i // H
                    if cell not in used:
                        used.add(cell)
                        fw = {}
                        for h in (5, 10, 20, 40):
                            fw[h] = cl[i + h] / cl[i] - 1 if i + h < n else np.nan
                        rows.append(dict(coin=c, window=w, year=ts[i].year, day=ts[i].normalize(),
                                         f=f[i], raw=raw[i], r5=fw[5], r10=fw[10], r20=fw[20], r40=fw[40]))
                    low = f[i]
                else:
                    low = min(low, f[i])
            # other rising-calm days, grid positions
            for i in range(0, n - H, H):
                if rc[i]:
                    rc_rows.append(dict(coin=c, r20=cl[i + H] / cl[i] - 1, case=f[i] > 0))
    d = pd.DataFrame(rows)
    d = d.dropna(subset=["r20"]).copy()
    d["u"] = d["r20"] - d["coin"].map(drift)
    d["s"] = d["u"] / d["coin"].map(usual)
    def tday(x):
        g = x.groupby("day")["u"].sum()
        m = x["u"].mean()
        dev = (x["u"] - m).groupby(x["day"]).sum()
        nd = len(dev)
        se = np.sqrt((dev ** 2).sum()) / len(x) if nd > 1 else np.nan
        return pd.Series(dict(n=len(x), days=nd, mean_u=m, t=m / se if se else np.nan,
                              median_u=x["u"].median(), share_pos=(x["u"] > 0).mean()))
    out["all"] = tday(d)
    out["by coin"] = d.groupby("coin").apply(tday)
    out["by year"] = d.groupby("year").apply(tday)
    out["by window"] = d.groupby("window").apply(tday)
    d["fq"] = pd.qcut(d["f"].rank(method="first"), 3, labels=["low", "mid", "high"])
    out["by forecast tercile"] = d.groupby("fq").apply(tday)
    hz = {}
    for h in (5, 10, 20, 40):
        x = d.dropna(subset=[f"r{h}"])
        hz[h] = pd.Series(dict(n=len(x), mean=x[f"r{h}"].mean(),
                               t=stats.ttest_1samp(x[f"r{h}"], 0).statistic,
                               share_pos=(x[f"r{h}"] > 0).mean()))
    out["total move by horizon"] = pd.DataFrame(hz).T
    rc = pd.DataFrame(rc_rows)
    rc["u"] = rc["r20"] - rc["coin"].map(drift)
    out["rising calm grid days: mean unusual 20d"] = rc.groupby("case")["u"].agg(["count", "mean", "median"])
    out["drift"] = pd.Series(drift)
    out["trim top 5 cases mean_u"] = d["u"].sort_values().iloc[:-5].mean()
    out["skew"] = float(d["u"].skew())
    return out
