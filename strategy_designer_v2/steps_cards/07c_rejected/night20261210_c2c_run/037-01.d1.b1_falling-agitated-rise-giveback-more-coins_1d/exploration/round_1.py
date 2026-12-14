import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            allr.append(c.pct_change().dropna())
        drift1 = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = r / sd
            df = pd.DataFrame({"z": z, "r": r,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"].astype(float)})
            for h in (1, 2, 3, 5):
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["coin"] = coin; df["win"] = w; df["drift1"] = drift1
            df["year"] = pd.to_datetime(b["timestamp"]).dt.year
            df["pos"] = np.arange(len(df))
            rows.append(df)
    d = pd.concat(rows, ignore_index=True).dropna(subset=["z", "f1"])
    d["u1"] = d["f1"] - d["drift1"]
    fa = d[(d.trend == "falling") & (d.agit == "agitated")]
    bins = [-np.inf, -2, -1, -0.5, 0, 0.5, 1, 2, np.inf]
    fa = fa.assign(zb=pd.cut(fa.z, bins))

    def summ(g, col="u1"):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean_%": 100 * x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})

    out = {}
    out["FA next-day unusual by z bin"] = fa.groupby("zb").apply(summ)
    # by regime: ordinary rises 0<z<=1
    d["reg"] = d.trend + "_" + d.agit
    ordr = d[(d.z > 0) & (d.z <= 1)]
    out["ordinary rise next-day by regime"] = ordr.groupby("reg").apply(summ)
    allr_ = d[(d.z > 1)]
    out["big rise z>1 next-day by regime"] = allr_.groupby("reg").apply(summ)
    # FA ordinary rises: by coin, by year
    fo = fa[(fa.z > 0) & (fa.z <= 1)]
    out["FA ordinary rise by coin"] = fo.groupby("coin").apply(summ)
    out["FA ordinary rise by year"] = fo.groupby("year").apply(summ)
    # longer horizons FA, non-overlapping grid per h, unusual = f_h - h*drift1 approx
    hz = []
    for h in (1, 2, 3, 5):
        g = fa[(fa.pos % h) == 0].copy()
        g["u"] = g[f"f{h}"] - h * g["drift1"]
        for name, s in [("z<=-1", g.z <= -1), ("-1<z<=0", (g.z > -1) & (g.z <= 0)),
                        ("0<z<=1", (g.z > 0) & (g.z <= 1)), ("z>1", g.z > 1)]:
            x = g.loc[s, "u"].dropna()
            hz.append({"h": h, "grp": name, "n": len(x), "mean_%": 100 * x.mean(),
                       "t": x.mean() / (x.std() / np.sqrt(len(x)))})
    out["FA horizons by z group"] = pd.DataFrame(hz)
    # slope of next-day on z within FA, for z>0 and all
    for nm, s in [("FA all z", fa), ("FA z>0", fa[fa.z > 0]), ("FA z<0", fa[fa.z < 0])]:
        lr = stats.linregress(s.z, s.u1)
        out[f"slope u1 on z, {nm}"] = f"slope%={100*lr.slope:.3f} t={lr.slope/lr.stderr:.2f} n={len(s)}"
    # 5-day prior return effect in FA
    return out
