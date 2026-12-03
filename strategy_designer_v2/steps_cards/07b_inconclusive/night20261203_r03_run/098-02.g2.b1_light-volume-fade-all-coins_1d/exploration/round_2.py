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
            r = b["close"].pct_change()
            b["ret1d"] = r
            b["zr"] = r / r.shift(1).rolling(20).std()
            for h in [1, 2, 3]:
                fr = b["close"].shift(-h) / b["close"] - 1
                grid = (np.arange(len(b)) % h) == 0
                sub = b[grid].copy()
                sub["fr"] = fr[grid].values
                sub["h"] = h; sub["coin"] = coin; sub["win"] = w
                rows.append(sub[["coin", "win", "h", "loc", "vr", "zr", "rc", "fr", "ret1d"]])
    d = pd.concat(rows).dropna(subset=["fr", "loc", "vr", "zr"])
    d = d[d["rc"]].copy()
    out = {}
    d["hi"] = d["loc"] >= 0.75
    d["up"] = d["zr"] > 0
    d["hiup"] = d["hi"] & d["up"]
    d["stretch"] = d["loc"].clip(0, 1) * d["zr"].clip(lower=0)
    res = []
    for h, g in d.groupby("h"):
        for name in ["hi", "hiup"]:
            a = g[g[name]]["fr"]; c = g[~g[name]]["fr"]
            res.append(dict(h=h, group=name, n=len(a), mean=a.mean(), oth=c.mean(),
                            diff=a.mean() - c.mean(),
                            t=stats.ttest_ind(a, c, equal_var=False).statistic))
        lv = g[g["hi"] & (g["vr"] < 1)]["fr"]; hv = g[g["hi"] & (g["vr"] >= 1)]["fr"]
        res.append(dict(h=h, group="hi light minus hi heavy", n=len(lv), mean=lv.mean(), oth=hv.mean(),
                        diff=lv.mean() - hv.mean(),
                        t=stats.ttest_ind(lv, hv, equal_var=False).statistic))
    out["groups"] = pd.DataFrame(res)
    g2 = d[d.h == 2].copy()
    hu = g2[g2.hiup].copy()
    hu["zbin"] = pd.qcut(hu["zr"], 3, labels=["small", "mid", "large"])
    out["hiup_fr2_by_scaled_rise"] = hu.groupby("zbin")["fr"].agg(["count", "mean"])
    u = g2[g2.up].copy()
    u["sbin"] = pd.qcut(u["stretch"], 4, labels=["q1", "q2", "q3", "q4"])
    out["up_days_fr2_by_stretch_quartile"] = u.groupby("sbin")["fr"].agg(["count", "mean"])
    lr = stats.linregress(u["stretch"], u["fr"])
    out["up_days_slope_fr2_on_stretch"] = f"slope {lr.slope:.5f} t {lr.slope/lr.stderr:.2f} n {len(u)}"
    lr2 = stats.linregress(g2[g2.hi]["loc"], g2[g2.hi]["fr"])
    out["hi_slope_fr2_on_loc"] = f"slope {lr2.slope:.5f} t {lr2.slope/lr2.stderr:.2f} n {int(g2.hi.sum())}"
    lr3 = stats.linregress(np.log(g2[g2.hi]["vr"]), g2[g2.hi]["fr"])
    out["hi_slope_fr2_on_logvr"] = f"slope {lr3.slope:.5f} t {lr3.slope/lr3.stderr:.2f}"
    out["hi_by_coin_h2"] = g2.groupby("coin").apply(lambda gg: pd.Series(dict(
        n_hi=gg.hi.sum(), mean_hi=gg[gg.hi]["fr"].mean(), mean_oth=gg[~gg.hi]["fr"].mean())))
    out["hi_by_year_h2"] = g2.assign(yr=g2["win"]).groupby("yr").apply(lambda gg: pd.Series(dict(
        n_hi=gg.hi.sum(), mean_hi=gg[gg.hi]["fr"].mean(), mean_oth=gg[~gg.hi]["fr"].mean())))
    return out
