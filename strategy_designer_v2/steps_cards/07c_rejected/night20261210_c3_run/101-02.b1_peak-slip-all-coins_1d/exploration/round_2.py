def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            hi = c.rolling(20, min_periods=20).max()
            slip = (c / hi - 1) / sd
            mu = slip.rolling(60, min_periods=20).mean(); sg = slip.rolling(60, min_periods=20).std()
            zs = (slip - mu) / sg
            ret20 = c.pct_change(20)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            f = b["forecast"].astype(float)
            n = len(b)
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, rc=bool(rc.iloc[i]), slip=slip.iloc[i], zs=zs.iloc[i],
                                     fc=f.iloc[i], r20p=ret20.iloc[i],
                                     ret=c.iloc[i + h] / c.iloc[i] - 1,
                                     r05=(c.iloc[i + 5] / c.iloc[i] - 1) if h == 20 else np.nan,
                                     r520=(c.iloc[i + 20] / c.iloc[i + 5] - 1) if h == 20 else np.nan,
                                     day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows).dropna(subset=["slip"])
    df = df.join(df.groupby(["coin", "h"])["ret"].mean().rename("drift"), on=["coin", "h"])
    df["ex"] = df["ret"] - df["drift"]
    rc = df[df.rc].copy()

    def clus(s, x, y):
        s = s.dropna(subset=[x, y])
        X = np.column_stack([np.ones(len(s)), s[x].values]); Y = s[y].values
        bta = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y - X @ bta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for d, idx in s.groupby("day").indices.items():
            g = X[idx].T @ e[idx]; meat += np.outer(g, g)
        V = XtXi @ meat @ XtXi
        return dict(n=len(s), days=s["day"].nunique(), slope=bta[1], t=bta[1] / np.sqrt(V[1, 1]))
    res = []
    for h in (5, 10, 20):
        s = rc[rc.h == h]
        res.append(dict(h=h, x="raw slip", **clus(s, "slip", "ex")))
        res.append(dict(h=h, x="raw slip, below high only", **clus(s[s.slip < -1e-9], "slip", "ex")))
        res.append(dict(h=h, x="standardised slip", **clus(s, "zs", "ex")))
        res.append(dict(h=h, x="recorded forecast", **clus(s, "fc", "ex")))
        res.append(dict(h=h, x="20d return", **clus(s, "r20p", "ex")))
    s = rc[rc.h == 20]
    res.append(dict(h="0-5 of 20", x="raw slip", **clus(s, "slip", "r05")))
    res.append(dict(h="5-20 of 20", x="raw slip", **clus(s, "slip", "r520")))
    out = {"day-clustered slopes, rising calm": pd.DataFrame(res)}
    out["corr raw slip vs standardised vs forecast (rc)"] = rc[rc.h == 5][["slip", "zs", "fc", "r20p"]].corr()
    s10 = rc[rc.h == 10].copy()
    s10["half"] = np.where(s10["w"].str[1:].astype(int) <= 12, "w1-w12", "w13-w18")
    s10["bin"] = pd.cut(s10["slip"], [-99, -2, -1e-9, 1], labels=["deep<-2", "below", "at high"])
    out["rc h10 by window half and bin"] = s10.groupby(["half", "bin"], observed=True).agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_ret=("ret", "mean"))
    s5 = rc[rc.h == 5].copy()
    s5["btceth"] = s5.coin.isin(["BTCUSD", "ETHUSD"])
    res2 = [dict(group=k, **clus(g, "slip", "ex")) for k, g in s5.groupby("btceth")]
    out["h5 slope BTC/ETH vs others"] = pd.DataFrame(res2)
    d = rc[(rc.h == 10) & (rc.slip < -2)]
    out["deep slip (<-2) h10 total return t"] = f"n={len(d)} mean={d.ret.mean():.4f} t={stats.ttest_1samp(d.ret,0).statistic:.2f}; ex mean={d.ex.mean():.4f} t={stats.ttest_1samp(d.ex,0).statistic:.2f}"
    return out
