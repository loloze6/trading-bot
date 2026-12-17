def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r4 = c / c.shift(4) - 1
            scale = r4.abs().rolling(720, min_periods=240).mean()
            z = r4 / scale
            ts = pd.to_datetime(b["timestamp"])
            ct = ts + pd.Timedelta(hours=1)
            df = pd.DataFrame({"coin": coin, "win": w, "hour": ct.dt.hour, "z": z,
                               "f8": c.shift(-8) / c - 1, "f24": c.shift(-24) / c - 1,
                               "f48": c.shift(-48) / c - 1,
                               "day": ct.dt.floor("D"), "year": ct.dt.year,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            rows.append(df)
    d = pd.concat(rows).dropna(subset=["z", "f8"])
    for h in ["f8", "f24", "f48"]:
        d[h + "x"] = d[h] - d.groupby("coin")[h].transform("mean")
    def daytstat(x, col):
        x = x.dropna(subset=[col])
        s = x.groupby("day")[col].sum()
        n = len(x); m = x[col].mean()
        se = np.sqrt(((s - s.index.map(x.groupby("day").size()) * m) ** 2).sum()) / n if n > 2 else np.nan
        return m / se if se and se > 0 else np.nan
    out = {}
    # morning continuation (close hours 5-8), one hour per coin-day: take close hour 7
    for name, hrs in [("morning_h6_7", [6, 7]), ("night_h1_2", [1, 2])]:
        m = d[d["hour"].isin(hrs)].copy()
        m["q"] = pd.qcut(m["z"].abs(), 5, labels=False)
        res = {}
        for h in ["f8x", "f24x", "f48x"]:
            m["dir_" + h] = np.sign(m["z"]) * m[h]  # continuation sign
        g = m.groupby("q")
        res = pd.DataFrame({"n": g.size(), "absz": g["z"].apply(lambda x: x.abs().mean()),
            "cont8_bp": g["dir_f8x"].mean() * 1e4, "t8": g.apply(lambda x: daytstat(x, "dir_f8x")),
            "cont24_bp": g["dir_f24x"].mean() * 1e4, "t24": g.apply(lambda x: daytstat(x, "dir_f24x")),
            "cont48_bp": g["dir_f48x"].mean() * 1e4, "t48": g.apply(lambda x: daytstat(x, "dir_f48x"))})
        out[name + "_by_absz"] = res.round(2)
        top = m[m["q"] >= 3]
        gs = top.groupby(np.sign(top["z"]))
        out[name + "_top2q_by_sign"] = pd.DataFrame({"n": gs.size(),
            "cont8_bp": gs["dir_f8x"].mean() * 1e4, "t8": gs.apply(lambda x: daytstat(x, "dir_f8x")),
            "cont24_bp": gs["dir_f24x"].mean() * 1e4, "t24": gs.apply(lambda x: daytstat(x, "dir_f24x")),
            "cont48_bp": gs["dir_f48x"].mean() * 1e4, "t48": gs.apply(lambda x: daytstat(x, "dir_f48x"))}).round(2)
        gy = top.groupby("year")
        out[name + "_top2q_by_year"] = pd.DataFrame({"n": gy.size(),
            "cont8_bp": gy["dir_f8x"].mean() * 1e4, "cont24_bp": gy["dir_f24x"].mean() * 1e4}).round(1)
        gc = top.groupby("coin")
        out[name + "_top2q_by_coin"] = pd.DataFrame({"n": gc.size(),
            "cont8_bp": gc["dir_f8x"].mean() * 1e4, "cont24_bp": gc["dir_f24x"].mean() * 1e4}).round(1)
        # slope t per regime trend, 24h
        m["reg"] = m["trend"].astype(str)
        gr = m.groupby("reg")
        out[name + "_by_trend"] = pd.DataFrame({"n": gr.size(),
            "corr_z_f24": gr.apply(lambda x: x["z"].clip(-6, 6).corr(x["f24x"])),
            "top_cont24_bp": gr.apply(lambda x: x.loc[x["q"] >= 3, "dir_f24x"].mean() * 1e4)}).round(3)
    return out
