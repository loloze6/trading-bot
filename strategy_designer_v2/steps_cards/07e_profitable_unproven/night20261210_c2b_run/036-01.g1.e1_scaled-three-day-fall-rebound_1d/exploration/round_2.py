def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for wn, b in ws.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"]
            d = pd.DataFrame({"coin": coin, "win": wn,
                              "reg": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                              "fc": b["forecast"].fillna(0),
                              "pos": b["postRebalance_current_allocation"].fillna(0)})
            r = c.pct_change()
            sd30 = r.rolling(30).std()
            d["r60"] = c / c.shift(60) - 1
            d["z60"] = (c / c.shift(60) - 1) / (sd30 * np.sqrt(60))
            d["r120"] = c / c.shift(120) - 1
            d["dd90"] = c / c.rolling(90).max() - 1
            d["z3"] = (c / c.shift(3) - 1) / sd30
            d["pos_i"] = np.arange(len(b))
            d["book"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            for h in [3, 5, 10]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in [3, 5, 10]:
        g = D[D["pos_i"] % h == 0]
        m = g.groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(m)
    out = {}
    for h in [3, 5, 10]:
        G = D[D["reg"] & (D["pos_i"] % h == 0)].dropna(subset=[f"x{h}"])
        res = []
        for f in ["r60", "z60", "r120", "dd90"]:
            gg = G.dropna(subset=[f])
            rr, _ = stats.spearmanr(gg[f], gg[f"x{h}"])
            sl = stats.linregress(gg[f], gg[f"x{h}"])
            res.append({"f": f, "n": len(gg), "rho": rr, "slope_t": sl.slope / sl.stderr})
        out[f"rel_h{h}"] = pd.DataFrame(res).round(3)
    # r60 terciles per h=5, and per coin rho
    G = D[D["reg"] & (D["pos_i"] % 5 == 0)].dropna(subset=["x5", "r60"]).copy()
    G["q"] = pd.qcut(G["r60"], 3, labels=False)
    out["r60_terc_h5"] = G.groupby("q").agg(n=("x5", "size"), lo=("r60", "min"), hi=("r60", "max"),
                                           x5_pct=("x5", lambda v: v.mean() * 100),
                                           t=("x5", lambda v: v.mean() / (v.std() / np.sqrt(len(v))))).round(3)
    out["r60_rho_by_coin_h5"] = G.groupby("coin").apply(lambda g: pd.Series({"n": len(g),
                                 "rho": stats.spearmanr(g["r60"], g["x5"])[0] if len(g) > 4 else np.nan})).round(3)
    # all 5 grid offsets pooled (overlap-aware: report per-offset rho)
    res = []
    for off in range(5):
        Gk = D[D["reg"] & (D["pos_i"] % 5 == off)].dropna(subset=["x5", "r60"])
        res.append({"off": off, "n": len(Gk), "rho": stats.spearmanr(Gk["r60"], Gk["x5"])[0]})
    out["r60_offsets_h5"] = pd.DataFrame(res).round(3)
    # forecast buckets on grid h5
    G5 = D[D["reg"] & (D["pos_i"] % 5 == 0)].dropna(subset=["x5"]).copy()
    G5["fb"] = pd.cut(G5["fc"], [-0.01, 0, 5, 10, 21])
    out["fc_bucket_h5"] = G5.groupby("fb").agg(n=("x5", "size"), x5_pct=("x5", lambda v: v.mean() * 100),
                                               t=("x5", lambda v: v.mean() / (v.std() / np.sqrt(len(v))) if len(v) > 2 else np.nan)).round(3)
    # trades
    tr = []
    for coin, ws in data["trades"].items():
        for wn, t in ws.items():
            t = t.copy(); t["coin"] = coin; t["win"] = wn; tr.append(t)
    T = pd.concat(tr, ignore_index=True)
    T["efb"] = pd.cut(T["entry_forecast"], [-0.01, 0, 5, 10, 21])
    out["trades_by_efc"] = T.groupby("efb").agg(n=("net_profit_loss_percent", "size"),
                                                 mean_net=("net_profit_loss_percent", "mean"),
                                                 sum_net=("net_profit_loss_percent", "sum"),
                                                 dur_days=("duration_minutes", lambda v: v.mean() / 1440)).round(3)
    T2 = T.sort_values("net_profit_loss_percent", ascending=False)
    out["trades_conc"] = pd.Series({"n": len(T2), "sum": T2["net_profit_loss_percent"].sum(),
                                    "top5": T2["net_profit_loss_percent"].head(5).sum(),
                                    "top10": T2["net_profit_loss_percent"].head(10).sum(),
                                    "win_share": (T2["net_profit_loss_percent"] > 0).mean()}).round(3)
    # book by r60 tercile (in regime)
    R = D[D["reg"]].dropna(subset=["book", "r60"]).copy()
    R["q"] = pd.qcut(R["r60"], 3, labels=False)
    out["book_by_r60"] = R.groupby("q").agg(n=("book", "size"), sum_pct=("book", lambda v: v.sum() * 100),
                                            mean_bps=("book", lambda v: v.mean() * 1e4), pos=("pos", "mean")).round(2)
    return out
