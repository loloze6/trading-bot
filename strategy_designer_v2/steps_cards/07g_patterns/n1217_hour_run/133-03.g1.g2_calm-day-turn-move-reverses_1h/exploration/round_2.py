def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float).values
            n = len(c)
            ch = ((ts.dt.hour + 1) % 24).values
            day = (ts + pd.Timedelta(hours=1)).dt.floor("D").dt.strftime("%Y%m%d").values
            r1 = np.full(n, np.nan); r1[:-1] = c[1:] / c[:-1] - 1
            ar1 = pd.Series(np.abs(np.r_[np.nan, c[1:] / c[:-1] - 1]))
            sc1 = ar1.rolling(720, min_periods=240).mean().values
            past4 = np.full(n, np.nan); past4[4:] = c[4:] / c[:-4] - 1
            scale = pd.Series(np.abs(past4)).rolling(720, min_periods=240).mean().values
            past24 = np.full(n, np.nan); past24[24:] = c[24:] / c[:-24] - 1
            f8 = np.full(n, np.nan); f8[:-8] = c[8:] / c[:-8] - 1
            f24 = np.full(n, np.nan); f24[:-24] = c[24:] / c[:-24] - 1
            df = pd.DataFrame({"coin": coin, "w": w, "ch": ch, "day": day, "r1": r1, "r1s": r1 / sc1,
                               "z": past4 / scale, "p24": past24, "f8": f8, "f24": f24,
                               "ag": b["regime_agitation"].values, "tr": b["regime_trend"].values,
                               "yr": ts.dt.year.values, "wd": (ts + pd.Timedelta(hours=1)).dt.weekday.values})
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    def tday(s, col):
        dd = s.groupby("day")[col].mean()
        return dd.mean() / (dd.std() / np.sqrt(len(dd))), len(dd)
    # hour seasonality with day-clustered t, for key hours, by window halves, coin, regime
    res = []
    for h in [3, 13, 14, 15, 21]:
        s = D[D.ch == h].dropna(subset=["r1"])
        t, nd = tday(s, "r1")
        row = {"h": h, "bp": s.r1.mean() * 1e4, "t_day": t, "days": nd}
        for y in sorted(D.yr.unique()):
            q = s[s.yr == y]; row[f"y{y}"] = q.r1.mean() * 1e4
        for a in ["calm", "agitated"]:
            q = s[s.ag == a]; row[a] = q.r1.mean() * 1e4
        for tr_ in ["rising", "falling", "choppy"]:
            q = s[s.tr == tr_]; row[tr_] = q.r1.mean() * 1e4
        res.append(row)
    out["hour returns bp robustness"] = pd.DataFrame(res).round(2)
    res = []
    for h in [13, 14, 21]:
        s = D[D.ch == h].dropna(subset=["r1"])
        row = {"h": h}
        for cn, q in s.groupby("coin"):
            row[cn[:4]] = q.r1.mean() * 1e4
        res.append(row)
    out["hour returns by coin bp"] = pd.DataFrame(res).round(2)
    s = D[D.ch == 21].dropna(subset=["r1"])
    out["h21 by weekday bp"] = s.groupby("wd")["r1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4).round(2)
    # is h21 graded on prior 24h move? quintiles of p24 scaled
    s = s.dropna(subset=["p24"]).copy()
    s["q"] = pd.qcut(s.p24, 5, labels=False)
    out["h21 r1 by prior24h quintile bp"] = s.groupby("q")["r1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4).round(2)
    # 00h fade graded: quintiles of z, calm and falling calm, next 8h and 24h
    s0 = D[(D.ch == 0) & (D.ag == "calm")].dropna(subset=["z", "f8", "f24"]).copy()
    s0["q"] = pd.qcut(s0.z, 5, labels=False)
    g = s0.groupby("q")
    out["00h calm by z quintile bp"] = pd.DataFrame({"n": g.size(), "z": g.z.mean(), "f8": g.f8.mean() * 1e4,
                                                     "f24": g.f24.mean() * 1e4}).round(2)
    s1 = s0[s0.tr == "falling"]
    g = s1.groupby("q")
    out["00h falling calm by z quintile bp"] = pd.DataFrame({"n": g.size(), "f8": g.f8.mean() * 1e4,
                                                             "f24": g.f24.mean() * 1e4}).round(2)
    # 00h calm fade by window
    s0["sz"] = -np.sign(s0.z) * s0.f8 * 1e4
    out["00h calm fade by window"] = s0.groupby("w")["sz"].agg(["count", "mean"]).round(1)
    # combined block 13->16 close return (bars closing 13,14,15) and 20->21
    return out
