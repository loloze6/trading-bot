def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; f = b["forecast"].values
            n = len(c); h = 20
            for i in range(0, n - h, h):
                rows.append(dict(coin=coin, win=w, i=i, fc=f[i],
                                 past=(c[i]/c[i-20]-1) if i >= 20 else np.nan,
                                 fwd=c[i+h]/c[i]-1,
                                 trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i],
                                 year=pd.Timestamp(b["timestamp"].iat[i]).year,
                                 day=pd.Timestamp(b["timestamp"].iat[i]).normalize()))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["sg"] = -df["ex"]
    # step-5-like measure on explore half
    cs = df[df.fc < 0].copy()
    cs["w"] = cs.fc.abs()
    def wt(g):
        m = (g.sg*g.w).sum()/g.w.sum()
        d = ((g.sg-m)*g.w).groupby(g.day).sum()
        se = np.sqrt((d**2).sum())/g.w.sum()
        return pd.Series(dict(n=len(g), days=g.day.nunique(), wmean=m, t=m/se if se > 0 else np.nan,
                              raw_short_total=(-g.fwd).mean(), unusual=g.sg.mean()))
    out["step5_like_all"] = wt(cs).round(4)
    out["step5_like_by_year"] = cs.groupby("year").apply(wt).round(4)
    out["step5_like_by_window"] = cs.groupby("win").apply(wt).round(4)
    # forecast<0 but past>=0 share
    out["fc_neg_past_pos_share"] = float((cs.past >= 0).mean())
    # falling calm all cells, by window: past<0 vs all
    fc = df[(df.trend == "falling") & (df.agit == "calm")]
    out["fallcalm_by_window"] = fc.groupby("win").agg(n=("sg", "size"), sg_all=("sg", "mean"),
                                                      raw_fwd=("fwd", "mean")).round(4)
    # falling agitated: deep drop rebound, by year
    fa = df[(df.trend == "falling") & (df.agit == "agitated") & df.past.notna()].copy()
    fa["drop_half"] = np.where(fa.past < fa.past.median(), "deeper", "shallower")
    out["fallagit_by_half_year"] = fa.groupby(["year", "drop_half"]).agg(n=("ex", "size"), ex=("ex", "mean")).round(4)
    out["fallagit_corr_past_ex"] = float(fa[["past", "ex"]].corr().iloc[0, 1])
    # book daily by year, explore half
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["year"] = pd.to_datetime(d["day"]).dt.year
            dd.append(d[["year", "book_return"]])
    dd = pd.concat(dd).dropna()
    out["book_daily_by_year_bps"] = (dd.groupby("year")["book_return"].agg(["mean", "count"]) * [1e4, 1]).round(2)
    return out
