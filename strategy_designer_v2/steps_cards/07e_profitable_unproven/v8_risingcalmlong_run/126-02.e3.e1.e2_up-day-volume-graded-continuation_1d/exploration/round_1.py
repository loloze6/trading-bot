def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    days = data["days"]; bars = data["bars"]; trades = data["trades"]
    # per-coin mean daily return over all windows (drift)
    drift = {}
    for c in days:
        allr = pd.concat([d["coin_return"] for d in days[c].values()]).dropna()
        drift[c] = allr.mean()
    # book days in regime: position from close of day t, return t->t+1
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            g = b.groupby("day").last()
            g["nr"] = g["close"].shift(-1) / g["close"] - 1
            g["pos"] = g["postRebalance_current_allocation"].fillna(0)
            g["bv"] = g["postRebalance_total_value"]
            g["br"] = g["bv"].shift(-1)/g["bv"] - 1
            g["inreg"] = (g["regime_trend"]=="rising") & (g["regime_agitation"]=="calm")
            g["coin"] = c; g["win"] = w
            g["year"] = g.index.year
            g["vr"] = b.groupby("day")["volume"].last().values / b.groupby("day")["volume"].last().rolling(30).mean().shift(1).values
            g["up"] = g["close"].pct_change() > 0
            for h in (1,3,5,10):
                g[f"f{h}"] = g["close"].shift(-h)/g["close"] - 1
            g["drift"] = drift[c]
            rows.append(g.reset_index())
    D = pd.concat(rows, ignore_index=True)
    R = D[D["inreg"]].dropna(subset=["br","nr"])
    R = R.assign(mkt=R["pos"]*R["drift"], timing=R["pos"]*(R["nr"]-R["drift"]))
    daily = R.groupby("day")[["br","mkt","timing","nr"]].mean()
    out["book_decomp_bps"] = (daily.mean()*1e4).round(2)
    out["book_t"] = round(daily["br"].mean()/daily["br"].std()*np.sqrt(len(daily)),2)
    out["by_coin"] = R.groupby("coin").agg(n=("br","size"), book_bps=("br", lambda x: x.mean()*1e4), hold_bps=("nr", lambda x: x.mean()*1e4), posshare=("pos", lambda x:(x>0).mean())).round(2)
    out["by_window"] = R.groupby("win").agg(n=("br","size"), book_bps=("br", lambda x: x.mean()*1e4), hold_bps=("nr", lambda x: x.mean()*1e4)).round(1)
    out["by_year"] = R.groupby("year").agg(n=("br","size"), book_bps=("br", lambda x: x.mean()*1e4), hold_bps=("nr", lambda x: x.mean()*1e4)).round(1)
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c in trades for t in trades[c].values()], ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(T), "sum": p.sum(), "top5": p.head(5).sum(), "top10": p.head(10).sum(), "mean": p.mean(), "median": p.median(), "win": (p>0).mean()}).round(2)
    # in-regime up days by volume ratio bucket, forward returns minus drift-scaled, grid per horizon
    U = D[D["inreg"] & D["up"]].dropna(subset=["vr"])
    res = []
    for h in (1,3,5,10):
        S = D.copy(); S["pos_in_win"] = S.groupby(["coin","win"]).cumcount()
        Uh = S[S["inreg"] & S["up"] & (S["pos_in_win"] % h == 0)].dropna(subset=["vr", f"f{h}"])
        Uh = Uh.assign(ex=Uh[f"f{h}"] - Uh["drift"]*h, q=pd.qcut(Uh["vr"], 4, labels=False))
        for q, gg in Uh.groupby("q"):
            res.append({"h": h, "q": q, "n": len(gg), "vr": gg["vr"].median(), "ex%": gg["ex"].mean()*100, "t": gg["ex"].mean()/gg["ex"].std()*np.sqrt(len(gg))})
        # also all in-regime days (non-up)
        Ah = S[S["inreg"] & (~S["up"]) & (S["pos_in_win"] % h == 0)].dropna(subset=[f"f{h}"])
        ex = Ah[f"f{h}"]-Ah["drift"]*h
        res.append({"h": h, "q": "down", "n": len(ex), "vr": np.nan, "ex%": ex.mean()*100, "t": ex.mean()/ex.std()*np.sqrt(len(ex))})
    out["vr_quartiles_by_h"] = pd.DataFrame(res).round(3)
    return out
