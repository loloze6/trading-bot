def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [3, 6, 12, 18]
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr.extend(c[idx + h] / c[idx] - 1)
            drift[h] = np.mean(rr)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            f = b["forecast"].fillna(0).values
            c = b["close"].values
            n = len(b)
            prev = np.r_[0, f[:-1]]
            sig = (f >= 2) & (f - prev >= 2)
            hi6 = pd.Series(b["high"].values).rolling(6).max().shift(1).values
            brk = c > hi6
            for g in range(0, n, 3):
                cell = [i for i in range(g, min(g + 3, n)) if sig[i]]
                i = cell[0] if cell else g
                if i < 36:
                    continue
                r = {"coin": coin, "w": w, "sig": bool(cell), "brk": bool(brk[i]) if not np.isnan(hi6[i]) else False,
                     "ret6d": c[i] / c[i - 36] - 1, "ret3d": c[i] / c[i - 18] - 1,
                     "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                for h in H:
                    if i + h < n:
                        r[f"x{h}"] = c[i + h] / c[i] - 1 - drift[h]
                        r[f"t{h}"] = c[i + h] / c[i] - 1
                rows.append(r)
    df = pd.DataFrame(rows)
    # quartile cut points from signal cases
    s = df[df.sig]
    q = s["ret6d"].quantile([0.25, 0.5, 0.75]).values
    edges = [-np.inf, q[0], q[1], q[2], np.inf]
    df["q6"] = pd.cut(df["ret6d"], edges, labels=["Q1", "Q2", "Q3", "Q4"])
    def summ(g):
        d = {"n": len(g)}
        for h in [3, 12, 18]:
            d[f"tot{h}"] = g[f"t{h}"].mean() * 100
            d[f"x{h}"] = g[f"x{h}"].mean() * 100
        x = g["x3"].dropna()
        d["t_x3"] = stats.ttest_1samp(x, 0).statistic if len(x) > 5 else np.nan
        x = g["x18"].dropna()
        d["t_x18"] = stats.ttest_1samp(x, 0).statistic if len(x) > 5 else np.nan
        return pd.Series(d)
    out["q6_cuts_pct"] = pd.Series(q * 100, index=["p25", "p50", "p75"])
    out["signal_by_q6"] = df[df.sig].groupby("q6").apply(summ)
    out["nosignal_by_q6"] = df[~df.sig].groupby("q6").apply(summ)
    out["nosignal_breakout_by_q6"] = df[(~df.sig) & df.brk].groupby("q6").apply(summ)
    out["signal_by_q6_window_half"] = df[df.sig].assign(late=lambda d: d.w.str[1:].astype(int) >= 10).groupby(["late", "q6"]).apply(summ)[["n", "x3", "x18"]]
    # signal minus nosignal per quartile, welch
    rr = {}
    for qq in ["Q1", "Q2", "Q3", "Q4"]:
        a = df[(df.sig) & (df.q6 == qq)]["x3"].dropna(); bb = df[(~df.sig) & (df.q6 == qq)]["x3"].dropna()
        a18 = df[(df.sig) & (df.q6 == qq)]["x18"].dropna(); b18 = df[(~df.sig) & (df.q6 == qq)]["x18"].dropna()
        rr[qq] = {"diff3": (a.mean() - bb.mean()) * 100, "t3": stats.ttest_ind(a, bb, equal_var=False).statistic,
                  "diff18": (a18.mean() - b18.mean()) * 100, "t18": stats.ttest_ind(a18, b18, equal_var=False).statistic}
    out["sig_minus_nosig"] = pd.DataFrame(rr).T
    # deepest falls of the book: equal-weight portfolio daily
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            c = b["close"].values
            b["ret6d"] = pd.Series(c).pct_change(36).values
            last = b.groupby("day").last()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"])
            dd = dd.merge(last[["ret6d", "postRebalance_current_allocation"]].reset_index(), on="day", how="left")
            dd["r6prev"] = dd["ret6d"].shift(1)
            dd["coin"] = coin; dd["w"] = w
            dl.append(dd)
    D = pd.concat(dl).dropna(subset=["book_return"])
    D["inpos"] = D["book_return"].abs() > 1e-12
    D["q6"] = pd.cut(D["r6prev"], edges, labels=["Q1", "Q2", "Q3", "Q4"])
    out["book_coinday_by_prior6d"] = D[D.inpos].groupby("q6").agg(n=("book_return", "size"),
        book_bps=("book_return", lambda x: x.mean() * 1e4), sd_bps=("book_return", lambda x: x.std() * 1e4),
        worst_share=("book_return", lambda x: (x < x.quantile(0.05)).mean()))
    # contribution of loss days: book losses <-1% by prior6d quartile
    L = D[D.inpos & (D.book_return < -0.01)]
    out["big_loss_coindays_by_q6"] = L.groupby("q6").agg(n=("book_return", "size"), sum_pct=("book_return", lambda x: x.sum() * 100))
    out["all_inpos_coindays_by_q6_sum_pct"] = D[D.inpos].groupby("q6")["book_return"].sum() * 100
    return out
