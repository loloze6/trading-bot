def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    hr = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float).values
            n = len(c)
            ch = ((ts.dt.hour + 1) % 24).values
            day = (ts + pd.Timedelta(hours=1)).dt.floor("D").dt.strftime("%Y%m%d").values
            r1 = np.full(n, np.nan); r1[:-1] = c[1:] / c[:-1] - 1
            past4 = np.full(n, np.nan); past4[4:] = c[4:] / c[:-4] - 1
            scale = pd.Series(np.abs(past4)).rolling(720, min_periods=240).mean().values
            f8 = np.full(n, np.nan); f8[:-8] = c[8:] / c[:-8] - 1
            vol = b["volume"].astype(float).values
            ag = b["regime_agitation"].values
            tr = b["regime_trend"].values
            alloc = b["postRebalance_current_allocation"].astype(float).values
            df = pd.DataFrame({"coin": coin, "w": w, "ch": ch, "day": day, "r1": r1, "z": past4 / scale,
                               "past4": past4, "f8": f8, "ag": ag, "tr": tr, "vol": vol,
                               "gain": alloc * r1, "yr": ts.dt.year.values})
            # volume relative to 30-day rolling mean
            df["vrel"] = vol / pd.Series(vol).rolling(720, min_periods=240).mean().values
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    # hour-of-day profile: volume share, mean 1h return t, book gain
    g = D.groupby("ch")
    prof = pd.DataFrame({"vrel": g["vrel"].mean(), "mean_r1_bp": g["r1"].mean() * 1e4,
                         "t_r1": g["r1"].mean() / (g["r1"].std() / np.sqrt(g["r1"].count())),
                         "book_gain_bp": g["gain"].mean() * 1e4})
    out["hour profile (close hour)"] = prof.round(3)
    # reversal by hour block: 4h move ending at close hour h -> next 8h, slope of f8 on z, per day clustering
    res = []
    for h in [0, 4, 8, 12, 16, 20]:
        for reg in ["calm", "agitated", "all"]:
            s = D[(D.ch == h)].dropna(subset=["z", "f8"])
            if reg != "all":
                s = s[s.ag == reg]
            s = s.copy()
            s["sz"] = -np.sign(s.z) * s.f8 * 1e4
            s["wz"] = -s.z * s.f8 * 1e4
            dd = s.groupby("day")["sz"].sum()
            t = dd.mean() / (dd.std() / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
            big = s[np.abs(s.z) > 1.5]
            bd = big.groupby("day")["sz"].sum()
            tb = bd.mean() / (bd.std() / np.sqrt(len(bd))) if len(bd) > 2 else np.nan
            res.append({"h": h, "reg": reg, "n": len(s), "fade_bp": s.sz.mean(), "t_day": t,
                        "big_n": len(big), "big_fade_bp": big.sz.mean(), "t_big": tb})
    out["fade 4h->8h by end hour"] = pd.DataFrame(res).round(2)
    # by trend regime at 00
    res = []
    s = D[(D.ch == 0)].dropna(subset=["z", "f8"]).copy()
    s["sz"] = -np.sign(s.z) * s.f8 * 1e4
    for (tr_, ag_), q in s.groupby(["tr", "ag"]):
        dd = q.groupby("day")["sz"].sum()
        res.append({"tr": tr_, "ag": ag_, "n": len(q), "fade_bp": q.sz.mean(),
                    "t": dd.mean() / (dd.std() / np.sqrt(len(dd))) if len(dd) > 2 else np.nan})
    out["00h fade by regime"] = pd.DataFrame(res).round(2)
    # by year at 00 calm
    q = s[s.ag == "calm"]
    out["00h calm fade by year"] = q.groupby("yr")["sz"].agg(["count", "mean"]).round(2)
    # book daily by weekday
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; dl.append(d)
    Dd = pd.concat(dl)
    Dd["wd"] = pd.to_datetime(Dd["day"]).dt.weekday
    gb = Dd.groupby("wd")
    out["book by weekday bp"] = pd.DataFrame({"book": gb.book_return.mean() * 1e4, "coin": gb.coin_return.mean() * 1e4,
                                              "n": gb.book_return.count()}).round(2)
    return out
