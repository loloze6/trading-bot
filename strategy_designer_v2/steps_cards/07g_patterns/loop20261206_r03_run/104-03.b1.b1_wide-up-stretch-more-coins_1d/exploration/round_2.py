def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    coinmean = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                allr.append(c[i + H] / c[i] - 1)
        coinmean[coin] = np.mean(allr)
    frames = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            mr20 = (h - l).rolling(20).mean()
            h3 = h.rolling(3).max(); l3 = l.rolling(3).min()
            b["r3"] = c / c.shift(3) - 1
            b["st3"] = (h3 - l3) / mr20
            b["loc3"] = (c - l3) / (h3 - l3)
            b["up_off_low"] = (c - l3) / mr20
            b["dn_off_high"] = (h3 - c) / mr20
            b["net3"] = (c - c.shift(3)) / mr20
            b["vol20"] = c.pct_change().rolling(20).std()
            b["z3"] = b["r3"] / (b["vol20"] * np.sqrt(3))
            b["dhi20"] = c / h.rolling(20).max() - 1
            b["fwd"] = c.shift(-H) / c - 1
            b["exc"] = b["fwd"] - coinmean[coin]
            b["pos"] = np.arange(len(b)); b["coin"] = coin; b["win"] = w
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["alloc"] = b["postRebalance_current_allocation"]
            frames.append(b)
    a = pd.concat(frames)
    out = {}
    feats = ["up_off_low", "dn_off_high", "net3", "z3", "loc3", "st3", "dhi20"]
    res = []
    for off in range(H):
        g = a[a["ra"] & ((a["pos"] % H) == off) & a["fwd"].notna()]
        for f in feats:
            x = g[[f, "exc"]].replace([np.inf, -np.inf], np.nan).dropna()
            sl = stats.linregress(x[f], x["exc"])
            res.append({"off": off, "feat": f, "n": len(x), "t": sl.slope / sl.stderr,
                        "rho": stats.spearmanr(x[f], x["exc"])[0]})
    r = pd.DataFrame(res)
    out["t_by_offset"] = r.pivot(index="feat", columns="off", values="t").round(2)
    out["rho_by_offset"] = r.pivot(index="feat", columns="off", values="rho").round(3)
    # within up3, st3 tells? grid offset 0
    g = a[a["ra"] & (a["pos"] % H == 0) & a["fwd"].notna()]
    up = g[g["r3"] > 0]
    for f in ["st3", "up_off_low", "loc3", "z3"]:
        x = up[[f, "exc"]].replace([np.inf, -np.inf], np.nan).dropna()
        q = pd.qcut(x[f], 4, labels=False, duplicates="drop")
        out["up3_q_" + f] = x.groupby(q)["exc"].agg(["count", "mean"]).round(4)
    # z3 by year/window halves
    g2 = g.copy(); g2["yr"] = pd.to_datetime(g2["timestamp"]).dt.year
    out["z3_by_year"] = g2.groupby("yr").apply(lambda x: pd.Series({"n": len(x.dropna(subset=["z3"])),
        "rho": stats.spearmanr(x["z3"], x["exc"], nan_policy="omit")[0]})).round(3)
    # book: daily returns by previous-day features in RA when holding
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; dd.append(d)
    dd = pd.concat(dd)
    out["book_daily_ret_desc"] = dd["book_return"].describe().round(5)
    # trades
    tr = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()])
    tr["dur_d"] = tr["duration_minutes"] / 1440
    out["trades"] = pd.Series({"n": len(tr), "mean_net": tr["net_profit_loss_percent"].mean(),
                               "win": (tr["net_profit_loss_percent"] > 0).mean(), "med_dur": tr["dur_d"].median()})
    tr["fq"] = pd.qcut(tr["entry_forecast"], 4, labels=False, duplicates="drop")
    out["trades_by_entry_fc"] = tr.groupby("fq")["net_profit_loss_percent"].agg(["count", "mean", "median"]).round(3)
    tr["dq"] = pd.qcut(tr["dur_d"], 4, labels=False, duplicates="drop")
    out["trades_by_dur"] = tr.groupby("dq").agg(n=("dur_d", "size"), dur=("dur_d", "mean"),
                                                 pnl=("net_profit_loss_percent", "mean")).round(3)
    return out
