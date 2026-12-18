def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lc = np.log(b["close"].astype(float))
            own = lc.diff()
            oth = []
            for k in range(1, 12):
                c = f"other_close_{k}"
                if c in b:
                    oth.append(np.log(b[c].astype(float)).diff())
            O = pd.concat(oth, axis=1)
            mkt = pd.concat([own, O], axis=1).mean(axis=1)
            mkt5 = mkt.rolling(5).sum()
            mkt20 = mkt.rolling(20).sum()
            sd60 = mkt.rolling(60, min_periods=20).std()
            nxt = b["close"].shift(-1) / b["close"] - 1
            d = pd.DataFrame({
                "coin": coin, "w": w, "ts": b["timestamp"], "fc": b["forecast"],
                "alloc": b["postRebalance_current_allocation"], "mkt": mkt,
                "z": mkt / sd60, "lag": own - mkt, "own": own, "mkt5": mkt5, "mkt20": mkt20,
                "nxt": nxt, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "year": pd.to_datetime(b["timestamp"]).dt.year})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D.groupby("coin")["nxt"].mean()
    D["ex"] = D["nxt"] - D["coin"].map(drift)
    D["day"] = pd.to_datetime(D["ts"]).dt.floor("D")
    out = {}

    def summ(g):
        g = g.dropna(subset=["ex"])
        if len(g) < 5:
            return pd.Series({"n": len(g)})
        dd = g.groupby("day")["ex"].sum()
        m = g["ex"].mean()
        se = np.sqrt((dd - dd.mean()*0).pow(2).sum()) / len(g) if False else None
        # day-clustered t
        dev = g["ex"] - m
        cs = dev.groupby(g["day"]).sum()
        G = len(cs)
        se = np.sqrt((cs**2).sum() * G / max(G-1, 1)) / len(g)
        return pd.Series({"n": len(g), "days": G, "mean_ex%": 100*m, "t": m/se if se > 0 else np.nan,
                          "mean_tot%": 100*g["nxt"].mean()})

    act = D[D["fc"] > 0]
    out["by_forecast_bucket"] = act.groupby(pd.cut(act["fc"], [0, 1, 3, 10, 15, 20.1])).apply(summ)
    out["active_by_trend_agit"] = act.groupby(["trend", "agit"]).apply(summ)
    out["active_by_year"] = act.groupby("year").apply(summ)
    act = act.assign(m20q=pd.qcut(act["mkt20"], 4, labels=False, duplicates="drop"),
                     m5q=pd.qcut(act["mkt5"], 4, labels=False, duplicates="drop"))
    out["active_by_mkt20_quartile"] = act.groupby("m20q").apply(summ)
    out["active_by_mkt5_quartile"] = act.groupby("m5q").apply(summ)
    # condition without signal: market fell sharply (z<-1) but coin led
    fall = D[(D["z"] < -1)]
    out["sharp_fall_laggard_vs_leader"] = fall.groupby(fall["lag"] < 0).apply(summ)
    allfall = D[D["mkt"] < 0]
    out["mkt_down_by_z_bucket_laggards"] = allfall[allfall["lag"] < 0].groupby(
        pd.cut(allfall[allfall["lag"] < 0]["z"], [-50, -2, -1, -0.5, 0])).apply(summ)
    # book daily
    br = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            br.append(d.assign(coin=coin, w=w))
    B = pd.concat(br, ignore_index=True)
    B["wn"] = B["w"].str[1:].astype(int)
    bk = B.groupby(["wn", "day"])[["book_return", "coin_return"]].mean().dropna().sort_index()
    v = (1 + bk["book_return"]).cumprod()
    peak = v.cummax(); dd = v / peak - 1
    out["book_deepest_fall%"] = 100 * dd.min()
    # find falls episodes: by window, min dd within window
    bk2 = bk.assign(dd=dd.values)
    out["book_by_window"] = bk2.groupby(level=0).agg(
        book_mean_bps=("book_return", lambda x: 1e4*x.mean()), hold_mean_bps=("coin_return", lambda x: 1e4*x.mean()),
        book_sum=("book_return", "sum"), hold_sum=("coin_return", "sum"), min_dd=("dd", "min"), n=("dd", "size"))
    # worst book days: market context
    D["bk_day_gain"] = D["alloc"] * D["nxt"]
    pos = D[D["alloc"].abs() > 1e-6]
    out["position_gain_by_trend_agit_bps"] = pos.groupby(["trend", "agit"])["bk_day_gain"].agg(
        lambda x: 1e4*x.mean()).to_frame("bps").join(pos.groupby(["trend", "agit"]).size().to_frame("n"))
    out["position_gain_by_mkt20q"] = pos.groupby(pd.qcut(pos["mkt20"], 4))["bk_day_gain"].agg(["mean", "count"])
    return out
