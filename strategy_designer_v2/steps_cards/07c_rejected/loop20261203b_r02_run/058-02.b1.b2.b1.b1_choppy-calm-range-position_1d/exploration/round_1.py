import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            hi = b["high"].rolling(20).max(); lo = b["low"].rolling(20).min()
            pos = 2*(b["close"]-lo)/(hi-lo) - 1
            ret5d = b["close"]/b["close"].shift(5) - 1
            ret20d = b["close"]/b["close"].shift(20) - 1
            n = len(b)
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     pos=pos.iloc[i], r5=ret5d.iloc[i], r20=ret20d.iloc[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     fc=b["forecast"].iloc[i],
                                     fwd=b["close"].iloc[i+h]/b["close"].iloc[i]-1))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin","h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    out = {}
    def slope(g):
        g = g.dropna(subset=["pos","ex"])
        if len(g) < 20: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        r = stats.linregress(g["pos"], g["ex"])
        return pd.Series(dict(n=len(g), slope=r.slope, t=r.slope/r.stderr))
    d["reg"] = d["tr"] + "_" + d["ag"]
    out["slope_by_regime_h"] = d.groupby(["reg","h"]).apply(slope).unstack("h")
    cc = d[d.reg == "choppy_calm"].copy()
    cc["q"] = pd.cut(cc["pos"], [-1.01,-0.6,-0.2,0.2,0.6,1.01], labels=["bot","lo","mid","hi","top"])
    def agg(g):
        return pd.Series(dict(n=len(g), mean_ex=g["ex"].mean(), mean_tot=g["fwd"].mean(),
                              t=g["ex"].mean()/(g["ex"].std()/np.sqrt(len(g))) if len(g)>2 else np.nan))
    out["cc_by_pos_bucket_h"] = cc.groupby(["h","q"]).apply(agg)
    c5 = cc[cc.h == 5]
    out["cc_h5_bucket_by_coin"] = c5.groupby(["coin","q"])["ex"].mean().unstack("q")
    out["cc_h5_bucket_by_year"] = c5.groupby(["year","q"])["ex"].mean().unstack("q")
    out["cc_h5_slope_by_coin"] = c5.groupby("coin").apply(slope)
    c5 = c5.copy()
    c5["r20q"] = pd.qcut(c5["r20"], 3, labels=["r20_low","r20_mid","r20_high"])
    out["cc_h5_r20q_by_bucket"] = c5.groupby(["r20q","q"])["ex"].agg(["count","mean"]).unstack("q")
    ca = d[(d.reg == "choppy_agitated") & (d.h == 5)].copy()
    ca["q"] = pd.cut(ca["pos"], [-1.01,-0.6,-0.2,0.2,0.6,1.01], labels=["bot","lo","mid","hi","top"])
    out["ca_h5_by_bucket"] = ca.groupby("q").apply(agg)
    return out
