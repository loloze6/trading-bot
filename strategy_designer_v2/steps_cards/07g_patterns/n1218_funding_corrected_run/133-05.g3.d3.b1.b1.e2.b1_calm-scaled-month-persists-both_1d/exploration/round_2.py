def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        g20, g5, g1 = [], [], []
        for w, b in ws.items():
            c = b["close"].values
            for i in range(0, len(c) - 20, 20): g20.append(c[i+20]/c[i]-1)
            for i in range(0, len(c) - 5, 5): g5.append(c[i+5]/c[i]-1)
            g1 += list(c[1:]/c[:-1]-1)
        m20, m5, m1 = np.mean(g20), np.mean(g5), np.mean(g1)
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r1 = c.pct_change(); vol20 = r1.rolling(20).std()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(len(b)),
                "day": ts.dt.floor("D").astype("int64") // 86400000000000,
                "wd": ts.dt.weekday, "yr": ts.dt.year,
                "sr": (c/c.shift(20)-1)/(vol20*np.sqrt(20)),
                "sr5": (c/c.shift(5)-1)/(vol20*np.sqrt(5)),
                "z1": r1/vol20.shift(1),
                "x20": c.shift(-20)/c-1-m20, "x5": c.shift(-5)/c-1-m5,
                "x1": c.shift(-1)/c-1-m1, "x3": c.shift(-3)/c-1-3*m1,
                "fc": b["forecast"], "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "alloc": b["postRebalance_current_allocation"]})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["reg"] = d["trend"].astype(str)+"_"+d["agit"].astype(str)

    def ct(v, day):
        s = pd.DataFrame({"v": v, "day": day}).dropna()
        if len(s) < 5: return pd.Series({"mean": np.nan, "t": np.nan, "n": len(s), "days": 0})
        m = s["v"].mean(); dev = (s["v"]-m).groupby(s["day"]).sum(); D = len(dev)
        se = np.sqrt((dev**2).sum()*D/(D-1))/len(s) if D > 1 else np.nan
        return pd.Series({"mean": m, "t": m/se if se else np.nan, "n": len(s), "days": D})

    # tested idea's measure by regime, on 20-grid, with forecast and sign(sr)
    g = d[d["i"] % 20 == 0].copy()
    g["sg"] = np.sign(g["sr"])*g["x20"]
    out["sign_sr_x20_by_reg"] = g.groupby("reg").apply(lambda x: ct(x["sg"], x["day"])).round(4)
    out["sign_sr_x20_by_trend"] = g.groupby("trend").apply(lambda x: ct(x["sg"], x["day"])).round(4)
    out["sr_x_x20_by_trend"] = g.groupby("trend").apply(lambda x: ct(x["sr"]*x["x20"], x["day"])).round(4)
    # 5-day scaled return -> next 5 days, 5-grid, clustered
    g5 = d[d["i"] % 5 == 0].copy()
    g5["m"] = g5["sr5"]*g5["x5"]
    out["sr5_x5_all"] = ct(g5["m"], g5["day"]).round(4).to_frame().T
    out["sr5_x5_by_agit"] = g5.groupby("agit").apply(lambda x: ct(x["m"], x["day"])).round(4)
    out["sr5_x5_by_trend"] = g5.groupby("trend").apply(lambda x: ct(x["m"], x["day"])).round(4)
    g5["q"] = pd.qcut(g5["sr5"], 5, labels=False)
    out["x5_by_sr5_q"] = g5.groupby("q").apply(lambda x: ct(x["x5"], x["day"])).round(4)
    # one-day down shock -> next 1 and 3 days, graded, clustered
    s = d.dropna(subset=["z1"]).copy()
    s["neg"] = -s["z1"]
    out["negz_x1_all"] = ct(s["neg"]*s["x1"], s["day"]).round(4).to_frame().T
    out["negz_x1_by_agit"] = s.groupby("agit").apply(lambda x: ct(x["neg"]*x["x1"], x["day"])).round(4)
    out["negz_x1_by_trend"] = s.groupby("trend").apply(lambda x: ct(x["neg"]*x["x1"], x["day"])).round(4)
    s["zb"] = pd.cut(s["z1"], [-99,-2.5,-1.5,-0.5,0.5,1.5,2.5,99])
    out["x1_by_zb_clustered"] = s.groupby("zb").apply(lambda x: ct(x["x1"], x["day"])).round(4)
    s3 = s[s["i"] % 3 == 0]
    out["x3_by_zb_grid3"] = s3.groupby("zb").apply(lambda x: ct(x["x3"], x["day"])).round(4)
    out["down_shock_x1_by_yr"] = s[s["z1"] < -1.5].groupby("yr").apply(lambda x: ct(x["x1"], x["day"])).round(4)
    out["down_shock_x1_by_coin"] = s[s["z1"] < -1.5].groupby("coin").apply(lambda x: ct(x["x1"], x["day"])).round(4)
    # weekday clustered
    out["x1_by_wd"] = d.groupby("wd").apply(lambda x: ct(x["x1"], x["day"])).round(4)
    out["x1_by_wd_yr_thu_fri"] = d[d["wd"].isin([3,4])].groupby("yr").apply(lambda x: ct(x["x1"], x["day"])).round(4)
    return out
