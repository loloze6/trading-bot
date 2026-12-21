def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["ret_next"] = b["close"].shift(-1) / b["close"] - 1
            b["book_next"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            b["coin"] = c; b["wn"] = int(w[1:]); b["i"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    try:
        R = B[B.inreg & B.book_next.notna()]
        day = R.groupby(["wn", "timestamp"]).agg(br=("book_next", "mean"), hr=("ret_next", "mean"),
                  npos=("pos", lambda s: (s != 0).sum())).reset_index().sort_values(["wn", "timestamp"]).reset_index(drop=True)
        day["val"] = (1 + day["br"]).cumprod()
        day["peak"] = day["val"].cummax()
        day["ddv"] = day["val"] / day["peak"] - 1
        out["max_dd"] = float(day["ddv"].min())
        out["book_by_window"] = day.groupby("wn").agg(days=("br", "size"), sum_bps=("br", lambda s: s.sum() * 1e4),
                    hold_sum_bps=("hr", lambda s: s.sum() * 1e4), min_dd=("ddv", "min"), pos_days=("npos", lambda s: (s > 0).sum()))
        # deepest falls episodes
        ep = []
        d = day["ddv"].values; v = day["val"].values
        i = 0
        while i < len(d):
            if d[i] < 0:
                j = i
                while j < len(d) and d[j] < 0: j += 1
                k = i + int(np.argmin(d[i:j]))
                ep.append(dict(start=i, trough=k, end=j, depth=d[k], wn=day.wn[k], len_to_trough=k - i + 1,
                               hold_ret_to_trough=float(np.prod(1 + day.hr.values[i:k+1]) - 1)))
                i = j
            else:
                i += 1
        E = pd.DataFrame(ep).sort_values("depth").head(6)
        out["deepest_falls"] = E[["wn", "depth", "len_to_trough", "hold_ret_to_trough"]].reset_index(drop=True)
    except Exception as e:
        out["book_err"] = str(e)
    # trades
    tr = []
    for (c, wn), b in B.groupby(["coin", "wn"]):
        b = b.reset_index(drop=True)
        cl = b.close.values; pos = b.pos.values; n = len(b)
        r1 = pd.Series(cl).pct_change()
        sd20 = r1.rolling(20).std().values
        for t in range(1, n):
            if pos[t] < 0 and pos[t-1] >= 0:
                e = t
                while e < n and pos[e] < 0: e += 1
                ex = min(e, n - 1)
                f = lambda h: cl[t+h]/cl[t]-1 if t+h < n else np.nan
                path = cl[t:ex+1] / cl[t] - 1
                tr.append(dict(coin=c, wn=wn, pos=pos[t], tradeR=-(cl[ex]/cl[t]-1), f3=f(3), f5=f(5), f10=f(10), f20=f(20),
                               mae=float(path.max()),
                               prior20=cl[t]/cl[t-20]-1 if t >= 20 else np.nan,
                               prior60=cl[t]/cl[t-60]-1 if t >= 60 else np.nan,
                               fall=(cl[t-2]/cl[t-3]-1)/sd20[t-3] if t >= 23 else np.nan,
                               slide=(cl[t]/cl[t-2]-1)/sd20[t] if t >= 20 else np.nan,
                               vol20=sd20[t], dur=ex - t))
    T = pd.DataFrame(tr)
    out["n_trades"] = len(T)
    out["trade_summary"] = T[["tradeR", "f3", "f5", "f10", "f20", "mae", "dur", "pos"]].describe().T[["mean", "50%", "min", "max"]]
    for col in ["prior20", "prior60", "fall", "slide", "vol20", "pos"]:
        x = T[col]
        q = pd.qcut(x.rank(method="first"), 3, labels=False)
        out["terc_" + col] = T.groupby(q).agg(n=("tradeR", "size"), lo=(col, "min"), hi=(col, "max"),
                     tr=("tradeR", "mean"), f10=("f10", "mean"), f20=("f20", "mean"),
                     win=("tradeR", lambda s: (s > 0).mean()), worst=("tradeR", "min"), mae=("mae", "mean"))
    T["up3"] = T.f3 > 0
    out["by_early3"] = T.groupby("up3").agg(n=("tradeR", "size"), tr=("tradeR", "mean"), f20=("f20", "mean"), f3=("f3", "mean"))
    # stop test: if price up > X from entry, what then (remaining return to exit)
    st = []
    for (c, wn), b in B.groupby(["coin", "wn"]):
        pass
    out["by_window_trades"] = T.groupby("wn").agg(n=("tradeR", "size"), tr=("tradeR", "mean"), worst=("tradeR", "min"))
    out["by_coin"] = T.groupby("coin").agg(n=("tradeR", "size"), tr=("tradeR", "mean"), worst=("tradeR", "min"))
    # condition check: grid of 20 bars in falling calm, without signal, by prior20 tercile thresholds
    try:
        g = []
        for (c, wn), b in B.groupby(["coin", "wn"]):
            b = b.reset_index(drop=True); cl = b.close.values; n = len(b)
            for t in range(20, n - 20, 20):
                if b.inreg[t]:
                    g.append(dict(f20=cl[t+20]/cl[t]-1, prior20=cl[t]/cl[t-20]-1,
                                  sig=bool((b.pos.values[max(0,t-2):t+1] < 0).any())))
        G = pd.DataFrame(g)
        G["q"] = pd.cut(G.prior20, [-9, -0.15, -0.05, 9])
        out["regime_grid_prior20"] = G.groupby(["q", "sig"]).agg(n=("f20", "size"), f20=("f20", "mean"))
        out["regime_grid_all_f20"] = float(G.f20.mean())
    except Exception as e:
        out["grid_err"] = str(e)
    return out
