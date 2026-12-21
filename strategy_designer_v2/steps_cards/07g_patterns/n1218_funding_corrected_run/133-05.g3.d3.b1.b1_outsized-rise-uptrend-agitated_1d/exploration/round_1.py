def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n - H, H):
                lo = max(0, i - 19)
                vol20 = np.nanstd(r1[lo:i + 1]) if i >= 5 else np.nan
                ret20 = c[i] / c[i - 20] - 1 if i >= 20 else np.nan
                rows.append(dict(coin=coin, w=w, fwd=c[i + H] / c[i] - 1,
                                 r1=r1[i], vol20=vol20, ret20=ret20,
                                 fc=b["forecast"].iloc[i],
                                 pos=b["postRebalance_current_allocation"].iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 wd=ts.iloc[i].weekday(), yr=ts.iloc[i].year))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["z1"] = df["r1"] / df["vol20"]
    out = {}
    def summ(g):
        x = g["ex"].dropna()
        return pd.Series({"n": len(x), "mean_ex": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan,
                          "mean_fwd": g["fwd"].mean()})
    out["by_regime"] = df.groupby(["trend", "agit"]).apply(summ)
    ag = df[df.agit == "agitated"].copy()
    ag["z1q"] = pd.qcut(ag["z1"], 5, labels=False, duplicates="drop")
    out["agit_by_z1_quint"] = ag.groupby("z1q").apply(summ)
    ag["r20q"] = pd.qcut(ag["ret20"], 5, labels=False, duplicates="drop")
    out["agit_by_ret20_quint"] = ag.groupby("r20q").apply(summ)
    df["z1q"] = pd.qcut(df["z1"], 5, labels=False, duplicates="drop")
    out["all_by_z1_quint"] = df.groupby("z1q").apply(summ)
    df["r20q"] = pd.qcut(df["ret20"], 5, labels=False, duplicates="drop")
    out["all_by_ret20_quint_trend"] = df.groupby(["trend", "r20q"]).apply(summ)
    out["agit_trend_z1"] = ag.groupby(["trend", "z1q"]).apply(summ)
    ag["vq"] = pd.qcut(ag["vol20"], 3, labels=False, duplicates="drop")
    out["agit_by_vol"] = ag.groupby("vq").apply(summ)
    out["agit_weekday"] = ag.groupby("wd").apply(summ)
    out["agit_fc_pos_vs_zero"] = ag.groupby(ag["fc"] > 0).apply(summ)
    # book daily
    d = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; t["w"] = w; d.append(t)
    D = pd.concat(d)
    D["yr"] = pd.to_datetime(D["day"]).dt.year
    out["book_by_year"] = D.groupby("yr").agg(n=("book_return", "count"), book=("book_return", "mean"), coin=("coin_return", "mean"))
    out["book_by_coin"] = D.groupby("coin").agg(n=("book_return", "count"), book=("book_return", "mean"), coin=("coin_return", "mean"))
    return out
