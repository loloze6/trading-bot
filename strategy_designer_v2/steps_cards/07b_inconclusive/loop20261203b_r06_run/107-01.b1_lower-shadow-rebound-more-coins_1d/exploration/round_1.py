def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True).copy()
            o, h, l, c = df["open"], df["high"], df["low"], df["close"]
            rng = (h - l).rolling(20, min_periods=20).mean()
            wick = (np.minimum(o, c) - l) / rng
            col = "debug_info.components.lower_wick.post_pipeline_value"
            fc = df[col] if col in df.columns else pd.Series(np.nan, index=df.index)
            yr = pd.to_datetime(df["timestamp"]).dt.year
            n = len(df)
            for H in [1, 3, 5, 10]:
                for i in range(0, n - H, H):
                    rows.append(dict(coin=coin, win=w, H=H, i=i, year=yr[i],
                                     ret=c[i+H]/c[i]-1, wick=wick[i], fc=fc[i],
                                     reg=(df["regime_trend"][i]=="rising") and (df["regime_agitation"][i]=="agitated"),
                                     dayret=c[i]/o[i]-1))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin","H"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["drift"]
    r = d[d.reg & d.wick.notna()].copy()
    out = {}
    def slope_t(g, x="wick"):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10: return np.nan
        s = stats.linregress(g[x], g["ex"])
        return s.slope / s.stderr if s.stderr > 0 else np.nan
    # by horizon
    hz = []
    for H, g in r.groupby("H"):
        g = g.copy(); g["q"] = pd.qcut(g.wick.rank(method="first"), 3, labels=["low","mid","top"])
        m = g.groupby("q")["ex"].mean()
        hz.append(dict(H=H, n=len(g), t_wick=slope_t(g), t_fc=slope_t(g,"fc"),
                       ex_low=m["low"], ex_mid=m["mid"], ex_top=m["top"], ex_all=g.ex.mean(), tot_all=g.ret.mean()))
    out["by_horizon_regime"] = pd.DataFrame(hz)
    # all bars (no regime) 3d
    a = d[(d.H==3) & d.wick.notna()]
    a = a.copy(); a["q"] = pd.qcut(a.wick.rank(method="first"), 3, labels=["low","mid","top"])
    out["all_bars_3d_terciles"] = a.groupby(["reg","q"])["ex"].agg(["mean","count"])
    r3 = r[r.H==3].copy()
    r3["q"] = pd.qcut(r3.wick.rank(method="first"), 3, labels=["low","mid","top"])
    out["3d_by_coin"] = r3.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), t=slope_t(g), ex=g.ex.mean(), ex_top=g[g.q=="top"].ex.mean())))
    out["3d_by_year"] = r3.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), t=slope_t(g), ex=g.ex.mean(), ex_top=g[g.q=="top"].ex.mean())))
    out["3d_by_window"] = r3.groupby("win").apply(lambda g: pd.Series(dict(n=len(g), t=slope_t(g), ex_top=g[g.q=="top"].ex.mean())))
    # wick on up day vs down day
    r3["upday"] = r3.dayret > 0
    out["3d_upday_split"] = r3.groupby(["upday","q"])["ex"].agg(["mean","count"])
    r3["q5"] = pd.qcut(r3.wick.rank(method="first"), 5, labels=False)
    out["3d_quintiles"] = r3.groupby("q5").agg(ex=("ex","mean"), tot=("ret","mean"), n=("ex","size"), wick=("wick","mean"))
    return out
