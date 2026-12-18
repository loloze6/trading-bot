import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [b[f"other_close_{k}"].astype(float) for k in range(1, 12) if f"other_close_{k}" in b]
            lc = np.log(c)
            for L in (3, 7, 14, 30, 60):
                own = lc - lc.shift(L)
                oth = pd.concat([np.log(o) - np.log(o.shift(L)) for o in oc], axis=1)
                b[f"lead{L}"] = own - oth.mean(axis=1)
                b[f"mkt{L}"] = oth.mean(axis=1)
                allm = pd.concat([own, oth], axis=1)
                b[f"rank{L}"] = allm.rank(axis=1, pct=True).iloc[:, 0]
            for h in (3, 7, 14, 30):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b)); b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin","win","day","pos"] + [f"lead{L}" for L in (3,7,14,30,60)] +
                          [f"rank{L}" for L in (3,7,14,30,60)] + ["mkt30","mkt7","f3","f7","f14","f30",
                          "regime_trend","regime_agitation"]])
    d = pd.concat(rows, ignore_index=True)
    out = {}
    def clust_t(x, y, day):
        # slope of excess return on standardised x, t with day-clustered sums
        x = (x - x.mean()) / x.std()
        beta = (x * y).sum() / (x * x).sum()
        e = x * (y - beta * x)
        s = e.groupby(day).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (x * x).sum()
        return beta, beta / se, G
    res = []
    for h in (3, 7, 14, 30):
        g = d[d.pos % h == 0].dropna(subset=[f"f{h}"]).copy()
        g["ex"] = g[f"f{h}"] - g.groupby("coin")[f"f{h}"].transform("mean")
        for L in (3, 7, 14, 30, 60):
            for var in ("lead", "rank"):
                gg = g.dropna(subset=[f"{var}{L}"])
                b_, t_, G = clust_t(gg[f"{var}{L}"], gg["ex"], gg["day"])
                res.append(dict(h=h, L=L, var=var, n=len(gg), days=G, slope_per_sd=b_, t=t_))
    out["slope of excess fwd return on lead/rank (per sd), day-clustered t"] = pd.DataFrame(res)
    # conditional on market direction and side, 7d and 14d horizons
    res = []
    for h in (7, 14):
        g = d[d.pos % h == 0].dropna(subset=[f"f{h}", "lead30"]).copy()
        g["ex"] = g[f"f{h}"] - g.groupby("coin")[f"f{h}"].transform("mean")
        for mk in ("down", "up"):
            for side in ("lead>0", "lead<0", "all"):
                gg = g[(g.mkt30 < 0) if mk == "down" else (g.mkt30 > 0)]
                if side == "lead>0": gg = gg[gg.lead30 > 0]
                if side == "lead<0": gg = gg[gg.lead30 < 0]
                for L in (7, 30):
                    b_, t_, G = clust_t(gg[f"lead{L}"], gg["ex"], gg["day"])
                    res.append(dict(h=h, mkt30=mk, side=side, L=L, n=len(gg), slope=b_, t=t_))
    out["by market direction and side"] = pd.DataFrame(res)
    # trend regime split, 14d, lead7 and lead30
    res = []
    g = d[d.pos % 14 == 0].dropna(subset=["f14"]).copy()
    g["ex"] = g["f14"] - g.groupby("coin")["f14"].transform("mean")
    for r, gg in g.groupby("regime_trend"):
        for L in (7, 30):
            x = gg.dropna(subset=[f"lead{L}"])
            if len(x) > 20:
                b_, t_, G = clust_t(x[f"lead{L}"], x["ex"], x["day"])
                res.append(dict(trend=r, L=L, n=len(x), slope=b_, t=t_))
    out["14d by trend"] = pd.DataFrame(res)
    return out
