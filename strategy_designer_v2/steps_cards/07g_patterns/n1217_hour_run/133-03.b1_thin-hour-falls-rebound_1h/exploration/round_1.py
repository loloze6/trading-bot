def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            r4 = c / c.shift(4) - 1
            r24 = c / c.shift(24) - 1
            scale4 = r4.abs().rolling(720, min_periods=200).mean()
            scale24 = r24.abs().rolling(720, min_periods=200).mean()
            f4 = c.shift(-4) / c - 1
            f24 = c.shift(-24) / c - 1
            df = pd.DataFrame({"coin": coin, "win": w, "hour": ts.dt.hour, "wd": ts.dt.weekday,
                               "z4": r4 / scale4, "z24": r24 / scale24, "f4": f4, "f24": f24,
                               "fc": b["forecast"].astype(float),
                               "pos": b["postRebalance_current_allocation"].astype(float),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "vol": b["volume"].astype(float), "i": np.arange(len(b))})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # excess: remove coin mean over all windows
    for h in ["f4", "f24"]:
        d[h + "x"] = d[h] - d.groupby("coin")[h].transform("mean")
    out = {}
    g4 = d[(d.i % 4 == 0)].dropna(subset=["z4", "f4x"])
    g24 = d[(d.i % 24 == 0)].dropna(subset=["z24", "f24x"])
    def summ(g, col, by):
        a = g.groupby(by)[col].agg(["count", "mean", "std"])
        a["t"] = a["mean"] / (a["std"] / np.sqrt(a["count"]))
        a["mean_bps"] = a["mean"] * 1e4
        return a[["count", "mean_bps", "t"]].round(2)
    g4 = g4.copy(); g4["zb"] = pd.qcut(g4.z4, 10, labels=False)
    out["f4x by past4h z decile"] = summ(g4, "f4x", "zb")
    g24 = g24.copy(); g24["zb"] = pd.qcut(g24.z24, 10, labels=False)
    out["f24x by past24h z decile"] = summ(g24, "f24x", "zb")
    # hour of situation end for large falls / rises over 4h
    big = g4[g4.z4.abs() > 2].copy()
    big["sgn"] = np.sign(big.z4)
    big["rev"] = -big.sgn * big.f4x
    big["h6"] = big.hour // 4
    out["4h reversal of |z|>2 moves by 4h block x sign"] = summ(big, "rev", ["h6", "sgn"])
    # regime
    g24["reg"] = g24.trend.astype(str) + "_" + g24.agit.astype(str)
    g24["fall"] = (g24.zb <= 1).astype(int)
    out["f24x by regime, bottom-2-decile falls vs rest"] = summ(g24, "f24x", ["reg", "fall"])
    rise = g24[g24.zb >= 8]
    out["f24x top-2 decile rises by regime"] = summ(rise, "f24x", "reg")
    # weekday / hour unconditional on 4h grid
    out["f4x by hour block"] = summ(g4.assign(hb=g4.hour // 4), "f4x", "hb")
    out["f24x by weekday (day grid)"] = summ(g24, "f24x", "wd")
    # book daily by regime
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, win=w))
    dd = pd.concat(dd)
    out["book daily mean bps / coin bps"] = pd.Series({"book": dd.book_return.mean()*1e4, "coin": dd.coin_return.mean()*1e4, "n": dd.book_return.count()}).round(2)
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, x in wins.items():
            tr.append(x)
    tr = pd.concat(tr)
    out["trades"] = pd.Series({"n": len(tr), "mean_pl_pct": tr.profit_loss_percent.mean(), "mean_net_pct": tr.net_profit_loss_percent.mean(), "median_dur_h": tr.duration_minutes.median()/60}).round(3)
    return out
