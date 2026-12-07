import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["coin"] = coin; b["win"] = w
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["fc"] = b["forecast"].fillna(0)
            b["raw"] = b.get("debug_info.components.high_cluster.last_history_value")
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["dist60"] = b["close"] / b["close"].rolling(60, min_periods=30).max() - 1
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["i"] = np.arange(len(b))
            for h in [1, 3, 5, 10, 20, 30]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    mu1 = B.groupby("coin")["r1"].mean()
    B["mu1"] = B["coin"].map(mu1)
    B["g"] = B["pos"] * B["r1"]
    B["gmkt"] = B["pos"] * B["mu1"]
    R = B[B["inreg"] & B["r1"].notna()]
    out["regime coin-days, mean pos gain, mean market part, mean timing"] = pd.Series({
        "n": len(R), "gain_bps": R["g"].mean()*1e4, "market_bps": R["gmkt"].mean()*1e4,
        "timing_bps": (R["g"]-R["gmkt"]).mean()*1e4,
        "t_timing": stats.ttest_1samp(R["g"]-R["gmkt"], 0).statistic,
        "hold_bps": R["r1"].mean()*1e4})
    by = R.groupby("coin").agg(n=("g","size"), days_in=("pos", lambda x:(x>0).sum()),
                               gain_sum=("g","sum"), mkt_sum=("gmkt","sum"), hold_mean=("r1","mean"))
    by["share_gain"] = by["gain_sum"]/by["gain_sum"].sum()
    out["by coin"] = by
    out["by year"] = R.groupby("year").agg(n=("g","size"), gain_sum=("g","sum"), mkt_sum=("gmkt","sum"), hold_mean=("r1","mean"))
    out["by window"] = R.groupby("win").agg(n=("g","size"), gain_sum=("g","sum"), hold_mean=("r1","mean"))
    # top day concentration
    gs = R["g"].sort_values(ascending=False)
    out["gain concentration"] = pd.Series({"total": gs.sum(), "top10_days": gs.head(10).sum(),
        "top30_days": gs.head(30).sum(), "n_pos_days": (R["pos"]>0).sum()})
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for w, t in ws.items()], ignore_index=True)
    if len(T):
        p = T["net_profit_loss_percent"].sort_values(ascending=False)
        out["trades"] = pd.Series({"n": len(T), "mean_net": p.mean(), "median_net": p.median(),
            "win_share": (p>0).mean(), "sum": p.sum(), "top5_sum": p.head(5).sum(), "top10_sum": p.head(10).sum()})
    # horizons
    res = []
    for h in [1, 3, 5, 10, 20, 30]:
        G = B[(B["i"] % h == 0) & B[f"f{h}"].notna()].copy()
        muh = G.groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(muh)
        Gr = G[G["inreg"]]
        for feat in ["fc", "raw", "ret20", "dist60"]:
            d = Gr[[feat, "ex"]].dropna()
            if len(d) > 20 and d[feat].std() > 0:
                lr = stats.linregress(d[feat], d["ex"])
                res.append({"h": h, "feat": feat, "n": len(d), "slope": lr.slope, "t": lr.slope/lr.stderr})
        a = Gr.loc[Gr["fc"]>0, "ex"]; z = Gr.loc[Gr["fc"]<=0, "ex"]
        res.append({"h": h, "feat": "on_minus_off", "n": len(a), "slope": a.mean()-z.mean(),
                    "t": stats.ttest_ind(a, z, equal_var=False).statistic})
        res.append({"h": h, "feat": "regime_all_mean_ex", "n": len(Gr), "slope": Gr["ex"].mean(),
                    "t": stats.ttest_1samp(Gr["ex"], 0).statistic})
    out["horizon slopes (rising calm grid, excess)"] = pd.DataFrame(res)
    # raw count buckets 10d grid
    G = B[(B["i"] % 10 == 0) & B["f10"].notna() & B["inreg"]].copy()
    G["ex"] = G["f10"] - G["coin"].map(B[(B["i"]%10==0)].groupby("coin")["f10"].mean())
    G["rawb"] = pd.cut(G["raw"], [-0.5, 0.5, 2.5, 5.5, 9.5, 21])
    out["10d excess by raw count"] = G.groupby("rawb", observed=True)["ex"].agg(["size", "mean", "median"])
    G["db"] = pd.qcut(G["dist60"], 4, duplicates="drop")
    out["10d excess by dist to 60d high"] = G.groupby("db", observed=True)["ex"].agg(["size", "mean"])
    return out
