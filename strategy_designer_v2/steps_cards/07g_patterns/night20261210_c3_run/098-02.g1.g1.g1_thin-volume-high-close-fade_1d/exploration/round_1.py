def explore(data):
    import numpy as np, pandas as pd
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        g = []
        for w, b in ws.items():
            c = b["close"].values
            n = len(c)
            for i in range(0, n - 2, 2):
                g.append(c[i+2]/c[i]-1)
        drift[coin] = (np.mean(g), np.std(g)) if g else (np.nan, np.nan)
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["ret1"] = b["close"].pct_change()
            b["sd20"] = b["ret1"].rolling(20).std().shift(1)
            b["zret"] = b["ret1"]/b["sd20"]
            rng = (b["high"]-b["low"]).replace(0, np.nan)
            b["loc"] = (b["close"]-b["low"])/rng
            b["vr"] = b["volume"]/b["volume"].rolling(20).mean().shift(1)
            b["ret5"] = b["close"]/b["close"].shift(5)-1
            b["z5"] = b["ret5"]/(b["sd20"]*np.sqrt(5))
            b["rng_z"] = (rng/b["close"])/(rng/b["close"]).rolling(20).mean().shift(1)
            b["gap"] = b["open"]/b["close"].shift(1)-1
            b["f2"] = b["close"].shift(-2)/b["close"]-1
            b["f1"] = b["close"].shift(-1)/b["close"]-1
            b["f5"] = b["close"].shift(-5)/b["close"]-1
            b["grid"] = (np.arange(len(b)) % 2 == 0)
            b["coin"] = coin; b["window"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin","window","day","wd","ret1","zret","loc","vr","z5","rng_z","f1","f2","f5","grid","forecast","regime_trend","regime_agitation"]])
    df = pd.concat(rows)
    df["u2"] = -(df["f2"] - df["coin"].map(lambda c: drift[c][0]))  # short-side unusual
    rc = df[(df.regime_trend=="rising")&(df.regime_agitation=="calm")&df.grid].dropna(subset=["u2","zret","loc","vr"])
    def summ(gr):
        def f(x):
            d = x.groupby("day")["u2"].sum() - x["u2"].mean()*x.groupby("day").size()
            se = np.sqrt((d**2).sum())/len(x) if len(x)>1 else np.nan
            return pd.Series({"n":len(x),"days":x["day"].nunique(),"mean_u2":x["u2"].mean(),"t":x["u2"].mean()/se if se else np.nan})
        return rc.groupby(gr).apply(f)
    out = {}
    out["all rc grid"] = summ(lambda i: 0)
    rc["q_zret"] = pd.qcut(rc["zret"],5,labels=False)
    rc["q_loc"] = pd.qcut(rc["loc"],5,labels=False)
    rc["q_vr"] = pd.qcut(rc["vr"],5,labels=False)
    rc["q_z5"] = pd.qcut(rc["z5"],5,labels=False)
    rc["q_rng"] = pd.qcut(rc["rng_z"],5,labels=False)
    out["by zret quintile"] = summ(rc["q_zret"])
    out["by loc quintile"] = summ(rc["q_loc"])
    out["by vol ratio quintile"] = summ(rc["q_vr"])
    out["by 5d scaled return quintile"] = summ(rc["q_z5"])
    out["by range expansion quintile"] = summ(rc["q_rng"])
    out["by weekday"] = summ(rc["wd"])
    out["by coin"] = summ(rc["coin"])
    out["by window"] = summ(rc["window"])
    out["zret top2 x loc top2"] = summ((rc["q_zret"]>=3).astype(int)*2+(rc["q_loc"]>=3).astype(int))
    return out
