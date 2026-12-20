def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 20
    out = {}
    def summ(df, col="unus"):
        x = df[col].dropna()
        if len(x) < 3: return pd.Series({"n": len(x)})
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean()/(x.std(ddof=1)/np.sqrt(len(x)))})
    # drift per coin, non-overlapping grid
    gr = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            f = c.shift(-H)/c - 1
            for i in range(0, len(c), H):
                if pd.notna(f.iloc[i]): gr.append((coin, f.iloc[i]))
    gr = pd.DataFrame(gr, columns=["coin","f"])
    drift = gr.groupby("coin")["f"].mean(); usual = gr.groupby("coin")["f"].std()
    # events: first sharp fall bar (z<=-2) per grid cell, measured from the fall bar's close and from 2 days later
    ev = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); r1 = c.pct_change(); sd = r1.rolling(20).std(); z = r1/sd
            f0 = c.shift(-H)/c - 1
            seen = set()
            for i in range(21, len(b)-2):
                if pd.notna(z.iloc[i]) and z.iloc[i] <= -1.5:
                    cell = i // H
                    if cell in seen: continue
                    seen.add(cell)
                    f2 = c.iloc[i+2+H]/c.iloc[i+2]-1 if i+2+H < len(b) else np.nan
                    ev.append(dict(coin=coin, w=w, z=z.iloc[i], f0=f0.iloc[i], f2=f2,
                                   slide=(c.iloc[i+2]/c.iloc[i]-1)/sd.iloc[i],
                                   trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                   year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                   day=pd.Timestamp(b["timestamp"].iloc[i]).normalize()))
    e = pd.DataFrame(ev)
    e["u0"] = e["f0"] - e["coin"].map(drift); e["u2"] = e["f2"] - e["coin"].map(drift)
    e["zb"] = pd.cut(e["z"], [-99, -3, -2, -1.5], labels=["<-3","-3..-2","-2..-1.5"])
    out["fall_by_agit_zb_u0"] = e.groupby(["agit","zb"]).apply(summ, col="u0")
    out["fall_by_agit_u2"] = e.groupby("agit").apply(summ, col="u2")
    cal = e[e["agit"]=="calm"]
    out["calm_fall_by_trend"] = cal.groupby("trend").apply(summ, col="u0")
    out["calm_fall_by_year"] = cal.groupby("year").apply(summ, col="u0")
    out["calm_fall_by_coin"] = cal.groupby("coin").apply(summ, col="u0")
    cc = cal.dropna(subset=["u0"])
    if len(cc) > 5:
        sl = stats.linregress(-cc["z"], cc["u0"])
        out["calm_slope_u0_on_absz"] = pd.Series({"slope": sl.slope, "t": sl.slope/sl.stderr, "n": len(cc)})
        sl2 = stats.linregress(cc["slide"], cc["u0"])
        out["calm_slope_u0_on_slide"] = pd.Series({"slope": sl2.slope, "t": sl2.slope/sl2.stderr})
    out["calm_fall_strength"] = pd.Series({"strength": (cc["u0"]/cc["coin"].map(usual)).mean()})
    # choppy calm grid: by coin and year
    g = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True); c = b["close"].astype(float); f = c.shift(-H)/c-1
            for i in range(0, len(b), H):
                g.append(dict(coin=coin, f=f.iloc[i], reg=b["regime_trend"].iloc[i]+" "+b["regime_agitation"].iloc[i],
                              year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    g = pd.DataFrame(g).dropna(); g["unus"] = g["f"] - g["coin"].map(drift)
    out["choppycalm_by_coin"] = g[g.reg=="choppy calm"].groupby("coin").apply(summ)
    out["choppycalm_by_year"] = g[g.reg=="choppy calm"].groupby("year").apply(summ)
    # weekday of daily unusual return
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; dd.append(d)
    D = pd.concat(dd).dropna(subset=["coin_return"])
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    D["u"] = D["coin_return"] - D.groupby("coin")["coin_return"].transform("mean")
    out["daily_unusual_by_wd"] = D.groupby("wd").apply(summ, col="u")
    # book days: distribution of nonzero
    B = D[D["book_return"].abs() > 0]
    out["book_nonzero"] = pd.Series({"n": len(B), "mean": B["book_return"].mean(), "min": B["book_return"].min(),
                                      "max": B["book_return"].max(), "share_pos": (B["book_return"]>0).mean()})
    return out
