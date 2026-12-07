def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            low30 = b["low"].shift(1).rolling(30, min_periods=30).min()
            ev = (b["low"] < low30) & (b["close"] >= low30)
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            pierce_depth = (low30 - b["low"]) / low30
            reclaim = (b["close"] - low30) / low30
            rng = (b["high"] - b["low"])
            clpos = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            r60 = b["close"] / b["close"].shift(60) - 1
            r5p = b["close"] / b["close"].shift(5) - 1
            for i in range(n):
                rows.append(dict(coin=coin, w=w, i=i, ts=b["timestamp"].iloc[i], ev=bool(ev.iloc[i]), fa=bool(fa.iloc[i]),
                                 pd_=pierce_depth.iloc[i], rc=reclaim.iloc[i], clpos=clpos.iloc[i], r60=r60.iloc[i], r5p=r5p.iloc[i],
                                 **{f"f{h}": (b["close"].iloc[i+h]/b["close"].iloc[i]-1) if i+h < n else np.nan for h in (1,3,5,10,20)}))
    df = pd.DataFrame(rows)
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    out = {}
    # drift per coin per h on grid
    for h in (1,3,5,10,20):
        g = df[(df["i"] % h == 0)]
        d = g.groupby("coin")[f"f{h}"].mean()
        df[f"u{h}"] = df[f"f{h}"] - df["coin"].map(d)
    def tstat(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 3: return (len(s), np.nan, np.nan, 0)
        per = s.groupby("day")[col].sum()
        G = len(per); m = s[col].mean(); N = len(s)
        se = np.sqrt((per - per.mean()*0 - m*s.groupby("day")[col].count()).pow(2).sum() * G/(G-1)) / N
        return (N, m, m/se if se > 0 else np.nan, G)
    tab = []
    for h in (1,3,5,10,20):
        df["cell"] = df["i"] // h
        for name, mask in [("event_FA", df.ev & df.fa), ("event_all", df.ev), ("FA_all", df.fa), ("event_notFA", df.ev & ~df.fa)]:
            s = df[mask].sort_values("i").groupby(["coin","w","cell"]).head(1)
            if name == "FA_all": s = df[mask & (df["i"] % h == 0)]
            N, m, t, G = tstat(s, f"u{h}")
            tab.append(dict(h=h, grp=name, n=N, days=G, mean_unusual=m, t=t, share_up=(s[f"f{h}"]>0).mean()))
    out["by_horizon"] = pd.DataFrame(tab)
    df["cell"] = df["i"] // 5
    e = df[df.ev & df.fa].sort_values("i").groupby(["coin","w","cell"]).head(1).copy()
    out["event5_by_coin"] = e.groupby("coin")["u5"].agg(["count","mean"])
    out["event5_by_year"] = e.groupby("year")["u5"].agg(["count","mean","median"])
    for col in ("pd_","rc","clpos","r60","r5p"):
        s = e.dropna(subset=[col,"u5"])
        if len(s) > 8:
            q = pd.qcut(s[col].rank(method="first"), 3, labels=["lo","mid","hi"])
            out[f"u5_by_{col}_tercile"] = s.groupby(q).agg(n=("u5","count"), mean_u5=("u5","mean"), mean_x=(col,"mean"), mean_u10=("u10","mean"))
            out[f"spearman_{col}_u5"] = float(stats.spearmanr(s[col], s["u5"]).correlation)
    out["event5_median_u5"] = float(e["u5"].median())
    out["event5_share_pos"] = float((e["u5"] > 0).mean())
    return out
