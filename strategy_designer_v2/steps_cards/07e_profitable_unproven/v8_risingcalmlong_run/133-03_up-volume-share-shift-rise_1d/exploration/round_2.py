import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    bars = data["bars"]
    g = []
    dd = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; vol = b["volume"]
            up = (c.diff()>0).astype(float)
            upv = vol*up
            s10 = upv.rolling(10).sum()/vol.rolling(10).sum()
            s20 = upv.shift(10).rolling(20).sum()/vol.shift(10).rolling(20).sum()
            raw = s10-s20
            z = (raw-raw.rolling(60,min_periods=20).mean())/raw.rolling(60,min_periods=20).std()
            r10 = c/c.shift(10)-1
            r5 = c/c.shift(5)-1
            r30 = c/c.shift(30)-1
            sd60 = c.pct_change().rolling(60).std()
            r10s = r10/(sd60*np.sqrt(10))
            upcnt10 = up.rolling(10).mean()
            s10_lvl = s10
            inreg = ((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"))
            fc = b["forecast"].fillna(0)
            yr = pd.to_datetime(b["timestamp"]).dt.year
            n = len(b); cv = c.values
            for t in range(0, n-5, 5):
                g.append(dict(coin=coin, win=w, yr=yr.iloc[t], inreg=inreg.iloc[t], fc=fc.iloc[t], raw=raw.iloc[t],
                              z=z.iloc[t], r10=r10.iloc[t], r5=r5.iloc[t], r30=r30.iloc[t], r10s=r10s.iloc[t],
                              upcnt=upcnt10.iloc[t], s10=s10_lvl.iloc[t], day=b["timestamp"].iloc[t],
                              r=cv[t+5]/cv[t]-1))
    g = pd.DataFrame(g)
    g["mh"] = g.groupby("coin")["r"].transform("mean"); g["ex"] = g.r-g.mh
    x = g[g.inreg].dropna(subset=["z","r10","r30","s10"]).copy()
    out["n in-regime h5"] = len(x)
    # spearman of various predictors with ex
    sp = {}
    for col in ["fc","raw","z","r5","r10","r30","r10s","upcnt","s10"]:
        rr = stats.spearmanr(x[col], x.ex)
        sp[col] = (rr.correlation, rr.pvalue)
    out["spearman with h5 ex (in regime)"] = pd.DataFrame(sp, index=["rho","p"]).T
    out["corr fc with price path"] = x[["fc","z","r5","r10","r30","upcnt","s10"]].corr(method="spearman")["fc"]
    # quintiles of z (unclipped standardised)
    x["qz"] = pd.qcut(x.z,5,labels=False)
    out["z quintile ex"] = x.groupby("qz")["ex"].agg(["size","mean"])
    x["q10"] = pd.qcut(x.r10,5,labels=False)
    out["r10 quintile ex"] = x.groupby("q10")["ex"].agg(["size","mean"])
    x["qs"] = pd.qcut(x.s10,5,labels=False)
    out["s10 level quintile ex"] = x.groupby("qs")["ex"].agg(["size","mean"])
    # regression ex on z and r10 standardized, day clustered approx via OLS t
    X = x[["z","r10s","s10"]].copy(); X = (X-X.mean())/X.std(); X["c"]=1
    beta, *_ = np.linalg.lstsq(X.values, x.ex.values, rcond=None)
    resid = x.ex.values - X.values@beta
    cov = np.linalg.inv(X.values.T@X.values)*resid.var(ddof=4)
    out["OLS ex ~ z + r10s + s10 (t)"] = pd.Series(beta/np.sqrt(np.diag(cov)), index=X.columns)
    # fc>0 vs 0 by year
    out["by year on/off ex"] = x.groupby(["yr", x.fc>0])["ex"].agg(["size","mean"]).unstack()
    # out of regime: z quintiles (is it regime-specific?)
    y = g[~g.inreg].dropna(subset=["z"]).copy()
    y["qz"] = pd.qcut(y.z,5,labels=False)
    out["out of regime z quintile ex"] = y.groupby("qz")["ex"].agg(["size","mean"])
    return out
