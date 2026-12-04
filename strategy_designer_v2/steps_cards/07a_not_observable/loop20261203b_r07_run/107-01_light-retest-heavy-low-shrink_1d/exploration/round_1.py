def explore(data):
    import numpy as np, pandas as pd
    rows = []
    reg_rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            low = b["low"].values; vol = b["volume"].values; close = b["close"].values
            vm20 = pd.Series(vol).shift(1).rolling(20).mean().values
            sit = np.zeros(n, bool); heavy_low = np.zeros(n, bool)
            shrink = np.full(n, np.nan); fwd = np.full(n, np.nan)
            for t in range(50, n):
                seg = low[t-30:t]
                j = t-30+int(np.argmin(seg))
                L = low[j]
                if not np.isfinite(vm20[j]) or vm20[j] <= 0: continue
                hv = vol[j] >= 1.5*vm20[j]
                near = abs(close[t]/L-1) <= 0.02
                if hv and near:
                    heavy_low[t] = True
                    if vol[t] < vol[j]:
                        sit[t] = True
                        shrink[t] = np.log(vol[j]/max(vol[t],1e-12))
                if t+5 < n: fwd[t] = close[t+5]/close[t]-1
            inreg = (b["regime_trend"]=="choppy").values & (b["regime_agitation"]=="agitated").values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            for i in range(n):
                rows.append((coin, w, yr[i], inreg[i], sit[i], heavy_low[i], shrink[i], fwd[i],
                             b["regime_trend"].iat[i], b["regime_agitation"].iat[i], b["forecast"].iat[i]))
    df = pd.DataFrame(rows, columns=["coin","w","year","inreg","sit","hl","shrink","fwd","tr","ag","fc"])
    out = {}
    out["per coin"] = df.groupby("coin").agg(bars=("sit","size"), regime_bars=("inreg","sum"),
                                             sit_all=("sit","sum"), sit_inreg=("sit", lambda s: (s & df.loc[s.index,"inreg"]).sum()),
                                             fc_pos=("fc", lambda s: (s>0).sum()))
    out["per year"] = df.groupby("year").agg(bars=("sit","size"), regime_bars=("inreg","sum"), sit_all=("sit","sum"),
                                             sit_inreg=("sit", lambda s: (s & df.loc[s.index,"inreg"]).sum()))
    out["regime mix"] = pd.crosstab(df["tr"], df["ag"])
    out["sit by regime"] = pd.crosstab(df["tr"], df["ag"], values=df["sit"].astype(int), aggfunc="sum")
    # non-overlap 5-day grid: outcome of situation by regime, all
    s = df[df.sit & df.fwd.notna()]
    out["sit fwd5 all regimes"] = pd.Series({"n": len(s), "mean": s.fwd.mean(), "sd": s.fwd.std(),
        "t": s.fwd.mean()/(s.fwd.std()/np.sqrt(len(s))) if len(s)>1 else np.nan,
        "spearman_shrink": s[["shrink","fwd"]].corr("spearman").iloc[0,1],
        "all_bars_mean": df.fwd.mean()})
    s2 = s[s.inreg]
    out["sit fwd5 in regime"] = pd.Series({"n": len(s2), "mean": s2.fwd.mean(), "sd": s2.fwd.std()})
    out["share of sit bars with heavy low"] = float(df.sit.sum()/max(df.hl.sum(),1))
    return out
