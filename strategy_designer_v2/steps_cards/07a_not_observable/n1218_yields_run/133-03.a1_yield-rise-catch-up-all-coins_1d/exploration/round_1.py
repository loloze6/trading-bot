def explore(data):
    import pandas as pd, numpy as np
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.copy()
            ts = pd.to_datetime(b["timestamp"])
            y = b["us_2y_yield"].astype(float)
            yc = y - y.shift(20)
            ret = b["close"] / b["close"].shift(20) - 1
            sit = (yc >= 0.46) & (ret >= 0)
            ysit = yc >= 0.46
            fneg = b["forecast"] < 0
            n = len(b)
            grid = np.arange(0, n - 20, 20)
            gneg = fneg.iloc[grid].sum() if len(grid) else 0
            gsit = sit.iloc[grid].sum() if len(grid) else 0
            # all 20 grid offsets: mean cases per offset
            offs = []
            for o in range(20):
                g = np.arange(o, n - 20, 20)
                offs.append(fneg.iloc[g].sum() if len(g) else 0)
            rows.append(dict(coin=coin, window=w, year=int(ts.dt.year.mode()[0]), bars=n,
                             yc_avail=int(y.notna().sum()), yield_sit=int(ysit.sum()),
                             sit=int(sit.sum()), fneg=int(fneg.sum()), grid_cells=len(grid),
                             grid_neg=int(gneg), grid_sit=int(gsit), mean_cases_any_offset=float(np.mean(offs))))
    df = pd.DataFrame(rows)
    by_year = df.groupby("year")[["bars","yc_avail","yield_sit","sit","fneg","grid_cells","grid_neg","mean_cases_any_offset"]].sum()
    by_coin = df.groupby("coin")[["bars","yield_sit","sit","fneg","grid_cells","grid_neg","mean_cases_any_offset"]].sum()
    by_win = df.groupby("window")[["bars","yield_sit","sit","fneg","grid_neg"]].sum()
    # yield 20d change distribution, one series (BTC, all windows)
    ycs = []
    for w, b in bars.get("BTCUSD", {}).items():
        y = b["us_2y_yield"].astype(float)
        ycs.append((y - y.shift(20)).dropna())
    ycs = pd.concat(ycs) if ycs else pd.Series(dtype=float)
    q = ycs.quantile([0.05,0.25,0.5,0.75,0.9,0.95,0.99]).to_frame("yc20")
    q.loc["std"] = ycs.std(); q.loc["share>=0.46"] = (ycs >= 0.46).mean()
    # outcome of situation bars (overlapping, for spread only)
    outs = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            fwd = b["close"].shift(-20) / b["close"] - 1
            m = b["forecast"] < 0
            outs.append(fwd[m].dropna())
    o = pd.concat(outs) if outs else pd.Series(dtype=float)
    spread = pd.Series({"n_bars_overlapping": len(o), "mean_fwd20": o.mean(), "std_fwd20": o.std(), "share_neg": (o<0).mean()})
    return {"by_year": by_year, "by_coin": by_coin, "by_window": by_win, "yc20_dist_BTC": q, "fwd20_on_short_bars": spread}
