def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    grid = {h: {} for h in (1,2,3,5)}
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"])
            c = b["close"].values
            for h in grid:
                idx = np.arange(0, len(b)-h, h)
                r = c[idx+h]/c[idx]-1
                grid[h].setdefault(coin, []).extend(r.tolist())
            raw = b.get("debug_info.components.wkday_vol.last_history_value")
            for i in range(len(b)):
                if ts[i].day != 1: continue
                d = {"coin": coin, "win": w, "year": ts[i].year, "wd": ts[i].dayofweek,
                     "fc": b["forecast"].iloc[i], "raw": raw.iloc[i] if raw is not None else np.nan,
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                     "date": ts[i].normalize()}
                for h in (1,2,3,5):
                    d[f"r{h}"] = c[i+h]/c[i]-1 if i+h < len(b) else np.nan
                d["rprev"] = c[i]/c[i-1]-1 if i>=1 else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    for h in (1,2,3,5):
        m = {k: np.mean(v) for k, v in grid[h].items()}
        df[f"x{h}"] = df[f"r{h}"] - df["coin"].map(m)
    out = {}
    def tclust(s, dates):
        g = pd.DataFrame({"v": s - s.mean(), "d": dates}).dropna().groupby("d")["v"].sum()
        n = s.notna().sum(); se = np.sqrt((g**2).sum())/n
        return s.mean()/se if se>0 else np.nan
    hz = []
    for h in (1,2,3,5):
        s = df[f"x{h}"]
        sub = df.dropna(subset=[f"x{h}"])
        sl = stats.linregress(sub["fc"], sub[f"x{h}"])
        hz.append({"h": h, "n": s.notna().sum(), "mean_x%": 100*s.mean(), "t_clust": tclust(s, df["date"]),
                   "slope": sl.slope, "slope_t_naive": sl.slope/sl.stderr})
    out["by_horizon_all_first_days"] = pd.DataFrame(hz)
    out["day0_return_mean%"] = 100*df["rprev"].mean()
    df["terc"] = pd.qcut(df["fc"].rank(method="first"), 3, labels=["lo","mid","hi"])
    out["by_fc_tercile"] = df.groupby("terc").agg(n=("x2","count"), fc=("fc","mean"), raw=("raw","mean"),
        x1=("x1","mean"), x2=("x2","mean"), x3=("x3","mean"), x5=("x5","mean"))
    out["by_coin"] = df.groupby("coin").agg(n=("x2","count"), x2=("x2","mean"),
        corr=("x2", lambda s: np.corrcoef(df.loc[s.index,"fc"].fillna(0), s.fillna(0))[0,1]))
    out["by_year"] = df.groupby("year").agg(n=("x2","count"), x2=("x2","mean"),
        corr=("x2", lambda s: np.corrcoef(df.loc[s.index,"fc"].fillna(0), s.fillna(0))[0,1]))
    out["by_trend"] = df.groupby("trend").agg(n=("x2","count"), x2=("x2","mean"),
        corr=("x2", lambda s: np.corrcoef(df.loc[s.index,"fc"].fillna(0), s.fillna(0))[0,1]))
    out["by_agit"] = df.groupby("agit").agg(n=("x2","count"), x2=("x2","mean"),
        corr=("x2", lambda s: np.corrcoef(df.loc[s.index,"fc"].fillna(0), s.fillna(0))[0,1]))
    out["by_weekday"] = df.groupby("wd").agg(n=("x2","count"), x2=("x2","mean"), fc=("fc","mean"))
    out["fc_zero_share"] = (df["fc"]==0).mean()
    sp = stats.spearmanr(df["fc"], df["x2"], nan_policy="omit")
    out["spearman_fc_x2"] = f"{sp.correlation:.3f} p={sp.pvalue:.3f}"
    # winsorised slope
    sub = df.dropna(subset=["x2"]); y = sub["x2"].clip(sub["x2"].quantile(.02), sub["x2"].quantile(.98))
    sl = stats.linregress(sub["fc"], y); out["slope_t_winsor"] = sl.slope/sl.stderr
    return out
