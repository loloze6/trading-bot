def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in (3, 5, 10):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            ret7 = c / c.shift(7) - 1
            scaled = ret7 / (sd * np.sqrt(7))
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in (3, 5, 10):
                for i in range(0, len(c) - h, h):
                    if not fa.iloc[i] or np.isnan(scaled.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, year=yr.iloc[i], h=h, s=scaled.iloc[i],
                                     fwd=c.iloc[i + h] / c.iloc[i] - 1,
                                     ex=c.iloc[i + h] / c.iloc[i] - 1 - drift[h],
                                     usual=np.nan, day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    def summ(g):
        n = len(g)
        m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum() * n / max(n - 1, 1)) / n if n > 1 else np.nan
        return pd.Series({"n": n, "days": g["day"].nunique(), "mean_ex": m, "t_day": m / se if se else np.nan,
                          "mean_tot": g["fwd"].mean(), "share_pos": (g["fwd"] > 0).mean()})
    up = df[df.s > 0].copy()
    for h in (3, 5, 10):
        u = up[up.h == h]
        if len(u) > 5:
            r = stats.spearmanr(u["s"], u["ex"])
            out[f"up_spearman_h{h}"] = f"rho {r.correlation:.3f} p {r.pvalue:.3f} n {len(u)}"
        # forecast-weighted mean (weight = s)
        wm = (u["ex"] * u["s"]).sum() / u["s"].sum() if len(u) else np.nan
        out[f"up_s_weighted_ex_h{h}"] = float(wm)
    up["half"] = up.groupby("h")["s"].transform(lambda x: (x > x.median()).astype(int))
    out["up_by_h_half"] = up.groupby(["h", "half"]).apply(summ)
    out["up_by_h"] = up.groupby("h").apply(summ)
    u3 = up[up.h == 3]
    out["up_h3_by_coin"] = u3.groupby("coin").apply(summ)
    out["up_h3_by_year"] = u3.groupby("year").apply(summ)
    u5 = up[up.h == 5]
    out["up_h5_by_coin"] = u5.groupby("coin").apply(summ)
    out["up_h5_by_year"] = u5.groupby("year").apply(summ)
    dn = df[df.s < 0]
    out["down_by_h"] = dn.groupby("h").apply(summ)
    return out
