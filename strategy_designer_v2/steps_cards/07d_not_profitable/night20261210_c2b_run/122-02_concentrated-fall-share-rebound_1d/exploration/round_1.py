def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; days = data["days"]
    out = {}
    # ---------- book on regime days ----------
    recs = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").tail(1).set_index("day")
            d = days[c][w].copy(); d["day"] = pd.to_datetime(d["day"]).dt.floor("D")
            d = d.set_index("day")
            d["next_book"] = d["book_return"].shift(-1)
            d["next_coin"] = d["coin_return"].shift(-1)
            d["inreg"] = (last["regime_trend"] == "falling") & (last["regime_agitation"] == "agitated")
            d["alloc"] = last["postRebalance_current_allocation"]
            d["fc"] = last["forecast"]
            cl = d["close"]
            d["ret20"] = cl / cl.shift(20) - 1
            d["ret5p"] = cl / cl.shift(5) - 1
            d["vol10"] = d["coin_return"].rolling(10).std()
            d["vol60"] = d["coin_return"].rolling(60).std()
            hi60 = cl.rolling(60, min_periods=20).max()
            d["dd60"] = cl / hi60 - 1
            d["coin"] = c; d["w"] = w; d["wn"] = int(w[1:])
            recs.append(d.reset_index())
    D = pd.concat(recs)
    R = D[D["inreg"] == True].dropna(subset=["next_book"])
    bk = R.groupby(["wn", "day"]).agg(br=("next_book", "mean"), hr=("next_coin", "mean"), n=("coin", "size"),
                                         alloc=("alloc", "mean"), ret20=("ret20", "mean"), vol=("vol10", "mean"),
                                         dd60=("dd60", "mean"), fc=("fc", "mean")).reset_index().sort_values(["wn", "day"])
    bk["val"] = (1 + bk["br"]).cumprod()
    bk["peak"] = bk["val"].cummax(); bk["dd"] = bk["val"] / bk["peak"] - 1
    bk["i"] = range(len(bk))
    out["book_summary"] = pd.Series({"days": len(bk), "mean_bps": bk.br.mean()*1e4, "sd": bk.br.std(),
                                     "sharpe": bk.br.mean()/bk.br.std()*np.sqrt(365), "maxdd": bk.dd.min(),
                                     "hold_sharpe": bk.hr.mean()/bk.hr.std()*np.sqrt(365)})
    # drawdown episodes
    ep = []; inep = False
    for _, r in bk.iterrows():
        if r.dd < 0 and not inep: inep = True; st = r.i
        if r.dd == 0 and inep:
            inep = False; seg = bk.iloc[int(st):int(r.i)]; ep.append(seg)
    if inep: ep.append(bk.iloc[int(st):])
    rows = []
    for seg in ep:
        rows.append({"start_i": seg.i.iloc[0], "len": len(seg), "depth": seg.dd.min(), "window": seg.wn.mode().iloc[0],
                     "book_sum": seg.br.sum(), "hold_sum": seg.hr.sum(), "alloc": seg.alloc.mean(),
                     "ret20": seg.ret20.mean(), "vol10": seg.vol.mean(), "dd60": seg.dd60.mean(), "fc": seg.fc.mean()})
    E = pd.DataFrame(rows).sort_values("depth").head(8)
    out["worst_falls"] = E
    # by window
    out["by_window"] = bk.groupby("wn").agg(days=("br", "size"), book_bps=("br", lambda x: x.mean()*1e4),
                                            hold_bps=("hr", lambda x: x.mean()*1e4), worst=("br", "min"))
    # ---------- grid cases ----------
    G = []
    allr = []
    for c in bars:
        for w, b in bars[c].items():
            cl = b["close"].values
            n = len(cl)
            for i in range(0, n - 5, 5):
                allr.append((c, cl[i+5]/cl[i]-1))
    A = pd.DataFrame(allr, columns=["coin", "r"]); drift = A.groupby("coin").r.mean()
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True); cl = b["close"]
            ret1 = cl.pct_change()
            hi60 = cl.rolling(60, min_periods=20).max()
            # days since 60d high
            age = cl.rolling(60, min_periods=20).apply(lambda x: len(x) - 1 - np.argmax(x), raw=True)
            r3 = cl / cl.shift(3) - 1
            v20 = ret1.rolling(20).std(); v60 = ret1.rolling(60).std()
            r20 = cl / cl.shift(20) - 1
            for i in range(0, len(b) - 5, 5):
                if b.regime_trend[i] == "falling" and b.regime_agitation[i] == "agitated":
                    G.append({"coin": c, "wn": int(w[1:]), "fc": b.forecast[i], "x": cl[i+5]/cl[i]-1-drift[c],
                              "age": age[i], "dd60": cl[i]/hi60[i]-1, "r3": r3[i], "volr": v20[i]/v60[i],
                              "r3z": r3[i]/(v60[i]*np.sqrt(3)) if v60[i] > 0 else np.nan, "r20": r20[i]})
    G = pd.DataFrame(G)
    def summ(g):
        return pd.Series({"n": len(g), "mean_x%": g.x.mean()*100, "t": g.x.mean()/(g.x.std()/np.sqrt(len(g))) if len(g) > 2 else np.nan})
    G["sig"] = G.fc > 0
    out["sig_vs_not"] = G.groupby("sig").apply(summ)
    S = G[G.sig]
    out["sig_fc_tercile"] = S.groupby(pd.qcut(S.fc, 3, labels=False, duplicates="drop")).apply(summ)
    for col in ["age", "dd60", "r3z", "volr", "r20"]:
        G[col + "_q"] = pd.qcut(G[col], 3, labels=False, duplicates="drop")
        out["by_" + col] = G.groupby([col + "_q", "sig"]).apply(summ).unstack()
    out["sig_by_window"] = S.groupby("wn").apply(summ)
    return out
