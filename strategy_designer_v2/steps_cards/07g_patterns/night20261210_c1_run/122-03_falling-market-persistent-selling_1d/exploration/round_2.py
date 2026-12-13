import numpy as np, pandas as pd

def explore(data):
    out = {}
    bars = data["bars"]
    L = "debug_info.components.down_share.last_history_value"
    P = "debug_info.components.down_share.post_pipeline_value"
    vals = []
    for c, ws in bars.items():
        for w, b in ws.items():
            m = b.regime_trend == "falling"
            lh = pd.to_numeric(b.loc[m, L], errors="coerce")
            pp = pd.to_numeric(b.loc[m, P], errors="coerce")
            cl = b.close.astype(float)
            d = cl.diff()
            up = (d > 0).astype(float).rolling(20).mean() - 0.5
            vals.append(pd.DataFrame(dict(lh=lh.values, pp=pp.values, upc=up[m].values)))
    v = pd.concat(vals)
    out["component_values_falling"] = v.describe().T
    out["corr_lh_vs_upshare"] = float(v[["lh", "upc"]].dropna().corr().iloc[0, 1])

    recs = []
    for H in [5, 10, 20]:
        for c, ws in bars.items():
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                cl = b.close.astype(float)
                lr = np.log(cl).diff()
                ma200 = None
                vol20 = lr.rolling(20).std()
                vol90 = lr.rolling(90).std()
                fwd = cl.shift(-H) / cl - 1
                idx = np.arange(0, len(b), H)
                recs.append(pd.DataFrame(dict(
                    H=H, coin=c, win=w,
                    day=pd.to_datetime(b.timestamp.iloc[idx]).dt.strftime("%Y-%m-%d").values,
                    r1=(cl / cl.shift(1) - 1).iloc[idx].values,
                    r5=(cl / cl.shift(5) - 1).iloc[idx].values,
                    r20=(cl / cl.shift(20) - 1).iloc[idx].values,
                    r60=(cl / cl.shift(60) - 1).iloc[idx].values,
                    dd60=(cl / cl.rolling(60).max() - 1).iloc[idx].values,
                    vr=(vol20 / vol90).iloc[idx].values,
                    fwd=fwd.iloc[idx].values,
                    trend=b.regime_trend.iloc[idx].values, agit=b.regime_agitation.iloc[idx].values)))
    g = pd.concat(recs).dropna(subset=["fwd"])
    g["ex"] = g.fwd - g.groupby(["H", "coin"]).fwd.transform("mean")
    g["zex"] = g.ex / g.groupby(["H", "coin"]).fwd.transform("std")

    def slope(sub, x):
        sub = sub.dropna(subset=[x, "zex"])
        if len(sub) < 30:
            return [np.nan, np.nan, len(sub), 0]
        X = (sub[x] - sub[x].mean()) / sub[x].std(); y = sub.zex
        beta = (X * y).sum() / (X * X).sum()
        res = y - y.mean() - beta * X
        clu = (X * res).groupby(sub.day.values).sum()
        G = len(clu)
        se = np.sqrt((clu ** 2).sum() * G / (G - 1)) / (X * X).sum()
        return [beta, beta / se, len(sub), G]

    rows = []
    for H in [5, 10, 20]:
        for t in ["falling", "rising", "choppy"]:
            s = g[(g.H == H) & (g.trend == t)]
            for x in ["r1", "r5", "r20", "r60", "dd60", "vr"]:
                rows.append([H, t, x] + slope(s, x))
    out["std_slopes"] = pd.DataFrame(rows, columns=["H", "trend", "x", "beta_per_sd", "t", "n", "days"])

    f = g[(g.H == 10) & (g.trend == "falling")].dropna(subset=["dd60"]).copy()
    f["q"] = pd.qcut(f.dd60.rank(method="first"), 5, labels=False)
    out["falling_dd60_q_H10"] = f.groupby("q").agg(dd60=("dd60", "mean"), fwd=("fwd", "mean"),
                                                   zex=("zex", "mean"), n=("zex", "size"))
    f = g[(g.H == 20) & (g.trend == "falling")].dropna(subset=["r60"]).copy()
    f["q"] = pd.qcut(f.r60.rank(method="first"), 5, labels=False)
    out["falling_r60_q_H20"] = f.groupby("q").agg(r60=("r60", "mean"), fwd=("fwd", "mean"),
                                                  zex=("zex", "mean"), n=("zex", "size"))
    return out
