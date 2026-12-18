import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 40: continue
            c = b["close"].astype(float)
            tc = b["trade_count"].astype(float)
            vol = b["volume"].astype(float)
            size = vol / tc.replace(0, np.nan)
            ret1 = c.pct_change()
            sd = ret1.rolling(30).std().shift(1)
            cnt_ex = tc / tc.rolling(30).mean().shift(1) - 1
            size_ex = size / size.rolling(30).mean().shift(1) - 1
            n = len(b)
            for h in [1, 2, 3, 5]:
                fwd = c.shift(-h) / c - 1
                for i in np.arange(0, n, h):
                    if i + h >= n or pd.isna(sd.iloc[i]) or pd.isna(cnt_ex.iloc[i]) or pd.isna(size_ex.iloc[i]) or pd.isna(ret1.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     yr=str(b["timestamp"].iloc[i])[:4],
                                     z=ret1.iloc[i] / sd.iloc[i], cnt=cnt_ex.iloc[i], sz=size_ex.iloc[i],
                                     fwd=fwd.iloc[i], trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd"] - df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["sgn"] = np.sign(df["z"])
    df["cont"] = df["ex"] * df["sgn"]
    df["tot"] = df["fwd"] * df["sgn"]

    def summ(g):
        if len(g) < 10: return pd.Series(dict(n=len(g), cont_mean=np.nan, t=np.nan, tot=np.nan))
        d = g.groupby("day")["cont"].sum(); nd = len(d); m = g["cont"].mean()
        se = np.sqrt((d - d.mean()).pow(2).sum() * nd / (nd - 1)) / len(g)
        return pd.Series(dict(n=len(g), cont_mean=m, t=m / se, tot=g["tot"].mean()))

    df["burst"] = (df["cnt"] > 0) & (df["sz"] < 0)
    out = {}
    b = df[df.burst & (df.sgn != 0)].copy()
    b["side"] = np.where(b.sgn < 0, "down_day", "up_day")
    out["burst_side_h"] = b.groupby(["h", "side"]).apply(summ)
    nb = df[~df.burst & (df.sgn != 0)].copy()
    nb["side"] = np.where(nb.sgn < 0, "down_day", "up_day")
    out["nonburst_side_h"] = nb.groupby(["h", "side"]).apply(summ)
    dn = b[b.side == "down_day"].copy()
    dn["strength"] = dn["cnt"] * (-dn["sz"]) * dn["z"].abs()
    dn["q"] = dn.groupby("h")["strength"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["down_burst_tercile_h"] = dn.groupby(["h", "q"]).apply(summ)
    dn["cq"] = dn.groupby("h")["cnt"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["down_burst_cnt_tercile_h"] = dn.groupby(["h", "cq"]).apply(summ)
    d2 = dn[dn.h == 2]
    out["down_burst_h2_year"] = d2.groupby("yr").apply(summ)
    out["down_burst_h2_trend"] = d2.groupby("trend").apply(summ)
    out["down_burst_h2_ag"] = d2.groupby("ag").apply(summ)
    out["down_burst_h2_coin"] = d2.groupby("coin").apply(summ)
    # all down days by count excess tercile, h2
    ad = df[(df.h == 2) & (df.sgn < 0)].copy()
    ad["cq"] = pd.qcut(ad["cnt"].rank(method="first"), 3, labels=False)
    ad["sq"] = pd.qcut(ad["sz"].rank(method="first"), 3, labels=False)
    out["all_down_h2_cnt_x_size"] = ad.groupby(["cq", "sq"]).apply(summ)
    return out
