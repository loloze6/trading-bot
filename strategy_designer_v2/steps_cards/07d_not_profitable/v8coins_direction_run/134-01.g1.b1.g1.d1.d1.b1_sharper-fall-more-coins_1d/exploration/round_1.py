def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    # regime days book
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            g = b.groupby("day").last()
            g["coin_ret_next"] = g["close"].shift(-1) / g["close"] - 1
            g["book_ret_next"] = g["postRebalance_total_value"].shift(-1) / g["postRebalance_total_value"] - 1
            g["pos"] = g["postRebalance_current_allocation"]
            g["inreg"] = (g["regime_trend"] == "falling") & (g["regime_agitation"] == "calm")
            g["coin"] = coin; g["window"] = w
            g["wnum"] = int(w[1:])
            g["ret20past"] = g["close"] / g["close"].shift(20) - 1
            g["dret"] = g["close"].pct_change()
            g["vol20"] = g["dret"].rolling(20).std()
            g["ret5past"] = g["close"] / g["close"].shift(5) - 1
            rows.append(g.reset_index())
    D = pd.concat(rows)
    R = D[D["inreg"] & D["book_ret_next"].notna()]
    bk = R.groupby(["wnum", "day"])["book_ret_next"].mean().sort_index()
    chain = (1 + bk).cumprod()
    dd = chain / chain.cummax() - 1
    out["book days, mean bps, sd bps"] = f"{len(bk)} {bk.mean()*1e4:.2f} {bk.std()*1e4:.2f}"
    out["max dd"] = float(dd.min())
    # drawdown episodes: by window, dd depth
    ddw = dd.groupby(level=0).min()
    out["min dd reached per window"] = ddw
    contrib = bk.groupby(level=0).agg(["count", "sum"])
    out["book sum by window"] = contrib
    # trades per entry
    T = []
    for coin, ws in data["trades"].items():
        for w, t in ws.items():
            if len(t) == 0: continue
            t = t.copy(); t["coin"] = coin; t["window"] = w
            T.append(t)
    T = pd.concat(T)
    T["day"] = pd.to_datetime(T["entry_time"]).dt.floor("D")
    T = T.merge(D[["coin", "window", "day", "ret20past", "vol20", "ret5past", "dret", "close"]], on=["coin", "window", "day"], how="left")
    # fall size and slide: recompute from D
    feats = []
    for (c, w), g in D.groupby(["coin", "window"]):
        g = g.set_index("day")
        fall = g["dret"].shift(2) / g["vol20"].shift(3)
        slide = (g["close"] / g["close"].shift(2) - 1) / g["vol20"]
        feats.append(pd.DataFrame({"coin": c, "window": w, "day": g.index, "fall": fall.values, "slide": slide.values}))
    F = pd.concat(feats)
    T = T.merge(F, on=["coin", "window", "day"], how="left")
    T["pl"] = T["net_profit_loss_percent"]
    out["trades n, mean pl, win share"] = f"{len(T)} {T['pl'].mean():.3f} {(T['pl']>0).mean():.2f}"
    out["trades by side"] = T.groupby("side")["pl"].agg(["count", "mean", "sum"])
    T["slide_q"] = pd.qcut(T["slide"], 3, labels=["deep", "mid", "shallow"], duplicates="drop")
    out["pl by slide tercile"] = T.groupby("slide_q")["pl"].agg(["count", "mean", "median"])
    T["r20_q"] = pd.qcut(T["ret20past"], 3, labels=["lowest", "mid", "highest"])
    out["pl by past20 ret tercile"] = T.groupby("r20_q")["pl"].agg(["count", "mean", "median", "min"])
    T["fall_q"] = pd.qcut(T["fall"], 3, labels=["sharpest", "mid", "mildest"])
    out["pl by fall tercile"] = T.groupby("fall_q")["pl"].agg(["count", "mean", "median"])
    T["dur_d"] = T["duration_minutes"] / 1440
    out["trade duration days describe"] = T["dur_d"].describe()
    out["worst 8 trades pl,r20,fall,slide,dur"] = T.sort_values("pl")[["pl", "ret20past", "fall", "slide", "dur_d", "window"]].head(8).round(3).reset_index(drop=True).astype(str)
    out["pl by coin"] = T.groupby("coin")["pl"].agg(["count", "mean", "sum"])
    # path: within trades, peak-to-trough adverse; check stop: day-by-day coin return while in short
    H = D[D["pos"] < 0].copy()
    H["pnl"] = H["pos"] * H["coin_ret_next"]
    # days since entry and cumulative coin return since entry
    H = H.sort_values(["coin", "wnum", "day"])
    out["position days, mean pnl bps"] = f"{len(H)} {H['pnl'].mean()*1e4:.2f}"
    # loss after adverse: cumulative coin move since entry ≥ +X
    rec = []
    for (c, w), g in D.groupby(["coin", "window"]):
        g = g.reset_index(drop=True)
        inpos = g["pos"] < 0
        start = None
        for i in range(len(g)):
            if inpos[i] and (i == 0 or not inpos[i-1]): start = g.loc[i, "close"]
            if inpos[i]:
                rec.append({"since": g.loc[i, "close"]/start - 1, "nxt": g.loc[i, "coin_ret_next"], "pnl": g.loc[i, "pos"]*g.loc[i, "coin_ret_next"]})
    Rc = pd.DataFrame(rec).dropna()
    Rc["since_b"] = pd.cut(Rc["since"], [-1, -0.1, -0.03, 0, 0.03, 0.08, 5])
    out["coin next-day ret by move since entry (short held)"] = Rc.groupby("since_b")["nxt"].agg(["count", "mean"]).assign(t=Rc.groupby("since_b")["nxt"].apply(lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    # condition alone: falling calm days without signal, 20d fwd return non-overlap, by ret20past tercile
    nr = []
    for (c, w), g in D.groupby(["coin", "window"]):
        g = g.reset_index(drop=True)
        g["f20"] = g["close"].shift(-20)/g["close"] - 1
        g = g.iloc[::20]
        nr.append(g)
    N = pd.concat(nr)
    N = N[N["inreg"]].dropna(subset=["f20", "ret20past"])
    N["r20_q"] = pd.cut(N["ret20past"], [-5, -0.2, -0.08, 0.0, 5])
    out["regime days fwd20 by past20 (no signal filter)"] = N.groupby("r20_q")["f20"].agg(["count", "mean"])
    return out
