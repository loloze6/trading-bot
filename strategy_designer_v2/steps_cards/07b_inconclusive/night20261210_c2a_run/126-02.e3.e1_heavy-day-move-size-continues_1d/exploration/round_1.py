import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 5
    rows = []
    allret = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            for i in range(0, len(b) - H, H):
                rets.append(c[i + H] / c[i] - 1)
        allret[coin] = (np.mean(rets) if rets else np.nan, np.std(rets, ddof=1) if len(rets) > 1 else np.nan)
    for coin, wins in data["bars"].items():
        drift, usd = allret[coin]
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            vr = v / v.shift(1).rolling(30, min_periods=20).mean()
            sr = r / sd30
            fwd = c.shift(-H) / c - 1
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            # one case per grid cell: first qualifying bar in each cell of the up-day type
            cell = np.arange(len(b)) // H
            df = pd.DataFrame({"coin": coin, "w": w, "cell": cell, "r": r, "sr": sr, "vr": vr,
                               "fwd": fwd, "rc": rc, "day": b["timestamp"].astype(str).str[:10],
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "drift": drift, "usd": usd, "ret20": c / c.shift(20) - 1})
            df = df[df["rc"] & (df["r"] > 0) & df["fwd"].notna() & df["vr"].notna() & df["sr"].notna()]
            df["heavy"] = df["vr"] >= 2
            df["unus"] = df["fwd"] - df["drift"]
            df = df.sort_values("vr", ascending=False).groupby(["coin", "w", "cell", "heavy"]).head(1)
            rows.append(df)
    d = pd.concat(rows)
    out = {}
    def tday(x):
        g = x.groupby("day")["unus"].apply(lambda s: (s - x["unus"].mean()).sum())
        n = len(x)
        se = np.sqrt((g ** 2).sum()) / n
        return x["unus"].mean() / se if se > 0 else np.nan
    def summ(x):
        return pd.Series({"n": len(x), "days": x["day"].nunique(), "mean_unus": x["unus"].mean(),
                          "t_day": tday(x), "median": x["unus"].median(), "share_pos": (x["unus"] > 0).mean()})
    out["heavy_vs_not"] = d.groupby("heavy").apply(summ)
    h = d[d["heavy"]].copy()
    # graded: quantiles of sr and vr
    h["sr_q"] = pd.qcut(h["sr"], 3, labels=["lo", "mid", "hi"])
    h["vr_q"] = pd.qcut(h["vr"], 3, labels=["lo", "mid", "hi"])
    out["heavy_by_move_tercile"] = h.groupby("sr_q").apply(summ)
    out["heavy_by_volratio_tercile"] = h.groupby("vr_q").apply(summ)
    allup = d.copy()
    allup["vr_q"] = pd.qcut(allup["vr"], 5, labels=False)
    out["allup_by_volratio_quintile"] = allup.groupby("vr_q").apply(
        lambda x: pd.concat([summ(x), pd.Series({"vr_mean": x["vr"].mean()})]))
    def slope(x, col):
        X = np.log(x[col]) if col == "vr" else x[col]
        res = stats.linregress(X, x["unus"])
        return pd.Series({"slope": res.slope, "t": res.slope / res.stderr, "n": len(x)})
    out["slopes"] = pd.DataFrame({"heavy_sr": slope(h, "sr"), "heavy_logvr": slope(h, "vr"),
                                  "allup_logvr": slope(d, "vr"), "allup_sr": slope(d, "sr")}).T
    out["heavy_by_coin"] = h.groupby("coin").apply(summ)
    out["heavy_by_year"] = h.groupby("year").apply(summ)
    h["prior20_pos"] = h["ret20"] > h["ret20"].median()
    out["heavy_by_prior20"] = h.groupby("prior20_pos").apply(summ)
    return out
