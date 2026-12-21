def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    allgrid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values.astype(float)
            n = len(b)
            vr = pd.Series(v).shift(1).rolling(30).mean().values
            ratio = v / vr
            up = np.r_[False, c[1:] > c[:-1]]
            heavy = up & (ratio >= 2)
            ret24 = pd.Series(c).pct_change(6).values  # past 1 day
            ret5d = pd.Series(c).pct_change(30).values
            for h in (6, 12, 24):
                fwd = np.full(n, np.nan)
                fwd[:n-h] = c[h:] / c[:n-h] - 1
                b["f%d" % h] = fwd
            for start in range(0, n - 6, 6):
                cell = range(start, start + 6)
                allgrid.append((coin, b["f6"].iat[start], b["f12"].iat[start] if start % 12 == 0 else np.nan))
                sig = [i for i in cell if heavy[i]]
                if sig:
                    i = sig[0]
                    rows.append(dict(coin=coin, win=w, f6=b["f6"].iat[i], f12=b["f12"].iat[i], f24=b["f24"].iat[i],
                                     ratio=ratio[i], barret=c[i]/c[i-1]-1, r24=ret24[i], r5d=ret5d[i],
                                     trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i],
                                     day=pd.Timestamp(b["timestamp"].iat[i]).floor("D")))
                # non-heavy up bars, for condition-alone checks
                sig2 = [i for i in cell if up[i] and not heavy[i]]
                if sig2:
                    i = sig2[0]
                    rows.append(dict(coin=coin, win=w, f6=b["f6"].iat[i], f12=b["f12"].iat[i], f24=b["f24"].iat[i],
                                     ratio=ratio[i], barret=c[i]/c[i-1]-1, r24=ret24[i], r5d=ret5d[i],
                                     trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i],
                                     day=pd.Timestamp(b["timestamp"].iat[i]).floor("D"), light=True))
    df = pd.DataFrame(rows); df["light"] = df["light"].fillna(False)
    g = pd.DataFrame(allgrid, columns=["coin", "f6", "f12"])
    drift6 = g.groupby("coin")["f6"].mean(); drift12 = g.groupby("coin")["f12"].mean()
    df["x6"] = df["f6"] - df["coin"].map(drift6)
    df["x12"] = df["f12"] - df["coin"].map(drift12)
    def summ(d, col="x6"):
        d = d.dropna(subset=[col])
        s = d.groupby("day")[col].sum(); m = d[col].mean()
        se = d[col].std() / np.sqrt(len(d))
        t = d[col].sum() / np.sqrt(((s - m * d.groupby("day").size())**2).sum()) if len(s) > 1 else np.nan
        return pd.Series(dict(n=len(d), days=len(s), mean_pct=100*m, t=t, mean_f6_pct=100*d["f6"].mean()))
    H = df[~df.light]; L = df[df.light]
    out["heavy_by_trend"] = H.groupby("trend").apply(summ).round(3)
    out["heavy_by_agit"] = H.groupby("agit").apply(summ).round(3)
    out["heavy_by_box"] = H.groupby(["trend", "agit"]).apply(summ).round(3)
    out["light_by_trend"] = L.groupby("trend").apply(summ).round(3)
    H = H.copy()
    H["rq"] = pd.qcut(H["ratio"], 5, labels=False)
    out["heavy_by_ratio_q"] = H.groupby("rq").apply(summ).round(3)
    H["bq"] = pd.qcut(H["barret"], 5, labels=False)
    out["heavy_by_barret_q"] = H.groupby("bq").apply(summ).round(3)
    H["dq"] = pd.qcut(H["r5d"], 5, labels=False)
    out["heavy_by_5d_ret_q"] = H.groupby("dq").apply(summ).round(3)
    out["heavy_x12_by_trend"] = H.groupby("trend").apply(lambda d: summ(d, "x12")).round(3)
    out["heavy_x12_all"] = summ(H, "x12").round(3)
    out["heavy_x6_all"] = summ(H).round(3)
    # book by regime on days
    recs = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            ts = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby(ts.values).last()
            d = d.copy(); d["dkey"] = pd.to_datetime(d["day"]).dt.floor("D")
            d["trend"] = d["dkey"].map(last["regime_trend"]).shift(1)
            d["agit"] = d["dkey"].map(last["regime_agitation"]).shift(1)
            d["pos"] = d["dkey"].map(last["postRebalance_current_allocation"]).shift(1)
            d["coin"] = coin; d["win"] = w
            recs.append(d)
    D = pd.concat(recs).dropna(subset=["book_return"])
    out["book_by_trend"] = D.groupby("trend").agg(n=("book_return", "size"), book_bps=("book_return", lambda x: 1e4*x.mean()),
                                                  coin_bps=("coin_return", lambda x: 1e4*x.mean()), pos=("pos", "mean")).round(2)
    out["book_by_box"] = D.groupby(["trend", "agit"]).agg(n=("book_return", "size"), book_bps=("book_return", lambda x: 1e4*x.mean()),
                                                  sd_bps=("book_return", lambda x: 1e4*x.std()), coin_bps=("coin_return", lambda x: 1e4*x.mean())).round(2)
    # deepest fall of book chain
    port = D.groupby(["win", "dkey"])["book_return"].mean().reset_index()
    port["wn"] = port["win"].str[1:].astype(int)
    port = port.sort_values(["wn", "dkey"]).reset_index(drop=True)
    v = (1 + port["book_return"]).cumprod(); dd = v / v.cummax() - 1
    trough = dd.idxmin(); peak = v[:trough+1].idxmax()
    out["max_dd_pct"] = round(100*dd.min(), 2)
    out["dd_length_days"] = int(trough - peak)
    keys = set(zip(port.loc[peak:trough, "win"], port.loc[peak:trough, "dkey"]))
    Dd = D[[k in keys for k in zip(D["win"], D["dkey"])]]
    out["in_dd_by_trend"] = Dd.groupby("trend").agg(n=("book_return", "size"), book_bps=("book_return", lambda x: 1e4*x.mean()),
                                                   coin_bps=("coin_return", lambda x: 1e4*x.mean())).round(2)
    # drawdown per year of the chain
    port["yr"] = pd.to_datetime(port["dkey"]).dt.year
    out["book_by_year"] = port.groupby("yr")["book_return"].agg(lambda x: 1e4*x.mean()).round(2)
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()])
    out["trades"] = pd.Series(dict(n=len(T), gross_mean=T["profit_loss_percent"].mean(), net_mean=T["net_profit_loss_percent"].mean(),
                                   dur_h=T["duration_minutes"].mean()/60, win_rate=(T["net_profit_loss_percent"] > 0).mean())).round(3)
    return out
