def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # drift per horizon on all windows
        drift = {}
        for h in (6, 12, 18, 36):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[h] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = (b["high"] - b["low"]) / b["close"]
            mr = rng.rolling(84, min_periods=84).mean()
            comp = 1 - rng / mr
            c = b["close"].values
            ts = pd.to_datetime(b["timestamp"])
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            body = np.sign(b["close"] - b["open"])
            n = len(b)
            for i in range(0, n, 6):
                if not inreg.iloc[i] or np.isnan(comp.iloc[i]):
                    continue
                r = {"coin": coin, "win": w, "year": ts.iloc[i].year, "hour": ts.iloc[i].hour,
                     "day": ts.iloc[i].floor("D"), "comp": comp.iloc[i], "body": body.iloc[i],
                     "fc": b["forecast"].iloc[i]}
                for h in (6, 12, 18, 36):
                    if i + h < n:
                        r[f"u{h}"] = -(c[i + h] / c[i] - 1 - drift[h])
                rows.append(r)
    d = pd.DataFrame(rows)

    def tday(df, col):
        x = df.dropna(subset=[col])
        g = x.groupby("day")[col].sum()
        m = x[col].mean()
        se = g.std(ddof=1) * np.sqrt(len(g)) / len(x)
        return pd.Series({"n": len(x), "days": len(g), "mean_short%": 100 * m, "t": m / se if se > 0 else np.nan})

    out = {}
    d["q"] = pd.qcut(d["comp"], 5, labels=["q1wide", "q2", "q3", "q4", "q5quiet"])
    for h in (6, 12, 18, 36):
        out[f"by quintile h{h}"] = d.groupby("q").apply(lambda x: tday(x, f"u{h}")).round(3)
    nar = d[d["comp"] > 0]
    out["narrow by coin u6"] = nar.groupby("coin").apply(lambda x: tday(x, "u6")).round(3)
    out["narrow by window u6"] = nar.groupby("win").apply(lambda x: tday(x, "u6")).round(3)
    out["narrow by year u6"] = nar.groupby("year").apply(lambda x: tday(x, "u6")).round(3)
    out["narrow by body u6"] = nar.groupby("body").apply(lambda x: tday(x, "u6")).round(3)
    out["narrow by hour u6"] = nar.groupby("hour").apply(lambda x: tday(x, "u6")).round(3)
    out["narrow all h"] = pd.DataFrame({h: tday(nar, f"u{h}") for h in (6, 12, 18, 36)}).round(3)
    out["wide all h"] = pd.DataFrame({h: tday(d[d["comp"] <= 0], f"u{h}") for h in (6, 12, 18, 36)}).round(3)
    return out
