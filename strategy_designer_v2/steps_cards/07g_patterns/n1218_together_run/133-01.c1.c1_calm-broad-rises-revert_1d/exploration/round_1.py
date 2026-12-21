def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r3 = c / c.shift(3) - 1
            r1 = c / c.shift(1) - 1
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            O3 = O / O.shift(3) - 1
            O1 = O / O.shift(1) - 1
            nvalid = O3.notna().sum(axis=1)
            up = (O3 > 0).sum(axis=1)
            dn = (O3 < 0).sum(axis=1)
            share_up = up / nvalid.replace(0, np.nan)
            net = (up - dn) / nvalid.replace(0, np.nan)
            mkt3 = O3.mean(axis=1)
            mkt1 = O1.mean(axis=1)
            fwd5 = c.shift(-5) / c - 1
            fwd1 = c.shift(-1) / c - 1
            vol20 = r1.rolling(20).std()
            n = len(b)
            for i in range(0, n, 5):
                rows.append(dict(coin=coin, w=w, i=i, ts=b["timestamp"].iloc[i],
                                 r3=r3.iloc[i], share_up=share_up.iloc[i], net=net.iloc[i],
                                 mkt3=mkt3.iloc[i], fwd5=fwd5.iloc[i], vol20=vol20.iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 nvalid=nvalid.iloc[i], alloc=b["postRebalance_current_allocation"].iloc[i]))
    d = pd.DataFrame(rows).dropna(subset=["r3", "fwd5", "net"])
    d = d[d["nvalid"] >= 3]
    drift = d.groupby("coin")["fwd5"].transform("mean")
    d["u5"] = d["fwd5"] - drift
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["idio3"] = d["r3"] - d["mkt3"]
    out = {}
    out["n_cases"] = len(d)

    def tday(x):
        g = x.groupby("day")["u5"].sum()
        nd = len(g)
        m = x["u5"].mean()
        se = np.sqrt((g - g.mean() * 0).pow(2).sum()) / len(x) if len(x) else np.nan
        return pd.Series({"n": len(x), "days": nd, "mean_u5": m, "t_day": m / se if se else np.nan})

    def tday2(x):
        dev = x["u5"] - x["u5"].mean()
        g = dev.groupby(x["day"]).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / max(G - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "days": G, "mean_u5": x["u5"].mean(), "t_day": x["u5"].mean() / se if se > 0 else np.nan})

    d["coin_dir"] = np.where(d["r3"] > 0, "up", "down")
    d["breadth_b"] = pd.cut(d["net"], [-1.01, -0.5, -0.1, 0.1, 0.5, 1.01], labels=["dn_broad", "dn", "split", "up", "up_broad"])
    out["by_dir_breadth"] = d.groupby(["coin_dir", "breadth_b"]).apply(tday2)
    out["by_dir_agit"] = d.groupby(["coin_dir", "agit"]).apply(tday2)
    out["by_dir_trend"] = d.groupby(["coin_dir", "trend"]).apply(tday2)
    # idiosyncratic 3d move quintile
    d["idq"] = pd.qcut(d["idio3"], 5, labels=False)
    out["by_idio_q"] = d.groupby("idq").apply(tday2)
    d["mq"] = pd.qcut(d["mkt3"], 5, labels=False)
    out["by_mkt3_q"] = d.groupby("mq").apply(tday2)
    out["by_idio_q_agit"] = d.groupby(["agit", "idq"]).apply(tday2)
    # corr signed
    for col in ["r3", "idio3", "mkt3", "net"]:
        x = d[[col, "u5"]].dropna()
        out["spearman_" + col] = round(stats.spearmanr(x[col], x["u5"])[0], 4)
    # book by year
    dl = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            x = dd.copy(); x["coin"] = coin; x["w"] = w; dl.append(x)
    D = pd.concat(dl)
    D["year"] = pd.to_datetime(D["day"]).dt.year
    out["book_by_year"] = D.groupby("year")[["book_return", "coin_return"]].mean() * 1e4
    out["coin_counts"] = d.groupby("coin").size()
    return out
