import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:] / c[:-1] - 1)
        mu = np.nanmean(np.concatenate(allr)) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            hi = b["high"].astype(float).values; lo = b["low"].astype(float).values
            rng = hi - lo
            cl = np.where(rng > 0, 2 * (c - lo) / np.where(rng > 0, rng, 1) - 1, np.nan)
            n = len(b)
            inreg = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values
            f = b["forecast"].astype(float).values
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                d = {"coin": coin, "win": w, "i": i, "cl": cl[i], "inreg": inreg[i], "fc": f[i],
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                     "year": ts.iloc[i].year, "day": ts.iloc[i].normalize().value, "mu": mu,
                     "range_pct": rng[i] / c[i] if c[i] else np.nan}
                for h in (1, 2, 3, 5):
                    d[f"r{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    df["s1"] = -(df["r1"] - df["mu"])  # short excess gain
    out = {}
    reg = df[df.inreg & df.cl.notna() & df.r1.notna()].copy()

    def tclus(x, day):
        g = pd.DataFrame({"x": x - x.mean(), "d": day}).groupby("d")["x"].sum()
        J = len(g)
        se = np.sqrt((g ** 2).sum() * J / (J - 1)) / len(x)
        return x.mean(), x.mean() / se, len(x), J

    # by close-location bin, in regime
    reg["clbin"] = pd.cut(reg.cl, [-1.01, -0.6, -0.2, 0.2, 0.6, 1.01])
    out["regime_by_closeloc_short_excess"] = reg.groupby("clbin", observed=True)["s1"].agg(["mean", "count", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    # other regimes: high closes (cl>0.6) short excess
    df2 = df[df.cl.notna() & df.r1.notna()].copy()
    df2["reg6"] = df2.trend + " " + df2.agit
    hi = df2[df2.cl > 0.6]
    out["cl>0.6_by_regime"] = hi.groupby("reg6")["s1"].agg(["mean", "count", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    cases = reg[reg.cl > 0]
    m, t, nn, J = tclus(cases.s1.values, cases.day.values)
    out["regime_cl>0_short_excess"] = pd.Series({"mean": m, "t_clustered": t, "n": nn, "days": J})
    out["by_coin"] = cases.groupby("coin")["s1"].agg(["mean", "count", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    out["by_year"] = cases.groupby("year")["s1"].agg(["mean", "count", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    # horizons, non-overlapping grid per window
    hres = {}
    for h in (1, 2, 3, 5):
        g = reg[(reg.i % h == 0) & (reg.cl > 0) & reg[f"r{h}"].notna()]
        x = -(g[f"r{h}"] - h * g["mu"])
        if len(g) > 5:
            m, t, nn, J = tclus(x.values, g.day.values)
            hres[h] = {"mean": m, "t": t, "n": nn}
    out["horizons_cl>0"] = pd.DataFrame(hres).T
    # by range size tercile (relative to own)
    cases = cases.copy()
    cases["rq"] = pd.qcut(cases.range_pct, 3, labels=["narrow", "mid", "wide"])
    out["by_range_tercile"] = cases.groupby("rq", observed=True)["s1"].agg(["mean", "count", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    # weekday
    return out
