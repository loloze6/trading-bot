def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    for H in [3, 5, 10]:
        rows = []
        cm = {}
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].astype(float).values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            cm[coin] = np.mean(allr) if allr else np.nan
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
                r = c.pct_change(); sd20 = r.rolling(20).std()
                hi3 = h.rolling(3).max(); lo3 = l.rolling(3).min()
                loc3 = (c - (hi3 + lo3) / 2) / (hi3 - lo3)
                stretch = (hi3 - lo3) / c / sd20
                cl1 = (c - (h + l) / 2) / (h - l)
                hi10 = h.rolling(10).max(); lo10 = l.rolling(10).min()
                loc10 = (c - (hi10 + lo10) / 2) / (hi10 - lo10)
                for i in range(0, len(c) - H, H):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "agitated":
                        continue
                    fwd = c.iloc[i + H] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, ex=fwd - cm[coin], loc3=loc3.iloc[i], stretch=stretch.iloc[i],
                                     cl1=cl1.iloc[i], loc10=loc10.iloc[i],
                                     ls=loc3.iloc[i] * stretch.iloc[i]))
        d = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan)
        res = {}
        for col in ["loc3", "cl1", "loc10", "ls"]:
            x = d.dropna(subset=[col, "ex"])
            sl = stats.linregress(x[col], x["ex"])
            res[col] = dict(n=len(x), slope=sl.slope, t=sl.slope / sl.stderr)
            # leave-one-window-out min t
        out[f"H{H} slopes"] = pd.DataFrame(res).T
        x = d.dropna(subset=["loc10", "ex"])
        tw = {}
        for w in x["w"].unique():
            y = x[x["w"] != w]
            s = stats.linregress(y["loc10"], y["ex"]); tw[w] = s.slope / s.stderr
        out[f"H{H} loc10 t leave window out min/max"] = f"{min(tw.values()):.2f} / {max(tw.values()):.2f}"
        out[f"H{H} loc10 by coin slope sign"] = x.groupby("coin").apply(
            lambda g: stats.linregress(g["loc10"], g["ex"]).slope if len(g) > 5 else np.nan)
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values() if len(t)])
    out["trades"] = pd.Series(dict(n=len(T), mean_net=T["net_profit_loss_percent"].mean(),
                                   win=(T["net_profit_loss_percent"] > 0).mean(),
                                   corr_entryfc=T[["entry_forecast", "net_profit_loss_percent"]].corr().iloc[0, 1]))
    return out
