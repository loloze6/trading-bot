def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    days = data["days"]; bars = data["bars"]
    drift = {}
    for c in days:
        allr = pd.concat([d["coin_return"] for d in days[c].values()]).dropna()
        drift[c] = allr.mean()
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            g = b.groupby("day").last()
            vol = b.groupby("day")["volume"].sum()
            g["vr"] = vol / vol.rolling(30).mean().shift(1)
            g["r1"] = g["close"].pct_change()
            g["inreg"] = (g["regime_trend"]=="rising") & (g["regime_agitation"]=="calm")
            g["coin"] = c; g["win"] = w; g["year"] = g.index.year
            g["pw"] = np.arange(len(g))
            for h in (1,2,3,5):
                g[f"f{h}"] = g["close"].shift(-h)/g["close"] - 1
            g["drift"] = drift[c]
            rows.append(g.reset_index())
    D = pd.concat(rows, ignore_index=True)
    R = D[D["inreg"]].dropna(subset=["vr","r1","f1"]).copy()
    R["ex1"] = R["f1"] - R["drift"]
    R["lvr"] = np.log(R["vr"])
    U = R[R["r1"]>0].copy(); Dn = R[R["r1"]<0].copy()
    def slope(df, col="lvr", y="ex1"):
        s = stats.linregress(df[col], df[y]); return pd.Series({"n": len(df), "slope_pct": s.slope*100, "t": s.slope/s.stderr})
    out["h1_slope_logvr_up_vs_down"] = pd.DataFrame({"up": slope(U), "down": slope(Dn)}).round(3)
    # by coin and year on up days, h=1
    out["h1_up_slope_by_coin"] = U.groupby("coin").apply(lambda d: slope(d) if len(d)>15 else pd.Series(dtype=float)).round(3)
    out["h1_up_slope_by_year"] = U.groupby("year").apply(lambda d: slope(d) if len(d)>15 else pd.Series(dtype=float)).round(3)
    # control for the day's move size
    X = np.column_stack([np.ones(len(U)), U["lvr"], U["r1"]])
    beta, *_ = np.linalg.lstsq(X, U["ex1"].values, rcond=None)
    resid = U["ex1"].values - X@beta
    s2 = resid.var(ddof=3); cov = s2*np.linalg.inv(X.T@X)
    out["h1_up_lvr_and_r1"] = pd.DataFrame({"beta": beta, "t": beta/np.sqrt(np.diag(cov))}, index=["const","lvr","r1"]).round(4)
    # horizons on non-overlapping grid, up days, top vs bottom tercile Welch
    res = []
    for h in (1,2,3,5):
        S = D[D["inreg"] & (D["r1"]>0) & (D["pw"] % h == 0)].dropna(subset=["vr", f"f{h}"]).copy()
        S["ex"] = S[f"f{h}"] - S["drift"]*h
        S["q"] = pd.qcut(S["vr"], 3, labels=False)
        top = S[S.q==2]["ex"]; bot = S[S.q==0]["ex"]; mid = S[S.q==1]["ex"]
        tw = stats.ttest_ind(top, bot, equal_var=False)
        res.append({"h": h, "n_top": len(top), "top%": top.mean()*100, "mid%": mid.mean()*100, "bot%": bot.mean()*100,
                    "top_med%": top.median()*100, "welch_t": tw.statistic})
    out["horizons_terciles"] = pd.DataFrame(res).round(3)
    # top-quartile h1 by coin: mean excess
    U["q"] = pd.qcut(U["vr"], 4, labels=False)
    out["h1_quartile_by_coin"] = U.pivot_table(index="coin", columns="q", values="ex1", aggfunc="mean").mul(100).round(2)
    return out
