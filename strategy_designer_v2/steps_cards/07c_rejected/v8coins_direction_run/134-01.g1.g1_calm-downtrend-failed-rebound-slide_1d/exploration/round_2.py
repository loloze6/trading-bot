def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []; drift = {}
    for coin, wins in bars.items():
        allr = {10: [], 20: []}
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].values; n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
            r = pd.Series(c).pct_change(); sd = r.rolling(20, min_periods=20).std()
            dbg = df["debug_info.components"] if "debug_info.components" in df else None
            for t in range(23, n):
                rec = dict(coin=coin, win=w, t=t, ts=df["timestamp"].iloc[t],
                           trend=df["regime_trend"].iloc[t], agit=df["regime_agitation"].iloc[t],
                           fz=r.iloc[t-2]/sd.iloc[t-3] if sd.iloc[t-3] > 0 else np.nan,
                           slide=(c[t]/c[t-2]-1)/(sd.iloc[t-3]*np.sqrt(2)),
                           r20=c[t]/c[t-20]-1, fc=df["forecast"].iloc[t])
                v = np.nan
                if dbg is not None:
                    x = dbg.iloc[t]
                    if isinstance(x, dict):
                        try: v = x.get("slide", {}).get("last_history_value", np.nan)
                        except Exception: v = np.nan
                rec["slide_rec"] = v
                for h in (10, 20):
                    rec[f"f{h}"] = c[t+h]/c[t]-1 if t+h < n else np.nan
                rows.append(rec)
        drift[coin] = {h: np.mean(v) if v else 0 for h, v in allr.items()}
    d = pd.DataFrame(rows)
    for h in (10, 20):
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(lambda k: drift[k][h])
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")

    def space(x, gap=10):
        keep = []
        for _, g in x.sort_values("t").groupby(["coin", "win"]):
            last = -999
            for idx, tt in zip(g.index, g["t"]):
                if tt - last >= gap: keep.append(idx); last = tt
        return x.loc[keep]

    def slope(x, y, days):
        dd = pd.DataFrame({"x": x.values, "y": y.values, "d": days.values}).dropna()
        if len(dd) < 5: return [np.nan]*4
        X = np.c_[np.ones(len(dd)), dd.x.values]
        b = np.linalg.lstsq(X, dd.y.values, rcond=None)[0]
        e = dd.y.values - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, g in dd.assign(e=e).groupby("d"):
            Xi = np.c_[np.ones(len(g)), g.x.values]; s = Xi.T @ g.e.values; meat += np.outer(s, s)
        G = dd.d.nunique(); V = XtXi @ meat @ XtXi * G/(G-1)
        return [round(b[1]*100, 3), round(b[1]/np.sqrt(V[1, 1]), 2), len(dd), G]

    def tst(s, days):
        g = pd.DataFrame({"v": s.values, "d": days.values}).dropna().groupby("d")["v"].sum()
        N = s.notna().sum(); nd = len(g)
        if nd < 3: return [np.nan, N, nd, np.nan]
        se = g.std(ddof=1)*np.sqrt(nd)/N
        return [round(s.mean()*100, 3), N, nd, round(s.mean()/se, 2)]

    out = {}
    fc = d[(d.trend == "falling") & (d.agit == "calm")]
    sf = space(fc[fc.fz <= -2])
    res = []
    for h in (10, 20):
        res.append(["raw slide", h] + slope(sf.slide, sf[f"x{h}"], sf.day))
        res.append(["recorded slide", h] + slope(sf.slide_rec, sf[f"x{h}"], sf.day))
        sw = sf.assign(sl=sf.slide.clip(-3, 3))
        res.append(["raw slide clipped +-3", h] + slope(sw.sl, sw[f"x{h}"], sw.day))
    out["sharp fall slope (slope pct per unit, t, N, days)"] = pd.DataFrame(res)
    out["corr raw vs recorded slide"] = float(sf[["slide", "slide_rec"]].corr().iloc[0, 1]) if sf.slide_rec.notna().sum() > 3 else "n/a"
    # every falling calm bar, graded by slide (no sharp fall needed)
    fa = space(fc)
    res = []
    for h in (10, 20):
        res.append(["all fc bars slide", h] + slope(fa.slide, fa[f"x{h}"], fa.day))
        res.append(["all fc bars 20d ret", h] + slope(fa.r20, fa[f"x{h}"], fa.day))
    out["falling calm all bars slopes"] = pd.DataFrame(res)
    res = []
    for lab, m in [("slide>1", fa.slide > 1), ("0..1", (fa.slide > 0) & (fa.slide <= 1)),
                   ("-1..0", (fa.slide > -1) & (fa.slide <= 0)), ("<-1", fa.slide <= -1)]:
        s = fa[m]
        for h in (10, 20): res.append([lab, h] + tst(s[f"x{h}"], s.day))
    out["falling calm all bars by slide"] = pd.DataFrame(res)
    # by coin falling calm all bars x20
    out["falling calm by coin x20"] = pd.DataFrame([[k] + tst(g.x20, g.day) for k, g in fa.groupby("coin")])
    out["falling calm by window x20"] = pd.DataFrame([[k] + tst(g.x20, g.day) for k, g in fa.groupby("win")])
    # book's bets: forecast<0 bars
    bets = space(d[d.fc < 0])
    out["book bets fc<0"] = pd.DataFrame([[h] + tst(bets[f"x{h}"], bets.day) for h in (10, 20)])
    return out
