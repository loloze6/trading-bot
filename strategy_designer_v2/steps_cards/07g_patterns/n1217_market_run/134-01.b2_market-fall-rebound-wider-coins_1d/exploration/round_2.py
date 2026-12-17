def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 40: continue
            d = pd.DataFrame()
            d["ts"] = pd.to_datetime(b["timestamp"], utc=True)
            d["coin"] = coin; d["win"] = w
            d["pos"] = np.arange(len(b))
            c = b["close"].astype(float)
            d["fwd1"] = c.shift(-1) / c - 1
            d["fwd3"] = c.shift(-3) / c - 1
            d["fwd5"] = c.shift(-5) / c - 1
            m = b["market_return"].astype(float)
            sw = m.abs().shift(1).rolling(30, min_periods=20).mean()
            d["mz"] = m / sw
            lr = np.log(c).diff()
            own_sw = lr.abs().shift(1).rolling(30, min_periods=20).mean()
            d["oz"] = lr / own_sw
            d["rz"] = (lr - m) / own_sw
            d["m5z"] = m.rolling(5).sum() / sw
            d["alloc"] = b["postRebalance_current_allocation"].astype(float)
            d["trend"] = b["regime_trend"].astype(str); d["agit"] = b["regime_agitation"].astype(str)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D")
    out = {}
    def summ(g, col):
        g = g.dropna(subset=[col])
        dd = g.groupby("day")[col].mean()
        n = len(dd); sd = dd.std(ddof=1)
        return pd.Series({"n": len(g), "days": n, "mean_pct": 100*g[col].mean(),
                          "t_day": dd.mean()/(sd/np.sqrt(n)) if n > 2 and sd > 0 else np.nan})
    for h in [1, 3, 5]:
        col = f"fwd{h}"
        dr = D[col].mean()
        D[f"x{h}"] = D[col] - dr
        G = D[D["pos"] % h == 0]
        G = G.dropna(subset=["mz"])
        G = G.assign(mzb=pd.cut(G["mz"], [-np.inf, -2.5, -1.5, 0, 1.5, 2.5, np.inf]))
        out[f"h{h}_by_market_z"] = G.groupby("mzb", observed=True).apply(lambda g: summ(g, f"x{h}"))
    G = D[D["pos"] % 3 == 0].dropna(subset=["m5z"])
    G = G.assign(b=pd.qcut(G["m5z"], 5, labels=False))
    out["h3_by_market5d_quint"] = G.groupby("b").apply(lambda g: summ(g, "x3"))
    G = D.dropna(subset=["rz"])
    G = G.assign(b=pd.qcut(G["rz"], 5, labels=False))
    out["h1_by_resid_quint"] = G.groupby("b").apply(lambda g: summ(g, "x1"))
    G = D.dropna(subset=["oz"])
    G = G.assign(b=pd.qcut(G["oz"], 5, labels=False))
    out["h1_by_own_quint"] = G.groupby("b").apply(lambda g: summ(g, "x1"))
    # book's own daily returns: largest gain/loss days, what came before
    dl = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            x = dd.copy(); x["coin"] = coin; x["win"] = w; dl.append(x)
    DD = pd.concat(dl)
    bk = DD.groupby("day")[["book_return", "coin_return"]].mean().dropna()
    out["book_mean_bps"] = 1e4*bk["book_return"].mean()
    out["hold_mean_bps"] = 1e4*bk["coin_return"].mean()
    bk["prev_coin"] = bk["coin_return"].shift(1)
    q = bk["book_return"].quantile([0.05, 0.95])
    out["prev_coin_ret_before_book_extremes_pct"] = pd.Series({
        "worst5pct_prev": 100*bk.loc[bk.book_return <= q[0.05], "prev_coin"].mean(),
        "best5pct_prev": 100*bk.loc[bk.book_return >= q[0.95], "prev_coin"].mean(),
        "all_prev": 100*bk["prev_coin"].mean()})
    return out
