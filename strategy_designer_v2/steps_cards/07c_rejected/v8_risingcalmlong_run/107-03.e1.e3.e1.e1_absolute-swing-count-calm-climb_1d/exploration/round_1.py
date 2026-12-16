def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    comp = "debug_info.components.swings_spanned.last_history_value"
    rows = []
    allret = {h: [] for h in (1, 5, 10, 20)}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            r1 = pd.Series(c).pct_change()
            up = (r1 > 0).astype(float).where(r1.notna())
            upshare = up.rolling(20).mean().values
            ret20 = pd.Series(c).pct_change(20).values
            sd20 = r1.rolling(20).std().values
            meanpos = r1.rolling(20).apply(lambda x: x[x > 0].mean() if (x > 0).any() else np.nan, raw=True).values
            ret60 = pd.Series(c).pct_change(60).values
            for h in allret:
                for i in range(0, n - h, h):
                    allret[h].append((coin, c[i + h] / c[i] - 1))
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            cv = b[comp] if comp in b.columns else pd.Series(np.nan, index=b.index)
            for i in range(0, n, 5):
                if not rc.iloc[i] or i < 20:
                    continue
                d = dict(coin=coin, w=w, i=i, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                         comp=cv.iloc[i], upshare=upshare[i], ret20=ret20[i], sd20=sd20[i],
                         meanpos=meanpos[i], ret60=ret60[i])
                for h in (1, 5, 10, 20):
                    d[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    drift = {}
    for h, l in allret.items():
        s = pd.DataFrame(l, columns=["coin", "r"])
        drift[h] = s.groupby("coin")["r"].mean()
    for h in (1, 5, 10, 20):
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(drift[h])
    df["scaled"] = df["ret20"] / (df["sd20"] * np.sqrt(20))
    out["n_cases"] = len(df)
    # quintiles of scaled, upshare, ret20 vs excess at horizons
    for var in ("scaled", "upshare", "ret20", "sd20"):
        q = pd.qcut(df[var].rank(method="first"), 5, labels=False)
        g = df.groupby(q)[[f"x{h}" for h in (1, 5, 10, 20)]].mean() * 100
        g["n"] = df.groupby(q).size()
        g["var_mean"] = df.groupby(q)[var].mean()
        out[f"q_{var}"] = g.round(3)
    # regressions: x_h on each var controlling ret20
    res = []
    for h in (5, 10, 20):
        for var in ("scaled", "upshare", "sd20", "ret60"):
            s = df[[f"x{h}", var, "ret20"]].dropna()
            X = np.column_stack([np.ones(len(s)), s[var], s["ret20"]]) if var != "ret20" else None
            beta, *_ = np.linalg.lstsq(X, s[f"x{h}"].values, rcond=None)
            e = s[f"x{h}"].values - X @ beta
            XtX = np.linalg.inv(X.T @ X)
            V = XtX @ (X.T * e**2) @ X @ XtX
            res.append(dict(h=h, var=var, slope=beta[1], t=beta[1] / np.sqrt(V[1, 1]), n=len(s)))
    out["reg_ctrl_ret20_HC0"] = pd.DataFrame(res).round(4)
    # by coin and year, mean excess 5 and corr of upshare
    out["by_coin"] = df.groupby("coin").agg(n=("x5", "size"), x5=("x5", "mean"), x20=("x20", "mean"),
                                            corr_up_x5=("x5", lambda s: s.corr(df.loc[s.index, "upshare"])),
                                            corr_sc_x5=("x5", lambda s: s.corr(df.loc[s.index, "scaled"]))).round(4)
    out["by_year"] = df.groupby("year").agg(n=("x5", "size"), x5=("x5", "mean"), x20=("x20", "mean"),
                                            corr_up_x5=("x5", lambda s: s.corr(df.loc[s.index, "upshare"])),
                                            corr_sc_x5=("x5", lambda s: s.corr(df.loc[s.index, "scaled"]))).round(4)
    # upshare tercile x ret20 tercile, x10
    df["ut"] = pd.qcut(df["upshare"].rank(method="first"), 3, labels=False)
    df["rt"] = pd.qcut(df["ret20"].rank(method="first"), 3, labels=False)
    out["up_by_ret20_x10"] = (df.pivot_table(index="ut", columns="rt", values="x10", aggfunc="mean") * 100).round(3)
    out["up_by_ret20_x5"] = (df.pivot_table(index="ut", columns="rt", values="x5", aggfunc="mean") * 100).round(3)
    return out
