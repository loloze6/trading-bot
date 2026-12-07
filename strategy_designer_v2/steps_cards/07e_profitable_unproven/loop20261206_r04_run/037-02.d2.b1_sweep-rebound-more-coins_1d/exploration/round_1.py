def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # regime days book returns per coin/window
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["ret1"] = b["close"].shift(-1)/b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["inreg"] = (b["regime_trend"]=="falling") & (b["regime_agitation"]=="agitated")
            b["gain"] = b["pos"]*b["ret1"]
            b["fc"] = b["forecast"].fillna(0)
            b["sig"] = (b["fc"]>0).astype(int)
            # days since last signal
            last = np.where(b["sig"]==1, np.arange(len(b)), np.nan)
            last = pd.Series(last).ffill().values
            b["since"] = np.arange(len(b)) - last
            b["fall"] = b["close"]/b["close"].shift(1)-1
            b["rng"] = (b["high"]-b["low"])/b["close"].shift(1)
            b["coin"]=c; b["w"]=w
            rows.append(b[["coin","w","day","ret1","pos","inreg","gain","fc","sig","since","fall","rng"]])
    A = pd.concat(rows)
    allmean = A.groupby("coin")["ret1"].mean()
    A["drift"] = A["coin"].map(allmean)
    R = A[A["inreg"]].dropna(subset=["ret1"])
    out["coin summary"] = R.groupby("coin").agg(n=("gain","size"), gainsum=("gain","sum"), meanpos=("pos","mean"),
        inpos=("pos", lambda s:(s.abs()>0).mean()), meanret=("ret1","mean"))
    R["mkt"] = R["pos"]*R["drift"]
    out["window summary"] = R.groupby("w").agg(n=("gain","size"), gainsum=("gain","sum"), mkt=("mkt","sum"), holdret=("ret1","mean"))
    out["total gain vs market part"] = pd.Series({"gain_sum":R["gain"].sum(),"mkt_sum":R["mkt"].sum(),"n":len(R)})
    # gain by days since signal
    R["sinceb"] = R["since"].clip(upper=6).fillna(99)
    g = R.groupby("sinceb").agg(n=("gain","size"), meanpos=("pos","mean"), gainsum=("gain","sum"), meanret=("ret1","mean"))
    g["t_ret"] = R.groupby("sinceb")["ret1"].apply(lambda s: s.mean()/s.std()*np.sqrt(len(s)))
    out["by days since signal"] = g
    # next-day return by fall/up day in regime
    R["dayk"] = np.where(R["fall"]<0, "down","up")
    R["rngq"] = pd.qcut(R["rng"], 4, labels=False, duplicates="drop")
    h = R.groupby(["dayk","rngq"]).agg(n=("ret1","size"), mean=("ret1","mean"), std=("ret1","std"))
    h["t"] = h["mean"]/h["std"]*np.sqrt(h["n"])
    out["next day by day kind x range quartile"] = h
    # gain on sig vs nonsig days
    out["gain sig vs not"] = R.groupby("sig").agg(n=("gain","size"), gainsum=("gain","sum"), meanret=("ret1","mean"), meanpos=("pos","mean"))
    return out
