import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].values; hi = b["high"]; lo = b["low"]
            rng3 = hi.rolling(3).max() - lo.rolling(3).min()
            mr20 = (hi - lo).rolling(20).mean()
            b["ratio"] = rng3 / mr20
            b["r3"] = b["close"] / b["close"].shift(3) - 1
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            for h in (2, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(b[["coin","win","pos","day","ratio","r3","ra","forecast","f2","f5","f10"]])
    df = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per horizon on each grid
    for h in (2, 5, 10):
        g = df[df["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(drift)
    def summ(sub, h):
        s = sub.dropna(subset=[f"x{h}", "ratio"])
        if len(s) < 5: return pd.Series({"n": len(s)})
        d = s.groupby("day")[f"x{h}"].sum()
        t_mean = s[f"x{h}"].mean() / (d.std(ddof=1) / np.sqrt(len(d)) / (len(s)/len(d))) if len(d) > 1 else np.nan
        sl = stats.linregress(s["ratio"], s[f"x{h}"])
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "mean_x": s[f"x{h}"].mean(),
                          "t_mean": t_mean, "slope": sl.slope, "t_slope": sl.slope / sl.stderr})
    tab = []
    for h in (2, 5, 10):
        g = df[(df["pos"] % h == 0) & df["ra"]]
        for name, sub in [("fall3", g[g["r3"] < 0]), ("rise3", g[g["r3"] > 0]), ("all", g)]:
            tab.append(summ(sub, h).rename(f"h{h}_{name}"))
    out["by_horizon_side"] = pd.DataFrame(tab)
    g = df[(df["pos"] % 5 == 0) & df["ra"]].dropna(subset=["x5", "ratio"]).copy()
    g["side"] = np.where(g["r3"] < 0, "fall", "rise")
    g["q"] = pd.qcut(g["ratio"], 4, labels=False)
    out["quartile_side_h5"] = g.groupby(["side", "q"]).agg(n=("x5", "size"), mean_x=("x5", "mean"), ratio=("ratio", "mean")).unstack(0)
    out["by_coin_h5"] = g.groupby(["coin", "side"]).agg(n=("x5", "size"), mean_x=("x5", "mean"),
                        corr=("x5", lambda s: np.corrcoef(s, g.loc[s.index, "ratio"])[0, 1] if len(s) > 3 else np.nan)).unstack(1)
    g["year"] = g["day"].dt.year
    out["by_year_h5"] = g.groupby(["year", "side"]).agg(n=("x5", "size"), mean_x=("x5", "mean"),
                        corr=("x5", lambda s: np.corrcoef(s, g.loc[s.index, "ratio"])[0, 1] if len(s) > 3 else np.nan)).unstack(1)
    # size of the 3-day fall itself
    g["fq"] = pd.qcut(g["r3"], 4, labels=False)
    out["by_r3_quartile_h5"] = g.groupby("fq").agg(n=("x5", "size"), r3=("r3", "mean"), mean_x=("x5", "mean"), ratio=("ratio", "mean"))
    return out
