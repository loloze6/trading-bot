def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in (6, 12):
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
            inreg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            body = np.sign(b["close"] - b["open"]).values
            pos = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            n = len(b)
            for off in range(6):
                for i in range(off, n, 6):
                    if not inreg[i] or np.isnan(comp.iloc[i]):
                        continue
                    r = {"coin": coin, "win": w, "off": off, "day": ts.iloc[i].floor("D"),
                         "comp": comp.iloc[i], "body": body[i], "clpos": pos.iloc[i]}
                    for h in (6, 12):
                        if i + h < n:
                            r[f"u{h}"] = -(c[i + h] / c[i] - 1 - drift[h])
                    rows.append(r)
    d = pd.DataFrame(rows)

    def tday(df, col):
        x = df.dropna(subset=[col])
        if len(x) < 5:
            return pd.Series({"n": len(x)})
        g = x.groupby("day")[col].sum()
        m = x[col].mean()
        se = g.std(ddof=1) * np.sqrt(len(g)) / len(x)
        return pd.Series({"n": len(x), "days": len(g), "mean_short%": 100 * m, "t": m / se if se > 0 else np.nan})

    out = {}
    nar = d[d["comp"] > 0].copy()
    out["narrow by grid offset u6"] = nar.groupby("off").apply(lambda x: tday(x, "u6")).round(3)
    out["narrow by body, offset 0 u6"] = nar[nar.off == 0].groupby("body").apply(lambda x: tday(x, "u6")).round(3)
    for off in (0, 3):
        s = nar[nar.off == off].copy()
        s["cq"] = pd.qcut(s["comp"], 3, labels=["mild", "mid", "quietest"])
        out[f"narrow up-close by comp tercile, off{off} u6"] = s[s.body > 0].groupby("cq").apply(lambda x: tday(x, "u6")).round(3)
        out[f"narrow down-close by comp tercile, off{off} u6"] = s[s.body < 0].groupby("cq").apply(lambda x: tday(x, "u6")).round(3)
        s["pq"] = pd.cut(s["clpos"], [-0.01, 0.33, 0.67, 1.01], labels=["near low", "middle", "near high"])
        out[f"narrow by close position, off{off} u6"] = s.groupby("pq").apply(lambda x: tday(x, "u6")).round(3)
    s = nar[nar.off == 0]
    out["narrow up-close by coin off0 u6"] = s[s.body > 0].groupby("coin").apply(lambda x: tday(x, "u6")).round(3)
    out["narrow up-close by coin off0 u12"] = s[s.body > 0].groupby("coin").apply(lambda x: tday(x, "u12")).round(3)
    return out
