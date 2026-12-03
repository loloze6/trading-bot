import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l).rolling(30, min_periods=20).mean()
            move = (c - c.shift(1)) / rng
            ts = pd.to_datetime(b["timestamp"])
            for H in (1, 2, 3, 5, 10):
                fwd = c.shift(-H) / c - 1
                idx = np.arange(0, len(b), H)
                d = pd.DataFrame({"coin": coin, "w": w, "H": H, "move": move.iloc[idx].values,
                                  "fwd": fwd.iloc[idx].values,
                                  "fa": ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).iloc[idx].values,
                                  "trend": b["regime_trend"].iloc[idx].values,
                                  "year": ts.iloc[idx].dt.year.values,
                                  "day": ts.iloc[idx].dt.floor("D").values})
                rows.append(d)
    D = pd.concat(rows).dropna(subset=["fwd", "move"])
    drift = D.groupby(["coin", "H"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - drift
    out = {}
    D["bucket"] = pd.cut(D["move"], [-99, -1.5, -1, -0.5, -0.2, 0.2, 0.5, 1, 1.5, 99])
    def summ(g):
        n = len(g); m = g["ex"].mean(); s = g["ex"].std()
        return pd.Series({"n": n, "mean_ex_%": 100 * m, "t": m / (s / np.sqrt(n)) if n > 2 else np.nan,
                          "mean_tot_%": 100 * g["fwd"].mean()})
    FA = D[D["fa"]]
    out["FA bucket x H"] = FA.groupby(["H", "bucket"]).apply(summ).round(3)
    out["notFA bucket H1,3"] = D[(~D["fa"]) & D["H"].isin([1, 3])].groupby(["H", "bucket"]).apply(summ).round(3)
    big = FA[(FA["move"] < -1)]
    out["FA bigfall by coin H1/3"] = big[big["H"].isin([1, 3])].groupby(["H", "coin"]).apply(summ).round(3)
    out["FA bigfall by year H1/3"] = big[big["H"].isin([1, 3])].groupby(["H", "year"]).apply(summ).round(3)
    corr = FA.groupby("H").apply(lambda g: pd.Series(dict(zip(["rho", "p"], stats.spearmanr(g["move"], g["ex"])))))
    out["FA spearman move vs ex"] = corr.round(4)
    return out
