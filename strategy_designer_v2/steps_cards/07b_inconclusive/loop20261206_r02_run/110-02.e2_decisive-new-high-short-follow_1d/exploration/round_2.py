def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    coinmean = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (5, 10, 20)}
        for w, df in wins.items():
            c = df["close"].values; n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        coinmean[coin] = {h: np.mean(v) for h, v in allr.items()}
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            c = df["close"].values; n = len(c); f = df["forecast"].fillna(0).values
            ts = pd.to_datetime(df["timestamp"])
            # step-5 style bets: rise of forecast >= 2 from its lowest since last bet (0 after a flat)
            lowest = 0.0; bets = []
            for t in range(n):
                if f[t] <= 0:
                    lowest = 0.0; continue
                if f[t] - lowest >= 2:
                    bets.append(t); lowest = f[t]
                else:
                    lowest = min(lowest, f[t])
            seen = set()
            for t in bets:
                cell = t // 10
                if cell in seen: continue
                seen.add(cell)
                lo = max(0, t - 90); ph = c[lo:t].max() if t > 0 else np.nan
                r = {h: (c[t + h] / c[t] - 1 - coinmean[coin][h]) if t + h < n else np.nan for h in (5, 10, 20)}
                rows.append(dict(coin=coin, win=w, day=ts.iloc[t].normalize(), fc=f[t], margin=c[t] / ph - 1,
                                 age_peak=t - (lo + int(np.argmax(c[lo:t]))), x5=r[5], x10=r[10], x20=r[20]))
    d = pd.DataFrame(rows)
    out = {}
    def tday(g, col):
        v = g[[col, "day"]].dropna()
        s = v.groupby("day")[col].sum()
        m = v[col].mean(); nd = len(s)
        se = np.sqrt(((s - v.groupby("day")[col].count() * m) ** 2).sum()) / len(v)
        return pd.Series(dict(n=len(v), days=nd, mean=m, t=m / se if se > 0 else np.nan))
    out["all"] = pd.DataFrame({h: tday(d, h) for h in ["x5", "x10", "x20"]})
    for key in ["fc", "margin", "age_peak"]:
        med = d[key].median()
        d["half"] = np.where(d[key] > med, "upper", "lower")
        out["split_" + key] = pd.DataFrame({h: d.groupby("half").apply(lambda g: g[h].dropna().mean()) for h in ["x5", "x10", "x20"]})
        out["split_" + key + "_n"] = d.groupby("half").size()
    out["spearman"] = pd.DataFrame({h: pd.Series({k: d[[k, h]].dropna().corr(method="spearman").iloc[0, 1]
                                    for k in ["fc", "margin", "age_peak"]}) for h in ["x5", "x10", "x20"]})
    out["fc_margin_spearman"] = float(d[["fc", "margin"]].corr(method="spearman").iloc[0, 1])
    d["m_q"] = pd.qcut(d["margin"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    d["f_q"] = pd.qcut(d["fc"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["m_q_x10"] = d.groupby("m_q").apply(lambda g: tday(g, "x10"))
    out["f_q_x10"] = d.groupby("f_q").apply(lambda g: tday(g, "x10"))
    out["by_coin"] = d.groupby("coin").apply(lambda g: tday(g, "x10"))
    out["median_x10"] = float(d["x10"].median())
    out["share_pos_x10"] = float((d["x10"].dropna() > 0).mean())
    return out
