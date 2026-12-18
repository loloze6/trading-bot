import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    scale = 0.07782096584216724
    rows = []
    sameday = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            y = b["us_2y_yield"].astype(float)
            cl = b["close"].astype(float)
            z = {L: (y - y.shift(L)) / scale for L in [5, 10, 20, 60]}
            dy = y.diff(); dr = cl.pct_change()
            sameday.append(pd.DataFrame(dict(dy=dy, dr=dr, dr_next=dr.shift(-1), trend=b["regime_trend"])))
            for h in [5, 10, 20, 40]:
                for i in range(0, len(b) - h, h):
                    r = dict(coin=c, h=h, day=str(b["timestamp"].iloc[i])[:10],
                             agit=b["regime_agitation"].iloc[i], trend=b["regime_trend"].iloc[i],
                             ret=cl.iloc[i + h] / cl.iloc[i] - 1)
                    for L in z: r["z%d" % L] = z[L].iloc[i]
                    rows.append(r)
    df = pd.DataFrame(rows)
    df["ex"] = df["ret"] - df.groupby(["coin", "h"])["ret"].transform("mean")

    def tday(g, col):
        s = g.groupby("day")[col].sum()
        if len(s) < 3: return pd.Series(dict(n=len(g), days=len(s), mean=np.nan, t=np.nan))
        return pd.Series(dict(n=len(g), days=len(s), mean=g[col].mean(),
                              t=s.mean() / (s.std(ddof=1) / np.sqrt(len(s)))))
    out = {}
    res = []
    for L in [5, 10, 20, 60]:
        d = df.dropna(subset=["z%d" % L, "ret"]).copy()
        d["sbet"] = -np.sign(d["z%d" % L]) * d["ex"]
        d["gbet"] = -d["z%d" % L].clip(-3, 3) * d["ex"]
        for h in [5, 10, 20, 40]:
            g = d[d.h == h]
            a = tday(g, "sbet"); bb = tday(g, "gbet")
            res.append(dict(L=L, h=h, n=a["n"], days=a["days"], sign_mean=a["mean"], sign_t=a["t"],
                            grad_mean=bb["mean"], grad_t=bb["t"]))
    out["lookback_x_horizon_idea_dir"] = pd.DataFrame(res)
    # falling trend detail, lookback 20, sign & graded
    d = df.dropna(subset=["z20", "ret"]).copy()
    d["sbet"] = -np.sign(d["z20"]) * d["ex"]
    d["gbet"] = -d["z20"].clip(-3, 3) * d["ex"]
    res = []
    for tr in ["falling", "rising", "choppy"]:
        for h in [5, 10, 20, 40]:
            g = d[(d.h == h) & (d.trend == tr)]
            a = tday(g, "sbet"); bb = tday(g, "gbet")
            res.append(dict(trend=tr, h=h, n=a["n"], days=a["days"], sign_t=a["t"], grad_mean=bb["mean"], grad_t=bb["t"]))
    out["trend_z20_idea_dir"] = pd.DataFrame(res)
    # falling trend, by z20 tercile at h20
    g = d[(d.h == 20) & (d.trend == "falling")].copy()
    g["zq"] = pd.qcut(g["z20"], 3, labels=False, duplicates="drop")
    out["falling_h20_terciles"] = g.groupby("zq").agg(n=("ex", "size"), z=("z20", "mean"), ex=("ex", "mean"), ret=("ret", "mean"))
    g["year"] = g["day"].str[:4]
    out["falling_h20_by_year"] = g.groupby("year").apply(lambda x: tday(x, "gbet"))
    out["falling_h20_by_coin"] = g.groupby("coin").apply(lambda x: tday(x, "gbet"))
    # same-day and next-day response
    sd = pd.concat(sameday).dropna()
    sd = sd[sd.dy != 0]
    res = {}
    for tr in ["all", "falling", "rising", "choppy"]:
        x = sd if tr == "all" else sd[sd.trend == tr]
        res[tr] = dict(n=len(x), corr_same=np.corrcoef(x.dy, x.dr)[0, 1], corr_next=np.corrcoef(x.dy, x.dr_next)[0, 1])
    out["sameday_response"] = pd.DataFrame(res).T
    return out
