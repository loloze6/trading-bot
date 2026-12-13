def explore(data):
    import numpy as np, pandas as pd
    out = {}
    bars = data["bars"]; days = data["days"]
    cases = []
    for c in bars:
        mus = {}
        for h in (5, 10):
            rr = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rr += list(cl[idx + h] / cl[idx] - 1)
            mus[h] = np.mean(rr) if rr else np.nan
        for w, b in bars[c].items():
            cl = b["close"].values; v = b["volume"].values; n = len(cl)
            ts = pd.to_datetime(b["timestamp"])
            lr = np.log(cl)
            for t in range(35, n, 5):
                r5 = cl[t] / cl[t - 5] - 1
                vr = np.log(v[t - 4:t + 1].mean() / max(v[t - 34:t - 4].mean(), 1e-12))
                sd = np.std(np.diff(lr[max(0, t - 30):t + 1]))
                rec = dict(coin=c, win=w, day=ts.iloc[t].floor("D"), year=ts.iloc[t].year,
                           trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                           r5=r5, vr=vr, r5s=r5 / (sd * np.sqrt(5)) if sd > 0 else np.nan,
                           r20=cl[t] / cl[t - 20] - 1, fc=b["forecast"].iloc[t])
                for h in (5, 10):
                    rec[f"x{h}"] = cl[t + h] / cl[t] - 1 - mus[h] if t + h < n else np.nan
                cases.append(rec)
    C = pd.DataFrame(cases)

    def ols(df, y, xs):
        d = df.dropna(subset=[y] + xs)
        if len(d) < 20:
            return pd.Series({"n": len(d)})
        X = np.column_stack([np.ones(len(d))] + [d[x].values for x in xs])
        Y = d[y].values
        beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
        res = Y - X @ beta
        s2 = res @ res / (len(d) - X.shape[1])
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        o = {"n": len(d)}
        for i, x in enumerate(xs):
            o[f"b_{x}"] = beta[i + 1]; o[f"t_{x}"] = beta[i + 1] / se[i + 1]
        return pd.Series(o)

    Cr = C[C.trend == "rising"]
    tbl = {}
    for y in ("x5", "x10"):
        tbl[f"{y}~r5"] = ols(Cr, y, ["r5"])
        tbl[f"{y}~r5s"] = ols(Cr, y, ["r5s"])
        tbl[f"{y}~vr"] = ols(Cr, y, ["vr"])
        tbl[f"{y}~r5+vr"] = ols(Cr, y, ["r5", "vr"])
        tbl[f"{y}~r20"] = ols(Cr, y, ["r20"])
        tbl[f"{y}~vr|up5"] = ols(Cr[Cr.r5 > 0], y, ["vr"])
    out["rising_regressions"] = pd.DataFrame(tbl).T.round(4)

    t2 = {}
    for a in ("agitated", "calm", "unknown"):
        s = Cr[Cr.agit == a]
        t2[a + "_x5~r5s"] = ols(s, "x5", ["r5s"])
        t2[a + "_x10~r5s"] = ols(s, "x10", ["r5s"])
        t2[a + "_x5~vr|up5"] = ols(s[s.r5 > 0], "x5", ["vr"])
    out["rising_by_agit_regr"] = pd.DataFrame(t2).T.round(4)

    # rising, r5s slope without w16, and by year
    t3 = {"no_w16": ols(Cr[Cr.win != "w16"], "x5", ["r5s"])}
    for yv, g in Cr.groupby("year"):
        t3[f"y{yv}"] = ols(g, "x5", ["r5s"])
    out["rising_r5s_robust"] = pd.DataFrame(t3).T.round(4)

    # day-clustered t for x5 ~ r5s in rising (sum deviations per day)
    d = Cr.dropna(subset=["x5", "r5s"]).copy()
    X = np.column_stack([np.ones(len(d)), d.r5s.values]); Y = d.x5.values
    b, *_ = np.linalg.lstsq(X, Y, rcond=None); e = Y - X @ b
    XtXi = np.linalg.inv(X.T @ X)
    S = pd.DataFrame(X * e[:, None]).groupby(d.day.values).sum().values
    V = XtXi @ (S.T @ S) @ XtXi
    out["rising_x5_r5s_daycluster_t"] = float(b[1] / np.sqrt(V[1, 1]))
    out["rising_n_days_cases"] = int(d.day.nunique())

    # other regimes: momentum and volume slopes (discovery scan)
    t4 = {}
    for (tr, ag), g in C.groupby(["trend", "agit"]):
        t4[f"{tr}_{ag}_x5~r5s"] = ols(g, "x5", ["r5s"])
        t4[f"{tr}_{ag}_x5~vr|dn5"] = ols(g[g.r5 <= 0], "x5", ["vr"])
        t4[f"{tr}_{ag}_x5~vr|up5"] = ols(g[g.r5 > 0], "x5", ["vr"])
    out["all_regimes_scan"] = pd.DataFrame(t4).T.round(4)

    # book: daily, rising days, w16 excluded, by year
    rows = []
    for c in days:
        for w, dd in days[c].items():
            bb = bars[c][w].copy(); bb["day"] = pd.to_datetime(bb["timestamp"]).dt.floor("D")
            last = bb.groupby("day").last()
            x = dd.copy(); x["day"] = pd.to_datetime(x["day"]); x = x.set_index("day")
            x["trend_prev"] = last["regime_trend"].reindex(x.index).shift(1)
            x["win"] = w; rows.append(x.reset_index())
    Dd = pd.concat(rows)
    R = Dd[Dd.trend_prev == "rising"].dropna(subset=["book_return"])
    dl = R.groupby(["win", "day"])[["book_return", "coin_return"]].mean().reset_index()
    def sh(s): return s.mean() / s.std() * np.sqrt(365)
    out["book_sharpe"] = pd.Series({"all": sh(dl.book_return), "no_w16": sh(dl[dl.win != "w16"].book_return),
                                    "hold_all": sh(dl.coin_return), "hold_no_w16": sh(dl[dl.win != "w16"].coin_return)}).round(3)
    dl["year"] = pd.to_datetime(dl.day).dt.year
    out["book_by_year_bps"] = (dl.groupby("year")[["book_return", "coin_return"]].mean() * 1e4).round(2)
    return out
