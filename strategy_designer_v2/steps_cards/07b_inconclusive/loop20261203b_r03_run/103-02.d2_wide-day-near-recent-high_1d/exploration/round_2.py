import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    drift = {}
    rows = []
    for coin, wins in bars.items():
        for H in [3,5]:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c)-H, H)
                allr += list(c[idx+H]/c[idx]-1)
            drift[(coin,H)] = np.mean(allr)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(20).std()
            rng = (b["high"]-b["low"])/c/sd
            prox = c/c.rolling(20).max()
            up = c > c.shift(1)
            clv = (c-b["low"])/(b["high"]-b["low"])
            inreg = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="agitated")
            for H in [3,5]:
                for i in range(0, len(b)-H, H):
                    if not inreg.iloc[i] or np.isnan(rng.iloc[i]): continue
                    fr = c.iloc[i+H]/c.iloc[i]-1
                    rows.append(dict(coin=coin, H=H, rng=rng.iloc[i], prox=prox.iloc[i], up=bool(up.iloc[i]),
                                     clv=clv.iloc[i], fc=b["forecast"].iloc[i], ex=fr-drift[(coin,H)]))
    d = pd.DataFrame(rows)
    out = {}
    def tert(g, col):
        return pd.qcut(g[col].rank(method="first"), 3, labels=["lo","mid","hi"])
    for H in [3,5]:
        dh = d[d.H==H].copy()
        dh["rt"] = dh.groupby("coin", group_keys=False).apply(lambda g: tert(g, "rng"))
        dh["pt"] = dh.groupby("coin", group_keys=False).apply(lambda g: tert(g, "prox"))
        dh["ft"] = dh.groupby("coin", group_keys=False).apply(lambda g: tert(g, "fc"))
        out[f"H{H}_rng_up"] = dh.groupby(["rt","up"]).ex.agg(["mean","count"]).round(4)
        out[f"H{H}_prox_up"] = dh.groupby(["pt","up"]).ex.agg(["mean","count"]).round(4)
        out[f"H{H}_fc_up"] = dh.groupby(["ft","up"]).ex.agg(["mean","count"]).round(4)
        hi = dh[dh.pt=="hi"].ex; lo = dh[dh.pt=="lo"].ex
        out[f"H{H}_prox_hi_lo_t"] = pd.Series({"diff": hi.mean()-lo.mean(), "t": stats.ttest_ind(hi, lo, equal_var=False).statistic, "n": len(dh)})
        out[f"H{H}_mean_ex_all"] = pd.Series({"mean": dh.ex.mean(), "t": stats.ttest_1samp(dh.ex,0).statistic, "n": len(dh)})
        out[f"H{H}_spearman"] = pd.Series({c: stats.spearmanr(dh[c], dh.ex).correlation for c in ["rng","prox","clv","fc"]})
    return out
