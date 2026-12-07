def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; trades = data["trades"]; days = data["days"]
    # ---- book on regime days, per coin-day
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).shift(1).fillna(False)
            br = b["postRebalance_total_value"].pct_change()
            cr = b["close"].pct_change()
            pos = b["postRebalance_current_allocation"].shift(1)
            yr = pd.to_datetime(b["timestamp"]).dt.year
            d = pd.DataFrame({"coin": c, "w": w, "yr": yr, "rc": rc, "br": br, "cr": cr, "pos": pos,
                              "ts": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(d.iloc[1:])
    D = pd.concat(rows)
    R = D[D.rc]
    out["regime coin-days by coin, book sum, pos days"] = R.groupby("coin").agg(n=("br", "size"), book_sum=("br", "sum"), pos_days=("pos", lambda x: (x.abs() > 0).sum()))
    out["book sum by window"] = R.groupby("w")["br"].agg(["size", "sum"]).T
    out["book sum by year"] = R.groupby("yr")["br"].agg(["size", "sum"])
    # drift part: position x coin mean daily return over all windows
    md = D.groupby("coin")["cr"].mean()
    R2 = R.assign(drift=R.pos.fillna(0) * R.coin.map(md))
    daybook = R2.groupby("ts").agg(br=("br", "mean"), drift=("drift", "mean"), cr=("cr", "mean"))
    out["book daily mean, drift part, hold mean, n days"] = pd.Series({"book": daybook.br.mean(), "drift": daybook.drift.mean(), "hold": daybook.cr.mean(), "n": len(daybook)})
    # ---- trades
    T = []
    for c in trades:
        for w, t in trades[c].items():
            if len(t):
                t = t.copy(); t["coin"] = c; t["w"] = w; T.append(t)
    T = pd.concat(T)
    T["days"] = T.duration_minutes / 1440
    out["trades by coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["size", "sum", "mean"])
    s = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades: n, total, top3 sum, top5 sum, share positive, median days"] = pd.Series({"n": len(s), "total": s.sum(), "top3": s.head(3).sum(), "top5": s.head(5).sum(), "pos_share": (s > 0).mean(), "med_days": T.days.median()})
    # ---- broad signal: new 60-day closing high in rising calm, by gap since previous such high
    cases = []; drift = {}
    for H in [5, 10, 20, 40]:
        for c in bars:
            allr = []
            for w, b in bars[c].items():
                cl = b["close"].values
                allr += [cl[i + H] / cl[i] - 1 for i in range(0, len(cl) - H, H)]
            drift[(c, H)] = np.mean(allr) if allr else np.nan
    for c in bars:
        for w, b in bars[c].items():
            cl = b["close"].reset_index(drop=True)
            prevmax = cl.shift(1).rolling(60).max()
            nh = (cl > prevmax)
            rcal = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            idx = np.where(nh.values)[0]
            lr = cl.pct_change()
            vol20 = lr.rolling(20).std()
            vol_rel = vol20 / vol20.rolling(365, min_periods=91).mean()
            ret20 = cl / cl.shift(20) - 1
            last = None
            for i in range(len(cl)):
                if not nh.iloc[i]:
                    continue
                # gap: bars since previous new 60d high
                gap = (i - last) if last is not None else np.nan
                last = i
                if not rcal[i]:
                    continue
                for H in [5, 10, 20, 40]:
                    if i + H < len(cl):
                        r = cl.iloc[i + H] / cl.iloc[i] - 1
                        cases.append({"coin": c, "w": w, "i": i, "cell": i // H, "H": H, "gap": gap,
                                      "u": r - drift[(c, H)], "tot": r, "volrel": vol_rel.iloc[i],
                                      "ret20": ret20.iloc[i], "ts": pd.to_datetime(b["timestamp"].iloc[i]).floor("D")})
    C = pd.DataFrame(cases)
    C = C.sort_values("i").groupby(["coin", "w", "H", "cell"]).head(1)
    C["gapb"] = pd.cut(C.gap, [0, 1, 5, 20, 60, 10000], labels=["1", "2-5", "6-20", "21-60", ">60"])
    def tday(g):
        x = g.groupby("ts")["u"].sum()
        n = len(x); m = g.u.mean()
        se = x.std(ddof=1) / np.sqrt(n) * n / len(g) if n > 1 else np.nan
        return pd.Series({"cases": len(g), "days": n, "mean_u": m, "t": m / se if se else np.nan, "tot": g.tot.mean()})
    out["new60h rising calm by H"] = C.groupby("H").apply(tday)
    out["new60h rc H20 by gap"] = C[C.H == 20].groupby("gapb").apply(tday)
    out["new60h rc H10 by gap"] = C[C.H == 10].groupby("gapb").apply(tday)
    C20 = C[C.H == 20].dropna(subset=["volrel"])
    C20["vq"] = pd.qcut(C20.volrel, 3, labels=["calm", "mid", "wild"])
    out["H20 by vol tercile"] = C20.groupby("vq").apply(tday)
    C20b = C[C.H == 20].dropna(subset=["ret20"])
    C20b["rq"] = pd.qcut(C20b.ret20, 3, labels=["low", "mid", "high"])
    out["H20 by 20d run tercile"] = C20b.groupby("rq").apply(tday)
    out["H20 by coin"] = C[C.H == 20].groupby("coin").apply(tday)
    # baseline: all rising calm grid bars
    base = []
    for c in bars:
        for w, b in bars[c].items():
            cl = b["close"].values
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            for i in range(0, len(cl) - 20, 20):
                if rc[i]:
                    base.append({"u": cl[i + 20] / cl[i] - 1 - drift[(c, 20)], "tot": cl[i + 20] / cl[i] - 1, "ts": pd.to_datetime(b["timestamp"].iloc[i]).floor("D")})
    out["baseline rising calm grid H20"] = tday(pd.DataFrame(base))
    return out
