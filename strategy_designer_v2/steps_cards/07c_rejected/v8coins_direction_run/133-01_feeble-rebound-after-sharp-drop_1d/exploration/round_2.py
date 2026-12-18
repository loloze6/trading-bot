def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    drift = {}
    for coin, wins in data["bars"].items():
        r = {5: [], 10: []}
        for w, b in wins.items():
            c = b["close"].values
            for h in (5, 10):
                idx = np.arange(0, len(c) - h, h)
                r[h] += list(c[idx + h] / c[idx] - 1)
        drift[coin] = {h: (np.mean(r[h]), np.std(r[h], ddof=1)) for h in (5, 10)}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z = r1 / sd
            n = len(b)
            last = -99
            for t in range(3, n):
                f = t - 2
                if not (z.iloc[f] <= -1.5):
                    continue
                if t - last < 5:
                    continue
                pre = c.iloc[f - 1]; low = c.iloc[f:t + 1].min()
                if pre - low <= 0:
                    continue
                last = t
                share = (c.iloc[t] - low) / (pre - low)
                rec = {"coin": coin, "win": w, "day": str(b["timestamp"].iloc[t])[:10],
                       "share": share, "z": z.iloc[f],
                       "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t]}
                for h in (5, 10):
                    if t + h < n:
                        x = c.iloc[t + h] / c.iloc[t] - 1 - drift[coin][h][0]
                        rec[f"x{h}"] = x; rec[f"s{h}"] = x / drift[coin][h][1]
                    else:
                        rec[f"x{h}"] = np.nan; rec[f"s{h}"] = np.nan
                rows.append(rec)
    E = pd.DataFrame(rows)
    def ct(g, col):
        g = g.dropna(subset=[col])
        d = g.groupby("day")[col].sum()
        if len(d) < 3: return np.nan
        return g[col].mean() / (d.std(ddof=1) * np.sqrt(len(d)) / len(g))
    def summ(g):
        o = {"n": len(g), "days": g["day"].nunique()}
        for h in (5, 10):
            o[f"x{h}%"] = 100 * g[f"x{h}"].mean(); o[f"t{h}"] = ct(g, f"x{h}")
            o[f"str{h}"] = g[f"s{h}"].mean()
        gg = g.dropna(subset=["s5"])
        o["slope_share_s5"] = stats.linregress(gg["share"].clip(-1, 3), gg["s5"]).slope if len(gg) > 4 else np.nan
        o["corr_z_s5"] = gg["z"].corr(gg["s5"]) if len(gg) > 4 else np.nan
        return pd.Series(o)
    E["reg"] = E["trend"] + " " + E["agit"]
    E["weak"] = np.where(E["share"] < 0.5, "weak<0.5", "strong>=0.5")
    res = {}
    res["by_reg"] = E.groupby("reg").apply(summ)
    res["rising_by_weak"] = E[E.trend == "rising"].groupby(["agit", "weak"]).apply(summ)
    res["nonrising_by_weak"] = E[E.trend != "rising"].groupby(["trend", "weak"]).apply(summ)
    res["agitated_by_weak"] = E[E.agit == "agitated"].groupby(["trend", "weak"]).apply(summ)
    res["weak_by_coin_nonrising"] = E[(E.trend != "rising") & (E.weak == "weak<0.5")].groupby("coin").apply(summ)
    return res
