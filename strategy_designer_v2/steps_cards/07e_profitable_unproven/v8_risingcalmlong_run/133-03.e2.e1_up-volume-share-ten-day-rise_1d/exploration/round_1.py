def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    # coin mean daily return over all windows
    rows = []
    for c, ws in bars.items():
        allr = []
        for w, b in ws.items():
            r = b["close"].pct_change().dropna()
            allr.append(r)
        mu = pd.concat(allr).mean()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            vol = b["volume"].values
            up = np.r_[False, cl[1:] > cl[:-1]]
            d = pd.DataFrame({"coin": c, "win": w, "i": np.arange(len(b)),
                              "year": pd.to_datetime(b["timestamp"]).dt.year.values,
                              "pos": b["postRebalance_current_allocation"].values,
                              "fc": b["forecast"].values,
                              "rc": ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values})
            s = pd.Series(cl)
            d["r1"] = s.shift(-1) / s - 1
            for h in [3, 5, 10, 20]:
                d[f"f{h}"] = s.shift(-h) / s - 1
            for p in [5, 10, 20]:
                uv = pd.Series(vol * up).rolling(p).sum(); tv = pd.Series(vol).rolling(p).sum()
                d[f"uvs{p}"] = (uv / tv).values
                d[f"past{p}"] = (s / s.shift(p) - 1).values
            d["mu"] = mu
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.rc & D.r1.notna()].copy()
    R["gain"] = R.pos * R.r1
    R["mkt"] = R.pos * R.mu
    R["timing"] = R.gain - R.mkt
    out["regime coin-days, mean pos, gain sum, mkt part sum, timing sum"] = pd.Series({
        "n": len(R), "mean_pos": R.pos.mean(), "share_in_pos": (R.pos.abs() > 1e-9).mean(),
        "gain_sum": R.gain.sum(), "mkt_sum": R.mkt.sum(), "timing_sum": R.timing.sum(),
        "t_gain": R.gain.mean() / R.gain.std() * np.sqrt(len(R)),
        "t_timing": R.timing.mean() / R.timing.std() * np.sqrt(len(R))})
    g = R.groupby("coin").agg(n=("gain", "size"), pos=("pos", "mean"), gain=("gain", "sum"),
                              mkt=("mkt", "sum"), timing=("timing", "sum"), coin_r=("r1", "mean"))
    out["by coin"] = g
    out["by window"] = R.groupby("win").agg(n=("gain", "size"), gain=("gain", "sum"), mkt=("mkt", "sum"), timing=("timing", "sum"))
    out["by year"] = R.groupby("year").agg(n=("gain", "size"), gain=("gain", "sum"), timing=("timing", "sum"), coin_r=("r1", "mean"))
    gs = R.gain.sort_values(ascending=False)
    out["top10 / top30 coin-days share of gain"] = pd.Series({"top10": gs.head(10).sum() / R.gain.sum(), "top30": gs.head(30).sum() / R.gain.sum()})
    # in-position vs flat in regime: next-day coin return
    R["inpos"] = R.pos > 1e-9
    out["regime days: next-day coin return in pos vs flat"] = R.groupby("inpos").r1.agg(["size", "mean"])
    # non-overlapping grids for horizons, rising calm
    res = []
    for h in [3, 5, 10, 20]:
        G = D[(D.i % h == 0) & D.rc & D[f"f{h}"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G.mu * h
        for var in ["fc", "uvs5", "uvs10", "uvs20", "past10", "past20"]:
            x = G[[var, "ex"]].dropna()
            if len(x) > 10:
                sl = stats.linregress(x[var], x["ex"])
                res.append({"h": h, "var": var, "n": len(x), "corr": sl.rvalue, "t": sl.slope / sl.stderr})
        # quintiles of uvs10
        G2 = G.dropna(subset=["uvs10"])
        if h == 10:
            G2["q"] = pd.qcut(G2.uvs10, 4, labels=False)
            out["h10 grid: excess by uvs10 quartile"] = G2.groupby("q").ex.agg(["size", "mean"])
            G2["fq"] = pd.cut(G2.fc, [-1, 0.001, 5, 10, 21])
            out["h10 grid: excess by forecast bucket"] = G2.groupby("fq").ex.agg(["size", "mean"])
            # partial: uvs10 controlling for past10
            x = G2[["uvs10", "past10", "ex"]].dropna()
            X = np.c_[np.ones(len(x)), x.uvs10, x.past10]
            b, *_ = np.linalg.lstsq(X, x.ex, rcond=None)
            e = x.ex - X @ b
            cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(x) - 3)
            out["h10 multivar t (uvs10, past10)"] = pd.Series({"t_uvs": b[1] / np.sqrt(cov[1, 1]), "t_past": b[2] / np.sqrt(cov[2, 2]), "n": len(x)})
    out["grid regressions in rising calm"] = pd.DataFrame(res)
    return out
