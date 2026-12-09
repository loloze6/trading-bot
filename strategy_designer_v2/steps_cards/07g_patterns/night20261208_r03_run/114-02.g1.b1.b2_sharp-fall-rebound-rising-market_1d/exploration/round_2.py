def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            vol = b["volume"].astype(float)
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "r0": r, "z": r / sd, "nxt": c.shift(-1) / c - 1,
                "nxt2": c.shift(-2) / c - 1, "pos": np.arange(len(b)),
                "tr": b["regime_trend"].astype(str), "ag": b["regime_agitation"].astype(str),
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "vrel": np.log(vol / vol.rolling(28).median()),
                "vz": (np.log(vol) - np.log(vol).rolling(20).mean()) / np.log(vol).rolling(20).std(),
                "bk": b["postRebalance_total_value"].astype(float)})
            df["bkr"] = df["bk"].shift(-1) / df["bk"] - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    mu = d.groupby("coin")["nxt"].mean()
    d["ex"] = d["nxt"] - d["coin"].map(mu)
    mu2 = d[d.pos % 2 == 0].groupby("coin")["nxt2"].mean()
    d["ex2"] = d["nxt2"] - d["coin"].map(mu2)
    d["day"] = d["ts"].dt.floor("D")

    def tclust(s, col):
        s = s.dropna(subset=[col]); n = len(s)
        if n < 10: return pd.Series({"mean": np.nan, "t": np.nan, "n": n})
        m = s[col].mean()
        dev = (s[col] - m).groupby(s["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"mean": m, "t": m / se, "n": n, "days": s["day"].nunique()})

    def wclust(s, col, wcol):
        s = s.dropna(subset=[col, wcol]); s = s[s[wcol] > 0]
        wsum = s[wcol].sum(); m = (s[col] * s[wcol]).sum() / wsum
        dev = ((s[col] - m) * s[wcol]).groupby(s["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / wsum
        return pd.Series({"wmean": m, "t": m / se, "n": len(s), "days": s["day"].nunique()})

    out = {}
    f = d[(d.z < 0)].copy()
    f["fall"] = -f["z"]
    f["vpos"] = f["vz"].clip(lower=0)
    f["fallvol"] = f["fall"] * f["vpos"]
    # graded fall x volume, every regime and rising
    res = {}
    for lab, s in [("all", f), ("rising", f[f.tr == "rising"]), ("not rising", f[f.tr != "rising"])]:
        res[lab + " fall-weighted"] = wclust(s, "ex", "fall")
        res[lab + " fall*volz-weighted"] = wclust(s, "ex", "fallvol")
    out["graded_fall_volume"] = pd.DataFrame(res).T
    # 2x2: fall depth x volume surprise, all regimes
    s = f.dropna(subset=["vz"])
    s["dq"] = np.where(s.z < -1, "deep", "shallow")
    s["vq"] = np.where(s.vz > 1, "vol>1sd", np.where(s.vz > 0, "vol 0-1sd", "vol<0"))
    out["fall_by_depth_volume_all"] = s.groupby(["dq", "vq"]).apply(lambda x: tclust(x, "ex"))
    out["fall_by_depth_volume_rising"] = s[s.tr == "rising"].groupby(["dq", "vq"]).apply(lambda x: tclust(x, "ex"))
    # volume surprise on deep falls, by trend, 2-day non-overlapping
    g2 = s[(s.pos % 2 == 0) & (s.z < -1)]
    out["deep_fall_hivol_2d_by_trend"] = g2[g2.vz > 0].groupby("tr").apply(lambda x: tclust(x, "ex2"))
    # by year: deep fall high volume, all regimes
    s2 = s[(s.z < -1) & (s.vz > 0)]
    out["deep_hivol_by_year"] = s2.groupby(s2.ts.dt.year).apply(lambda x: tclust(x, "ex"))
    out["deep_hivol_by_coin"] = s2.groupby("coin").apply(lambda x: tclust(x, "ex"))
    # close location on falls
    s3 = f.dropna(subset=["clv"]).copy()
    s3["cq"] = pd.cut(s3["clv"], [-0.01, 0.25, 0.5, 1.01], labels=["low", "mid", "high"])
    out["fall_by_close_location"] = s3[s3.z < -1].groupby("cq", observed=True).apply(lambda x: tclust(x, "ex"))
    # big rises continuation
    rr = d[d.z > 2]
    out["big_rise_by_trend"] = rr.groupby("tr").apply(lambda x: tclust(x, "ex"))
    out["big_rise_by_volume"] = rr.dropna(subset=["vz"]).groupby(np.where(rr.dropna(subset=["vz"]).vz > 1, "vol>1sd", "vol<=1sd")).apply(lambda x: tclust(x, "ex"))
    # turn of month in rising, next day returns from last day close
    dom = d["ts"].dt.day
    last = (d["ts"] + pd.Timedelta(days=1)).dt.month != d["ts"].dt.month
    d["tom"] = np.where(last, "last", np.where(dom <= 2, "first2", "other"))
    out["tom_nextday_by_trend"] = d.groupby(["tr", "tom"]).apply(lambda x: tclust(x, "ex"))
    # book: largest gains/losses days - what preceded
    b = d.dropna(subset=["bkr"]).copy()
    b = b[b.tr == "rising"]
    q = b["bkr"].quantile([0.05, 0.95])
    b["bq"] = np.where(b.bkr <= q.iloc[0], "worst5%", np.where(b.bkr >= q.iloc[1], "best5%", "mid"))
    out["book_extremes_context"] = b.groupby("bq")[["z", "vz", "clv"]].mean()
    return out
