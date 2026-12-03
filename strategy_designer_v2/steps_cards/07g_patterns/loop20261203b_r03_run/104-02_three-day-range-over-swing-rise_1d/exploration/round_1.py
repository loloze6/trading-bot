import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            r = c.pct_change()
            sd20 = r.rolling(20).std()
            hi3 = h.rolling(3).max(); lo3 = l.rolling(3).min()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "pos": np.arange(len(b)),
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "fc": b["forecast"],
                "rng3": (hi3 - lo3) / c / sd20,
                "rng1": (h - l) / c / sd20,
                "loc3": (c - lo3) / (hi3 - lo3),
                "r3": c / c.shift(3) - 1,
                "r3z": (c / c.shift(3) - 1) / sd20,
                "r1z": r / sd20,
                "r20": c / c.shift(20) - 1,
                "dhi20": c / h.rolling(20).max() - 1,
                "volr": sd20 / r.rolling(60).std(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fwd": c.shift(-H) / c - 1,
            })
            rows.append(f[f["pos"] % H == 0])
    g = pd.concat(rows)
    drift = g.groupby("coin")["fwd"].mean()
    g["ex"] = g["fwd"] - g["coin"].map(drift)
    ra = g[g["ra"]].dropna(subset=["fwd", "rng3", "r3z", "loc3", "dhi20", "volr", "r20"])
    out = {"n_ra": len(ra), "mean_fwd_ra": ra["fwd"].mean(), "mean_ex_ra": ra["ex"].mean()}

    def terc(col):
        q = pd.qcut(ra[col].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        t = ra.groupby(q)["ex"].agg(["count", "mean"])
        a = ra.loc[q == "hi", "ex"]; bb = ra.loc[q == "lo", "ex"]
        t.loc["t_hi_lo", "mean"] = stats.ttest_ind(a, bb, equal_var=False).statistic
        return t
    for col in ["rng3", "rng1", "loc3", "r3z", "r1z", "r20", "dhi20", "volr", "fc"]:
        out["terc_" + col] = terc(col)
    # partial: rng3 controlling rng1 via regression
    X = ra[["rng3", "rng1", "r3z", "loc3", "dhi20"]].copy()
    X = (X - X.mean()) / X.std()
    X["const"] = 1
    beta, res, *_ = np.linalg.lstsq(X.values, ra["ex"].values, rcond=None)
    resid = ra["ex"].values - X.values @ beta
    s2 = resid.var(ddof=X.shape[1]) * np.linalg.inv(X.values.T @ X.values).diagonal()
    out["ols_t"] = pd.Series(beta / np.sqrt(s2), index=X.columns)
    # rng3 split by sign of r3
    ra2 = ra.assign(up=ra["r3"] > 0, wide=ra["rng3"] > ra["rng3"].median())
    out["wide_x_up"] = ra2.groupby(["wide", "up"])["ex"].agg(["count", "mean", "std"])
    out["wd"] = ra.groupby("wd")["ex"].agg(["count", "mean"])
    out["by_coin"] = ra.groupby("coin")["ex"].agg(["count", "mean"])
    # book: daily returns, top/bottom days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, win=w))
    D = pd.concat(dd)
    out["book_ret_by_coin"] = D.groupby("coin")["book_return"].agg(["count", "mean", "std"])
    return out
