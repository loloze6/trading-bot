import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20, min_periods=20).mean()
            sf = r1 / mabs
            reg = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            n = len(df)
            for i in range(n):
                d = {"coin": coin, "w": w, "pos": i, "sf": sf.iloc[i], "reg": bool(reg.iloc[i]),
                     "fc": float(df["forecast"].iloc[i]), "yr": pd.Timestamp(df["timestamp"].iloc[i]).year,
                     "day": pd.Timestamp(df["timestamp"].iloc[i]).normalize()}
                for h in (1, 2, 3):
                    d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < n else np.nan
                rows.append(d)
    X = pd.DataFrame(rows)
    for h in (1, 2, 3):
        g = X[X["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        X[f"e{h}"] = X[f"f{h}"] - X["coin"].map(drift)
    out = {}
    def tday(df, col):
        s = df.dropna(subset=[col]).groupby("day")[col].sum()
        k = len(df.dropna(subset=[col]))
        m = df[col].dropna().mean()
        se = np.sqrt((s - s.mean()*0).pow(2).sum()) / k if k else np.nan
        return pd.Series({"n": k, "days": len(s), "mean%": 100*m, "t_day": m/se if se else np.nan})
    # record forecast vs horizon, regime grid
    sl = []
    for h in (1, 2, 3):
        g = X[(X["pos"] % h == 0) & X["reg"]].dropna(subset=[f"e{h}"])
        r = stats.linregress(g["fc"], g[f"e{h}"])
        pos = g[g["fc"] > 0]
        q = pos["fc"].quantile(0.75)
        sl.append({"h": h, "n": len(g), "n_fc>0": len(pos), "t_slope_fc": r.slope/r.stderr,
                   "top_q_mean%": 100*pos[pos["fc"] >= q][f"e{h}"].mean(),
                   "rest_mean%": 100*pos[pos["fc"] < q][f"e{h}"].mean()})
    out["fc_slope_by_h"] = pd.DataFrame(sl).round(3)
    g1 = X[X["reg"]].dropna(subset=["e1", "sf"])
    dn = g1[g1["sf"] < 0].copy()
    dn["deep"] = dn["sf"] < -1.5
    out["h1_down_by_coin"] = dn.groupby("coin").apply(lambda d: tday(d, "e1")).round(3)
    out["h1_down_by_year"] = dn.groupby("yr").apply(lambda d: tday(d, "e1")).round(3)
    out["h1_deep_vs_rest"] = dn.groupby("deep").apply(lambda d: tday(d, "e1")).round(3)
    out["h1_deep_by_coin"] = dn[dn["deep"]].groupby("coin").apply(lambda d: tday(d, "e1")).round(3)
    out["h1_up_days"] = tday(g1[g1["sf"] >= 0], "e1").round(3).to_frame("v")
    # day 2 and day 3 after deep fall, separately (marginal)
    X["m2"] = X["f2"] - X["f1"]
    X["m3"] = X["f3"] - X["f2"]
    dd = X[X["reg"] & (X["sf"] < -1.5)]
    out["deep_marginal_days"] = pd.DataFrame({k: tday(dd, k) for k in ("f1", "m2", "m3")}).round(4)
    return out
