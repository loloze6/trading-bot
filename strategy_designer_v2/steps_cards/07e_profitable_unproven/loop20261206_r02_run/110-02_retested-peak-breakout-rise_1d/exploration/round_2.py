def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"]); b["day"] = b["ts"].dt.floor("D")
            d = b.groupby("day").last()
            d["bookret_next"] = d["total_portfolio_value"].shift(-1) / d["postRebalance_total_value"] - 1
            d["coinret_next"] = d["close"].shift(-1) / d["close"] - 1
            d["alloc"] = d["postRebalance_current_allocation"]
            d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            d["raw"] = d.get("debug_info.components.peak_clear.last_history_value")
            cl = d["close"].values; n = len(cl)
            for h in (10, 20):
                d["f%d" % h] = np.r_[cl[h:] / cl[:-h] - 1, [np.nan] * h] if n > h else np.full(n, np.nan)
            for L in (90, 180):
                age = np.full(n, np.nan); newhi = np.zeros(n, bool); marg = np.full(n, np.nan)
                for i in range(1, n):
                    lo = max(0, i - L); prev = cl[lo:i]; m = prev.max()
                    if cl[i] > m:
                        newhi[i] = True; age[i] = i - (lo + prev.argmax()); marg[i] = cl[i] / m - 1
                d["nh%d" % L] = newhi; d["age%d" % L] = age; d["marg%d" % L] = marg
            # days since last new 90d high (for in-position attribution)
            last = -10**9; since = np.full(n, np.nan)
            for i in range(n):
                if d["nh90"].values[i]: last = i
                since[i] = i - last if last > -10**8 else np.nan
            d["since_nh"] = since
            d["pos"] = np.arange(n); d["coin"] = c; d["win"] = w
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)
    drift = {}
    for h in (10, 20):
        drift[h] = D[D["pos"] % h == 0].groupby("coin")["f%d" % h].mean()
    RC = D[D["inreg"]].copy()
    def tday(s, col):
        dd = s.groupby("day")[col].sum()
        nd = len(dd)
        # t of mean with day clustering: mean / (sd of day sums * sqrt(nd) / ncases)
        se = dd.std(ddof=1) * np.sqrt(nd) / len(s)
        return s[col].mean() / se if se > 0 else np.nan, nd
    res = []
    for h in (10, 20):
        RC["cell"] = RC["pos"] // h
        RC["ex"] = RC["f%d" % h] - RC["coin"].map(drift[h])
        for lab, mask in [("nh90", RC["nh90"]), ("nh180", RC["nh180"]),
                          ("nh90_age>=20", RC["nh90"] & (RC["age90"] >= 20)),
                          ("nh90_age<20", RC["nh90"] & (RC["age90"] < 20)),
                          ("rc_not_nh90_grid", (~RC["nh90"]) & (RC["pos"] % h == 0))]:
            s = RC[mask].dropna(subset=["ex"]).groupby(["coin", "win", "cell"]).first().reset_index()
            if len(s) < 3: continue
            t, nd = tday(s, "ex")
            res.append({"h": h, "set": lab, "cases": len(s), "days": nd, "mean_ex": s["ex"].mean(),
                        "median_ex": s["ex"].median(), "mean_tot": s["f%d" % h].mean(), "t": t,
                        "share_pos": (s["ex"] > 0).mean()})
    out["event"] = pd.DataFrame(res)
    # grading: 20d, nh180 cases, ex vs log age and margin
    RC["cell"] = RC["pos"] // 20; RC["ex"] = RC["f20"] - RC["coin"].map(drift[20])
    for L in (90, 180):
        s = RC[RC["nh%d" % L]].dropna(subset=["ex"]).groupby(["coin", "win", "cell"]).first().reset_index()
        la = np.log1p(s["age%d" % L])
        r1 = stats.spearmanr(la, s["ex"]); r2 = stats.spearmanr(s["marg%d" % L], s["ex"])
        out["grade_%d" % L] = pd.Series({"n": len(s), "spearman_logage": r1.correlation, "p_age": r1.pvalue,
            "spearman_margin": r2.correlation, "p_margin": r2.pvalue,
            "mean_ex_age_top_half": s.loc[la >= la.median(), "ex"].mean(),
            "mean_ex_age_bottom_half": s.loc[la < la.median(), "ex"].mean()})
        s["agebin"] = pd.cut(s["age%d" % L], [0, 3, 10, 30, 60, 180])
        out["byage_%d" % L] = s.groupby("agebin", observed=True)["ex"].agg(["size", "mean", "median"])
        out["bycoin_%d" % L] = s.groupby("coin")["ex"].agg(["size", "mean"])
        out["bywin_%d" % L] = s.groupby("win")["ex"].agg(["size", "mean"])
    # book attribution: in-position regime coin-days by days since last new 90d high
    R = RC[RC["bookret_next"].notna() & (RC["alloc"] > 0)].copy()
    R["sb"] = pd.cut(R["since_nh"], [-1, 0, 5, 10, 20, 40, 1e6])
    out["book_by_since_newhigh"] = R.groupby("sb", observed=True).agg(coin_days=("bookret_next", "size"),
        sum_book=("bookret_next", "sum"), mean_bps=("bookret_next", lambda x: x.mean()*1e4),
        hold_bps=("coinret_next", lambda x: x.mean()*1e4))
    # book on regime days: excess over market part by coin
    drift1 = D.groupby("coin")["coinret_next"].mean()
    A = RC[RC["bookret_next"].notna()].copy()
    A["mkt"] = A["alloc"] * A["coin"].map(drift1)
    A["timing"] = A["bookret_next"] - A["mkt"]
    out["timing_by_coin"] = A.groupby("coin").agg(n=("timing", "size"), sum_book=("bookret_next", "sum"),
        sum_mkt=("mkt", "sum"), sum_timing=("timing", "sum"))
    return out
