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
            sdlong = r.rolling(120, min_periods=60).std()
            ret5 = c / c.shift(5) - 1
            ts = pd.to_datetime(df["timestamp"])
            for h in (3, 5, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df), h)
                sub = pd.DataFrame({"coin": coin, "win": w, "h": h, "z": z.iloc[idx].values,
                                    "fwd": fwd.iloc[idx].values, "ret60": ret60.iloc[idx].values,
                                    "agit": (sd30 > sdlong).iloc[idx].values,
                                    "ret5": ret5.iloc[idx].values, "day": ts.dt.floor("D").iloc[idx].values,
                                    "year": ts.dt.year.iloc[idx].values,
                                    "fc": df["forecast"].iloc[idx].values})
                rows.append(sub)
    A = pd.concat(rows).dropna(subset=["fwd"])
    A["ex"] = A["fwd"] - A.groupby(["coin", "h"])["fwd"].transform("mean")
    A = A.dropna(subset=["z"])
    def summ(g):
        n = len(g)
        d = g.groupby("day")["ex"].sum()
        td = d.mean() / (d.std() / np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series({"n": n, "days": len(d), "mean_ex_%": 100 * g["ex"].mean(), "t_day": td})
    out = {}
    # forecast (what the test used) vs raw z
    F = A[(A.h == 3) & (A.fc < 0)].copy()
    out["fc_neg_share_z_pos"] = float((F.z > 0).mean())
    F["fb"] = pd.cut(F["fc"], [-20.01, -15, -10, -5, -2, 0])
    out["fc_buckets_h3"] = F.groupby("fb", observed=True).apply(summ)
    # coarse depth bands
    A["band"] = pd.cut(A["z"], [-np.inf, -8, -1.5, 0, np.inf], labels=["extreme<-8", "moderate-8..-1.5", "shallow-1.5..0", "up"])
    out["band_h"] = A.groupby(["h", "band"], observed=True).apply(summ).unstack(0)
    M = A[(A.h == 3) & (A.band == "moderate-8..-1.5")].copy()
    out["moderate_by_year"] = M.groupby("year").apply(summ)
    out["moderate_by_agit"] = M.groupby("agit").apply(summ)
    M["trend"] = np.where(M.ret60 > 0.10, "rising", np.where(M.ret60 < -0.10, "falling", "choppy"))
    out["moderate_by_trend"] = M.groupby("trend").apply(summ)
    M["r5b"] = pd.qcut(M["ret5"], 3)
    out["moderate_by_last5d"] = M.groupby("r5b", observed=True).apply(summ)
    X = A[(A.band == "extreme<-8")]
    out["extreme_by_h_year"] = X[X.h == 10].groupby("year").apply(summ)
    out["extreme_by_coin_h5"] = X[X.h == 5].groupby("coin").apply(summ)
    # quadratic fit on z<0, h3 and h5
    for h in (3, 5):
        s = A[(A.h == h) & (A.z < 0)]
        Xm = np.column_stack([np.ones(len(s)), s.z, s.z ** 2])
        b, res, *_ = np.linalg.lstsq(Xm, s.ex.values, rcond=None)
        e = s.ex.values - Xm @ b
        cov = (e @ e / (len(s) - 3)) * np.linalg.inv(Xm.T @ Xm)
        out[f"quad_h{h}"] = f"b1 {b[1]:.5f} t {b[1]/np.sqrt(cov[1,1]):.2f}; b2 {b[2]:.6f} t {b[2]/np.sqrt(cov[2,2]):.2f}; n {len(s)}"
    return out
