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
            for L in (7, 30):
                own = lc - lc.shift(L)
                oth = pd.concat([np.log(o) - np.log(o.shift(L)) for o in oc], axis=1)
                b[f"lead{L}"] = own - oth.mean(axis=1)
                b[f"mkt{L}"] = oth.mean(axis=1)
            for h in (3, 7, 14, 30):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","win","year","pos","lead7","lead30","mkt30","f3","f7","f14","f30",
                           "regime_trend","regime_agitation","forecast"]])
    d = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in (3, 7, 14, 30):
        g = d[d.pos % h == 0].dropna(subset=[f"f{h}", "lead30"]).copy()
        drift = g.groupby("coin")[f"f{h}"].transform("mean")
        g["ex"] = g[f"f{h}"] - drift
        for L in (7, 30):
            gg = g.dropna(subset=[f"lead{L}"])
            r, p = stats.spearmanr(gg[f"lead{L}"], gg["ex"])
            gg = gg.assign(q=pd.qcut(gg[f"lead{L}"], 5, labels=False))
            m = gg.groupby("q")["ex"].mean()
            res.append(dict(h=h, L=L, n=len(gg), rho=r, p=p, **{f"q{i}": m[i] for i in range(5)}))
    out["horizon x lookback: excess fwd return by lead quintile (q4 = top lead)"] = pd.DataFrame(res)
    # 7-day horizon, lead30 detail by regime/coin/year
    g = d[d.pos % 7 == 0].dropna(subset=["f7", "lead30"]).copy()
    g["ex"] = g["f7"] - g.groupby("coin")["f7"].transform("mean")
    g["top"] = g["lead30"] > 0
    def summ(x):
        a = x[x.top]["ex"]; bb = x[~x.top]["ex"]
        t = stats.ttest_ind(a, bb, equal_var=False).statistic if len(a) > 2 and len(bb) > 2 else np.nan
        return pd.Series(dict(n_lead=len(a), ex_lead=a.mean(), n_lag=len(bb), ex_lag=bb.mean(), t_lead_minus_lag=t,
                              rho=stats.spearmanr(x.lead30, x.ex)[0]))
    out["by trend"] = g.groupby("regime_trend").apply(summ)
    out["by agitation"] = g.groupby("regime_agitation").apply(summ)
    g["reg"] = g.regime_trend + " " + g.regime_agitation
    out["by regime"] = g.groupby("reg").apply(summ)
    out["by coin"] = g.groupby("coin").apply(summ)
    out["by year"] = g.groupby("year").apply(summ)
    g["mktup"] = np.where(g.mkt30 > 0, "mkt30 up", "mkt30 down")
    out["by market 30d direction"] = g.groupby("mktup").apply(summ)
    return out
