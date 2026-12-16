def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["inrc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            age = np.zeros(len(b)); a = 0
            for i, f in enumerate(b["inrc"].values):
                a = a + 1 if f else 0
                age[i] = a
            b["age"] = age
            up = (b["close"] > b["close"].shift(1)).astype(float)
            for n in (5, 10, 20):
                b[f"upvs{n}"] = (b["volume"] * up).rolling(n).sum() / b["volume"].rolling(n).sum()
                b[f"upd{n}"] = up.rolling(n).mean()
                b[f"pr{n}"] = b["close"] / b["close"].shift(n) - 1
            b["sd20"] = b["close"].pct_change().rolling(20).std()
            for h in (5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    mu = B.groupby("coin")["ret1"].mean()
    B["mu"] = B["coin"].map(mu)
    R = B[B["inrc"] & B["ret1"].notna()].copy()
    R["gain"] = R["pos"] * R["ret1"]
    R["drift"] = R["pos"] * R["mu"]
    s = R.sort_values("gain", ascending=False).head(20)
    out["top20 gain days by coin/win"] = s.groupby(["coin", "win"]).agg(n=("gain", "size"), gain=("gain", "sum"),
                                                                      age_mean=("age", "mean"))
    R["ageb"] = pd.cut(R["age"], [0, 14, 34, 60, 100, 400])
    out["gain by window x agebucket"] = R.pivot_table(index="win", columns="ageb", values="gain", aggfunc="sum", observed=False).fillna(0)
    out["gain excl top20"] = pd.Series({"rest_gain": R["gain"].sum() - s["gain"].sum(),
                                        "rest_drift": R["drift"].sum() - s["drift"].sum()})
    # Book daily returns on regime days
    drows = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w].copy()
            bb["day"] = pd.to_datetime(bb["timestamp"]).dt.floor("D")
            last = bb.groupby("day")[["regime_trend", "regime_agitation"]].last()
            d = d.copy(); d["day"] = pd.to_datetime(d["day"])
            d = d.merge(last, left_on="day", right_index=True, how="left")
            d["inrc_prev"] = ((d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")).shift(1)
            d["coin"] = coin; d["win"] = w
            drows.append(d)
    D = pd.concat(drows, ignore_index=True)
    D = D[D["inrc_prev"] == True].dropna(subset=["book_return"])
    bk = D.groupby(["win", "day"])[["book_return", "coin_return"]].mean().reset_index()
    out["book daily by window"] = bk.groupby("win").agg(days=("book_return", "size"),
                                                        book_bps=("book_return", lambda x: x.mean() * 1e4),
                                                        hold_bps=("coin_return", lambda x: x.mean() * 1e4))
    sh = lambda x: x.mean() / x.std() * np.sqrt(365)
    srt = bk["book_return"].sort_values(ascending=False)
    out["book daily summary"] = pd.Series({"days": len(bk), "book_sharpe": sh(bk["book_return"]),
                                           "hold_sharpe": sh(bk["coin_return"]),
                                           "book_sharpe_drop_top10days": sh(srt.iloc[10:]),
                                           "hold_sharpe_drop_same": sh(bk.loc[srt.index[10:], "coin_return"])})
    # Grid regressions with control for price path
    G = R[(R["i"] % 10 == 0)].dropna(subset=["upvs10", "upvs20", "pr10", "pr20", "f10", "sd20", "upd10"]).copy()
    G["ex10"] = G["f10"] - G["coin"].map(B.groupby("coin")["f10"].mean())
    G["z10"] = G["pr10"] / (G["sd20"] * np.sqrt(10))
    G["z20"] = G["pr20"] / (G["sd20"] * np.sqrt(20))
    import numpy.linalg as la
    def ols(ycol, xcols, df):
        X = np.column_stack([np.ones(len(df))] + [df[c].values for c in xcols]); y = df[ycol].values
        b_, *_ = la.lstsq(X, y, rcond=None); e = y - X @ b_
        s2 = e @ e / (len(y) - X.shape[1]); se = np.sqrt(np.diag(s2 * la.inv(X.T @ X)))
        return " ".join(f"{c}:{bb:.3f}(t{bb/ss:.2f})" for c, bb, ss in zip(["c"] + xcols, b_, se)) + f" n{len(y)}"
    out["ex10 ~ upvs10"] = ols("ex10", ["upvs10"], G)
    out["ex10 ~ upvs10 + pr10"] = ols("ex10", ["upvs10", "pr10"], G)
    out["ex10 ~ upvs10 + upd10"] = ols("ex10", ["upvs10", "upd10"], G)
    out["ex10 ~ z10"] = ols("ex10", ["z10"], G)
    out["ex10 ~ z20"] = ols("ex10", ["z20"], G)
    out["ex10 ~ age"] = ols("ex10", ["age"], G)
    G["upvx"] = G["upvs10"] - G["upd10"]
    out["ex10 ~ upvx (vol lean beyond day count)"] = ols("ex10", ["upvx"], G)
    out["upvs10 slope by window"] = G.groupby("win").apply(
        lambda x: pd.Series({"n": len(x), "corr": x["upvs10"].corr(x["ex10"]) if len(x) > 3 else np.nan,
                             "ex10_mean": x["ex10"].mean()}))
    return out
