def explore(data):
    import numpy as np, pandas as pd
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        grid = []
        for w, b in wins.items():
            c = b["close"].values
            g = c[::H]
            grid += list(g[1:] / g[:-1] - 1)
        drift = np.mean(grid); usual = np.std(grid, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            c = b["close"].values; f = b["forecast"].fillna(0).values
            hi = b["high"].values; lo = b["low"].values; vol = b["volume"].values
            prev6 = pd.Series(hi).shift(1).rolling(6).max().values
            rng = pd.Series(hi - lo).shift(1).rolling(30).mean().values
            vr = vol / pd.Series(vol).shift(1).rolling(30).mean().values
            seen = set(); low_since = 0.0
            for t in range(1, n - H):
                if f[t] > 0 and f[t] - low_since >= 2:
                    cell = t // H; low_since = f[t]
                    if cell in seen: continue
                    seen.add(cell)
                    ts = pd.Timestamp(b["timestamp"].iloc[t])
                    rows.append(dict(coin=coin, win=w, day=ts.floor("D"), f=f[t],
                                     brk=(c[t] - prev6[t]) / rng[t] if rng[t] > 0 else np.nan,
                                     vr=vr[t], ex=c[t + H] / c[t] - 1 - drift,
                                     s=(c[t + H] / c[t] - 1 - drift) / usual,
                                     trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t]))
                else:
                    low_since = min(low_since, max(f[t], 0))
    d = pd.DataFrame(rows)

    def tday(x, col="ex"):
        s = x.groupby("day")[col].sum(); G = len(s); n = len(x)
        if G < 3: return np.nan
        m = s.mean(); se_m = s.std(ddof=1) / np.sqrt(G)
        return (x[col].mean()) / (se_m * G / n) if se_m > 0 else np.nan

    def summ(gb, col="ex"):
        return d.groupby(gb).apply(lambda x: pd.Series(dict(
            n=len(x), days=x["day"].nunique(), mean=x[col].mean(), median=x[col].median(),
            t_day=tday(x, col), strength=x["s"].mean(), win=(x["ex"] > 0).mean()))).round(5)

    out = {}
    lim = d["ex"].quantile([0.01, 0.99]).values
    d["exw"] = d["ex"].clip(lim[0], lim[1])
    out["overall"] = pd.Series(dict(n=len(d), days=d["day"].nunique(), mean=d["ex"].mean(), t=tday(d),
                                    mean_w=d["exw"].mean(), t_w=tday(d, "exw"), median=d["ex"].median(),
                                    strength=d["s"].mean(), max_ex=d["ex"].max(), min_ex=d["ex"].min())).round(5)
    d["capped"] = np.where(d["f"] >= 19.999, "f=20", "f<20")
    out["by_capped"] = summ("capped", "exw")
    d["combo"] = d["brk"].rank(pct=True) + d["vr"].rank(pct=True)
    d["cq"] = pd.qcut(d["combo"].rank(method="first"), 5, labels=False)
    out["by_rawcombo_q_w"] = summ("cq", "exw")
    d["bq"] = pd.qcut(d["brk"].rank(method="first"), 5, labels=False)
    d["vq"] = pd.qcut(d["vr"].rank(method="first"), 5, labels=False)
    out["by_breakout_q_w"] = summ("bq", "exw")
    out["by_volratio_q_w"] = summ("vq", "exw")
    med = d["combo"].median()
    out["combo_above_minus_below_w"] = pd.Series(dict(diff=d.loc[d.combo > med, "exw"].mean() - d.loc[d.combo <= med, "exw"].mean()))
    out["by_trend_w"] = summ("trend", "exw")
    out["by_agit_w"] = summ("agit", "exw")
    out["by_coin_w"] = summ("coin", "exw")
    return out
