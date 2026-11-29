def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drifts = {}
    for coin, wins in data["bars"].items():
        rr = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            rr.append(c.pct_change())
        drifts[coin] = pd.concat(rr).mean()
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std().shift(2)
            col = "debug_info.components.held_rise.post_pipeline_value"
            hr = b[col] if col in b.columns else pd.Series(np.nan, index=b.index)
            n = len(c)
            for t in range(1, n - 1):
                if b["regime"].iloc[t] != "trending":
                    continue
                zsp = r[t - 1] / sd[t] if t >= 2 else np.nan
                rows.append(dict(coin=coin, win=w, zsp=zsp, r1=r[t], held=(c[t] / c[t - 2] - 1) if t >= 2 else np.nan,
                                 hr=hr.iloc[t], nxt=r[t + 1] - drifts[coin],
                                 f3=(c[t + 3] / c[t] - 1 - 3 * drifts[coin]) if t + 3 < n else np.nan,
                                 sd=sd[t]))
    ev = pd.DataFrame(rows)
    res = {}
    def s(g, cc="nxt"):
        x = g[cc].dropna()
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    res["all_regime"] = s(ev)
    e = ev.dropna(subset=["zsp"]).copy()
    e["zq"] = pd.qcut(e["zsp"], 3, labels=["z_lo", "z_mid", "z_hi"])
    res["by_spike_z"] = e.groupby("zq").apply(s)
    res["by_spike_z_f3"] = e.groupby("zq").apply(lambda g: s(g, "f3"))
    e["d1"] = np.where(e["r1"] > 0, "day1_up", "day1_down")
    res["by_day1"] = e.groupby("d1").apply(s)
    res["by_z_and_day1"] = e.groupby(["zq", "d1"]).apply(s)
    e["hq"] = pd.qcut(e["held"] / e["sd"], 3, labels=["h_lo", "h_mid", "h_hi"])
    res["by_held_scaled"] = e.groupby("hq").apply(s)
    res["spearman"] = pd.Series({
        "zsp_vs_nxt": stats.spearmanr(e["zsp"], e["nxt"], nan_policy="omit")[0],
        "r1_vs_nxt": stats.spearmanr(e["r1"], e["nxt"], nan_policy="omit")[0],
        "hr_vs_nxt": stats.spearmanr(e["hr"], e["nxt"], nan_policy="omit")[0]})
    hi = e[e.zq == "z_hi"]["nxt"].dropna(); lo = e[e.zq == "z_lo"]["nxt"].dropna()
    res["welch_zhi_minus_zlo"] = stats.ttest_ind(hi, lo, equal_var=False).statistic
    up = e[e.d1 == "day1_up"]["nxt"].dropna(); dn = e[e.d1 == "day1_down"]["nxt"].dropna()
    res["welch_up_minus_down"] = stats.ttest_ind(up, dn, equal_var=False).statistic
    e["era"] = np.where(e["win"].str[1:].astype(int) <= 12, "w1-w12", "w13-w18")
    res["by_era_z"] = e.groupby(["era", "zq"]).apply(s)
    res["by_coin"] = e.groupby("coin").apply(s)
    return res
