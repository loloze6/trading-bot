def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; days = data["days"]
    H = [3, 6, 12, 18]
    rows = []
    coinmean = {}
    for c in bars:
        # coin mean h-return over non-overlapping grid of all windows
        cm = {h: [] for h in H}
        for w, b in bars[c].items():
            cl = b["close"].values
            for h in H:
                idx = np.arange(0, len(cl) - h, h)
                cm[h].extend(list(cl[idx + h] / cl[idx] - 1))
        coinmean[c] = {h: np.mean(cm[h]) for h in H}
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            hi = b["high"]; lo = b["low"]; cl = b["close"]; v = b["volume"]
            ph = hi.shift(1).rolling(6).max()
            rng = (hi - lo).shift(1).rolling(30).mean()
            mv = v.shift(1).rolling(30).mean()
            depth = (cl - ph) / rng
            vr = v / mv
            ma = cl.rolling(30).mean()
            r5d = cl / cl.shift(30) - 1
            n = len(b)
            for t in range(0, n, 3):
                # first breakout in grid cell
                for k in range(t, min(t + 3, n)):
                    if pd.notna(depth.iloc[k]) and depth.iloc[k] > 0:
                        d = {"coin": c, "w": w, "day": str(b["timestamp"].iloc[k])[:10],
                             "depth": depth.iloc[k], "vr": vr.iloc[k],
                             "fc": b["forecast"].iloc[k],
                             "trend": b["regime_trend"].iloc[k], "agit": b["regime_agitation"].iloc[k],
                             "r5d": r5d.iloc[k], "year": str(b["timestamp"].iloc[k])[:4]}
                        for h in H:
                            if k + h < n:
                                ret = cl.iloc[k + h] / cl.iloc[k] - 1
                                d[f"x{h}"] = ret - coinmean[c][h]
                                d[f"r{h}"] = ret
                        rows.append(d); break
    df = pd.DataFrame(rows)
    df["prod"] = df["depth"] * df["vr"]
    def ct(s, dcol):
        g = pd.DataFrame({"v": s, "d": dcol}).dropna()
        m = g["v"].mean()
        dsum = (g["v"] - m).groupby(g["d"]).sum()
        se = np.sqrt((dsum ** 2).sum()) / len(g)
        return m, m / se if se > 0 else np.nan, g["d"].nunique()
    def summ(gr):
        out = {}
        for h in H:
            m, t, nd = ct(gr[f"x{h}"], gr["day"])
            out[f"x{h}_bps"] = m * 1e4; out[f"t{h}"] = t
            out[f"tot{h}_bps"] = gr[f"r{h}"].mean() * 1e4
        out["n"] = len(gr)
        return pd.Series(out)
    res = {}
    res["all"] = summ(df).to_frame().T
    df["pq"] = pd.qcut(df["prod"].rank(method="first"), 5, labels=False)
    res["by_prod_quintile"] = df.groupby("pq").apply(summ)
    df["dq"] = pd.qcut(df["depth"].rank(method="first"), 3, labels=False)
    df["vq"] = pd.qcut(df["vr"].rank(method="first"), 3, labels=False)
    res["by_depth_x_vol_x12"] = df.pivot_table(index="dq", columns="vq", values="x12", aggfunc="mean") * 1e4
    res["by_trend"] = df.groupby("trend").apply(summ)
    res["by_agit"] = df.groupby("agit").apply(summ)
    res["by_year"] = df.groupby("year").apply(summ)[["x3_bps", "t3", "x12_bps", "t12", "n"]]
    # book side
    bk = []
    for c in days:
        for w, d in days[c].items():
            dd = d.copy(); dd["coin"] = c; dd["w"] = w
            bb = bars[c][w].copy()
            bb["day"] = bb["timestamp"].astype(str).str[:10]
            last = bb.groupby("day").last()
            dd["day"] = dd["day"].astype(str).str[:10]
            dd = dd.merge(last[["regime_trend", "regime_agitation", "postRebalance_current_allocation"]],
                          left_on="day", right_index=True, how="left")
            bk.append(dd)
    bk = pd.concat(bk)
    bk["prev_trend"] = bk.groupby(["coin", "w"])["regime_trend"].shift(1)
    bk["prev_agit"] = bk.groupby(["coin", "w"])["regime_agitation"].shift(1)
    g = bk.groupby(["prev_trend", "prev_agit"]).agg(book_bps=("book_return", lambda s: s.mean() * 1e4),
                                                     hold_bps=("coin_return", lambda s: s.mean() * 1e4),
                                                     n=("book_return", "count"))
    res["book_by_regime"] = g
    # portfolio daily
    port = bk.groupby(["w", "day"])[["book_return", "coin_return"]].mean().dropna()
    port = port.reset_index().sort_values(["w", "day"]) if False else port.reset_index()
    port["wn"] = port["w"].str[1:].astype(int); port = port.sort_values(["wn", "day"])
    eq = (1 + port["book_return"]).cumprod(); dd_ = eq / eq.cummax() - 1
    res["book_deepest_fall"] = float(dd_.min())
    port["dd"] = dd_.values
    res["book_by_window"] = port.groupby("wn").agg(book_bps=("book_return", lambda s: s.mean() * 1e4),
                                                   hold_bps=("coin_return", lambda s: s.mean() * 1e4),
                                                   mindd=("dd", "min"))
    # trades
    tr = []
    for c in data["trades"]:
        for w, t in data["trades"][c].items():
            tr.append(t)
    tr = pd.concat(tr)
    res["trades"] = pd.Series({"n": len(tr), "gross_mean_pct": tr["profit_loss_percent"].mean(),
                               "net_mean_pct": tr["net_profit_loss_percent"].mean(),
                               "dur_h_median": tr["duration_minutes"].median() / 60,
                               "dur_h_mean": tr["duration_minutes"].mean() / 60})
    return res
