import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["loc"] = (b["close"] - b["low"]) / rng
            b["vr"] = b["volume"] / b["volume"].shift(1).rolling(20).mean()
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["ret1d"] = b["close"].pct_change()
            for h in [1, 2, 3, 5]:
                fr = b["close"].shift(-h) / b["close"] - 1
                grid = (np.arange(len(b)) % h) == 0
                sub = b[grid].copy()
                sub["fr"] = fr[grid].values
                sub["h"] = h; sub["coin"] = coin; sub["win"] = w
                sub["pos"] = np.arange(len(b))[grid]
                rows.append(sub[["coin", "win", "h", "pos", "loc", "vr", "rc", "forecast", "fr", "ret1d"]])
    d = pd.concat(rows).dropna(subset=["fr", "loc", "vr"])
    d = d[d["rc"]]
    d["sit"] = (d["loc"] >= 0.75) & (d["vr"] < 1)
    out = {}

    # horizon comparison: situation minus other rising calm
    hz = []
    for h, g in d.groupby("h"):
        a = g[g.sit]["fr"]; c = g[~g.sit]["fr"]
        t = stats.ttest_ind(a, c, equal_var=False).statistic
        hz.append(dict(h=h, n_sit=len(a), mean_sit=a.mean(), n_oth=len(c), mean_oth=c.mean(), diff=a.mean() - c.mean(), t=t))
    out["by_horizon"] = pd.DataFrame(hz)

    g2 = d[d.h == 2].copy()
    # grading by location bins among all rising calm
    g2["locbin"] = pd.cut(g2["loc"], [-0.01, 0.25, 0.5, 0.75, 0.9, 1.01])
    out["fr2_by_loc"] = g2.groupby("locbin")["fr"].agg(["count", "mean", "std"])
    g2["vrbin"] = pd.cut(g2["vr"], [0, 0.6, 0.8, 1.0, 1.3, 100])
    out["fr2_by_volratio"] = g2.groupby("vrbin")["fr"].agg(["count", "mean", "std"])
    hi = g2[g2["loc"] >= 0.75]
    out["fr2_highclose_by_volratio"] = hi.groupby("vrbin")["fr"].agg(["count", "mean"])
    # day's rise in situation
    s = g2[g2.sit].copy()
    s["upbin"] = pd.qcut(s["ret1d"], 3, labels=["low", "mid", "high"])
    out["sit_fr2_by_dayreturn_tercile"] = s.groupby("upbin")["fr"].agg(["count", "mean"])
    # by coin and window
    def cmp(gg):
        a = gg[gg.sit]["fr"]; c = gg[~gg.sit]["fr"]
        return pd.Series(dict(n_sit=len(a), mean_sit=a.mean(), mean_oth=c.mean(), diff=a.mean() - c.mean()))
    out["by_coin_h2"] = g2.groupby("coin").apply(cmp)
    out["by_window_h2"] = g2.groupby("win").apply(cmp)
    # slope of fr on loc and on log vr among situation
    out["sit_slope_loc"] = float(stats.linregress(s["loc"], s["fr"]).slope)
    out["sit_slope_logvr"] = float(stats.linregress(np.log(s["vr"]), s["fr"]).slope)
    out["sit_slope_forecast"] = float(stats.linregress(s["forecast"], s["fr"]).slope) if s["forecast"].notna().sum() > 5 else np.nan
    return out
