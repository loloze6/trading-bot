def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    def tclu(u, day):
        u = pd.Series(u).reset_index(drop=True); day = pd.Series(day).reset_index(drop=True)
        m = u.mean(); dev = u - m
        g = dev.groupby(day).sum(); G = len(g)
        se = np.sqrt((g ** 2).sum() * G / max(G - 1, 1)) / len(u)
        return pd.Series({"n": len(u), "days": G, "mean": m, "t": m / se if se > 0 else np.nan})
    rows5, rows1 = [], []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c / c.shift(1) - 1
            r3 = c / c.shift(3) - 1
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            O3 = (O / O.shift(3) - 1)
            nv = O3.notna().sum(axis=1)
            net = ((O3 > 0).sum(axis=1) - (O3 < 0).sum(axis=1)) / nv.replace(0, np.nan)
            vol20 = r1.rolling(20).std()
            vol90 = r1.rolling(90).std()
            z1 = r1 / vol20
            fwd5 = c.shift(-5) / c - 1
            fwd1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b), 5):
                rows5.append(dict(coin=coin, w=w, ts=ts.iloc[i], r3=r3.iloc[i], net=net.iloc[i], nv=nv.iloc[i],
                                  fwd5=fwd5.iloc[i], vr=vol20.iloc[i] / vol90.iloc[i] if vol90.iloc[i] else np.nan,
                                  r3z=r3.iloc[i] / (vol20.iloc[i] * np.sqrt(3)) if vol20.iloc[i] else np.nan,
                                  trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
            for i in range(len(b)):
                rows1.append(dict(coin=coin, ts=ts.iloc[i], z1=z1.iloc[i], fwd1=fwd1.iloc[i],
                                  trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                  wd=ts.iloc[i].dayofweek))
    d = pd.DataFrame(rows5).dropna(subset=["r3", "fwd5"])
    d["u5"] = d["fwd5"] - d.groupby("coin")["fwd5"].transform("mean")
    d["day"] = d["ts"].dt.floor("D")
    d["sgn"] = np.sign(d["r3"])
    d["s_u5"] = d["sgn"] * d["u5"]
    # continuation by trend, graded by r3z
    x = d.dropna(subset=["r3z"])
    x["zq"] = pd.qcut(x["r3z"], 5, labels=False)
    out["u5_by_r3z_q"] = x.groupby("zq").apply(lambda g: tclu(g["u5"], g["day"]))
    out["u5_by_trend_r3zq"] = x.groupby(["trend", "zq"]).apply(lambda g: tclu(g["u5"], g["day"]))
    out["signed_cont_by_trend"] = d.groupby("trend").apply(lambda g: tclu(g["s_u5"], g["day"]))
    xv = d.dropna(subset=["vr"]); xv["vq"] = pd.qcut(xv["vr"], 4, labels=False)
    out["u5_by_volratio_q"] = xv.groupby("vq").apply(lambda g: tclu(g["u5"], g["day"]))
    out["signedcont_by_volratio_q"] = xv.groupby("vq").apply(lambda g: tclu(g["s_u5"], g["day"]))
    # lone vs broad contrast: agreement of coin dir with net
    y = d[(d["nv"] >= 3)].dropna(subset=["net"]).copy()
    y["agree"] = y["sgn"] * y["net"]
    y["aq"] = pd.qcut(y["agree"], 3, labels=False, duplicates="drop")
    out["signedcont_by_agreement_tercile"] = y.groupby("aq").apply(lambda g: tclu(g["s_u5"], g["day"]))
    out["spearman_agree_scont"] = round(stats.spearmanr(y["agree"], y["s_u5"])[0], 4)
    # daily: after large 1d moves
    e = pd.DataFrame(rows1).dropna(subset=["z1", "fwd1"])
    e["u1"] = e["fwd1"] - e.groupby("coin")["fwd1"].transform("mean")
    e["day"] = e["ts"].dt.floor("D")
    e["zb"] = pd.cut(e["z1"], [-99, -2, -1, 1, 2, 99])
    out["u1_after_z1"] = e.groupby("zb").apply(lambda g: tclu(g["u1"], g["day"]))
    out["u1_after_z1_agit"] = e.groupby(["agit", "zb"]).apply(lambda g: tclu(g["u1"], g["day"]))
    out["u1_by_weekday"] = e.groupby("wd").apply(lambda g: tclu(g["u1"], g["day"]))
    # book days: largest gains / losses
    dl = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            z = dd.copy(); z["coin"] = coin; dl.append(z)
    D = pd.concat(dl).dropna(subset=["book_return"])
    B = D.groupby("day")[["book_return", "coin_return"]].mean()
    q = B["book_return"]
    out["book_extremes"] = pd.DataFrame({
        "worst5pct_book": B[q <= q.quantile(0.05)].mean() * 1e4,
        "best5pct_book": B[q >= q.quantile(0.95)].mean() * 1e4,
        "all": B.mean() * 1e4})
    out["book_coin_corr"] = round(B.corr().iloc[0, 1], 4)
    return out
