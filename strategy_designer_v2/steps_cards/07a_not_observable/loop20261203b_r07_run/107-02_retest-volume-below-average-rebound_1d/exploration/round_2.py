def explore(data):
    import numpy as np, pandas as pd
    out_rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            vol = b["volume"]
            vmean20 = vol.shift(1).rolling(20, min_periods=20).mean()
            vratio = vol / vmean20
            low30 = b["low"].shift(1).rolling(30, min_periods=30).min()
            lows = b["low"].values
            idx = np.full(n, -1)
            for t in range(30, n):
                idx[t] = t - 30 + int(np.argmin(lows[t-30:t]))
            lowvr = pd.Series([vratio.iloc[i] if i >= 0 else np.nan for i in idx])
            heavy = lowvr >= 1.5
            near_close = ((b["close"] / low30 - 1) * 100).between(-2, 2)
            # some intraday price in the band: the day's range touches [0.98, 1.02] x low30
            touch = (b["low"] <= low30 * 1.02) & (b["high"] >= low30 * 0.98)
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            chop = b["regime_trend"] == "choppy"
            # 5-day grid cells
            cell = np.arange(n) // 5
            def cells(mask):
                return int(pd.Series(cell[mask.fillna(False).values]).nunique())
            out_rows.append(dict(coin=coin, window=w,
                                 cells=int(n // 5),
                                 reg_cells=cells(reg),
                                 heavy_low_cells=cells(heavy),
                                 heavy_low_reg_cells=cells(heavy & reg),
                                 close_sit_cells=cells(near_close & heavy),
                                 touch_sit_cells=cells(touch & heavy),
                                 close_sit_reg_cells=cells(near_close & heavy & reg),
                                 touch_sit_reg_cells=cells(touch & heavy & reg),
                                 touch_sit_chop_cells=cells(touch & heavy & chop)))
    df = pd.DataFrame(out_rows)
    by_coin = df.drop(columns="window").groupby("coin").sum()
    tot = df.drop(columns=["coin", "window"]).sum()
    rates = pd.Series({
        "share of cells in regime": tot["reg_cells"] / tot["cells"],
        "share of cells with heavy prior low": tot["heavy_low_cells"] / tot["cells"],
        "close-situation cells per cell": tot["close_sit_cells"] / tot["cells"],
        "touch-situation cells per cell": tot["touch_sit_cells"] / tot["cells"],
        "touch / close multiplier": tot["touch_sit_cells"] / max(tot["close_sit_cells"], 1),
        "close-sit cells per regime cell": tot["close_sit_reg_cells"] / max(tot["reg_cells"], 1),
        "touch-sit cells per regime cell": tot["touch_sit_reg_cells"] / max(tot["reg_cells"], 1),
    })
    return {"by_coin": by_coin, "totals": tot, "rates": rates}
