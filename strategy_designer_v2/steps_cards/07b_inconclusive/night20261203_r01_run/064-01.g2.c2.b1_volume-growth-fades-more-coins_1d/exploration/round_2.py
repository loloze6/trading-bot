def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    def raw_col(df):
        for c in df.columns:
            if "vol_growth" in c and "last_history_value" in c:
                return pd.to_numeric(df[c], errors="coerce")
        return pd.Series(np.nan, index=df.index)
    rows = []
    for h in [10, 20, 30, 40]:
        for coin, wins in bars.items():
            allr = []
            for w, df in wins.items():
                c = df["close"].astype(float).values
                idx = np.arange(0, len(c)-h, h)
                allr += list(c[idx+h]/c[idx]-1)
            drift = np.mean(allr) if allr else np.nan
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                c = df["close"].astype(float).values
                raw = raw_col(df).values
                f = df["forecast"].astype(float).values
                ra = ((df["regime_trend"]=="rising")&(df["regime_agitation"]=="agitated")).values
                for i in range(0, len(c)-h, h):
                    if ra[i] and f[i] != 0:
                        rows.append(dict(h=h, coin=coin, w=w, f=f[i], raw=raw[i],
                                         ex=c[i+h]/c[i]-1-drift,
                                         year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    out["raw recorded share"] = d.groupby("h")["raw"].apply(lambda s: s.notna().mean())
    res = []
    for h, g in d.groupby("h"):
        gr = g.dropna(subset=["raw"])
        s1 = stats.linregress(g.f, g.ex)
        s2 = stats.linregress(-gr.raw, gr.ex) if len(gr) > 5 else None
        grow = gr[gr.raw > 0]
        s3 = stats.linregress(-grow.raw, grow.ex) if len(grow) > 5 else None
        sh = g[g.f < 0]
        s4 = stats.linregress(sh.f, sh.ex) if len(sh) > 5 else None
        res.append(dict(h=h, n=len(g), t_forecast=s1.slope/s1.stderr, n_raw=len(gr),
                        t_neg_raw=s2.slope/s2.stderr if s2 else np.nan,
                        n_grown=len(grow), t_grown_only=s3.slope/s3.stderr if s3 else np.nan,
                        grown_mean_ex=grow.ex.mean(),
                        n_short=len(sh), t_short_slope=s4.slope/s4.stderr if s4 else np.nan,
                        short_mean_ex=sh.ex.mean()))
    out["by horizon, raw vs forecast"] = pd.DataFrame(res)
    for h in [20, 40]:
        g = d[(d.h==h)].dropna(subset=["raw"])
        r = []
        for k, x in g.groupby("coin"):
            t = np.nan
            if len(x) > 3:
                s = stats.linregress(-x.raw, x.ex); t = s.slope/s.stderr
            r.append(dict(coin=k, n=len(x), t_neg_raw=t, grown_n=(x.raw>0).sum(), grown_ex=x[x.raw>0].ex.mean()))
        out[f"h{h} by coin raw"] = pd.DataFrame(r)
        r = []
        for k, x in g.groupby("year"):
            t = np.nan
            if len(x) > 3:
                s = stats.linregress(-x.raw, x.ex); t = s.slope/s.stderr
            r.append(dict(year=k, n=len(x), t_neg_raw=t, grown_ex=x[x.raw>0].ex.mean()))
        out[f"h{h} by year raw"] = pd.DataFrame(r)
        gg = g.copy(); gg["q"] = pd.qcut(gg.raw, 4, labels=False, duplicates="drop")
        out[f"h{h} raw quartile"] = gg.groupby("q").agg(n=("ex","size"), raw=("raw","mean"), ex=("ex","mean"))
    return out
