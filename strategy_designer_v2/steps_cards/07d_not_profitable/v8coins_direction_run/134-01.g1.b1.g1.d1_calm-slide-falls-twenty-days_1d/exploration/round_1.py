def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    # ---- book on regime days ----
    rows = []
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["ret_next"] = b["close"].shift(-1) / b["close"] - 1
            b["book_next"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            b["coin"] = c; b["win"] = w; b["i"] = np.arange(len(b))
            b["wn"] = int(w[1:])
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B.inreg & B.book_next.notna()]
    day = R.groupby(["wn", "timestamp"]).agg(br=("book_next", "mean"), hr=("ret_next", "mean"),
                                              npos=("pos", lambda s: (s != 0).sum())).reset_index().sort_values(["wn", "timestamp"])
    day["eq"] = (1 + day.br).cumprod()
    day["dd"] = day.eq / day.eq.cummax() - 1
    out["book_by_window"] = day.groupby("wn").agg(days=("br", "size"), sum_bps=("br", lambda s: s.sum() * 1e4),
                                                  hold_sum_bps=("hr", lambda s: s.sum() * 1e4), mindd=("dd", "min"))
    out["max_dd"] = float(day.dd.min())
    # ---- trades / cases ----
    tr = []
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b.close.values; pos = b.postRebalance_current_allocation.fillna(0).values
            lr = np.log(cl)
            r1 = pd.Series(cl).pct_change()
            sd20 = r1.rolling(20).std().values
            ma20 = pd.Series(cl).rolling(20).mean().values
            for t in range(1, len(b)):
                if pos[t] < 0 and pos[t-1] >= 0:
                    e = t
                    while e < len(b) and pos[e] < 0: e += 1
                    ex = min(e, len(b)-1)
                    def f(h):
                        return cl[t+h]/cl[t]-1 if t+h < len(b) else np.nan
                    fall = (cl[t-2]/cl[t-3]-1)/sd20[t-3] if t >= 23 else np.nan
                    slide = (cl[t]/cl[t-2]-1)/sd20[t] if t >= 20 else np.nan
                    tr.append(dict(coin=c, wn=int(w[1:]), pos=pos[t], fc=b.forecast[t],
                                   tradeR=-(cl[ex]/cl[t]-1), f1=f(1), f3=f(3), f5=f(5), f10=f(10), f20=f(20),
                                   mae=-(np.max(cl[t:ex+1])/cl[t]-1),
                                   prior20=cl[t]/cl[t-20]-1 if t >= 20 else np.nan,
                                   fall=fall, slide=slide,
                                   vsma20=cl[t]/ma20[t]-1 if t >= 19 else np.nan,
                                   vol20=sd20[t], dur=ex-t))
    T = pd.DataFrame(tr)
    T["pnl_w"] = T.tradeR * T.pos.abs()
    out["n_trades"] = len(T)
    out["trade_summary"] = T[["tradeR", "f1", "f3", "f5", "f10", "f20", "mae", "dur"]].describe().T[["mean", "50%", "min", "max"]]
    T["q_tr"] = pd.qcut(T.tradeR.rank(method="first"), 4, labels=False)
    out["by_outcome_quartile"] = T.groupby("q_tr")[["tradeR", "prior20", "fall", "slide", "vsma20", "vol20", "f3", "mae", "pos"]].mean()
    for col in ["prior20", "fall", "slide", "vsma20", "vol20"]:
        q = pd.qcut(T[col].rank(method="first"), 3, labels=False)
        g = T.groupby(q).agg(n=("tradeR", "size"), mean_tr=("tradeR", "mean"), mean_f20=("f20", "mean"),
                             share_win=("tradeR", lambda s: (s > 0).mean()), worst=("tradeR", "min"))
        out["tercile_" + col] = g
    # early behaviour: after first 3 days against, outcome
    T["early_up"] = T.f3 > 0
    out["by_early3"] = T.groupby("early_up").agg(n=("tradeR", "size"), f20=("f20", "mean"), tradeR=("tradeR", "mean"),
                                                 f3=("f3", "mean"))
    out["by_coin"] = T.groupby("coin").agg(n=("tradeR", "size"), tr=("tradeR", "mean"), pnl_w=("pnl_w", "sum"))
    out["by_window"] = T.groupby("wn").agg(n=("tradeR", "size"), tr=("tradeR", "mean"), pnl_w=("pnl_w", "sum"))
    out["pos_size_vs_tr"] = float(np.corrcoef(T.pos.abs(), T.tradeR)[0, 1])
    return out
