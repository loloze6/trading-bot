def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    col = "debug_info.components.gap_closed.last_history_value"
    out = {}
    drift = {}
    sd = {}
    for coin, ws in data["bars"].items():
        allr = {h: [] for h in (5, 10, 20)}
        for w, b in ws.items():
            c = b["close"].values
            n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        drift[coin] = {h: np.mean(v) if v else np.nan for h, v in allr.items()}
        sd[coin] = {h: np.std(v, ddof=1) if len(v) > 1 else np.nan for h, v in allr.items()}
    res = {}
    for h in (5, 10, 20):
        rows = []
        for coin, ws in data["bars"].items():
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                lo = b["low"].values
                n = len(c)
                ts = pd.to_datetime(b["timestamp"])
                for i in range(0, n - h, h):
                    if b.loc[i, "regime_trend"] != "falling" or b.loc[i, "regime_agitation"] != "calm":
                        continue
                    s = b.loc[i, col] if col in b else np.nan
                    if pd.isna(s):
                        continue
                    x = c[i + h] / c[i] - 1 - drift[coin][h]
                    rows.append({"coin": coin, "win": w, "year": ts[i].year, "day": ts[i].normalize(),
                                 "share": float(s), "x": x, "raw": c[i + h] / c[i] - 1,
                                 "str": x / sd[coin][h],
                                 "near_low": 1 - float(s)})
        d = pd.DataFrame(rows)
        res[h] = d
        r = stats.linregress(d["share"], d["x"])
        d["half"] = np.where(d["share"] <= d["share"].median(), "low", "high")
        g = d.groupby("half").agg(n=("x", "count"), share=("share", "mean"), x=("x", "mean"),
                                  raw=("raw", "mean"), strength=("str", "mean"))
        # short direction t for low half, day-grouped
        lowh = d[d["half"] == "low"]
        dd = (-lowh["x"]).groupby(lowh["day"]).sum()
        g.loc["low", "t_short_daygrp"] = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) * 1.0
        hi = d[d["half"] == "high"]
        dh = (hi["x"]).groupby(hi["day"]).sum()
        g.loc["high", "t_short_daygrp"] = -dh.mean() / (dh.std(ddof=1) / np.sqrt(len(dh)))
        g["slope_all"] = r.slope
        g["slope_t"] = r.slope / r.stderr
        out[f"halves_h{h}"] = g
        def wl(gg):
            if len(gg) < 6:
                return pd.Series({"n": len(gg), "low_x": np.nan, "high_x": np.nan, "slope_t": np.nan})
            rr = stats.linregress(gg["share"], gg["x"])
            return pd.Series({"n": len(gg), "low_x": gg.loc[gg["half"] == "low", "x"].mean(),
                              "high_x": gg.loc[gg["half"] == "high", "x"].mean(),
                              "slope_t": rr.slope / rr.stderr})
        out[f"by_window_h{h}"] = d.groupby("win").apply(wl)
        out[f"by_coin_h{h}"] = d.groupby("coin").apply(wl)
    # graded: near_low regression in short direction (negated)
    d = res[10]
    r = stats.linregress(d["near_low"], -d["x"])
    out["near_low_short_h10"] = pd.Series({"slope": r.slope, "t": r.slope / r.stderr, "n": len(d)})
    d = res[20]
    r = stats.linregress(d["near_low"], -d["x"])
    out["near_low_short_h20"] = pd.Series({"slope": r.slope, "t": r.slope / r.stderr, "n": len(d)})
    return out
