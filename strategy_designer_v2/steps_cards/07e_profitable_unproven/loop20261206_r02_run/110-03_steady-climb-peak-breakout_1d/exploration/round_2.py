def explore(data):
    import numpy as np, pandas as pd
    out = {}
    bars = data["bars"]; trades = data["trades"]
    def safe(name, f):
        try:
            out[name] = f()
        except Exception as e:
            out[name] = "error: " + str(e)[:120]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            rcb = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"))
            rc = rcb.shift(1).fillna(False).astype(bool)
            d = pd.DataFrame({"coin": c, "w": w, "yr": pd.to_datetime(b["timestamp"]).dt.year.values,
                              "rc": rc.values, "br": b["postRebalance_total_value"].pct_change().values,
                              "cr": b["close"].pct_change().values,
                              "pos": b["postRebalance_current_allocation"].shift(1).values,
                              "ts": pd.to_datetime(b["timestamp"]).dt.floor("D").values})
            rows.append(d.iloc[1:])
    D = pd.concat(rows)
    R = D[D.rc]
    md = D.groupby("coin")["cr"].mean()
    safe("regime coin-days by coin", lambda: R.groupby("coin").agg(n=("br", "size"), book_sum=("br", "sum"), pos_days=("pos", lambda x: (x.abs() > 0).sum())))
    safe("book sum by window", lambda: R.groupby("w")["br"].agg(["size", "sum"]))
    safe("book sum by year", lambda: R.groupby("yr")["br"].agg(["size", "sum"]))
    def dec():
        R2 = R.assign(drift=R.pos.fillna(0) * R.coin.map(md))
        db = R2.groupby("ts").agg(br=("br", "mean"), drift=("drift", "mean"), cr=("cr", "mean"))
        return pd.Series({"book": db.br.mean(), "drift": db.drift.mean(), "timing": db.br.mean() - db.drift.mean(), "hold": db.cr.mean(), "n": len(db)})
    safe("book daily mean decomposition", dec)
    T = []
    for c in trades:
        for w, t in trades[c].items():
            if len(t):
                t = t.copy(); t["coin"] = c; t["w"] = w; T.append(t)
    if T:
        T = pd.concat(T); T["days"] = T.duration_minutes / 1440
        safe("trades by coin", lambda: T.groupby("coin")["net_profit_loss_percent"].agg(["size", "sum", "mean"]))
        safe("trades by window", lambda: T.groupby("w")["net_profit_loss_percent"].agg(["size", "sum"]))
        def tsum():
            s = T["net_profit_loss_percent"].sort_values(ascending=False)
            return pd.Series({"n": len(s), "total": s.sum(), "top3": s.head(3).sum(), "top5": s.head(5).sum(), "pos_share": (s > 0).mean(), "med_days": T.days.median()})
        safe("trades summary", tsum)
    drift = {}
    for H in [5, 10, 20, 40]:
        for c in bars:
            allr = []
            for w, b in bars[c].items():
                cl = b["close"].values
                allr += [cl[i + H] / cl[i] - 1 for i in range(0, len(cl) - H, H)]
            drift[(c, H)] = np.mean(allr) if allr else np.nan
    cases = []
    for c in bars:
        for w, b in bars[c].items():
            cl = b["close"].reset_index(drop=True)
            prevmax = cl.shift(1).rolling(60).max()
            nh = (cl > prevmax).values
            rcal = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            lr = cl.pct_change()
            vol20 = lr.rolling(20).std()
            vol_rel = (vol20 / vol20.rolling(365, min_periods=91).mean()).values
            ret20 = (cl / cl.shift(20) - 1).values
            # days since the prior peak (the max of prior 60 closes) was set
            last = None
            for i in range(len(cl)):
                if not nh[i]:
                    continue
                gap = (i - last) if last is not None else np.nan
                last = i
                if not rcal[i]:
                    continue
                pk_age = np.nan
                if i >= 120:
                    win = cl.iloc[i - 120:i].values
                    pk_age = 120 - int(np.argmax(win))
                for H in [5, 10, 20, 40]:
                    if i + H < len(cl):
                        r = cl.iloc[i + H] / cl.iloc[i] - 1
                        cases.append({"coin": c, "w": w, "i": i, "cell": i // H, "H": H, "gap": gap, "pk_age": pk_age,
                                      "u": r - drift[(c, H)], "tot": r, "volrel": vol_rel[i], "ret20": ret20[i],
                                      "ts": pd.to_datetime(b["timestamp"].iloc[i]).floor("D")})
    C = pd.DataFrame(cases)
    C = C.sort_values("i").groupby(["coin", "w", "H", "cell"]).head(1)
    def tday(g):
        x = g.groupby("ts")["u"].sum(); n = len(x); m = g.u.mean()
        se = x.std(ddof=1) / np.sqrt(n) * n / len(g) if n > 1 else np.nan
        return pd.Series({"cases": len(g), "days": n, "mean_u": m, "t": m / se if se else np.nan, "tot": g.tot.mean()})
    def terc(s):
        return pd.qcut(s.rank(method="first"), 3, labels=["low", "mid", "high"])
    safe("new60h rc by H", lambda: C.groupby("H").apply(tday))
    for H in [10, 20]:
        CH = C[C.H == H].copy()
        CH["gapb"] = pd.cut(CH.gap, [0, 1, 5, 20, 10000], labels=["1", "2-5", "6-20", ">20"])
        safe(f"H{H} by gap since prior 60d high", lambda CH=CH: CH.groupby("gapb").apply(tday))
    C20 = C[C.H == 20].copy()
    safe("H20 by vol20 rel tercile", lambda: C20.dropna(subset=["volrel"]).assign(q=lambda d: terc(d.volrel)).groupby("q").apply(tday))
    safe("H20 by 20d run tercile", lambda: C20.dropna(subset=["ret20"]).assign(q=lambda d: terc(d.ret20)).groupby("q").apply(tday))
    safe("H20 by peak age (120d) tercile", lambda: C20.dropna(subset=["pk_age"]).assign(q=lambda d: terc(d.pk_age)).groupby("q").apply(tday))
    safe("H20 by coin", lambda: C20.groupby("coin").apply(tday))
    def basef():
        base = []
        for c in bars:
            for w, b in bars[c].items():
                cl = b["close"].values
                rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
                for i in range(0, len(cl) - 20, 20):
                    if rc[i]:
                        base.append({"u": cl[i + 20] / cl[i] - 1 - drift[(c, 20)], "tot": cl[i + 20] / cl[i] - 1, "ts": pd.to_datetime(b["timestamp"].iloc[i]).floor("D")})
        return tday(pd.DataFrame(base))
    safe("baseline rising calm grid H20", basef)
    return out
