def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    out = {}
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            allr = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    allr.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            lr = np.log(c).diff()
            p10 = c / c.shift(10) - 1
            p20 = c / c.shift(20) - 1
            sw = df.get("debug_info.components.swing_excess.last_history_value")
            ca = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            ts = pd.to_datetime(df["timestamp"])
            for h in H:
                for i in range(0, len(df) - h, h):
                    if not bool(ca.iloc[i]):
                        continue
                    f = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                     fwd=f, ex=f - drift[(coin, h)], p10=p10.iloc[i], p20=p20.iloc[i],
                                     sw=(sw.iloc[i] if sw is not None else np.nan),
                                     fc=df["forecast"].iloc[i],
                                     alloc=df["postRebalance_current_allocation"].iloc[i]))
    r = pd.DataFrame(rows)
    out["n_rows"] = len(r)
    if len(r) == 0:
        return out
    def summ(g):
        n = len(g)
        m = g["ex"].mean()
        sd = g["ex"].std(ddof=1)
        t = m / (sd / np.sqrt(n)) if n > 2 and sd > 0 else np.nan
        return pd.Series(dict(n=n, days=g["day"].nunique(), mean_fwd=g["fwd"].mean(), mean_ex=m, t_ex=t,
                              share_down=(g["fwd"] < 0).mean()))
    out["drift"] = pd.Series({f"{k[0]}_{k[1]}": v for k, v in drift.items()})
    out["by_h"] = r.groupby("h").apply(summ)
    out["by_h_fc_short_vs_flat"] = r.assign(fs=np.where(r.fc < 0, "short", "flat")).groupby(["h", "fs"]).apply(summ)
    for v in ["p10", "p20", "sw"]:
        res = []
        for h in H:
            g = r[(r.h == h)].dropna(subset=[v]).copy()
            if len(g) < 9:
                continue
            try:
                g["q"] = pd.qcut(g[v].rank(method="first"), 3, labels=["lo", "mid", "hi"])
            except Exception:
                continue
            s = g.groupby("q").apply(summ)
            s["v_mean"] = g.groupby("q")[v].mean()
            sl = stats.linregress(g[v], g["ex"])
            s["slope"] = sl.slope
            s["slope_t"] = sl.slope / sl.stderr if sl.stderr > 0 else np.nan
            s["h"] = h
            res.append(s.reset_index())
        if res:
            out["by_" + v] = pd.concat(res)
    for h in [10, 20]:
        g = r[r.h == h].dropna(subset=["p20"])
        g = g.assign(dir=np.where(g.p20 < 0, "down20", "up20"))
        out[f"by_dir_h{h}"] = g.groupby("dir").apply(summ)
    out["by_coin_h20"] = r[r.h == 20].groupby("coin").apply(summ)
    out["by_coin_h10"] = r[r.h == 10].groupby("coin").apply(summ)
    out["by_year_h10"] = r[r.h == 10].groupby("year").apply(summ)
    out["by_window_h10"] = r[r.h == 10].groupby("w").apply(summ)
    return out
