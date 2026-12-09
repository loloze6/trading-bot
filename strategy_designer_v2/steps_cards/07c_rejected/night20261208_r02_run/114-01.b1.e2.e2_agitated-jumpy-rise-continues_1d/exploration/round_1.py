def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, df in wins.items():
            d = df[["timestamp", "close", "regime_trend", "regime_agitation"]].copy().reset_index(drop=True)
            c = d["close"].astype(float)
            lr = np.log(c).diff()
            d["ret28"] = c / c.shift(28) - 1
            d["lr28"] = lr.rolling(28).sum()
            d["abs28"] = lr.abs().rolling(28).sum()
            d["er"] = d["lr28"].abs() / d["abs28"]  # efficiency ratio: 1 = smooth
            top3 = lr.rolling(28).apply(lambda x: np.sort(x)[-3:].sum(), raw=True)
            bot3 = lr.rolling(28).apply(lambda x: np.sort(x)[:3].sum(), raw=True)
            d["jshare"] = np.where(d["lr28"] > 0, top3 / d["lr28"], np.where(d["lr28"] < 0, bot3 / d["lr28"], np.nan))
            d["dayn"] = pd.to_datetime(d["timestamp"]).dt.floor("D").astype("int64")
            d["year"] = pd.to_datetime(d["timestamp"]).dt.year
            for h in (7, 14, 28):
                d[f"f{h}"] = c.shift(-h) / c - 1
                d[f"g{h}"] = (np.arange(len(d)) % h) == 0
            d["coin"] = coin; d["win"] = w
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    for h in (7, 14, 28):
        m = A[A[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        A[f"x{h}"] = A[f"f{h}"] - A["coin"].map(m)

    def ols(df, y, xs):
        df = df.dropna(subset=[y] + xs)
        if len(df) < 20:
            return [np.nan] * len(xs) + [len(df), df["dayn"].nunique()]
        X = np.column_stack([np.ones(len(df))] + [df[x].values for x in xs]); Y = df[y].values
        b = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y - X @ b
        XtXi = np.linalg.pinv(X.T @ X)
        S = np.zeros((X.shape[1], X.shape[1]))
        for _, idx in df.groupby("dayn").indices.items():
            s = X[idx].T @ e[idx]; S += np.outer(s, s)
        V = XtXi @ S @ XtXi
        t = b / np.sqrt(np.diag(V))
        return list(t[1:]) + [len(df), df["dayn"].nunique()]

    out = {}
    res = []
    for h in (7, 14, 28):
        g = A[A[f"g{h}"]]
        for reg, sub in [("agitated", g[g.regime_agitation == "agitated"]), ("calm", g[g.regime_agitation == "calm"]), ("all", g)]:
            r = ols(sub, f"x{h}", ["lr28"]); res.append((h, reg, "t_mom_signed", r[0], r[1], r[2]))
            up = sub[sub.lr28 > 0]
            r = ols(up, f"x{h}", ["lr28"]); res.append((h, reg, "t_rise_size(up only)", r[0], r[1], r[2]))
            r = ols(up, f"x{h}", ["er"]); res.append((h, reg, "t_smooth_er(up only)", r[0], r[1], r[2]))
            r = ols(up, f"x{h}", ["jshare"]); res.append((h, reg, "t_jshare(up only)", r[0], r[1], r[2]))
            dn = sub[sub.lr28 < 0].copy(); dn["neg"] = -dn[f"x{h}"]
            r = ols(dn, "neg", ["er"]); res.append((h, reg, "t_smooth_er(down, fall-cont)", r[0], r[1], r[2]))
            r = ols(dn, "neg", ["jshare"]); res.append((h, reg, "t_jshare(down, fall-cont)", r[0], r[1], r[2]))
    out["regressions"] = pd.DataFrame(res, columns=["h", "regime", "test", "t", "n", "days"]).round(2)

    g = A[A["g14"] & (A.regime_agitation == "agitated")].dropna(subset=["lr28", "x14", "er"]).copy()
    g["side"] = np.where(g.lr28 > 0, "up", "down")
    g["er_t"] = g.groupby("side")["er"].transform(lambda s: pd.qcut(s, 3, labels=["jumpy", "mid", "smooth"]))
    g["sz_t"] = g.groupby("side")["lr28"].transform(lambda s: pd.qcut(s.abs(), 3, labels=["small", "mid", "large"]))
    out["agit_14d_excess_by_side_smooth"] = g.groupby(["side", "er_t"])["x14"].agg(["mean", "count"]).round(4)
    out["agit_14d_excess_by_side_size"] = g.groupby(["side", "sz_t"])["x14"].agg(["mean", "count"]).round(4)
    out["agit_14d_by_trend_side"] = g.groupby(["regime_trend", "side"])["x14"].agg(["mean", "count"]).round(4)
    out["agit_14d_by_coin_side"] = g.groupby(["coin", "side"])["x14"].agg(["mean", "count"]).round(4)
    out["agit_14d_by_year_side"] = g.groupby(["year", "side"])["x14"].agg(["mean", "count"]).round(4)
    return out
