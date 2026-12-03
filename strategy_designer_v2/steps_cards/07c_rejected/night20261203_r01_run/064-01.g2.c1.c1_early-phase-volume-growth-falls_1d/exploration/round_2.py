import numpy as np, pandas as pd
from scipy import stats

def tday(df, col):
    x = df.dropna(subset=[col])
    if len(x) < 3: return np.nan, 0
    s = x.groupby("day")[col].sum()
    D = len(s)
    m = x[col].mean()
    dev = (x[col] - m).groupby(x["day"]).sum()
    se = np.sqrt((dev**2).sum() * D/(D-1)) / len(x)
    return m/se if se > 0 else np.nan, D

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            m1 = v.rolling(30).mean(); m0 = v.shift(30).rolling(30).mean()
            b["vg"] = np.log(m1 / m0)
            b["vg7"] = np.log(v.rolling(7).mean() / v.shift(7).rolling(23).mean())
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            grp = (ra != ra.shift()).cumsum()
            b["age"] = ra.groupby(grp).cumcount() + 1
            b["ra"] = ra
            b["r5"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["dd20"] = c / c.rolling(20).max() - 1
            lr = np.log(c).diff()
            b["volr"] = lr.rolling(10).std() / lr.rolling(60).std()
            for h in (3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin","pos","year","day","vg","vg7","ra","age","r5","r20","dd20","volr","f3","f5","f10"]])
    d = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in (3, 5, 10):
        g = d[d["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["u"] = g[f"f{h}"] - g["coin"].map(drift)
        s = g[g["ra"]].dropna(subset=["u"]).copy()
        for var in ["vg", "vg7", "r5", "r20", "dd20", "volr"]:
            ss = s.dropna(subset=[var]).copy()
            q = pd.qcut(ss[var], 3, labels=["lo", "mid", "hi"])
            for lab in ["lo", "hi"]:
                x = ss[q == lab]
                t, D = tday(x, "u")
                res.append({"h": h, "var": var, "terc": lab, "n": len(x), "days": D, "u%": 100*x["u"].mean(), "t": t})
            res.append({"h": h, "var": var, "terc": "rho", "n": len(ss), "days": np.nan, "u%": stats.spearmanr(ss[var], ss["u"])[0], "t": np.nan})
        # early phase vg sign
        e = s[(s["age"] <= 42)].dropna(subset=["vg"])
        for lab, x in [("early_grown", e[e["vg"] > 0]), ("early_shrunk", e[e["vg"] <= 0])]:
            t, D = tday(x, "u")
            res.append({"h": h, "var": "phase", "terc": lab, "n": len(x), "days": D, "u%": 100*x["u"].mean(), "t": t})
        if len(e) > 5:
            res.append({"h": h, "var": "phase", "terc": "early_rho", "n": len(e), "days": np.nan, "u%": stats.spearmanr(e["vg"], e["u"])[0], "t": np.nan})
    out["RA short-side candidates"] = pd.DataFrame(res)
    # share of RA 5-day grid cases with negative total return
    g = d[(d["pos"] % 5 == 0) & d["ra"]].dropna(subset=["f5"])
    out["RA 5d share negative total, by coin"] = g.groupby("coin")["f5"].agg(["count", lambda x: (x < 0).mean(), "mean"])
    out["RA 5d by year"] = g.groupby("year")["f5"].agg(["count", "mean"])
    return out
