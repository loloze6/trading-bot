def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    drift = {}; usual = {}
    for coin, wins in bars.items():
        for H in (6,):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                rs.extend(c[idx + H] / c[idx] - 1)
            drift[coin] = np.mean(rs); usual[coin] = np.std(rs, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values.astype(float); n = len(b)
            vm = pd.Series(v).shift(1).rolling(30).mean().values
            ratio = v / vm
            up = np.r_[np.nan, c[1:] / c[:-1] - 1]
            absr = pd.Series(np.abs(up)).shift(1).rolling(30).mean().values
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n, 6):
                for j in range(i, min(i + 6, n)):
                    if up[j] > 0 and np.isfinite(ratio[j]) and ratio[j] >= 1.5 and j + 6 < n and np.isfinite(absr[j]):
                        u = c[j + 6] / c[j] - 1 - drift[coin]
                        rows.append(dict(coin=coin, ratio=ratio[j], ret1=up[j], rel=up[j] / absr[j],
                                         trend=b["regime_trend"].iat[j], year=ts.iat[j].year,
                                         day=ts.iat[j].floor("D"), u6=u, s6=u / usual[coin]))
                        break
    df = pd.DataFrame(rows)
    def tday(x):
        g = x.groupby("day")["u6"].sum(); D = len(g)
        se = np.sqrt((g ** 2).sum() * D / (D - 1)) / len(x)
        return x["u6"].mean() / se
    def summ(s):
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "mean_u6": s["u6"].mean(),
                          "median_u6": s["u6"].median(), "share_pos": (s["u6"] > 0).mean(),
                          "t": tday(s) if s["day"].nunique() > 2 else np.nan, "strength": s["s6"].mean()})
    res = {}
    r = df[df.trend == "rising"].copy()
    r["relq"] = pd.qcut(r["rel"], 5, labels=False)
    res["rising_by_relsize_q"] = r.groupby("relq").apply(summ)
    df["relq"] = pd.qcut(df["rel"], 5, labels=False)
    res["all_by_trend_relq"] = df.groupby(["trend", "relq"]).apply(summ)
    top = r[r.relq == 4]
    res["rising_top_by_year"] = top.groupby("year").apply(summ)
    res["rising_top_by_coin"] = top.groupby("coin").apply(summ)
    res["rising_top_ex2017"] = summ(top[top.year != 2017])
    top2 = top.copy(); top2["vq"] = pd.qcut(top2["ratio"], 3, labels=False)
    res["rising_top_by_volume_tercile"] = top2.groupby("vq").apply(summ)
    res["corr_rel_u6_rising_spearman"] = float(r[["rel", "u6"]].corr("spearman").iloc[0, 1])
    res["corr_ratio_u6_rising_spearman"] = float(r[["ratio", "u6"]].corr("spearman").iloc[0, 1])
    return res
