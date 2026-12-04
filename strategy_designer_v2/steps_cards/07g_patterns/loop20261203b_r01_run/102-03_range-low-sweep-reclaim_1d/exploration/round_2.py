def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            idx = np.arange(0, len(b) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr) if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c = b["open"], b["high"], b["low"], b["close"]
            rng = (h - l)
            avgr = rng.shift(1).rolling(20).mean()
            lr = np.log(c).diff()
            vol20 = lr.rolling(20).std()
            f = pd.DataFrame({
                "lshadow": (np.minimum(o, c) - l) / avgr,
                "body": (c - o) / avgr,
                "cloc": (c - l) / rng.replace(0, np.nan),
                "oloc": (o - l) / rng.replace(0, np.nan),
                "r1": lr / vol20,
                "r3": np.log(c / c.shift(3)) / (vol20 * np.sqrt(3)),
                "range_rel": rng / avgr,
            })
            f["up"] = c > o
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            f["fwd"] = c.shift(-H) / c - 1 - drift[coin]
            f["fwd1"] = c.shift(-1) / c - 1
            f["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            f["grid"] = (np.arange(len(b)) % H == 0)
            f["coin"] = coin; f["win"] = w
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").astype(str)
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    g = d[d["ca"] & d["grid"]].dropna(subset=["fwd", "lshadow"]).copy()
    out = {}
    def dayt(s, days):
        x = pd.DataFrame({"v": s, "d": days}).groupby("d")["v"].sum()
        return x.mean() / x.std() * np.sqrt(len(x)), len(x)
    g["lq"] = pd.qcut(g["lshadow"], 5, labels=False)
    tab = []
    for q, s in g.groupby("lq"):
        t, nd = dayt(s["fwd"], s["day"])
        tab.append({"lq": q, "n": len(s), "days": nd, "mean": s["fwd"].mean(), "t_day": t,
                    "lsh_mean": s["lshadow"].mean(), "share_up": s["up"].mean(),
                    "cloc": s["cloc"].mean(), "oloc": s["oloc"].mean(), "r1": s["r1"].mean()})
    out["lshadow_quint"] = pd.DataFrame(tab).set_index("lq").round(4)
    # split by up/down day
    t2 = []
    for up, s in g.groupby("up"):
        rho, p = stats.spearmanr(s["lshadow"], s["fwd"])
        lo = s[s["lshadow"] <= s["lshadow"].median()]
        hi = s[s["lshadow"] > s["lshadow"].median()]
        t2.append({"up": up, "n": len(s), "rho": rho, "p": p, "mean_lo_half": lo["fwd"].mean(),
                   "mean_hi_half": hi["fwd"].mean(),
                   "welch_lo_minus_hi": stats.ttest_ind(lo["fwd"], hi["fwd"], equal_var=False).statistic})
    out["by_updown"] = pd.DataFrame(t2).round(4)
    # partial: regression fwd on lshadow, cloc, r1, range_rel
    x = g[["lshadow", "cloc", "r1", "range_rel", "fwd"]].dropna()
    X = np.column_stack([np.ones(len(x)), (x[["lshadow", "cloc", "r1", "range_rel"]] - x[["lshadow", "cloc", "r1", "range_rel"]].mean()) / x[["lshadow", "cloc", "r1", "range_rel"]].std()])
    beta, *_ = np.linalg.lstsq(X, x["fwd"].values, rcond=None)
    resid = x["fwd"].values - X @ beta
    s2 = resid @ resid / (len(x) - X.shape[1])
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["ols_std"] = pd.DataFrame({"beta": beta, "t": beta / se}, index=["const", "lshadow", "cloc", "r1", "range_rel"]).round(4)
    # robustness of low-lshadow quintile
    lo = g[g["lq"] == 0]
    out["lowq_by_coin"] = lo.groupby("coin")["fwd"].agg(["count", "mean"]).round(4)
    out["lowq_by_year"] = lo.groupby("yr")["fwd"].agg(["count", "mean"]).round(4)
    out["allq_by_year_rho"] = g.groupby("yr").apply(lambda s: pd.Series({"n": len(s), "rho": stats.spearmanr(s["lshadow"], s["fwd"])[0] if len(s) > 5 else np.nan})).round(3)
    # all choppy-agitated days (not grid), 1-day forward, by lshadow quintile
    a = d[d["ca"]].dropna(subset=["fwd1", "lshadow"]).copy()
    a["lq"] = pd.qcut(a["lshadow"], 5, labels=False)
    out["all_days_fwd1_by_lq"] = a.groupby("lq")["fwd1"].agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))]).round(4)
    # Monday robustness
    m = g[g["wd"] == 0]
    out["monday_by_year"] = m.groupby("yr")["fwd"].agg(["count", "mean"]).round(4)
    return out
