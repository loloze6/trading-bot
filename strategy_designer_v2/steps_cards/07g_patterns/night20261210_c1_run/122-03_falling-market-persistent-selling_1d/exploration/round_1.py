import numpy as np, pandas as pd

def explore(data):
    out = {}
    bars = data["bars"]
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            ppv = b["debug_info.components.down_share.post_pipeline_value"] if "debug_info.components.down_share.post_pipeline_value" in b else None
            lhv = b["debug_info.components.down_share.last_history_value"] if "debug_info.components.down_share.last_history_value" in b else None
            rows.append(dict(coin=c, n=len(b),
                             falling=int((b.regime_trend == "falling").sum()),
                             slot_unknown=int((b.regime == "unknown").sum()),
                             fc_nonzero=int((b.forecast != 0).sum()),
                             ppv_notna=0 if ppv is None else int(pd.to_numeric(ppv, errors="coerce").notna().sum()),
                             ppv_neg=0 if ppv is None else int((pd.to_numeric(ppv, errors="coerce") < 0).sum()),
                             lhv_notna=0 if lhv is None else int(pd.to_numeric(lhv, errors="coerce").notna().sum())))
    out["diag"] = pd.DataFrame(rows).groupby("coin").sum()

    H = 10
    recs = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b.close.astype(float)
            d = cl.diff()
            down = (d < 0).astype(float)
            down[d.isna()] = np.nan
            ds = down.rolling(20).mean()
            r20 = cl / cl.shift(20) - 1
            fwd = cl.shift(-H) / cl - 1
            idx = np.arange(0, len(b), H)
            recs.append(pd.DataFrame(dict(
                coin=c, win=w,
                day=pd.to_datetime(b.timestamp.iloc[idx]).dt.strftime("%Y-%m-%d").values,
                ds=ds.iloc[idx].values, r20=r20.iloc[idx].values, fwd=fwd.iloc[idx].values,
                trend=b.regime_trend.iloc[idx].values, agit=b.regime_agitation.iloc[idx].values)))
    g = pd.concat(recs).dropna(subset=["fwd"])
    g["ex"] = g.fwd - g.groupby("coin").fwd.transform("mean")
    g["zex"] = g.ex / g.groupby("coin").fwd.transform("std")

    def slope(sub, x):
        sub = sub.dropna(subset=[x, "zex"])
        if len(sub) < 30:
            return [np.nan, np.nan, len(sub), 0]
        X = sub[x] - sub[x].mean(); y = sub.zex
        beta = (X * y).sum() / (X * X).sum()
        res = y - y.mean() - beta * X
        clu = (X * res).groupby(sub.day.values).sum()
        G = len(clu)
        se = np.sqrt((clu ** 2).sum() * G / (G - 1)) / (X * X).sum()
        return [beta, beta / se, len(sub), G]

    rows = []
    for t in ["falling", "rising", "choppy"]:
        s = g[g.trend == t]
        for x in ["ds", "r20"]:
            rows.append([t, "all", x] + slope(s, x))
            for a in ["calm", "agitated"]:
                rows.append([t, a, x] + slope(s[s.agit == a], x))
    out["slopes_zex_on_x"] = pd.DataFrame(rows, columns=["trend", "agit", "x", "beta", "t", "n", "days"])

    f = g[g.trend == "falling"].dropna(subset=["ds"]).copy()
    f["q"] = pd.qcut(f.ds.rank(method="first"), 5, labels=False)
    out["falling_ds_quintiles"] = f.groupby("q").agg(ds=("ds", "mean"), fwd=("fwd", "mean"),
                                                     ex=("ex", "mean"), zex=("zex", "mean"), n=("ex", "size"))
    f2 = g[g.trend == "falling"].dropna(subset=["r20"]).copy()
    f2["q"] = pd.qcut(f2.r20.rank(method="first"), 5, labels=False)
    out["falling_r20_quintiles"] = f2.groupby("q").agg(r20=("r20", "mean"), fwd=("fwd", "mean"),
                                                       ex=("ex", "mean"), zex=("zex", "mean"), n=("ex", "size"))
    out["by_regime"] = g.groupby(["trend", "agit"]).agg(fwd=("fwd", "mean"), zex=("zex", "mean"), n=("fwd", "size"))
    return out
