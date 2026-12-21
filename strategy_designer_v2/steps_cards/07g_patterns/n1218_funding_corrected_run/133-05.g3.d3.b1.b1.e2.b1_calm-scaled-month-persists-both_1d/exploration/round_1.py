def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    daily = []
    for coin, ws in data["bars"].items():
        # coin mean 20-bar return over all windows (non-overlapping)
        g20 = []
        for w, b in ws.items():
            c = b["close"].values
            for i in range(0, len(c) - 20, 20):
                g20.append(c[i+20]/c[i]-1)
        m20 = np.mean(g20) if g20 else 0.0
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            sr = (c/c.shift(20)-1)/(vol20*np.sqrt(20))
            z1 = r1/vol20.shift(1)
            f20 = c.shift(-20)/c-1
            f5 = c.shift(-5)/c-1
            f1 = c.shift(-1)/c-1
            ret5 = c/c.shift(5)-1
            vol5 = r1.rolling(5).std()
            volr = vol5/vol20
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for i in range(n):
                rows.append((coin, w, i, sr.iat[i], z1.iat[i], ret5.iat[i]/(vol20.iat[i]*np.sqrt(5)) if vol20.iat[i] else np.nan,
                             volr.iat[i], f20.iat[i]-m20 if not np.isnan(f20.iat[i]) else np.nan, f5.iat[i], f1.iat[i],
                             b["regime_trend"].iat[i], b["regime_agitation"].iat[i], ts.iat[i].weekday(), ts.iat[i].year,
                             b["forecast"].iat[i], b["postRebalance_current_allocation"].iat[i]))
    d = pd.DataFrame(rows, columns=["coin","w","i","sr","z1","sr5","volr","x20","f5","f1","trend","agit","wd","yr","fc","alloc"])
    d["reg"] = d["trend"].astype(str)+"_"+d["agit"].astype(str)
    g = d[(d["i"] % 20 == 0)].dropna(subset=["sr","x20"])
    # scaled 20d return quintile vs excess 20d fwd, by agitation
    g["q"] = pd.qcut(g["sr"], 5, labels=False)
    out["x20_by_agit_q"] = g.groupby(["agit","q"])["x20"].agg(["mean","count"]).round(4)
    out["x20_by_reg_corr"] = g.groupby("reg").apply(lambda x: pd.Series({"n":len(x),"slope_sign_mean":(np.sign(x["sr"])*x["x20"]).mean(),
        "t":stats.ttest_1samp(np.sign(x["sr"])*x["x20"],0).statistic if len(x)>5 else np.nan})).round(4)
    # 5-day grid: 5-day scaled return vs next 5-day
    g5 = d[(d["i"] % 5 == 0)].dropna(subset=["sr5","f5"])
    g5["q"] = pd.qcut(g5["sr5"], 5, labels=False)
    out["f5_by_sr5_q_reg"] = g5.groupby(["reg","q"])["f5"].mean().unstack().round(4)
    out["f5_by_sr5_q_t"] = g5.groupby("q")["f5"].agg(["mean","count", lambda x: stats.ttest_1samp(x,0).statistic]).round(4)
    # 1-day shocks: z1 extremes vs next 5d
    s = d.dropna(subset=["z1","f5"])
    s["zb"] = pd.cut(s["z1"], [-99,-2.5,-1.5,-0.5,0.5,1.5,2.5,99])
    out["f5_by_z1"] = s.groupby(["agit","zb"])["f5"].agg(["mean","count"]).round(4)
    out["f1_by_z1"] = s.groupby("zb")["f1"].agg(["mean","count", lambda x: stats.ttest_1samp(x.dropna(),0).statistic]).round(4)
    # vol compression ratio vs next 5d abs move and signed
    v = d.dropna(subset=["volr","f5"])
    v["vq"] = pd.qcut(v["volr"],5,labels=False)
    out["f5_by_volratio"] = v.groupby("vq")["f5"].agg(["mean", lambda x: x.abs().mean(), "count"]).round(4)
    out["f1_by_weekday"] = d.dropna(subset=["f1"]).groupby("wd")["f1"].agg(["mean","count", lambda x: stats.ttest_1samp(x,0).statistic]).round(4)
    # book: position-side gains
    d["gain"] = d["alloc"]*d["f1"]
    out["gain_by_reg"] = d.groupby("reg")["gain"].agg(["mean","count"]).round(5)
    out["gain_by_year"] = d.groupby("yr")["gain"].agg(["mean","sum"]).round(4)
    out["gain_long_short"] = d.groupby(np.sign(d["alloc"]))["gain"].agg(["mean","sum","count"]).round(5)
    return out
