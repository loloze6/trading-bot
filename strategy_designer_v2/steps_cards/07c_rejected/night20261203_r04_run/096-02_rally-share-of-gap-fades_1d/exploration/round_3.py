def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    col = "debug_info.components.gap_closed.last_history_value"
    out = {}
    drift, sd = {}, {}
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
    summ = []
    for h in (5, 10, 20):
        rows = []
        for coin, ws in data["bars"].items():
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                lo = b["low"].values
                hi = b["high"].values
                n = len(c)
                ts = pd.to_datetime(b["timestamp"])
                for i in range(0, n - h, h):
                    if b.loc[i, "regime_trend"] != "falling" or b.loc[i, "regime_agitation"] != "calm":
                        continue
                    s = b.loc[i, col] if col in b else np.nan
                    m10 = c[i] / c[i - 10] - 1 if i >= 10 else np.nan
                    rng = (c[i] - lo[max(0, i - 9):i + 1].min()) / (hi[max(0, i - 9):i + 1].max() - lo[max(0, i - 9):i + 1].min() + 1e-12) if i >= 9 else np.nan
                    x = c[i + h] / c[i] - 1 - drift[coin][h]
                    rows.append({"coin": coin, "win": w, "day": ts[i].normalize(), "share": s,
                                 "mom10": m10, "rng10": rng, "x": x, "raw": c[i + h] / c[i] - 1,
                                 "str": x / sd[coin][h]})
        d = pd.DataFrame(rows)
        out[f"all_inregime_h{h}"] = pd.Series({"n": len(d), "x_mean": d["x"].mean(), "raw_mean": d["raw"].mean(),
                                               "share_missing": d["share"].isna().mean()})
        for v in ("share", "mom10", "rng10"):
            g = d.dropna(subset=[v, "x"])
            if len(g) < 10:
                continue
            r = stats.linregress(g[v], g["x"])
            # day-grouped t of the short-direction excess for the lower half of v
            lowh = g[g[v] <= g[v].median()]
            dd = (-lowh["x"]).groupby(lowh["day"]).sum()
            tlow = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd)))
            # windows where slope is positive (lower v -> bigger fall)
            pos = 0; tot = 0
            for w, gw in g.groupby("win"):
                if len(gw) >= 6 and gw[v].std() > 0:
                    tot += 1
                    pos += int(stats.linregress(gw[v], gw["x"]).slope > 0)
            summ.append({"h": h, "var": v, "n": len(g), "slope": r.slope, "slope_t": r.slope / r.stderr,
                         "low_half_short_x": -lowh["x"].mean(), "low_half_str": -lowh["str"].mean(),
                         "low_half_t_day": tlow, "low_half_days": len(dd),
                         "win_slope_pos": pos, "win_tot": tot})
        if h == 5:
            g = d.dropna(subset=["rng10"])
            g["q"] = pd.qcut(g["rng10"].rank(method="first"), 4, labels=False)
            out["rng10_quartiles_h5"] = g.groupby("q").agg(n=("x", "count"), rng=("rng10", "mean"),
                                                           x=("x", "mean"), raw=("raw", "mean"))
    out["graded_summary"] = pd.DataFrame(summ)
    return out
