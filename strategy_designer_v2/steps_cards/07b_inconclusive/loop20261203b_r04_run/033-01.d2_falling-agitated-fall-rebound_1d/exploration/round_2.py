def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:] / c[:-1] - 1)
        mu = np.nanmean(np.concatenate(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = r / sd.shift(1)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "z": z, "r": r,
                "tr": b["regime_trend"], "ag": b["regime_agitation"], "mu": mu})
            for h in [1, 2, 3, 5]:
                df[f"f{h}"] = c.shift(-h) / c - 1 - ((1 + mu) ** h - 1)
                df[f"tot{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    R = D[(D.tr == "falling") & (D.ag == "agitated")]
    F = R[R.r < 0].dropna(subset=["z"]).copy()
    F["x"] = -F.z
    out = {}

    def clu(s, ycol):
        s = s.dropna(subset=[ycol])
        if len(s) < 5:
            return (np.nan, np.nan, len(s))
        x = s.x.values; y = s[ycol].values
        xm = x - x.mean()
        b1 = (xm * (y - y.mean())).sum() / (xm ** 2).sum()
        e = y - y.mean() - b1 * xm
        cl = pd.Series(xm * e).groupby(s.day.values).sum()
        se = np.sqrt((cl ** 2).sum()) / (xm ** 2).sum()
        return (b1 * 1e4, b1 / se, len(s))

    def tmean(s, ycol):
        s = s.dropna(subset=[ycol])
        d = (s[ycol] - s[ycol].mean()).groupby(s.day.values).sum()
        se = np.sqrt((d ** 2).sum()) / len(s)
        return s[ycol].mean() * 100, s[ycol].mean() / se if se > 0 else np.nan, len(s), s.day.nunique()

    res = {}
    for h in [1, 2, 3, 5]:
        G = F[F.pos % h == 0]
        b, t, n = clu(G, f"f{h}")
        m, tm, n2, nd = tmean(G, f"f{h}")
        tot = G[f"tot{h}"].mean() * 100
        res[f"h{h}_grid"] = {"slope_bp": b, "slope_t": t, "unusual%": m, "t_unusual": tm,
                             "total%": tot, "n": n2, "days": nd}
    out["nonoverlap_grid"] = pd.DataFrame(res).T.round(3)

    res = {}
    for k, s in F.groupby("coin"):
        b, t, n = clu(s, "f3")
        res[k] = {"n": n, "slope3_t": t, "mean3%": s.f3.mean() * 100,
                  "slope1_t": clu(s, "f1")[1]}
    out["by_coin_h3"] = pd.DataFrame(res).T.round(3)
    res = {}
    for k, s in F.groupby("year"):
        b, t, n = clu(s, "f3")
        res[k] = {"n": n, "slope3_t": t, "mean3%": s.f3.mean() * 100, "slope1_t": clu(s, "f1")[1]}
    out["by_year_h3"] = pd.DataFrame(res).T.round(3)
    res = {}
    for k, s in F.groupby("win"):
        res[k] = {"n": len(s), "mean1%": s.f1.mean() * 100, "mean3%": s.f3.mean() * 100}
    out["by_window"] = pd.DataFrame(res).T.round(3)
    # top half vs bottom half of fall size, h3
    F["half"] = np.where(F.x > F.x.median(), "large", "small")
    g = F.groupby("half")
    out["halves"] = pd.DataFrame({"n": g.f3.count(), "f1%": g.f1.mean() * 100,
                                  "f3%": g.f3.mean() * 100, "f5%": g.f5.mean() * 100}).round(3)
    # whole sample regardless regime, h1 vs h3 slope
    Fa = D[D.r < 0].dropna(subset=["z"]).copy(); Fa["x"] = -Fa.z
    out["all_regimes_slope"] = pd.DataFrame({f"h{h}": dict(zip(["slope_bp", "t", "n"], clu(Fa, f"f{h}")))
                                             for h in [1, 3]}).T.round(3)
    return out
