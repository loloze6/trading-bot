import numpy as np, pandas as pd
from scipy import stats

def tday(df, col):
    x = df.dropna(subset=[col])
    if len(x) < 3: return np.nan, 0
    D = x["day"].nunique()
    if D < 2: return np.nan, D
    m = x[col].mean()
    dev = (x[col] - m).groupby(x["day"]).sum()
    se = np.sqrt((dev**2).sum() * D/(D-1)) / len(x)
    return (m/se if se > 0 else np.nan), D

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            b["vg"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            grp = (ra != ra.shift()).cumsum()
            b["age"] = ra.groupby(grp).cumcount() + 1
            b["ra"] = ra
            b["r5"] = c / c.shift(5) - 1
            b["r10"] = c / c.shift(10) - 1
            b["dd20"] = c / c.rolling(20).max() - 1
            for h in (2, 3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = b["day"].dt.year
            rows.append(b[["coin","win","pos","year","day","vg","ra","age","r5","r10","dd20","f2","f3","f5","f10"]])
    d = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    byyear = []
    for h in (2, 3, 5, 10):
        g = d[d["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["u"] = g[f"f{h}"] - g["coin"].map(drift)
        g["tot"] = g[f"f{h}"]
        s = g[g["ra"]].dropna(subset=["u"]).copy()
        for var in ["r5", "r10", "dd20"]:
            ss = s.dropna(subset=[var]).copy()
            q = pd.qcut(ss[var], 3, labels=["lo", "mid", "hi"])
            for lab in ["lo", "mid", "hi"]:
                x = ss[q == lab]
                t, D = tday(x, "u")
                res.append({"h": h, "var": var, "terc": lab, "n": len(x), "days": D,
                            "u%": 100*x["u"].mean(), "tot%": 100*x["tot"].mean(), "t": t})
            res.append({"h": h, "var": var, "terc": "rho", "n": len(ss), "days": np.nan,
                        "u%": stats.spearmanr(ss[var], ss["u"])[0], "tot%": np.nan, "t": np.nan})
            if h == 5:
                for yr, x in ss[q == "lo"].groupby("year"):
                    byyear.append({"var": var, "year": yr, "n": len(x), "u%": 100*x["u"].mean(), "tot%": 100*x["tot"].mean()})
        e = s[s["age"] <= 42].dropna(subset=["vg"])
        for lab, x in [("early_grown", e[e["vg"] > 0]), ("early_shrunk", e[e["vg"] <= 0]),
                       ("late_grown", s[(s["age"] > 42) & (s["vg"] > 0)]), ("late_shrunk", s[(s["age"] > 42) & (s["vg"] <= 0)])]:
            t, D = tday(x, "u")
            res.append({"h": h, "var": "vg_phase", "terc": lab, "n": len(x), "days": D,
                        "u%": 100*x["u"].mean(), "tot%": 100*x["tot"].mean(), "t": t})
    out["RA past-move and vg-phase"] = pd.DataFrame(res)
    out["h5 low tercile by year"] = pd.DataFrame(byyear)
    return out
