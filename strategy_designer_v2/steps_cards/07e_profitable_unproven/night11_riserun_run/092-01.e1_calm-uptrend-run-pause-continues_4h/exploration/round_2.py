def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]; days = data["days"]; trades = data["trades"]
    out = {}
    rows = []
    for c in bars:
        dfs = []
        for w, d in days[c].items():
            d = d.copy(); d["w"] = w; dfs.append(d)
        D = pd.concat(dfs)
        mu = D["coin_return"].mean()
        al = []
        for w, b in bars[c].items():
            bb = b.copy(); bb["day"] = pd.to_datetime(bb["timestamp"]).dt.floor("D")
            g = bb.groupby("day").agg(alloc=("postRebalance_current_allocation", "mean"),
                                      inprof=("regime", lambda x: x.isin(["unknown", "trending"]).mean())).reset_index()
            g["w"] = w; al.append(g)
        A = pd.concat(al)
        D["day"] = pd.to_datetime(D["day"]).dt.floor("D")
        M = D.merge(A, on=["w", "day"], how="left")
        M["mkt"] = M["alloc"] * mu
        M["coin"] = c
        rows.append(M)
    M = pd.concat(rows)
    M["year"] = M["day"].dt.year
    out["by_coin"] = M.groupby("coin").agg(n=("book_return", "count"), book_mean=("book_return", "mean"),
                                         mkt_part=("mkt", "mean"), alloc=("alloc", "mean"),
                                         coin_mean=("coin_return", "mean"), inprof=("inprof", "mean"))
    out["by_year"] = M.groupby("year").agg(book_mean=("book_return", "mean"), mkt_part=("mkt", "mean"),
                                         book_sum=("book_return", "sum"), coin_mean=("coin_return", "mean"))
    M["held"] = M["alloc"].abs() > 0.01
    out["coin_ret_held_vs_not"] = M.groupby("held")["coin_return"].agg(["mean", "count"])
    br = M["book_return"].dropna()
    out["book_sum_and_top20"] = pd.Series({"sum": br.sum(), "top20": br.sort_values(ascending=False).head(20).sum(),
                                           "bottom20": br.sort_values().head(20).sum(), "mean": br.mean()})
    T = []
    for c in trades:
        for w, t in trades[c].items():
            if len(t):
                t = t.copy(); t["coin"] = c; T.append(t)
    T = pd.concat(T)
    tp = T["net_profit_loss_percent"]
    out["trades"] = pd.Series({"n": len(T), "mean_net": tp.mean(), "median_net": tp.median(),
                               "win": (tp > 0).mean(), "sum": tp.sum(),
                               "top10_sum": tp.sort_values(ascending=False).head(10).sum(),
                               "mean_dur_h": T["duration_minutes"].mean() / 60})
    H = [1, 3, 6, 12, 18, 36, 60]
    sig = []; prof = []; drift = {h: [] for h in H}
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            cl = b["close"].values.astype(float); n = len(cl)
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            reg = b["regime"].astype(str).values
            up = np.r_[False, cl[1:] > cl[:-1]]
            runc = np.zeros(n, int)
            for i in range(1, n):
                runc[i] = runc[i - 1] + 1 if up[i] else 0
            inprof = np.isin(reg, ["unknown", "trending"])
            for h in H:
                idx = np.arange(0, n - h, h)
                r = cl[idx + h] / cl[idx] - 1
                drift[h] += [(c, x) for x in r]
                prof += [(c, h, r[k], day[i]) for k, i in enumerate(idx) if inprof[i]]
            # signals on grid of 18: first trending bar in each cell
            for i in range(1, n):
                if cl[i] < cl[i - 1] and runc[i - 1] >= 1 and inprof[i]:
                    L = runc[i - 1]; j0 = i - 1 - L
                    gain = cl[i - 1] / cl[j0] - 1
                    dbar = cl[i] / cl[i - 1] - 1
                    for h in H:
                        if i + h < n:
                            sig.append((c, w, h, cl[i + h] / cl[i] - 1, day[i], L, gain, dbar, i // 18))
    Dr = {}
    for h in H:
        dd = pd.DataFrame(drift[h], columns=["coin", "r"])
        Dr[h] = dd.groupby("coin")["r"].mean()
    S = pd.DataFrame(sig, columns=["coin", "w", "h", "r", "day", "L", "gain", "dbar", "cell"])
    S["u"] = S["r"] - [Dr[h][c] for h, c in zip(S["h"], S["coin"])]
    P = pd.DataFrame(prof, columns=["coin", "h", "r", "day"])
    P["u"] = P["r"] - [Dr[h][c] for h, c in zip(P["h"], P["coin"])]

    def dayt(df):
        n = len(df)
        if n < 5: return np.nan, np.nan, n, 0
        m = df["u"].mean()
        dev = (df["u"] - m).groupby(df["day"]).sum()
        Dn = len(dev)
        se = np.sqrt((dev ** 2).sum() * Dn / (Dn - 1)) / n
        return m, m / se, n, Dn

    res = []
    for h in H:
        sh = S[S.h == h]
        # one signal per grid cell of h bars
        sh = sh.assign(cellh=sh.index).copy()
        m, t, n, Dn = dayt(sh)
        m3, t3, n3, _ = dayt(sh[sh.L >= 3])
        m2, t2, n2, _ = dayt(P[P.h == h])
        res.append((h, m, t, n, Dn, m3, t3, n3, m2, t2, n2))
    out["horizon_all_signals_vs_profile"] = pd.DataFrame(res, columns=["h", "sig_u", "sig_t", "sig_n", "sig_days",
                                                                        "L3_u", "L3_t", "L3_n", "prof_u", "prof_t", "prof_n"])
    s18 = S[S.h == 18].drop_duplicates(["coin", "w", "cell"]).copy()
    s18["Lb"] = pd.cut(s18["L"], [0, 1, 2, 3, 4, 6, 40])
    out["h18_by_runlen"] = s18.groupby("Lb", observed=True)["u"].agg(["mean", "count"])
    s18["gq"] = pd.qcut(s18["gain"], 4, labels=False, duplicates="drop")
    out["h18_by_gain_q"] = s18.groupby("gq")["u"].agg(["mean", "count"])
    s18["dq"] = pd.qcut(s18["dbar"], 4, labels=False, duplicates="drop")
    out["h18_by_downbar_q"] = s18.groupby("dq")["u"].agg(["mean", "count"])
    out["h18_by_coin"] = s18.groupby("coin")["u"].agg(["mean", "count"])
    s18["year"] = pd.to_datetime(s18["day"]).dt.year
    out["h18_by_year"] = s18.groupby("year")["u"].agg(["mean", "count"])
    s60 = S[S.h == 60].drop_duplicates(["coin", "w", "cell"]).copy()
    s60["Lb"] = pd.cut(s60["L"], [0, 1, 2, 3, 4, 6, 40])
    out["h60_by_runlen"] = s60.groupby("Lb", observed=True)["u"].agg(["mean", "count"])
    return out
