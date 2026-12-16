def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 2, 3, 5]
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs += list(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            o, hi, lo, cl = b["open"], b["high"], b["low"], b["close"]
            r = cl.pct_change()
            sd = r.rolling(20, min_periods=15).std()
            rng = (hi - lo).replace(0, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            f = pd.DataFrame({
                "pos": np.arange(len(b)),
                "r1s": r / sd,
                "cloc": (cl - lo) / rng,
                "r20s": (cl / cl.shift(20) - 1) / (sd * np.sqrt(20)),
                "wd": ts.dt.weekday,
                "year": ts.dt.year,
                "day": ts.dt.floor("D"),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
            })
            for h in H:
                fr = cl.shift(-h) / cl - 1
                f[f"u{h}"] = fr - drift[(c, h)]
                f[f"g{h}"] = (f["pos"] % h == 0) & fr.notna()
            f["coin"] = c; f["win"] = w
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    R = A[A.rc]
    wnum = R["win"].str[1:].astype(int)
    R = R.assign(half=np.where(wnum <= 12, "w1-12", "w13-18"))

    def dt(x, dcol):
        # day-clustered t of the mean
        d = pd.DataFrame({"v": x.values, "d": dcol.values})
        s = d.groupby("d")["v"].sum()
        n = len(x); D = len(s)
        m = x.mean()
        dev = (d["v"] - m).groupby(d["d"]).sum()
        se = np.sqrt((dev**2).sum() * D / (D - 1)) / n
        return m, m / se, n, D

    out = {}
    # r1s graded, positive side only, each horizon
    res = []
    for h in H:
        G = R[R[f"g{h}"]].dropna(subset=["r1s", f"u{h}"])
        P = G[G.r1s > 0]
        rho, p = stats.spearmanr(P.r1s, -P[f"u{h}"])
        top = G[G.r1s >= G.r1s.quantile(0.8)]
        m, t, n, D = dt(-top[f"u{h}"], top["day"])
        res.append({"h": h, "n_pos": len(P), "rho_pos_fall": round(rho, 3), "p": round(p, 3),
                    "top20_fall_pct": round(m*100, 2), "top20_t": round(t, 2), "n": n, "days": D})
    out["r1s_rise_fall"] = pd.DataFrame(res)
    # top quintile r1s at h=3 by half, coin, year
    G = R[R["g3"]].dropna(subset=["r1s", "u3"])
    q = G.r1s.quantile(0.8)
    top = G[G.r1s >= q]
    out["top_r1s_h3_by_half"] = top.groupby("half")["u3"].agg(lambda x: -x.mean()*100).to_frame("fall_pct").join(top.groupby("half").size().to_frame("n"))
    out["top_r1s_h3_by_coin"] = top.groupby("coin")["u3"].agg(lambda x: -x.mean()*100).to_frame("fall_pct").join(top.groupby("coin").size().to_frame("n"))
    out["top_r1s_h3_by_year"] = top.groupby("year")["u3"].agg(lambda x: -x.mean()*100).to_frame("fall_pct").join(top.groupby("year").size().to_frame("n"))
    # combined with close location
    top2 = top.assign(hc=top.cloc >= 0.8)
    out["top_r1s_h3_by_highclose"] = top2.groupby("hc")["u3"].agg(["count", lambda x: -x.mean()*100])
    # weekday stability
    G1 = R[R["g1"]].dropna(subset=["u1"])
    wk = []
    for hf in ["w1-12", "w13-18"]:
        for d_ in [0, 4]:
            x = G1[(G1.half == hf) & (G1.wd == d_)]["u1"]
            wk.append({"half": hf, "wd": d_, "n": len(x), "mean_pct": round(x.mean()*100, 3),
                       "t": round(x.mean()/x.std()*np.sqrt(len(x)), 2)})
    out["weekday_by_half"] = pd.DataFrame(wk)
    mon = G1[G1.wd == 0]
    out["monday_by_coin"] = mon.groupby("coin")["u1"].agg(["count", lambda x: x.mean()*100])
    return out
