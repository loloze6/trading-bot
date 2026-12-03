import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        grid_all = []
        feats = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, h, l = b["close"], b["high"], b["low"]
            fwd = c.shift(-H) / c - 1
            g = pd.Series(np.arange(len(b)) % H == 0)
            grid_all.append(fwd[g & fwd.notna()])
            d = pd.DataFrame({
                "fwd": fwd, "grid": g,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "r1": c / c.shift(1) - 1,
                "r3": c / c.shift(3) - 1,
                "r10": c / c.shift(10) - 1,
                "r20": c / c.shift(20) - 1,
                "rng3": (h.rolling(3).max() - l.rolling(3).min()) / (h - l).rolling(20).mean(),
                "rng1": (h - l) / (h - l).rolling(20).mean(),
                "near20": c / h.rolling(20).max() - 1,
                "clpos3": (c - l.rolling(3).min()) / (h.rolling(3).max() - l.rolling(3).min()),
                "volr": (c.pct_change().rolling(10).std()) / (c.pct_change().rolling(60).std()),
                "ma50": c / c.rolling(50).mean() - 1,
                "reg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
            })
            d["coin"] = coin; d["win"] = w
            feats.append(d)
        drift = pd.concat(grid_all).mean()
        for d in feats:
            d["ex"] = d["fwd"] - drift
            rows.append(d)
    D = pd.concat(rows)
    C = D[D["reg"] & D["grid"] & D["ex"].notna()].copy()

    def tday(s, days):
        x = pd.Series(s.values, index=days.values).groupby(level=0).sum()
        n = len(s)
        if len(x) < 3: return np.nan
        # mean over cases; se from day sums
        m = s.mean()
        dev = (s - m)
        x = pd.Series(dev.values, index=days.values).groupby(level=0).sum()
        se = np.sqrt((x**2).sum()) / n
        return m / se if se > 0 else np.nan

    def bucket(col, q=5):
        sub = C[C[col].notna()].copy()
        sub["b"] = pd.qcut(sub[col].rank(method="first"), q, labels=False)
        out = sub.groupby("b").apply(lambda g: pd.Series({
            "lo": g[col].min(), "hi": g[col].max(), "n": len(g),
            "mean_ex%": 100 * g["ex"].mean(), "t": tday(g["ex"], g["day"])}))
        r, p = stats.spearmanr(sub[col], sub["ex"])
        out.loc["rho"] = [r, p, len(sub), np.nan, np.nan]
        return out

    res = {"n_cases_regime": len(C), "mean_ex_all%": 100 * C["ex"].mean(),
           "t_all": tday(C["ex"], C["day"])}
    for col in ["r3", "r10", "r20", "rng3", "rng1", "near20", "clpos3", "volr", "ma50", "r1"]:
        res["q_" + col] = bucket(col)
    res["weekday"] = C.groupby("wd").apply(lambda g: pd.Series({"n": len(g), "mean_ex%": 100*g["ex"].mean(), "t": tday(g["ex"], g["day"])}))
    res["by_coin"] = C.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "mean_ex%": 100*g["ex"].mean(), "t": tday(g["ex"], g["day"])}))
    # rng3 split by r3 sign
    up = C[C["r3"] >= 0]; dn = C[C["r3"] < 0]
    res["rng3_rho_up_dn"] = pd.DataFrame({
        "rho": [stats.spearmanr(up["rng3"], up["ex"], nan_policy="omit")[0], stats.spearmanr(dn["rng3"], dn["ex"], nan_policy="omit")[0]],
        "n": [len(up), len(dn)], "mean_ex%": [100*up["ex"].mean(), 100*dn["ex"].mean()],
        "t": [tday(up["ex"], up["day"]), tday(dn["ex"], dn["day"])]}, index=["r3>=0", "r3<0"])
    return res
