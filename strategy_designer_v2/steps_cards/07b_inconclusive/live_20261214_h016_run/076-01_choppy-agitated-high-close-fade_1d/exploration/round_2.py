import pandas as pd, numpy as np

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:] / c[:-1] - 1)
        mu = np.nanmean(np.concatenate(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            hi = b["high"].astype(float).values; lo = b["low"].astype(float).values
            rng = hi - lo
            cl = np.where(rng > 0, 2 * (c - lo) / np.where(rng > 0, rng, 1) - 1, np.nan)
            r1 = np.append(c[1:] / c[:-1] - 1, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "cl": cl, "r1": r1, "mu": mu,
                               "fc": b["forecast"].astype(float).values,
                               "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                               "day": ts.dt.normalize().astype("int64").values})
            rows.append(df)
    df = pd.concat(rows, ignore_index=True)
    df = df[df.r1.notna() & df.cl.notna()]
    df["s1"] = -(df.r1 - df.mu)
    reg = df[(df.trend == "choppy") & (df.agit == "agitated")].copy()

    def tclus(x, w, day):
        m = np.sum(w * x) / np.sum(w)
        g = pd.DataFrame({"x": w * (x - m), "d": day}).groupby("d")["x"].sum()
        J = len(g)
        se = np.sqrt((g ** 2).sum() * J / (J - 1)) / np.sum(w)
        return pd.Series({"mean": m, "t": m / se, "n": len(x), "days": J})

    out = {}
    reg["top"] = pd.cut(reg.cl, [0, 0.4, 0.6, 0.8, 0.9, 1.01])
    out["regime_top_bins"] = reg[reg.cl > 0].groupby("top", observed=True).apply(
        lambda g: tclus(g.s1.values, np.ones(len(g)), g.day.values))
    c = reg[reg.fc < 0]
    out["fc_weighted_explore"] = tclus(c.s1.values, np.abs(c.fc.values), c.day.values)
    out["fc<0_cases_by_coin"] = c.groupby("coin").size()
    for name, sub in {"cl>0.8_choppy_any": df[(df.trend == "choppy") & (df.cl > 0.8)],
                      "cl>0.8_choppy_agitated": reg[reg.cl > 0.8],
                      "cl>0.8_all": df[df.cl > 0.8]}.items():
        out[name] = tclus(sub.s1.values, np.ones(len(sub)), sub.day.values)
    return out
