def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    # 1) mean excess in regime, with t, at horizons 1,3,5 (non-overlapping grids)
    res = []
    feat_rows = {1: [], 3: [], 5: []}
    for H in [1, 3, 5]:
        cases = []
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values.astype(float)
                idx = np.arange(0, len(c) - H, H)
                allr.extend(list(c[idx + H] / c[idx] - 1))
            mu = np.mean(allr); sd = np.std(allr, ddof=1)
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float)
                r1 = c.pct_change()
                vol30 = r1.rolling(30).std()
                hi30 = c.rolling(30).max()
                df = pd.DataFrame({
                    "coin": coin, "win": w,
                    "gap": (c / hi30 - 1) / vol30,
                    "r1s": r1 / vol30,
                    "r3s": (c / c.shift(3) - 1) / (vol30 * np.sqrt(3)),
                    "r10s": (c / c.shift(10) - 1) / (vol30 * np.sqrt(10)),
                    "rng_s": (b["high"] - b["low"]) / c / vol30,
                    "upclose": (r1 > 0).astype(float),
                    "ex": (c.shift(-H) / c - 1 - mu) / sd,
                    "exraw": c.shift(-H) / c - 1 - mu,
                    "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str),
                })
                df = df.iloc[np.arange(0, len(df), H)]
                cases.append(df)
        D = pd.concat(cases)
        D = D[D["reg"] == "falling_agitated"].dropna(subset=["ex"])
        t = stats.ttest_1samp(D["ex"], 0).statistic
        res.append([H, len(D), D["exraw"].mean(), D["ex"].mean(), t])
        for f in ["gap", "r1s", "r3s", "r10s", "rng_s", "upclose"]:
            d = D.dropna(subset=[f])
            rho, p = stats.spearmanr(d[f], d["ex"])
            feat_rows[H].append([f, len(d), rho, p])
        if H == 1:
            d = D.dropna(subset=["gap"])
            d = d.assign(q=pd.qcut(d["gap"].rank(method="first"), 4, labels=False))
            out["h1_gap_quartiles"] = d.groupby("q")["exraw"].agg(["count", "mean"])
            d2 = D.dropna(subset=["gap"]).assign(q=lambda x: pd.qcut(x["gap"].rank(method="first"), 2, labels=["far", "near"]))
            out["h1_gap_x_upclose"] = d2.groupby(["q", "upclose"])["exraw"].agg(["count", "mean"])
    out["mean_excess_in_regime"] = pd.DataFrame(res, columns=["H", "n", "mean_exraw", "mean_ex_sd", "t"])
    for H in [1, 3, 5]:
        out[f"spearman_H{H}"] = pd.DataFrame(feat_rows[H], columns=["feat", "n", "rho", "p"])
    # 2) book daily returns in regime: before/after largest gains/losses
    br = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            reg = (b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)).values
            d = d.reset_index(drop=True).copy()
            d["reg_prev"] = pd.Series(reg[: len(d)]).shift(1).values if len(reg) >= len(d) else np.nan
            d["coin"] = coin
            d["prev_coin_ret"] = d["coin_return"].shift(1)
            br.append(d)
    B = pd.concat(br)
    B = B[B["reg_prev"] == "falling_agitated"].dropna(subset=["book_return"])
    out["book_days_n_mean_t"] = pd.Series({"n": len(B), "mean_bps": B["book_return"].mean() * 1e4,
                                           "t": stats.ttest_1samp(B["book_return"], 0).statistic})
    B = B.assign(q=pd.qcut(B["prev_coin_ret"].rank(method="first"), 4, labels=False))
    out["book_by_prev_day_coin_ret_quartile"] = B.groupby("q")["book_return"].agg(["count", "mean"])
    return out
