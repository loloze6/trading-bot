def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = np.log(b["close"].astype(float))
            O = pd.concat([np.log(b[f"other_close_{k}"].astype(float)) for k in range(1, 12) if f"other_close_{k}" in b], axis=1)
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            vol = c.diff().rolling(60, min_periods=20).std()
            for L in (5, 7, 10, 14):
                own = c - c.shift(L)
                oth = (O - O.shift(L)).mean(axis=1)
                gap = own - oth
                z = (gap - gap.rolling(60, min_periods=20).mean()) / gap.rolling(60, min_periods=20).std()
                for H in (3, 7, 14):
                    fo = c.shift(-H) - c
                    rel = fo - (O.shift(-H) - O).mean(axis=1)
                    for off in range(0, H if H <= 7 else 1):
                        idx = np.arange(off, n, H)
                        rows.append(pd.DataFrame({"coin": coin, "w": w, "L": L, "H": H, "off": off,
                            "gap": gap.values[idx], "z": z.values[idx], "gv": (gap / (vol * np.sqrt(L))).values[idx],
                            "rel": rel.values[idx], "own": fo.values[idx],
                            "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx],
                            "day": ts.dt.floor("D").values[idx], "wd": ts.dt.dayofweek.values[idx],
                            "win": int(w[1:])}))
    D = pd.concat(rows).dropna(subset=["gap", "rel", "z"])
    D["fade"] = -np.sign(D["gap"]) * D["rel"]
    D["zfade"] = -(D["z"].clip(-2, 2)) * D["rel"]

    def cl_t(df, col):
        m = df[col].mean(); n = len(df)
        dev = df.groupby("day")[col].apply(lambda s: (s - m).sum())
        G = len(dev)
        if G < 3: return np.nan
        return m / (np.sqrt((dev**2).sum() * G / (G - 1)) / n)

    out = {}
    r = []
    for (L, H, tr), g in D[D.off == 0].groupby(["L", "H", "trend"]):
        r.append({"L": L, "H": H, "trend": tr, "n": len(g), "fade_%": 100*g.fade.mean(), "t": cl_t(g, "fade"),
                  "zfade_%": 100*g.zfade.mean(), "tz": cl_t(g, "zfade")})
    out["fade L/H/trend grid0"] = pd.DataFrame(r).round(3)
    # all regimes together, offsets as robustness for L7H7
    r = []
    for (off, tr), g in D[(D.L == 7) & (D.H == 7)].groupby(["off", "trend"]):
        r.append({"off": off, "trend": tr, "n": len(g), "fade_%": 100*g.fade.mean(), "t": cl_t(g, "fade")})
    out["L7H7 by grid offset"] = pd.DataFrame(r).round(3)
    g = D[(D.L == 7) & (D.H == 7) & (D.off == 0)]
    out["L7H7 all regimes"] = pd.DataFrame([{"n": len(g), "fade_%": 100*g.fade.mean(), "t": cl_t(g, "fade"),
                                             "zfade_%": 100*g.zfade.mean(), "tz": cl_t(g, "zfade")}]).round(3)
    gg = g.copy(); gg["q"] = pd.qcut(gg["gv"], 6, labels=False)
    out["L7H7 all: vol-scaled gap sextile"] = gg.groupby("q").agg(n=("rel", "size"), gv=("gv", "mean"), rel_pct=("rel", lambda s: 100*s.mean()),
                                                                 t=("rel", lambda s: s.mean()/s.std()*np.sqrt(len(s)))).round(3)
    out["L7H7 all by window half"] = g.assign(h=np.where(g.win <= 12, "w1-12", "w13-18")).groupby(["h", "trend"]).agg(
        n=("fade", "size"), fade_pct=("fade", lambda s: 100*s.mean())).round(3)
    out["L7H7 all by coin"] = g.groupby("coin").agg(n=("fade", "size"), fade_pct=("fade", lambda s: 100*s.mean())).round(3)
    # weekday by trend, own H1-like: use H3 off all? do daily directly
    rr = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            ts = pd.to_datetime(b["timestamp"]).reset_index(drop=True)
            cl = b["close"].astype(float).reset_index(drop=True)
            f = cl.shift(-1) / cl - 1
            rr.append(pd.DataFrame({"wd": ts.dt.dayofweek.shift(-1), "r": f, "trend": b["regime_trend"].values, "win": int(w[1:]), "day": ts.dt.floor("D")}))
    R = pd.concat(rr).dropna()
    R["thfr"] = R.wd.isin([3, 4])
    out["Thu-Fri next-day vs others by trend"] = R.groupby(["trend", "thfr"]).agg(n=("r", "size"), bps=("r", lambda s: 1e4*s.mean()),
                                                                               t=("r", lambda s: s.mean()/s.std()*np.sqrt(len(s)))).round(2)
    out["Thu-Fri by window half"] = R.assign(h=np.where(R.win <= 12, "w1-12", "w13-18")).groupby(["h", "thfr"]).agg(
        n=("r", "size"), bps=("r", lambda s: 1e4*s.mean())).round(2)
    return out
