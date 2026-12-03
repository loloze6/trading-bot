def explore(data):
    import numpy as np, pandas as pd
    H = [1, 3, 5, 10, 20]
    drift, usual = {}, {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            sma = c.rolling(20).mean()
            vol = c.pct_change().rolling(20).std()
            z = (c - sma) / (sma * vol)
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            for i in range(len(b)):
                if not fc.iloc[i] or np.isnan(z.iloc[i]):
                    continue
                r = {"coin": coin, "win": w, "pos": i, "z": z.iloc[i],
                     "day": str(b["timestamp"].iloc[i])[:10]}
                for h in H:
                    t = c.iloc[i + h] / c.iloc[i] - 1 if i + h < len(b) else np.nan
                    r[f"s{h}"] = -(t - drift[(coin, h)])
                    r[f"st{h}"] = -t
                    r[f"k{h}"] = r[f"s{h}"] / usual[(coin, h)]
                rows.append(r)
    d = pd.DataFrame(rows)
    def tday(g, col):
        g = g[g[col].notna()]
        n = len(g)
        if n < 3: return n, np.nan, np.nan
        m = g[col].mean()
        dev = (g[col] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return n, m, m / se
    sets = {"z<=-3": lambda x: x.z <= -3, "-3<z<=-2": lambda x: (x.z > -3) & (x.z <= -2),
            "z<=-2": lambda x: x.z <= -2, "-2<z<=-1": lambda x: (x.z > -2) & (x.z <= -1),
            "-1<z<=0": lambda x: (x.z > -1) & (x.z <= 0), "0<z<=1": lambda x: (x.z > 0) & (x.z <= 1),
            "1<z<=2": lambda x: (x.z > 1) & (x.z <= 2), "z>2": lambda x: x.z > 2, "z>0": lambda x: x.z > 0}
    res = []
    for h in H:
        d["cell"] = d.pos // h
        for name, f in sets.items():
            sub = d[f(d)].sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
            n, m, t = tday(sub, f"s{h}")
            res.append({"h": h, "set": name, "cases": n, "days": sub["day"].nunique(),
                        "short unusual": m, "short total": sub[f"st{h}"].mean(), "strength": sub[f"k{h}"].mean(), "t(day)": t})
    out = {"first-per-cell cases, short-signed, falling calm": pd.DataFrame(res)}
    for h in [5, 10]:
        d["cell"] = d.pos // h
        for name in ["z<=-2", "z>0"]:
            sub = d[sets[name](d)].sort_values("pos").groupby(["coin", "win", "cell"]).head(1).copy()
            sub["year"] = sub.day.str[:4]
            out[f"{name} h{h} by year"] = sub.groupby("year")[f"s{h}"].agg(["count", "mean"])
            out[f"{name} h{h} by coin"] = sub.groupby("coin")[f"s{h}"].agg(["count", "mean"])
    return out
