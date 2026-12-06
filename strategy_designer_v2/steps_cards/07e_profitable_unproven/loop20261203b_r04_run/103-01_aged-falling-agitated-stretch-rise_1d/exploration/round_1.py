def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["age"] = b.get("debug_info.components.stretch_age.last_history_value")
            b["fc"] = b.get("debug_info.components.stretch_age.post_pipeline_value")
            # own run age of regime within window
            run = np.zeros(len(b)); c = 0
            for i, r in enumerate(b["inreg"].values):
                c = c + 1 if r else 0
                run[i] = c
            b["runage"] = run
            b["dd60"] = b["close"] / b["close"].rolling(60, min_periods=20).max() - 1
            lowidx = b["close"].rolling(20, min_periods=5).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)
            b["since_low"] = lowidx
            b["ret5_back"] = b["close"] / b["close"].shift(5) - 1
            for h in [1, 3, 5, 10, 20]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w; b["pos_i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    # coin means over all windows
    for h in [1, 3, 5, 10, 20]:
        m = {}
        for coin, g in df.groupby("coin"):
            gg = g[(g["pos_i"] % h == 0)]
            m[coin] = gg[f"f{h}"].mean()
        df[f"m{h}"] = df["coin"].map(m)
    reg = df[df["inreg"] & df["ret1"].notna()].copy()
    reg["contrib"] = reg["pos"] * reg["ret1"]
    reg["mkt"] = reg["pos"] * reg["m1"]
    reg["hold"] = reg["ret1"]
    reg["day"] = pd.to_datetime(reg["timestamp"]).dt.floor("D")
    daily = reg.groupby("day").agg(book=("contrib", "mean"), mkt=("mkt", "mean"), hold=("hold", "mean"), n=("coin", "size"))
    out["book daily"] = pd.Series({"mean_bps": daily.book.mean()*1e4, "mkt_part_bps": daily.mkt.mean()*1e4,
        "hold_bps": daily.hold.mean()*1e4, "days": len(daily), "sharpe": daily.book.mean()/daily.book.std()*np.sqrt(365),
        "t": daily.book.mean()/(daily.book.std()/np.sqrt(len(daily))), "mean_pos": reg["pos"].mean()})
    # share per coin: sum of contrib / n coins per day weight
    reg["w"] = 1 / reg.groupby("day")["coin"].transform("size")
    reg["wc"] = reg["contrib"] * reg["w"]
    tot = reg["wc"].sum()
    out["by coin"] = reg.groupby("coin").agg(days=("wc", "size"), share=("wc", lambda x: x.sum()/tot), hold_bps=("ret1", lambda x: x.mean()*1e4)).round(3)
    out["by window"] = reg.groupby("win").agg(days=("wc", "size"), share=("wc", lambda x: x.sum()/tot), hold_bps=("ret1", lambda x: x.mean()*1e4), coins=("coin", "nunique")).round(3)
    out["by year"] = reg.groupby("year").agg(days=("wc", "size"), share=("wc", lambda x: x.sum()/tot), hold_bps=("ret1", lambda x: x.mean()*1e4)).round(3)
    # top days share
    ds = daily["book"].sort_values(ascending=False)
    out["top days"] = pd.Series({"top10_share": ds.head(10).sum()/ds.sum(), "top20_share": ds.head(20).sum()/ds.sum(), "total_sum": ds.sum()})
    # horizon x age bucket, grid excess
    res = []
    reg2 = df[df["inreg"]].copy()
    reg2["agebin"] = pd.cut(reg2["runage"], [0, 20, 40, 70, 120, 1000])
    for h in [1, 3, 5, 10, 20]:
        g = reg2[(reg2["pos_i"] % h == 0) & reg2[f"f{h}"].notna()].copy()
        g["ex"] = g[f"f{h}"] - g[f"m{h}"]
        for ab, gg in g.groupby("agebin", observed=True):
            t = gg["ex"].mean()/(gg["ex"].std()/np.sqrt(len(gg))) if len(gg) > 2 else np.nan
            res.append({"h": h, "age": str(ab), "n": len(gg), "ex_pct": gg["ex"].mean()*100, "tot_pct": gg[f"f{h}"].mean()*100, "t": t})
        r = stats.spearmanr(g["runage"], g["ex"], nan_policy="omit")
        res.append({"h": h, "age": "spearman_all", "n": len(g), "ex_pct": r.correlation, "tot_pct": np.nan, "t": r.pvalue})
    out["age x horizon"] = pd.DataFrame(res).round(3)
    # other gradings at h=5 and 10
    res = []
    for h in [5, 10]:
        g = reg2[(reg2["pos_i"] % h == 0) & reg2[f"f{h}"].notna()].copy()
        g["ex"] = g[f"f{h}"] - g[f"m{h}"]
        for var in ["dd60", "since_low", "ret5_back", "runage"]:
            gg = g[g[var].notna()]
            if len(gg) < 10: continue
            q = pd.qcut(gg[var], 4, labels=False, duplicates="drop")
            for k, s in gg.groupby(q):
                res.append({"h": h, "var": var, "q": k, "n": len(s), "ex_pct": s["ex"].mean()*100, "t": s["ex"].mean()/(s["ex"].std()/np.sqrt(len(s)))})
    out["other gradings"] = pd.DataFrame(res).round(3)
    return out
