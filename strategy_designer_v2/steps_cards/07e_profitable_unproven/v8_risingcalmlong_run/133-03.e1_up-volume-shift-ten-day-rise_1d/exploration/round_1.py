def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    FC = "debug_info.components.up_share_change.post_pipeline_value"
    RAW = "debug_info.components.up_share_change.last_history_value"
    rows = []
    coin_mean = {}
    for c, ws in bars.items():
        rs = []
        for w, b in ws.items():
            r = b["close"].shift(-1) / b["close"] - 1
            rs.append(r.dropna())
        coin_mean[c] = pd.concat(rs).mean()
    grid = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            nxt = b["close"].shift(-1) / b["close"] - 1
            bk = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            pos = b["postRebalance_current_allocation"].fillna(0)
            yr = pd.to_datetime(b["timestamp"]).dt.year
            d = pd.DataFrame({"coin": c, "win": w, "year": yr, "inreg": inreg, "nxt": nxt, "bk": bk,
                              "pos": pos, "fc": b.get(FC), "raw": b.get(RAW), "dayidx": pd.to_datetime(b["timestamp"]).dt.normalize()})
            d["mkt"] = pos * coin_mean[c]
            rows.append(d)
            for h in [1, 3, 5, 10, 20]:
                idx = np.arange(0, len(b), h)
                f = b["close"].shift(-h) / b["close"] - 1
                g = pd.DataFrame({"coin": c, "h": h, "inreg": inreg.values[idx], "fwd": f.values[idx],
                                  "fc": (b[FC].values[idx] if FC in b else np.nan),
                                  "raw": (b[RAW].values[idx] if RAW in b else np.nan),
                                  "day": pd.to_datetime(b["timestamp"]).dt.normalize().values[idx]})
                grid.append(g)
    D = pd.concat(rows); D = D[D["inreg"] & D["nxt"].notna()]
    D["timing"] = D["bk"] - D["mkt"]
    day = D.groupby("dayidx").agg(bk=("bk", "mean"), mkt=("mkt", "mean"), hold=("nxt", "mean"))
    out = {}
    out["book overall (daily, regime days)"] = pd.Series({"days": len(day), "mean_bk_bps": day.bk.mean()*1e4,
        "mkt_part_bps": day.mkt.mean()*1e4, "timing_bps": (day.bk-day.mkt).mean()*1e4,
        "hold_bps": day.hold.mean()*1e4, "t_bk": stats.ttest_1samp(day.bk, 0).statistic,
        "t_timing": stats.ttest_1samp(day.bk-day.mkt, 0).statistic,
        "top10days_share_of_sum": day.bk.nlargest(10).sum()/day.bk.sum()})
    out["by coin"] = D.groupby("coin").agg(n=("bk", "size"), sum_bk=("bk", "sum"), sum_mkt=("mkt", "sum"),
        mean_pos=("pos", "mean"), hold_mean_bps=("nxt", lambda x: x.mean()*1e4)).round(4)
    out["by year"] = D.groupby("year").agg(n=("bk", "size"), sum_bk=("bk", "sum"), sum_mkt=("mkt", "sum"),
        hold_mean_bps=("nxt", lambda x: x.mean()*1e4)).round(4)
    out["by window"] = D.groupby("win").agg(n=("bk", "size"), sum_bk=("bk", "sum"), sum_mkt=("mkt", "sum")).round(4)
    ip = D["pos"].abs() > 1e-6
    out["in pos vs flat, next-day coin ret in regime"] = pd.Series({"n_in": ip.sum(), "in_bps": D.loc[ip, "nxt"].mean()*1e4,
        "n_flat": (~ip).sum(), "flat_bps": D.loc[~ip, "nxt"].mean()*1e4,
        "welch_t": stats.ttest_ind(D.loc[ip, "nxt"], D.loc[~ip, "nxt"], equal_var=False).statistic})
    G = pd.concat(grid); G = G[G["inreg"] & G["fwd"].notna()]
    res = []
    for h, g in G.groupby("h"):
        g = g.copy()
        g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")
        for col in ["fc", "raw"]:
            gg = g.dropna(subset=[col])
            if len(gg) > 10:
                r, p = stats.spearmanr(gg[col], gg["ex"])
                pos_ = gg[gg[col] > 0]["fwd"]; neg_ = gg[gg[col] <= 0]["fwd"]
                res.append({"h": h, "var": col, "n": len(gg), "spearman": r, "p": p,
                            "fwd_pos_mean": pos_.mean(), "fwd_nonpos_mean": neg_.mean(),
                            "welch_t": stats.ttest_ind(pos_, neg_, equal_var=False).statistic})
    out["horizon scan (in-regime grid)"] = pd.DataFrame(res).round(4)
    # raw quintiles at h=10
    g = G[G.h == 10].dropna(subset=["raw"]).copy()
    g["q"] = pd.qcut(g["raw"], 5, labels=False)
    out["raw quintile h10 fwd"] = g.groupby("q")["fwd"].agg(["count", "mean", "median"]).round(4)
    g = G[G.h == 5].dropna(subset=["raw"]).copy()
    g["q"] = pd.qcut(g["raw"], 5, labels=False)
    out["raw quintile h5 fwd"] = g.groupby("q")["fwd"].agg(["count", "mean", "median"]).round(4)
    return out
