def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        allr = {h: [] for h in (1,3,5,10)}
        for w, df in ws.items():
            c = df["close"].values
            n = len(c)
            for h in allr:
                for i in range(0, n-h, h):
                    allr[h].append(c[i+h]/c[i]-1)
        drift[coin] = {h: np.mean(v) for h, v in allr.items()}
        for w, df in ws.items():
            c = df["close"].values; n = len(c)
            f = df["forecast"].values
            ts = pd.to_datetime(df["timestamp"])
            for i in range(0, n, 5):
                if i < 29: continue
                lo = c[i-29:i+1].min()
                dist = (c[i]/lo-1)*100
                r30 = c[i]/c[i-29]-1 if i>=29 else np.nan
                r60 = c[i]/c[i-59]-1 if i>=59 else np.nan
                rec = dict(coin=coin, w=w, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                           dist=dist, r30=r30, r60=r60, fc=f[i])
                for h in (1,3,5,10):
                    rec[f"x{h}"] = (c[i+h]/c[i]-1 - drift[coin][h]) if i+h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    sit = d[d.dist <= 5].copy()
    out = {}
    def tt(x):
        x = x.dropna(); 
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan))
    # by forecast>0 or not
    sit["fpos"] = sit.fc > 0
    out["near_low_by_fpos_x5"] = sit.groupby("fpos")["x5"].apply(tt).unstack()
    # by dist bucket
    sit["dbin"] = pd.cut(sit.dist, [-0.01, 0.001, 1, 2.5, 5])
    out["near_low_by_dist_x5"] = sit.groupby("dbin")["x5"].apply(tt).unstack()
    out["near_low_by_dist_x10"] = sit.groupby("dbin")["x10"].apply(tt).unstack()
    # by raw r30 bucket
    sit["r30bin"] = pd.cut(sit.r30, [-1, -0.3, -0.2, -0.1, 0, 5])
    out["near_low_by_r30_x5"] = sit.groupby("r30bin")["x5"].apply(tt).unstack()
    out["near_low_by_r30_x10"] = sit.groupby("r30bin")["x10"].apply(tt).unstack()
    # horizons
    out["near_low_horizons"] = pd.DataFrame({h: tt(sit[f"x{h}"]) for h in (1,3,5,10)}).T
    # by coin, year
    out["by_coin_x5"] = sit.groupby("coin")["x5"].apply(tt).unstack()
    out["by_year_x5"] = sit.groupby("year")["x5"].apply(tt).unstack()
    # trend profile
    sit["trend"] = pd.cut(sit.r60, [-1, -0.1, 0.1, 100], labels=["falling","choppy","rising"])
    out["by_trend_x5"] = sit.groupby("trend")["x5"].apply(tt).unstack()
    # slope of x5 on -r30 within down month
    s = sit[(sit.r30 < 0)].dropna(subset=["x5"])
    lr = stats.linregress(-s.r30, s.x5)
    out["slope_x5_on_fall30_downmonth"] = f"slope {lr.slope:.4f} t {lr.slope/lr.stderr:.2f} n {len(s)}"
    s10 = sit[(sit.r30 < 0)].dropna(subset=["x10"])
    lr = stats.linregress(-s10.r30, s10.x10)
    out["slope_x10_on_fall30_downmonth"] = f"slope {lr.slope:.4f} t {lr.slope/lr.stderr:.2f} n {len(s10)}"
    s2 = sit.dropna(subset=["x5"])
    lr = stats.linregress(-s2.dist, s2.x5)
    out["slope_x5_on_minus_dist"] = f"slope {lr.slope:.4f} t {lr.slope/lr.stderr:.2f} n {len(s2)}"
    # all bars baseline (not near low)
    out["far_from_low_x5"] = tt(d[d.dist > 5]["x5"])
    return out
