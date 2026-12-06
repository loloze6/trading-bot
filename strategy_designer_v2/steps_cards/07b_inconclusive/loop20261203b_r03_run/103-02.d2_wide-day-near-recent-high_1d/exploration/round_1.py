import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for H in [1,3,5,10]:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c)-H, H)
                allr += list(c[idx+H]/c[idx]-1)
            drift[(coin,H)] = (np.mean(allr), np.std(allr, ddof=1), len(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(20).std()
            rng = (b["high"]-b["low"])/c/sd
            prox = c/c.rolling(20).max()
            upc = (c > c.shift(1))
            ret20 = c/c.shift(20)-1
            inreg = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="agitated")
            for H in [1,3,5,10]:
                for i in range(0, len(b)-H, H):
                    if not inreg.iloc[i] or np.isnan(rng.iloc[i]): continue
                    fr = c.iloc[i+H]/c.iloc[i]-1
                    rows.append(dict(coin=coin, win=w, year=pd.Timestamp(b["timestamp"].iloc[i]).year, H=H,
                                     rng=rng.iloc[i], prox=prox.iloc[i], up=bool(upc.iloc[i]), ret20=ret20.iloc[i],
                                     fc=b["forecast"].iloc[i], ex=fr-drift[(coin,H)][0], fr=fr))
    d = pd.DataFrame(rows)
    out = {}
    out["drift"] = pd.DataFrame({k: v for k, v in drift.items() if k[1]==5}, index=["mean","sd","n"]).T
    def tert(g, col):
        return pd.qcut(g[col].rank(method="first"), 3, labels=["lo","mid","hi"])
    res = []
    for H in [1,3,5,10]:
        dh = d[d.H==H].copy()
        for col in ["fc","rng","prox","ret20"]:
            dh["t"] = dh.groupby("coin", group_keys=False).apply(lambda g: tert(g, col))
            hi = dh[dh.t=="hi"].ex; lo = dh[dh.t=="lo"].ex
            tt = stats.ttest_ind(hi, lo, equal_var=False).statistic
            res.append(dict(H=H, col=col, hi=hi.mean(), mid=dh[dh.t=="mid"].ex.mean(), lo=lo.mean(), diff=hi.mean()-lo.mean(), t=tt, n=len(dh)))
    out["terciles_by_measure_H"] = pd.DataFrame(res)
    d5 = d[d.H==5].copy()
    d5["rt"] = d5.groupby("coin", group_keys=False).apply(lambda g: tert(g, "rng"))
    d5["pt"] = d5.groupby("coin", group_keys=False).apply(lambda g: tert(g, "prox"))
    out["H5_rng_x_up"] = d5.groupby(["rt","up"]).ex.agg(["mean","count"])
    out["H5_rng_x_prox"] = d5.groupby(["rt","pt"]).ex.agg(["mean","count"]).round(4)
    out["H5_by_coin_rng"] = d5.groupby(["coin","rt"]).ex.agg(["mean","count"]).round(4)
    out["H5_by_year_rng"] = d5.groupby(["year","rt"]).ex.agg(["mean","count"]).round(4)
    out["H5_corr"] = pd.Series({c: stats.spearmanr(d5[c], d5.ex, nan_policy="omit").correlation for c in ["fc","rng","prox","ret20"]})
    return out
