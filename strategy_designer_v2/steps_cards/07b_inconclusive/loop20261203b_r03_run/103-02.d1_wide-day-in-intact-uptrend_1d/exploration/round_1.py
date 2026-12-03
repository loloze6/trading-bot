def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (1,3,5,10)}
        for w, b in wins.items():
            c = b["close"].values
            for h in allr:
                idx = np.arange(0, len(c)-h, h)
                allr[h] += list(c[idx+h]/c[idx]-1)
        drift[coin] = {h: np.mean(v) for h, v in allr.items()}
        usual[coin] = np.std(allr[5], ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(20).std()
            width = (b["high"]-b["low"])/c/sd
            up20 = c/c.shift(20)-1
            ra = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            year = pd.to_datetime(b["timestamp"]).dt.year
            n = len(b)
            for i in range(0, n-5, 5):
                rec = dict(coin=coin, win=w, year=year[i], fc=b["forecast"].iloc[i],
                           width=width.iloc[i], up20=up20.iloc[i], ra=bool(ra.iloc[i]),
                           down=bool(c.iloc[i] < c.iloc[i-1]) if i>0 else np.nan,
                           pos=b["postRebalance_current_allocation"].iloc[i])
                for h in (1,3,5,10):
                    if i+h < n:
                        rec[f"x{h}"] = c.iloc[i+h]/c.iloc[i]-1-drift[coin][h]
                rows.append(rec)
    df = pd.DataFrame(rows)
    act = df[df.fc>0].copy()
    act["ter"] = pd.qcut(act.fc.rank(method="first"), 3, labels=["low","mid","top"])
    def summ(g, col="x5"):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>1 else np.nan})
    out = {}
    out["active by tercile"] = act.groupby("ter").apply(summ)
    out["active by tercile x down"] = act.groupby(["ter","down"]).apply(summ)
    out["active by coin"] = act.groupby("coin").apply(summ)
    out["active by year"] = act.groupby("year").apply(summ)
    hz = {}
    for h in (1,3,5,10):
        top = act[act.ter=="top"][f"x{h}"].dropna(); low = act[act.ter=="low"][f"x{h}"].dropna()
        hz[h] = {"top": top.mean(), "low": low.mean(), "all": act[f"x{h}"].mean(),
                 "welch_t": stats.ttest_ind(top, low, equal_var=False).statistic}
    out["horizons top-low"] = pd.DataFrame(hz).T
    # all rising agitated bars regardless of up20, width terciles from prices
    ra = df[df.ra & df.width.notna()].copy()
    ra["wter"] = pd.qcut(ra.width.rank(method="first"), 3, labels=["low","mid","top"])
    out["RA all by width tercile"] = ra.groupby("wter").apply(summ)
    out["RA by up20 sign x wter"] = ra.groupby([ra.up20>0, "wter"]).apply(summ)
    out["RA width-x5 spearman"] = str(stats.spearmanr(ra.width, ra.x5, nan_policy="omit"))
    out["drift5"] = pd.Series({k: v[5] for k, v in drift.items()})
    return out
