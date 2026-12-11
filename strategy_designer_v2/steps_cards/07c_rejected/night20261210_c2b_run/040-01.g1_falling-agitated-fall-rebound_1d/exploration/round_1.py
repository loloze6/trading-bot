import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std()
            z = r / sd
            r3 = c / c.shift(3) - 1
            z3 = r3 / (sd * np.sqrt(3))
            reg = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            n = len(b)
            for h in (1, 2, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    rows.append((coin, w, h, i, r.iloc[i], z.iloc[i], z3.iloc[i], fwd.iloc[i], reg.iloc[i],
                                 b["timestamp"].iloc[i]))
    df = pd.DataFrame(rows, columns=["coin", "w", "h", "i", "r", "z", "z3", "fwd", "reg", "ts"]).dropna(subset=["fwd"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    fa = df[df.reg == "falling agitated"].dropna(subset=["z"])
    out = {}

    def summ(g):
        return pd.Series({"n": len(g), "mean_ex%": g.ex.mean() * 100,
                          "t": g.ex.mean() / (g.ex.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan})

    fa = fa.copy()
    fa["zb"] = pd.cut(fa.z, [-99, -2, -1, -0.5, 0, 0.5, 1, 2, 99])
    out["FA by z bucket x horizon"] = fa.groupby(["h", "zb"], observed=True).apply(summ).unstack(0)["mean_ex%"].round(3)
    out["FA by z bucket x horizon t"] = fa.groupby(["h", "zb"], observed=True).apply(summ).unstack(0)["t"].round(2)
    out["FA n by z bucket h1"] = fa[fa.h == 1].groupby("zb", observed=True).size()
    # slope ex on z by horizon and regime
    sl = []
    for (reg, h), g in df.dropna(subset=["z"]).groupby(["reg", "h"]):
        if len(g) > 30:
            s = stats.linregress(g.z, g.ex)
            sl.append((reg, h, len(g), s.slope * 100, s.slope / s.stderr))
    out["slope ex% on z by regime,h"] = pd.DataFrame(sl, columns=["reg", "h", "n", "slope%", "t"]).round(3)
    # 3-day fall
    fa["z3b"] = pd.cut(fa.z3, [-99, -2, -1, 0, 1, 2, 99])
    out["FA by 3d z bucket mean_ex%"] = fa.groupby(["h", "z3b"], observed=True).apply(summ).unstack(0)["mean_ex%"].round(3)
    out["FA by 3d z bucket t"] = fa.groupby(["h", "z3b"], observed=True).apply(summ).unstack(0)["t"].round(2)
    # down days in FA by coin, year, h1 and h3
    dd = fa[fa.z < -1]
    out["FA z<-1 by coin"] = dd.groupby(["coin", "h"]).apply(summ).unstack(1)["mean_ex%"].round(3)
    out["FA z<-1 by year"] = dd.groupby(["year", "h"]).apply(summ).unstack(1)["mean_ex%"].round(3)
    out["FA z<-1 by window h1"] = dd[dd.h == 1].groupby("w").apply(summ).round(3)
    return out
