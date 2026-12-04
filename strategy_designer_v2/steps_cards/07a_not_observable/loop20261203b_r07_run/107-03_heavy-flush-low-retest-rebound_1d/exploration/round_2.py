def explore(data):
    import pandas as pd, numpy as np
    out = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            lowmin = b["low"].rolling(30).min().shift(1)
            lowvol = pd.Series(np.nan, index=b.index)
            for t in range(30, n):
                j = b["low"].iloc[t-30:t].idxmin()
                lowvol.iloc[t] = b["volume"].iloc[j]
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            dist = (b["close"] / lowmin - 1) * 100
            sit_close = dist.between(-2, 2) & (b["volume"] < lowvol)
            # intraday touch proxy: the day's range overlaps the band and close not well below
            touch = (b["low"] <= lowmin * 1.02) & (b["close"] >= lowmin * 0.98)
            valid = lowmin.notna()
            for t in range(0, n, 5):
                cell = list(range(t, min(t+5, n)))
                rc = [i for i in cell if reg.iloc[i] and valid.iloc[i]]
                out.append({"coin": coin, "window": w,
                            "regime_cell": len(rc) > 0,
                            "hit_close": any(sit_close.iloc[i] for i in rc),
                            "hit_touch": any(touch.iloc[i] for i in rc),
                            "regime_days": len(rc)})
    d = pd.DataFrame(out)
    pc = d.groupby("coin").agg(regime_cells=("regime_cell", "sum"), regime_days=("regime_days", "sum"),
                               hit_close=("hit_close", "sum"), hit_touch=("hit_touch", "sum"))
    tot = pc.sum()
    return {"per_coin": pc,
            "cells_per_close_case": float(tot["regime_cells"] / max(tot["hit_close"], 1)),
            "regime_days_per_close_case": float(tot["regime_days"] / max(tot["hit_close"], 1)),
            "touch_over_close_ratio": float(tot["hit_touch"] / max(tot["hit_close"], 1)),
            "total_coin_days": int(d["regime_days"].sum())}
