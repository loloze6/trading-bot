def explore(data):
    import numpy as np, pandas as pd
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        g = []
        for w, b in ws.items():
            c = b["close"].values
            for i in range(0, len(c) - 2, 2):
                g.append(c[i+2]/c[i]-1)
        drift[coin] = np.mean(g) if g else np.nan
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["ret1"] = b["close"].pct_change()
            b["sd20"] = b["ret1"].rolling(20).std().shift(1)
            rng = (b["high"]-b["low"]).replace(0, np.nan)
            b["loc"] = (b["close"]-b["low"])/rng
            b["vr"] = b["volume"]/b["volume"].rolling(20).mean().shift(1)
            b["rng_z"] = (rng/b["close"])/(rng/b["close"]).rolling(20).mean().shift(1)
            b["z5"] = (b["close"]/b["close"].shift(5)-1)/(b["sd20"]*np.sqrt(5))
            b["f2"] = b["close"].shift(-2)/b["close"]-1
            b["grid"] = (np.arange(len(b)) % 2 == 0)
            b["coin"] = coin; b["window"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["held"] = b["postRebalance_current_allocation"]
            rows.append(b[["coin","window","day","loc","vr","rng_z","z5","f2","grid","forecast","held","regime_trend","regime_agitation"]])
    df = pd.concat(rows)
    df["u2"] = -(df["f2"] - df["coin"].map(drift))
    rc = df[(df.regime_trend=="rising")&(df.regime_agitation=="calm")&df.grid].dropna(subset=["u2","loc","vr","rng_z","z5"]).copy()
    def f(x):
        d = x.groupby("day")["u2"].sum() - x["u2"].mean()*x.groupby("day").size()
        se = np.sqrt((d**2).sum())/len(x) if len(x)>1 else np.nan
        return pd.Series({"n":len(x),"days":x["day"].nunique(),"mean_u2":x["u2"].mean(),"t":x["u2"].mean()/se if se else np.nan})
    out = {}
    hi = rc[rc["loc"]>0.5].copy()
    hi["q_vr"] = pd.qcut(hi["vr"],4,labels=False)
    hi["q_rng"] = pd.qcut(hi["rng_z"],4,labels=False)
    hi["q_z5"] = pd.qcut(hi["z5"],4,labels=False)
    out["high close: by vol ratio quartile"] = hi.groupby("q_vr").apply(f)
    out["high close: by range expansion quartile"] = hi.groupby("q_rng").apply(f)
    out["high close: by 5d scaled ret quartile"] = hi.groupby("q_z5").apply(f)
    rc["thin_narrow"] = ((rc["vr"]<rc["vr"].median()).astype(int)*2+(rc["rng_z"]<rc["rng_z"].median()).astype(int))
    out["all rc: thin(2)+narrow(1)"] = rc.groupby("thin_narrow").apply(f)
    lo = rc[rc["loc"]<=0.5].copy()
    lo["q_vr"] = pd.qcut(lo["vr"],4,labels=False)
    out["low close: by vol ratio quartile"] = lo.groupby("q_vr").apply(f)
    cs = rc[rc["forecast"]<0].copy()
    cs["q_f"] = pd.qcut(cs["forecast"].abs(),4,labels=False,duplicates="drop")
    out["cases: by |forecast| quartile"] = cs.groupby("q_f").apply(f)
    # spearman correlations within high closes
    from scipy.stats import spearmanr
    out["spearman hi: vr,u2"] = float(spearmanr(hi["vr"],hi["u2"]).correlation)
    out["spearman hi: rng_z,u2"] = float(spearmanr(hi["rng_z"],hi["u2"]).correlation)
    out["spearman hi: z5,u2"] = float(spearmanr(hi["z5"],hi["u2"]).correlation)
    out["n hi"] = len(hi)
    return out
