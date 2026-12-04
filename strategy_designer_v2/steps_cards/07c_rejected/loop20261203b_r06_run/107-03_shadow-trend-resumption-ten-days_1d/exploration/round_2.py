def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [2, 3, 4, 5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"])
            mr = rng.rolling(20, min_periods=20).mean()
            lo_body = np.minimum(b["open"], b["close"])
            b["ls"] = (lo_body - b["low"]) / mr
            b["r5back"] = b["close"] / b["close"].shift(5) - 1
            b["r10back"] = b["close"] / b["close"].shift(10) - 1
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            ts = pd.to_datetime(b["timestamp"])
            b["year"] = ts.dt.year
            b["dayk"] = ts.dt.floor("D").astype("int64")
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            for h in H:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(b[["coin","win","pos","year","dayk","inreg","ls","clv","r5back","r10back"] + [f"f{h}" for h in H]])
    d = pd.concat(rows, ignore_index=True)
    out = {}
    def prep(h):
        g = d[(d["pos"] % h == 0)].dropna(subset=[f"f{h}"])
        drift = g.groupby("coin")[f"f{h}"].mean()
        usual = g.groupby("coin")[f"f{h}"].std()
        gi = g[g["inreg"]].dropna(subset=["ls"]).copy()
        gi["ex"] = gi[f"f{h}"] - gi["coin"].map(drift)
        gi["str"] = gi["ex"] / gi["coin"].map(usual)
        return gi
    def tsl(x, col="ls"):
        x = x.dropna(subset=[col, "ex"])
        if len(x) < 8: return np.nan
        s = stats.linregress(x[col], x["ex"]); return s.slope / s.stderr
    res = []
    for h in [2, 3, 4, 5]:
        gi = prep(h)
        r = dict(h=h, n=len(gi), t_ls=tsl(gi))
        # day-clustered: weighted by ls demeaned
        z = gi["ls"] - gi["ls"].mean()
        prod = (z * gi["ex"]).groupby(gi["dayk"]).sum()
        r["t_cov_dayclust"] = prod.sum() / (prod.std() * np.sqrt(len(prod)))
        q = pd.qcut(gi["ls"].rank(method="first"), 3, labels=False)
        mm = gi.groupby(q)["ex"].mean()
        r.update(ex_lo=mm[0], ex_mid=mm[1], ex_hi=mm[2])
        up = gi[gi["r5back"] > 0]; dn = gi[gi["r5back"] <= 0]
        r.update(n_up=len(up), t_ls_up=tsl(up), n_dn=len(dn), t_ls_dn=tsl(dn))
        r["t_clv"] = tsl(gi, "clv")
        res.append(r)
    out["short_h"] = pd.DataFrame(res).round(4)
    gi = prep(3)
    out["h3_coin"] = gi.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x["ex"].mean(), t_ls=tsl(x)))).round(4)
    out["h3_year"] = gi.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x["ex"].mean(), t_ls=tsl(x)))).round(4)
    out["h3_win_parity"] = gi.groupby(gi["win"].str[1:].astype(int) % 2).apply(lambda x: pd.Series(dict(n=len(x), t_ls=tsl(x)))).round(4)
    gi["q5"] = pd.qcut(gi["ls"].rank(method="first"), 5, labels=False)
    out["h3_quint"] = gi.groupby("q5").agg(n=("ex","size"), ls=("ls","mean"), ex=("ex","mean"), strength=("str","mean")).round(4)
    up = gi[gi["r5back"] > 0].copy()
    up["q3"] = pd.qcut(up["ls"].rank(method="first"), 3, labels=False)
    out["h3_afterrise_terc"] = up.groupby("q3").agg(n=("ex","size"), ls=("ls","mean"), ex=("ex","mean"), strength=("str","mean")).round(4)
    out["h3_afterrise_coin"] = up.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), t_ls=tsl(x)))).round(4)
    g10 = prep(10)
    g10["q5"] = pd.qcut(g10["ls"].rank(method="first"), 5, labels=False)
    out["h10_top_quint_by_coin"] = g10[g10["q5"] == 4].groupby("coin")["ex"].agg(["size","mean"]).round(4)
    out["h10_top_vs_rest_welch_t"] = float(stats.ttest_ind(g10.loc[g10.q5==4,"ex"], g10.loc[g10.q5<4,"ex"], equal_var=False).statistic)
    out["usual_move_h3_mean"] = float(d[(d.pos%3==0)].dropna(subset=["f3"]).groupby("coin")["f3"].std().mean())
    return out
