def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; days = data["days"]; trades = data["trades"]
    out = {}
    # --- book daily: per coin, gain split market vs timing
    rows = []
    for c in bars:
        dfs = []
        for w, d in days[c].items():
            d = d.copy(); d["w"] = w; dfs.append(d)
        D = pd.concat(dfs)
        mu = D["coin_return"].mean()
        # daily mean allocation
        al = []
        for w, b in bars[c].items():
            bb = b.copy(); bb["day"] = pd.to_datetime(bb["timestamp"]).dt.floor("D")
            g = bb.groupby("day")["postRebalance_current_allocation"].mean().reset_index()
            g["w"] = w; al.append(g)
        A = pd.concat(al)
        D["day"] = pd.to_datetime(D["day"]).dt.floor("D")
        M = D.merge(A, on=["w", "day"], how="left")
        M["mkt"] = M["postRebalance_current_allocation"] * mu
        M["coin"] = c
        rows.append(M)
    M = pd.concat(rows)
    M["year"] = M["day"].dt.year
    out["by_coin"] = M.groupby("coin").agg(n=("book_return", "count"), book_mean=("book_return", "mean"),
                                         mkt_part=("mkt", "mean"), alloc=("postRebalance_current_allocation", "mean"),
                                         coin_mean=("coin_return", "mean"))
    out["by_year"] = M.groupby("year").agg(book_mean=("book_return", "mean"), mkt_part=("mkt", "mean"),
                                         book_sum=("book_return", "sum"), coin_mean=("coin_return", "mean"))
    out["by_window_sum"] = M.groupby("w")["book_return"].sum().sort_values()
    # top days share
    br = M["book_return"].dropna()
    s = br.sort_values(ascending=False)
    out["book_total_sum"] = float(br.sum())
    out["top20_days_sum"] = float(s.head(20).sum())
    # trades
    T = []
    for c in trades:
        for w, t in trades[c].items():
            t = t.copy(); t["coin"] = c; T.append(t)
    T = pd.concat(T)
    tp = T["net_profit_loss_percent"]
    out["trades"] = pd.Series({"n": len(T), "mean_net": tp.mean(), "median_net": tp.median(),
                               "win": (tp > 0).mean(), "sum": tp.sum(),
                               "top10_sum": tp.sort_values(ascending=False).head(10).sum(),
                               "mean_dur_h": T["duration_minutes"].mean() / 60})
    # --- forward returns by horizon: signal bars vs in-profile grid vs coin drift
    H = [1, 3, 6, 12, 18, 36, 60]
    sig = []; prof = []; drift = {h: [] for h in H}
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            cl = b["close"].values; n = len(cl)
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            reg = b["regime"].values
            rl = b["debug_info.components.run_len.last_history_value"].values
            # gain of the run (from start of run to bar before down bar)
            for h in H:
                idx = np.arange(0, n - h, h)
                r = cl[idx + h] / cl[idx] - 1
                drift[h] += [(c, x) for x in r]
                pr = [(c, h, r[k], day[i], reg[i]) for k, i in enumerate(idx) if reg[i] in ("unknown", "trending")]
                prof += pr
            for i in np.where(reg == "trending")[0]:
                L = rl[i]
                if np.isnan(L): continue
                L = int(L)
                j0 = i - 1 - L
                gain = cl[i - 1] / cl[j0] - 1 if j0 >= 0 else np.nan
                dbar = cl[i] / cl[i - 1] - 1
                for h in H:
                    if i + h < n:
                        sig.append((c, w, h, cl[i + h] / cl[i] - 1, day[i], L, gain, dbar))
    Dr = {}
    for h in H:
        dd = pd.DataFrame(drift[h], columns=["coin", "r"])
        Dr[h] = dd.groupby("coin")["r"].mean()
    S = pd.DataFrame(sig, columns=["coin", "w", "h", "r", "day", "L", "gain", "dbar"])
    S["u"] = S.apply(lambda x: x["r"] - Dr[x["h"]][x["coin"]], axis=1)
    P = pd.DataFrame(prof, columns=["coin", "h", "r", "day", "reg"])
    P["u"] = P.apply(lambda x: x["r"] - Dr[x["h"]][x["coin"]], axis=1)

    def dayt(df):
        g = df.groupby("day")["u"].sum()
        n = len(df); m = df["u"].mean()
        dev = (df["u"] - m).groupby(df["day"]).sum()
        D = len(dev)
        se = np.sqrt((dev ** 2).sum() * D / (D - 1)) / n
        return m, m / se, n, D

    res = []
    for h in H:
        m, t, n, D = dayt(S[S.h == h]); m2, t2, n2, D2 = dayt(P[P.h == h])
        res.append((h, m, t, n, D, m2, t2, n2))
    out["horizon_signal_vs_profile"] = pd.DataFrame(res, columns=["h", "sig_u", "sig_t", "sig_n", "sig_days",
                                                                   "prof_u", "prof_t", "prof_n"])
    s18 = S[S.h == 18].copy()
    s18["Lb"] = pd.cut(s18["L"], [0, 1, 2, 3, 4, 6, 30])
    out["h18_by_runlen"] = s18.groupby("Lb")["u"].agg(["mean", "count", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    s18["gq"] = pd.qcut(s18["gain"], 4, labels=False, duplicates="drop")
    out["h18_by_gain_q"] = s18.groupby("gq")["u"].agg(["mean", "count"])
    s18["dq"] = pd.qcut(s18["dbar"], 4, labels=False, duplicates="drop")
    out["h18_by_downbar_q"] = s18.groupby("dq")["u"].agg(["mean", "count"])
    out["h18_by_coin"] = s18.groupby("coin")["u"].agg(["mean", "count"])
    s18["year"] = pd.to_datetime(s18["day"]).dt.year
    out["h18_by_year"] = s18.groupby("year")["u"].agg(["mean", "count"])
    return out
