import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float)
            r = c.pct_change()
            z = (c / c.shift(30) - 1) / r.rolling(20).std()
            ret60 = c / c.shift(60) - 1
            sd30 = r.rolling(30).std()
            ret5 = c / c.shift(5) - 1
            yr = pd.to_datetime(df["timestamp"]).dt.year
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df), h)
                sub = pd.DataFrame({"coin": coin, "win": w, "h": h, "z": z.iloc[idx].values,
                                    "fwd": fwd.iloc[idx].values, "ret60": ret60.iloc[idx].values,
                                    "sd30": sd30.iloc[idx].values, "ret5": ret5.iloc[idx].values,
                                    "year": yr.iloc[idx].values, "fc": df["forecast"].iloc[idx].values})
                rows.append(sub)
    A = pd.concat(rows)
    A = A.dropna(subset=["fwd"])
    drift = A.groupby(["coin", "h"])["fwd"].transform("mean")
    A["ex"] = A["fwd"] - drift
    A = A.dropna(subset=["z"])
    out = {}
    def summ(g):
        return pd.Series({"n": len(g), "mean_ex_%": 100*g["ex"].mean(),
                          "t": g["ex"].mean()/(g["ex"].std()/np.sqrt(len(g))) if len(g) > 2 else np.nan})
    bins = [-np.inf, -12, -8, -5, -3, -1.5, 0, 1.5, 3, 5, 8, np.inf]
    A["zb"] = pd.cut(A["z"], bins)
    out["by_z_bucket_h"] = A.groupby(["h", "zb"], observed=True).apply(summ).unstack(0)
    N = A[A["z"] < 0]
    out["neg_by_year_h3"] = N[N.h == 3].groupby("year").apply(summ)
    out["neg_by_coin_h3"] = N[N.h == 3].groupby("coin").apply(summ)
    N3 = N[N.h == 3].copy()
    N3["trend"] = np.where(N3.ret60 > 0.10, "rising", np.where(N3.ret60 < -0.10, "falling", "choppy"))
    out["neg_by_trend_h3"] = N3.groupby("trend").apply(summ)
    N3["r5b"] = pd.qcut(N3["ret5"], 4)
    out["neg_by_last5d_h3"] = N3.groupby("r5b", observed=True).apply(summ)
    for h in (1, 3, 5, 10):
        s = A[(A.h == h) & (A.z < 0)]
        sl = stats.linregress(s["z"], s["ex"])
        out[f"slope_neg_h{h}"] = f"slope {sl.slope:.5f} t {sl.slope/sl.stderr:.2f} n {len(s)}"
    return out
