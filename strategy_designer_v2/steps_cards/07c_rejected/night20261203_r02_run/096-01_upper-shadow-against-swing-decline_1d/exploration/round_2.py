import numpy as np, pandas as pd
from scipy import stats

def tclus(df, col):
    g = df.groupby("dkey")[col].sum()
    n = df[col].count()
    m = df[col].mean()
    dev = (df[col] - m).groupby(df["dkey"]).sum()
    D = len(dev)
    if D < 3: return np.nan, D
    se = np.sqrt((dev**2).sum() * D / (D - 1)) / n
    return m / se, D

def explore(data):
    rows = []
    H = [3, 5, 10]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            o, hi, lo, c = b["open"], b["high"], b["low"], b["close"]
            rng = (hi - lo).rolling(30, min_periods=20).mean()
            us = (hi - np.maximum(o, c)) / rng
            r5 = c / c.shift(5) - 1
            r10 = c / c.shift(10) - 1
            r20 = c / c.shift(20) - 1
            hh20 = hi.rolling(20, min_periods=10).max(); ll20 = lo.rolling(20, min_periods=10).min()
            rpos = (c - ll20) / (hh20 - ll20)
            hidist = (hh20 - c) / rng
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            ts = pd.to_datetime(b["timestamp"])
            fc = b["forecast"].fillna(0)
            n = len(b)
            for i in range(n):
                if not cc.iloc[i] or np.isnan(us.iloc[i]): continue
                d = {"coin": coin, "win": w, "i": i, "dkey": ts.iloc[i].normalize(), "year": ts.iloc[i].year,
                     "us": us.iloc[i], "r5": r5.iloc[i], "r10": r10.iloc[i], "r20": r20.iloc[i],
                     "rpos": rpos.iloc[i], "hidist": hidist.iloc[i], "fc": fc.iloc[i]}
                for h in H:
                    d[f"s{h}"] = -(c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    # short-signed unusual move, all choppy calm days, grid per h, day-clustered t, by window
    res = []
    for h in H:
        g = df[df["i"] % h == 0].dropna(subset=[f"s{h}"])
        t, D = tclus(g, f"s{h}")
        res.append({"h": h, "n": len(g), "days": D, "mean_short": g[f"s{h}"].mean(), "t": t,
                    "share_windows_pos": (g.groupby(["coin", "win"])[f"s{h}"].mean() > 0).mean(),
                    "n_coinwin": g.groupby(["coin", "win"]).ngroups})
    out["all_cc_days_short_signed"] = pd.DataFrame(res)
    # graded predictors: spearman and quartile means of short-signed move
    feat = []
    for h in H:
        g = df[df["i"] % h == 0].dropna(subset=[f"s{h}", "r5", "r10", "r20", "rpos", "hidist"])
        for f in ["us", "r5", "r10", "r20", "rpos", "hidist"]:
            rho, p = stats.spearmanr(g[f], g[f"s{h}"])
            q = pd.qcut(g[f].rank(method="first"), 4, labels=False)
            m = g.groupby(q)[f"s{h}"].mean()
            feat.append({"h": h, "feat": f, "rho": rho, "p": p, "q1": m.iloc[0], "q2": m.iloc[1], "q3": m.iloc[2], "q4": m.iloc[3], "n": len(g)})
    out["graded_short_signed"] = pd.DataFrame(feat)
    # shadow days only: shadow x prior 10-day return at h=5 and 10
    for h in [5, 10]:
        g = df[(df["i"] % h == 0) & (df["us"] > 0)].dropna(subset=[f"s{h}", "r10"])
        g = g.assign(longsh=g["us"] > g["us"].median(), fell10=g["r10"] < 0)
        out[f"h{h}_shadowdays_shadow_x_fell10"] = g.groupby(["fell10", "longsh"])[f"s{h}"].agg(["mean", "count"]).reset_index()
    # shadow days, by coin at h=5, r10 negative half
    g = df[(df["i"] % 5 == 0) & (df["us"] > 0)].dropna(subset=["s5", "r10"])
    g = g.assign(fell10=g["r10"] < 0)
    out["h5_shadowdays_by_coin_fell10"] = g.groupby(["coin", "fell10"])["s5"].agg(["mean", "count"]).unstack()
    out["h5_shadowdays_by_year_fell10"] = g.groupby(["year", "fell10"])["s5"].agg(["mean", "count"]).unstack()
    # among shadow days with prior 10d fall: graded by size of the fall?
    gf = g[g["fell10"]]
    rho, p = stats.spearmanr(-gf["r10"], gf["s5"])
    t, D = tclus(gf, "s5")
    out["h5_shadow_after_fall10"] = pd.Series({"n": len(gf), "days": D, "mean_short": gf["s5"].mean(), "t_clus": t, "rho_fallsize": rho, "p": p})
    return out
