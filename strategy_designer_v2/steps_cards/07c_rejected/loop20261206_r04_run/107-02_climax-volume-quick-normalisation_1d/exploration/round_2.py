def explore(data):
    import numpy as np, pandas as pd
    H = [1, 3, 5, 10, 20]
    bars = data["bars"]
    drift = {}
    for coin, wins in bars.items():
        allret = {h: [] for h in H}
        for w, df in wins.items():
            c = df["close"].values; n = len(c)
            for h in H:
                idx = np.arange(0, n - h, h)
                allret[h].extend(list(c[idx + h] / c[idx] - 1))
        drift[coin] = {h: np.mean(allret[h]) for h in H}

    def tclust(vals, days):
        s = pd.DataFrame({"v": vals, "d": days}).dropna()
        nn = len(s)
        if nn < 3: return (nn, np.nan, np.nan, np.nan)
        m = s.v.mean(); S = (s.v - m).groupby(s.d).sum(); D = len(S)
        if D < 2: return (nn, m, np.nan, D)
        se = np.sqrt(D / (D - 1) * (S ** 2).sum()) / nn
        return (nn, m, m / se, D)

    res = {}
    # 1) the strategy's own active bars (forecast>0), first per grid cell, at several horizons
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True); c = df["close"].values; n = len(df)
            f = df["forecast"].fillna(0).values
            ts = pd.to_datetime(df["timestamp"])
            for t in range(n):
                if f[t] > 0:
                    r = dict(coin=coin, win=w, pos=t, day=ts[t].normalize(), year=ts[t].year, fc=f[t])
                    for h in H:
                        r[f"u{h}"] = c[t + h] / c[t] - 1 - drift[coin][h] if t + h < n else np.nan
                        r[f"f{h}"] = c[t + h] / c[t] - 1 if t + h < n else np.nan
                    rows.append(r)
    ev = pd.DataFrame(rows)
    out = []
    for h in H:
        d = ev.assign(cell=ev.pos // h).sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
        n_, m, t, D = tclust(d[f"u{h}"], d["day"])
        out.append(dict(h=h, n=n_, days=D, mean_unusual=m, t=t, mean_total=d[f"f{h}"].mean()))
    res["strategy active bars by horizon"] = pd.DataFrame(out)
    d5 = ev.assign(cell=ev.pos // 5).sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
    d10 = ev.assign(cell=ev.pos // 10).sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
    res["active h5/h10 by coin"] = pd.concat([d5.groupby("coin")["u5"].agg(["count", "mean"]),
                                              d10.groupby("coin")["u10"].agg(["count", "mean"])], axis=1)
    res["active h5/h10 by year"] = pd.concat([d5.groupby("year")["u5"].agg(["count", "mean"]),
                                             d10.groupby("year")["u10"].agg(["count", "mean"])], axis=1)
    d10 = d10.copy(); d10["fq"] = pd.qcut(d10["fc"].rank(method="first"), 2, labels=["low", "high"])
    res["active h10 by forecast half"] = d10.groupby("fq")["u10"].agg(["count", "mean"])

    # 2) FA baseline grid at all horizons (every FA bar, unusual move)
    out = []
    for h in H:
        vals, days = [], []
        for coin, wins in bars.items():
            for w, df in wins.items():
                df = df.reset_index(drop=True); c = df["close"].values; n = len(df)
                ts = pd.to_datetime(df["timestamp"])
                for p in range(0, n - h, h):
                    if df["regime_trend"].iat[p] == "falling" and df["regime_agitation"].iat[p] == "agitated":
                        vals.append(c[p + h] / c[p] - 1 - drift[coin][h]); days.append(ts[p].normalize())
        n_, m, t, D = tclust(vals, days)
        out.append(dict(h=h, n=n_, mean_unusual=m, t=t))
    res["FA every bar baseline"] = pd.DataFrame(out)

    # 3) FA climax events, held low, grade by distance above climax low and by climax-day close location, h10
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True); c = df["close"].values; lo = df["low"].values; hi = df["high"].values
            v = df["volume"].values.astype(float); n = len(df)
            ratio = v / pd.Series(v).shift(1).rolling(20).mean().values
            ts = pd.to_datetime(df["timestamp"])
            for t in range(21, n):
                if not (df["regime_trend"].iat[t] == "falling" and df["regime_agitation"].iat[t] == "agitated"):
                    continue
                k = next((kk for kk in range(1, 5) if np.isfinite(ratio[t - kk]) and ratio[t - kk] >= 2), None)
                if k is None: continue
                cd = t - k
                if np.min(c[cd + 1:t + 1]) < lo[cd]: continue
                rng = hi[cd] - lo[cd]
                r = dict(coin=coin, win=w, pos=t, day=ts[t].normalize(),
                         above_low=c[t] / lo[cd] - 1,
                         cloc=(c[cd] - lo[cd]) / rng if rng > 0 else np.nan,
                         vratio_now=ratio[t])
                for h in [5, 10]:
                    r[f"u{h}"] = c[t + h] / c[t] - 1 - drift[coin][h] if t + h < n else np.nan
                rows.append(r)
    e = pd.DataFrame(rows)
    out = []
    for h in [5, 10]:
        d = e.assign(cell=e.pos // h).sort_values("pos").groupby(["coin", "win", "cell"]).head(1).copy()
        for col in ["above_low", "cloc", "vratio_now"]:
            d["q"] = pd.qcut(d[col].rank(method="first"), 2, labels=["low", "high"])
            for g, gs in d.groupby("q"):
                n_, m, t, D = tclust(gs[f"u{h}"], gs["day"])
                out.append(dict(h=h, by=col, half=g, n=n_, mean_unusual=m, t=t))
    res["FA held climax: halves"] = pd.DataFrame(out)
    return res
