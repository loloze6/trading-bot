def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            oc = np.column_stack([b[f"other_close_{k}"].astype(float).values for k in range(1, 12)])
            n = len(c)
            for t in range(0, n, 3):
                if t < 3 or t + 3 >= n:
                    continue
                r_own = c[t] / c[t-3] - 1
                ro = oc[t] / oc[t-3] - 1
                ro = ro[np.isfinite(ro)]
                if len(ro) < 3 or not np.isfinite(r_own):
                    continue
                ts = pd.Timestamp(b["timestamp"].iloc[t])
                d = dict(coin=coin, w=w, day=ts.normalize(), year=ts.year,
                         r_own=r_own, mkt=np.median(ro), share_up=np.mean(ro > 0),
                         fwd=c[t+3]/c[t]-1, fwd1=c[t+1]/c[t]-1,
                         trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t])
                rows.append(d)
    df = pd.DataFrame(rows)
    df["fwd_x"] = df["fwd"] - df["coin"].map(df.groupby("coin")["fwd"].mean())
    df["fwd1_x"] = df["fwd1"] - df["coin"].map(df.groupby("coin")["fwd1"].mean())
    lo, hi = df["fwd_x"].quantile([0.01, 0.99])
    df["fwd_w"] = df["fwd_x"].clip(lo, hi)
    out = {}

    def dayreg(g, y="fwd_x", x="mkt"):
        dg = g.groupby("day").agg(y=(y, "mean"), x=(x, "mean"))
        if len(dg) < 10:
            return pd.Series({"days": len(dg), "slope": np.nan, "t": np.nan, "spear": np.nan, "sp_p": np.nan})
        r = stats.linregress(dg["x"], dg["y"])
        sp = stats.spearmanr(g[x], g[y])
        return pd.Series({"days": len(dg), "slope": r.slope, "t": r.slope / r.stderr,
                          "spear": sp.correlation, "sp_p": sp.pvalue})

    ch = df[df["trend"] == "choppy"]
    out["choppy_dayreg_variants"] = pd.DataFrame({
        "fwd_x~mkt": dayreg(ch), "fwd_w~mkt": dayreg(ch, "fwd_w"),
        "fwd1_x~mkt": dayreg(ch, "fwd1_x"), "fwd_x~share_up": dayreg(ch, x="share_up"),
        "fwd_x~r_own": dayreg(ch, x="r_own")}).T
    out["by_trend_dayreg"] = df.groupby("trend").apply(dayreg)
    out["choppy_by_agit"] = ch.groupby("agit").apply(dayreg)
    out["choppy_by_year"] = ch.groupby("year").apply(dayreg)
    out["choppy_by_coin"] = ch.groupby("coin").apply(dayreg)
    # leave one window out
    lo_rows = {}
    for w in ch["w"].unique():
        lo_rows[w] = dayreg(ch[ch["w"] != w])
    out["choppy_leave_window_out"] = pd.DataFrame(lo_rows).T.describe().loc[["min", "max", "mean"]]
    # signed: market down vs up halves, quintile of mkt with winsorized fwd and t
    ch = ch.copy()
    ch["q"] = pd.qcut(ch["mkt"], 5, labels=False)
    def summ(g):
        x = g["fwd_w"]
        return pd.Series({"n": len(x), "mkt": g["mkt"].mean(), "fwd_w": x.mean(),
                          "t": x.mean()/(x.std(ddof=1)/np.sqrt(len(x)))})
    out["choppy_mkt_quintile_w"] = ch.groupby("q").apply(summ)
    # own move vs market: does own share matter given market? regression on both, choppy
    X = np.column_stack([np.ones(len(ch)), ch["mkt"], ch["r_own"] - ch["mkt"]])
    beta, *_ = np.linalg.lstsq(X, ch["fwd_w"].values, rcond=None)
    out["choppy_two_var_w"] = pd.Series({"b_mkt": beta[1], "b_idio": beta[2]})
    # book: largest gains/losses days, market move before
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin
            bk.append(d[["day", "book_return", "coin_return", "coin"]])
    bk = pd.concat(bk).dropna()
    bk = bk[bk["book_return"] != 0]
    out["book_active_days"] = pd.Series({"n": len(bk), "mean": bk["book_return"].mean(),
                                         "share_pos": (bk["book_return"] > 0).mean(),
                                         "corr_coin": bk[["book_return", "coin_return"]].corr().iloc[0, 1]})
    return out
