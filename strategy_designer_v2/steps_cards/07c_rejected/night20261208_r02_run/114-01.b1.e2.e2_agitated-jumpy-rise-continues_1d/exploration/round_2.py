def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, df in wins.items():
            d = df[["timestamp", "close", "regime_trend", "regime_agitation"]].copy().reset_index(drop=True)
            c = d["close"].astype(float)
            r = c.pct_change()
            lr = np.log(c).diff()
            d["lr28"] = lr.rolling(28).sum()
            d["ret28"] = c / c.shift(28) - 1
            top3 = lr.rolling(28).apply(lambda x: np.sort(x)[-3:].sum(), raw=True)
            pos = lr.clip(lower=0).rolling(28).sum()
            d["jshare"] = np.where(d["lr28"] > 0, top3 / d["lr28"], np.nan)
            d["jb"] = np.where(d["lr28"] > 0, top3 / pos, np.nan)  # bounded 0..1: top3 share of all up-moves
            d["nup"] = (lr > 0).astype(float).rolling(28).sum()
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
        if len(df) < 15:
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
        g = A[A[f"g{h}"] & (A.lr28 > 0)]
        for reg in ["agitated", "calm"]:
            sub = g[g.regime_agitation == reg]
            for x in ["jb", "nup"]:
                rr = ols(sub, f"x{h}", [x]); res.append((h, reg, x, rr[0], rr[1], rr[2]))
            rr = ols(sub, f"x{h}", ["jb", "lr28"]); res.append((h, reg, "jb|size", rr[0], rr[2], rr[3]))
            sub2 = sub.copy(); sub2["jbxlr"] = sub2["jb"] * sub2["lr28"]
            rr = ols(sub2, f"x{h}", ["jbxlr"]); res.append((h, reg, "jb*rise", rr[0], rr[1], rr[2]))
    out["up_regressions"] = pd.DataFrame(res, columns=["h", "regime", "x", "t", "n", "days"]).round(2)

    # every-bar (overlapping) excess check on grid offsets, calm up, 14d: robustness over grid offsets
    off = []
    for o in range(0, 14, 2):
        rows2 = []
        B = A.copy()
        B["pos"] = B.groupby(["coin", "win"]).cumcount()
        gg = B[((B.pos - o) % 14 == 0) & (B.lr28 > 0) & (B.regime_agitation == "calm")]
        rr = ols(gg, "x14", ["jb"]); off.append((o, rr[0], rr[1], rr[2]))
    out["calm_up_14d_jb_by_grid_offset"] = pd.DataFrame(off, columns=["offset", "t", "n", "days"]).round(2)

    for reg in ["calm", "agitated"]:
        g = A[A.g14 & (A.lr28 > 0) & (A.regime_agitation == reg)].dropna(subset=["jb", "x14"]).copy()
        g["jb_t"] = pd.qcut(g["jb"], 3, labels=["smooth", "mid", "jumpy"])
        out[f"{reg}_up_14d_by_jb_tercile"] = g.groupby("jb_t")["x14"].agg(["mean", "median", "count"]).round(4)
        g["half"] = np.where(g["jb"] > g["jb"].median(), "jumpy", "smooth")
        out[f"{reg}_up_14d_by_coin_jumpy_minus_smooth"] = (g.groupby(["coin", "half"])["x14"].mean().unstack().assign(diff=lambda t: t["jumpy"] - t["smooth"])).round(4)
        out[f"{reg}_up_14d_by_year_jumpy_minus_smooth"] = (g.groupby(["year", "half"])["x14"].mean().unstack().assign(diff=lambda t: t["jumpy"] - t["smooth"])).round(4)
        out[f"{reg}_up_14d_by_trend"] = g.groupby(["regime_trend", "half"])["x14"].agg(["mean", "count"]).round(4)
    g = A[A.g28 & (A.lr28 > 0) & (A.regime_agitation == "agitated")].dropna(subset=["jb", "x28"]).copy()
    g["jb_t"] = pd.qcut(g["jb"], 3, labels=["smooth", "mid", "jumpy"])
    out["agit_up_28d_by_jb_tercile"] = g.groupby("jb_t")["x28"].agg(["mean", "count"]).round(4)
    return out
