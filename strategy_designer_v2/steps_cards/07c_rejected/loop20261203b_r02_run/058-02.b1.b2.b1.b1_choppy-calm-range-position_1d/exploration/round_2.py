import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            P = {}
            for L in (10, 20, 40):
                hi = b["high"].rolling(L).max(); lo = b["low"].rolling(L).min()
                P[L] = 2*(b["close"]-lo)/(hi-lo) - 1
            for h in (3, 5, 10):
                for off in range(h):
                    for i in range(off, n - h, h):
                        rows.append(dict(coin=coin, w=w, h=h, off=off, ts=b["timestamp"].iloc[i],
                                         p10=P[10].iloc[i], p20=P[20].iloc[i], p40=P[40].iloc[i],
                                         fc=b["forecast"].iloc[i],
                                         tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                         fwd=b["close"].iloc[i+h]/b["close"].iloc[i]-1))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin","h","off"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    d["reg"] = d["tr"] + "_" + d["ag"]
    out = {}
    bins = [-1.01, -0.8, -0.6, -0.4, -0.2, 0.0, 0.2, 0.6, 1.01]
    labs = ["b1","b2","b3","b4","b5","m","hi","top"]
    cc = d[d.reg == "choppy_calm"].copy()
    cc["q"] = pd.cut(cc["p20"], bins, labels=labs)
    # robustness over grid offsets at h=5
    c5 = cc[cc.h == 5]
    out["cc_h5_bucket_by_offset_mean_ex"] = c5.groupby(["off","q"])["ex"].mean().unstack("q")
    out["cc_h5_bucket_by_offset_n"] = c5.groupby(["off","q"])["ex"].count().unstack("q")
    # bottom half graded: depth = -p20 for p20<0, offset 0 grid, per horizon
    res = []
    for h in (3,5,10):
        for L in ("p10","p20","p40"):
            for regname in ("choppy_calm","choppy_agitated"):
                g = d[(d.reg==regname)&(d.h==h)&(d.off==0)].dropna(subset=[L,"ex"])
                lowh = g[g[L] < 0]
                if len(lowh) > 10:
                    r = stats.linregress(-lowh[L], lowh["ex"])
                    bot = g[g[L] < -0.6]["ex"]; rest = g[g[L] >= -0.6]["ex"]
                    tt = stats.ttest_ind(bot, rest, equal_var=False)
                    res.append(dict(h=h, L=L, reg=regname, n_low=len(lowh), slope_depth=r.slope,
                                    t_depth=r.slope/r.stderr, n_bot=len(bot), bot_ex=bot.mean(),
                                    rest_ex=rest.mean(), t_bot_vs_rest=tt.statistic))
    out["bottom_half_depth"] = pd.DataFrame(res)
    # bottom edge in cc by coin and year, h=5, all offsets pooled (overlapping, descriptive)
    bb = c5[c5["p20"] < -0.6]
    out["cc_h5_bottom_by_coin"] = bb.groupby("coin")["ex"].agg(["count","mean"])
    out["cc_h5_bottom_by_year"] = bb.groupby("year")["ex"].agg(["count","mean"])
    # pooled all offsets day-clustered t of bottom bucket (sum by day)
    s = bb.groupby("day")["ex"].sum()
    nd = bb.groupby("day")["ex"].size().sum()
    out["cc_h5_bottom_pooled"] = pd.Series(dict(cases=len(bb), days=len(s), mean=bb["ex"].mean(),
        t_day=(s.sum()/nd)/ (np.sqrt(((s - s.mean()*0 - bb.groupby('day')['ex'].size()*bb['ex'].mean())**2).sum())/nd)))
    # standardised forecast vs raw position correlation in cc
    g = c5.dropna(subset=["fc","p20"])
    out["corr_fc_p20_cc"] = float(np.corrcoef(g["fc"], g["p20"])[0,1])
    # forecast buckets (what the strategy used), h=5 off 0
    g0 = c5[c5.off==0].dropna(subset=["fc"]).copy()
    g0["fq"] = pd.cut(g0["fc"], [-21,-10,-3,3,10,21])
    out["cc_h5_fc_bucket"] = g0.groupby("fq")["ex"].agg(["count","mean"])
    return out
