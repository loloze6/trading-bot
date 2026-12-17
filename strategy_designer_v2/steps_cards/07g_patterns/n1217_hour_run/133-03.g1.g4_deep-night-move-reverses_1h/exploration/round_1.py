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
            closehour = (ts + pd.Timedelta(hours=1)).dt.hour
            f8 = c.shift(-8) / c - 1
            f24 = c.shift(-24) / c - 1
            f48 = c.shift(-48) / c - 1
            v = b["volume"].astype(float)
            vrel4 = v.rolling(4).sum() / v.rolling(720, min_periods=240).mean() / 4
            df = pd.DataFrame({"coin": coin, "win": w, "hour": closehour, "z": z, "r4": r4,
                               "f8": f8, "f24": f24, "f48": f48, "vrel4": vrel4,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "wd": (ts + pd.Timedelta(hours=1)).dt.weekday,
                               "year": ts.dt.year})
            rows.append(df)
    d = pd.concat(rows).dropna(subset=["z", "f8"])
    # drift-remove per coin
    for h in ["f8", "f24", "f48"]:
        d[h + "x"] = d[h] - d.groupby("coin")[h].transform("mean")
    d["fade8"] = -np.sign(d["z"]) * d["f8x"]
    d["fade24"] = -np.sign(d["z"]) * d["f24x"]
    d["fade48"] = -np.sign(d["z"]) * d["f48x"]
    out = {}
    # per close hour: one case per coin-day -> independent-ish
    def tstat(x):
        x = x.dropna(); return x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
    g = d.groupby("hour")
    out["by_hour"] = pd.DataFrame({
        "n": g.size(),
        "corr_z_f8": g.apply(lambda x: x["z"].corr(x["f8x"])),
        "fade8_bp": g["fade8"].mean() * 1e4,
        "t_fade8": g["fade8"].apply(tstat),
        "fade24_bp": g["fade24"].mean() * 1e4,
        "t_fade24": g["fade24"].apply(tstat),
    }).round(3)
    # night hours 1-3 by |z| quintile
    n = d[d["hour"].isin([1, 2, 3])].copy()
    n["q"] = pd.qcut(n["z"].abs(), 5, labels=False)
    gq = n.groupby("q")
    out["night_absz_quint"] = pd.DataFrame({"n": gq.size(), "absz": gq["z"].apply(lambda x: x.abs().mean()),
        "fade8_bp": gq["fade8"].mean()*1e4, "t8": gq["fade8"].apply(tstat),
        "fade24_bp": gq["fade24"].mean()*1e4, "t24": gq["fade24"].apply(tstat),
        "fade48_bp": gq["fade48"].mean()*1e4, "t48": gq["fade48"].apply(tstat)}).round(2)
    # top quintile at night by sign of move
    top = n[n["q"] == 4]
    gs = top.groupby(np.sign(top["z"]))
    out["night_top_by_sign"] = pd.DataFrame({"n": gs.size(), "fade8_bp": gs["fade8"].mean()*1e4,
        "t8": gs["fade8"].apply(tstat), "fade24_bp": gs["fade24"].mean()*1e4, "t24": gs["fade24"].apply(tstat)}).round(2)
    # night by regime
    n["reg"] = n["trend"].astype(str) + "_" + n["agit"].astype(str)
    gr = n.groupby("reg")
    out["night_by_regime"] = pd.DataFrame({"n": gr.size(), "corr": gr.apply(lambda x: x["z"].corr(x["f8x"])),
        "fade8_bp": gr["fade8"].mean()*1e4, "t8": gr["fade8"].apply(tstat),
        "fade24_bp": gr["fade24"].mean()*1e4, "t24": gr["fade24"].apply(tstat)}).round(3)
    # all hours top |z| decile by hour block
    d["absq"] = d.groupby("hour")["z"].transform(lambda x: pd.qcut(x.abs(), 10, labels=False, duplicates="drop"))
    tt = d[d["absq"] == 9]
    gh = tt.groupby("hour")
    out["topdecile_by_hour"] = pd.DataFrame({"n": gh.size(), "fade8_bp": gh["fade8"].mean()*1e4,
        "t8": gh["fade8"].apply(tstat), "fade24_bp": gh["fade24"].mean()*1e4, "t24": gh["fade24"].apply(tstat)}).round(2)
    # night by relative volume of the move
    n["vq"] = pd.qcut(n["vrel4"], 4, labels=False, duplicates="drop")
    gv = n[n["q"] >= 3].groupby("vq")
    out["night_bigmove_by_vol"] = pd.DataFrame({"n": gv.size(), "fade8_bp": gv["fade8"].mean()*1e4,
        "t8": gv["fade8"].apply(tstat), "fade24_bp": gv["fade24"].mean()*1e4, "t24": gv["fade24"].apply(tstat)}).round(2)
    # book daily returns by weekday and regime
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; dd.append(x)
    dd = pd.concat(dd).dropna(subset=["book_return"])
    dd["wd"] = pd.to_datetime(dd["day"]).dt.weekday
    gw = dd.groupby("wd")
    out["book_by_weekday"] = pd.DataFrame({"n": gw.size(), "book_bp": gw["book_return"].mean()*1e4,
        "t": gw["book_return"].apply(tstat)}).round(2)
    return out
