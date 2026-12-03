def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        cm = np.mean(allr)
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, h, l, o, v = b["close"], b["high"], b["low"], b["open"], b["volume"]
            rng = (h - l) / c
            m20 = rng.rolling(20).mean()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "r1": rng / m20 - 1,
                "r3": rng.rolling(3).mean() / m20 - 1,
                "r5": rng.rolling(5).mean() / m20 - 1,
                "v1": v / v.rolling(20).mean() - 1,
                "v3": v.rolling(3).mean() / v.rolling(20).mean() - 1,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "clv3": ((c - l) / (h - l).replace(0, np.nan)).rolling(3).mean(),
                "ret3": c / c.shift(3) - 1,
                "fc": b["forecast"],
                "alloc": b["postRebalance_current_allocation"],
                "cc": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"),
            })
            for hh in [1, 3, 5, 10]:
                f["exr%d" % hh] = c.shift(-hh) / c - 1 - cm * hh / 3
            rows.append(f.iloc[np.arange(0, len(f), H)])
    D = pd.concat(rows)
    D = D[D["cc"] & D["exr3"].notna()]
    out = {}
    res = []
    for x in ["r1", "r3", "r5", "v1", "v3", "clv3", "ret3"]:
        for y in ["exr1", "exr3", "exr5", "exr10"]:
            s = D[[x, y]].dropna()
            sl = stats.linregress(s[x], s[y])
            res.append([x, y, len(s), round(sl.slope / sl.stderr, 2)])
    out["t_by_horizon"] = pd.DataFrame(res, columns=["x", "y", "n", "t"])
    # joint regression r3 and v3
    s = D[["r3", "v3", "exr3"]].dropna()
    X = np.column_stack([np.ones(len(s)), s["r3"], s["v3"]])
    beta, *_ = np.linalg.lstsq(X, s["exr3"], rcond=None)
    resid = s["exr3"] - X @ beta
    sig2 = resid.var(ddof=3)
    se = np.sqrt(np.diag(sig2 * np.linalg.inv(X.T @ X)))
    out["joint_r3_v3_t"] = pd.Series(beta / se, index=["c", "r3", "v3"]).round(2)
    s = D[["r3", "v3", "exr3"]].dropna().copy()
    s["wide"] = s["r3"] > 0
    s["vhi"] = s["v3"] > 0
    out["wide_x_vol"] = s.groupby(["wide", "vhi"])["exr3"].agg(["mean", "count"]).round(4)
    s = D[["r3", "clv3", "exr3"]].dropna().copy()
    s["wide"] = s["r3"] > 0
    s["clvlo"] = s["clv3"] < 0.5
    out["wide_x_clv3"] = s.groupby(["wide", "clvlo"])["exr3"].agg(["mean", "count"]).round(4)
    # book days: largest gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w
            dd.append(d)
    Dd = pd.concat(dd).dropna(subset=["book_return"])
    Dd = Dd[Dd["book_return"] != 0]
    out["book_days_in_pos"] = len(Dd)
    out["book_top5pct_share_of_sum"] = Dd["book_return"].nlargest(int(len(Dd) * 0.05)).sum() / Dd["book_return"].sum()
    out["book_bot5pct_share_of_sum"] = Dd["book_return"].nsmallest(int(len(Dd) * 0.05)).sum() / Dd["book_return"].sum()
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            tr.append(t)
    T = pd.concat(tr)
    T["dur_d"] = T["duration_minutes"] / 1440
    T["fq"] = pd.qcut(T["entry_forecast"], 4, labels=False, duplicates="drop")
    out["trades_by_entry_fc"] = T.groupby("fq")[["net_profit_loss_percent", "dur_d", "entry_forecast"]].agg(["mean", "count"]).round(3)
    return out
