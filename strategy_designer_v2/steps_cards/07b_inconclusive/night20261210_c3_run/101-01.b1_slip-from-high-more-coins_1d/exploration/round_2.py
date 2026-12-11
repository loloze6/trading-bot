def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [10, 20]
    rows = []
    allret = {h: {} for h in H}
    col = "debug_info.components.slip.post_pipeline_value"
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            hi = c.rolling(20, min_periods=20).max()
            vol = c.pct_change().rolling(30, min_periods=30).std()
            slip = (c - hi) / hi / vol
            fc = pd.to_numeric(b[col], errors="coerce") if col in b.columns else pd.Series(np.nan, index=b.index)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                allret[h].setdefault(coin, []).extend(fwd.iloc[idx].dropna().tolist())
                for i in idx:
                    if i + h < len(b) and rc.iloc[i] and not np.isnan(slip.iloc[i]):
                        rows.append(dict(coin=coin, h=h, slip=slip.iloc[i], fc=fc.iloc[i], ret=fwd.iloc[i],
                                         day=ts.iloc[i].normalize(), year=ts.iloc[i].year))
    df = pd.DataFrame(rows)
    drift = {h: {k: np.mean(v) for k, v in allret[h].items()} for h in H}
    df["ex"] = df.apply(lambda r: r["ret"] - drift[r["h"]][r["coin"]], axis=1)
    def clus(d, x):
        d = d.dropna(subset=[x, "ex"])
        X = np.column_stack([np.ones(len(d)), d[x].values]); y = d["ex"].values
        XtX = np.linalg.inv(X.T @ X); beta = XtX @ X.T @ y; e = y - X @ beta
        meat = np.zeros((2, 2))
        for _, g in d.assign(e=e).groupby("day"):
            Xi = np.column_stack([np.ones(len(g)), g[x].values]); s = Xi.T @ g["e"].values
            meat += np.outer(s, s)
        G = d["day"].nunique(); n = len(d)
        V = XtX @ meat @ XtX * G / (G - 1) * (n - 1) / (n - 2)
        return dict(n=n, days=G, slope=beta[1], t=beta[1] / np.sqrt(V[1, 1]))
    out = {}
    res = []
    for h in H:
        d = df[df.h == h]
        res.append(dict(h=h, x="raw slip", **clus(d, "slip")))
        res.append(dict(h=h, x="forecast", **clus(d, "fc")))
        res.append(dict(h=h, x="raw slip, below high only", **clus(d[d.slip < 0], "slip")))
        res.append(dict(h=h, x="forecast, both present", **clus(d.dropna(subset=["fc"]), "fc")))
        res.append(dict(h=h, x="raw slip, both present", **clus(d.dropna(subset=["fc"]), "slip")))
    out["clustered"] = pd.DataFrame(res)
    d20 = df[df.h == 20].dropna(subset=["fc"])
    out["corr_slip_fc_h20"] = float(np.corrcoef(d20["slip"], d20["fc"])[0, 1])
    d10 = df[df.h == 10]
    d10q = d10.assign(q=pd.qcut(d10["slip"].rank(method="first"), 5, labels=False))
    out["h10_quintile"] = d10q.groupby("q").agg(n=("ex", "size"), slip=("slip", "mean"), ex=("ex", "mean"),
                                                ret=("ret", "mean"), share_neg=("ret", lambda x: (x < 0).mean()))
    out["share_at_high_h20"] = float((df[df.h == 20].slip == 0).mean())
    return out
