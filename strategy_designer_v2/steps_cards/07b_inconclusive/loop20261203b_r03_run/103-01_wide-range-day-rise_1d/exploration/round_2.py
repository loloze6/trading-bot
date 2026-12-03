import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]) / b["close"]
            b["mult"] = rng / rng.rolling(20, min_periods=20).mean()
            pc = b["close"].shift(1)
            b["up"] = np.where(pc.isna(), np.nan, (b["close"] > pc).astype(float))
            b["ret1"] = b["close"] / pc - 1
            for h in (2, 3, 5):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["pos"] = np.arange(len(b))
            b["coin"] = coin
            b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["fc"] = b["forecast"]
            rows.append(b[["coin", "win", "year", "pos", "mult", "up", "ret1", "f2", "f3", "f5", "inreg", "fc"]])
    df = pd.concat(rows, ignore_index=True)
    out = {}
    drift = {h: df[df["pos"] % h == 0].groupby("coin")[f"f{h}"].mean() for h in (2, 3, 5)}
    reg = df[df["inreg"] & df["mult"].notna()].copy()

    def lr(x, y):
        if len(x) < 6:
            return (np.nan, np.nan)
        s = stats.linregress(x, y)
        return (s.slope, s.slope / s.stderr)

    res = []
    for h in (2, 3, 5):
        g = reg[reg["pos"] % h == 0].dropna(subset=[f"f{h}"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        for lab, sub in [("all", g), ("up", g[g["up"] == 1]), ("down", g[g["up"] == 0]),
                         ("mult<=q80", g[g["mult"] <= g["mult"].quantile(0.8)])]:
            sl, t = lr(sub["mult"], sub["ex"])
            res.append({"h": h, "set": lab, "n": len(sub), "slope_mult": sl, "t": t, "mean_ex": sub["ex"].mean()})
        sl, t = lr(g["ret1"].fillna(0), g["ex"])
        res.append({"h": h, "set": "slope on day return", "n": len(g), "slope_mult": sl, "t": t, "mean_ex": np.nan})
        gg = g.dropna(subset=["fc"])
        sl, t = lr(gg["fc"], gg["ex"])
        res.append({"h": h, "set": "slope on recorded forecast", "n": len(gg), "slope_mult": sl, "t": t, "mean_ex": gg["ex"].mean()})
    out["slopes by horizon and set"] = pd.DataFrame(res)

    g = reg[reg["pos"] % 3 == 0].dropna(subset=["f3"]).copy()
    g["ex"] = g["f3"] - g["coin"].map(drift[3])
    g["q"] = pd.qcut(g["mult"], 4, labels=False)
    out["h3 by mult quartile x up"] = g.groupby(["q", "up"])["ex"].agg(["size", "mean"])
    out["h3 by coin"] = g.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "slope": lr(x["mult"], x["ex"])[0], "t": lr(x["mult"], x["ex"])[1]}))
    out["h3 by year"] = g.groupby("year").apply(lambda x: pd.Series({"n": len(x), "slope": lr(x["mult"], x["ex"])[0], "t": lr(x["mult"], x["ex"])[1]}))

    d = reg.dropna(subset=["f5"]).copy()
    d["ex"] = d["f5"] - d["coin"].map(drift[5])
    d["q"] = pd.qcut(d["mult"], 4, labels=False)
    out["all regime bars h5 quartile x up (overlapping, info)"] = d.groupby(["q", "up"])["ex"].agg(["size", "mean"])
    return out
