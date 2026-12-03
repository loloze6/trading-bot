def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    # book on regime days
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            d = b.groupby("day").last()
            d["nxt"] = d["close"].shift(-1) / d["close"] - 1
            d["pos"] = d["postRebalance_current_allocation"]
            d["bv"] = d["postRebalance_total_value"]
            d["bret_next"] = d["total_portfolio_value"].shift(-1) / d["bv"] - 1
            d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            d["coin"] = coin; d["w"] = w
            d["year"] = d.index.year
            d["fc"] = d["forecast"]
            raw = d["close"].pct_change()
            d["z"] = raw / raw.rolling(20).std().shift(0)
            for h in [1, 2, 3, 5, 10]:
                d[f"f{h}"] = d["close"].shift(-h) / d["close"] - 1
            d["pos_in_w"] = np.arange(len(d))
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)
    # coin mean daily return over all windows
    mu = D.groupby("coin")["nxt"].mean()
    D["mu"] = D["coin"].map(mu)
    R = D[D["inreg"] & D["nxt"].notna()].copy()
    R["book"] = R["pos"] * R["nxt"]
    R["drift_part"] = R["pos"] * R["mu"]
    R["timing"] = R["book"] - R["drift_part"]
    daily = R.groupby("day")[["book", "drift_part", "timing", "nxt", "pos"]].mean()
    out["book decomposition (daily means, bps)"] = (daily[["book", "drift_part", "timing", "nxt"]].mean() * 1e4).round(2)
    out["mean position"] = round(daily["pos"].mean(), 3)
    sh = lambda x: x.mean() / x.std() * np.sqrt(365)
    out["sharpe book / hold / timing"] = f"{sh(daily['book']):.2f} / {sh(daily['nxt']):.2f} / {sh(daily['timing']):.2f}, days {len(daily)}"
    # by coin, window, year
    for key in ["coin", "w", "year"]:
        g = R.groupby(key).agg(n=("book", "size"), book_bps=("book", lambda x: x.mean() * 1e4),
                               hold_bps=("nxt", lambda x: x.mean() * 1e4), pos=("pos", "mean"),
                               timing_bps=("timing", lambda x: x.mean() * 1e4))
        out[f"by {key}"] = g.round(2)
    # position vs forecast: does position track forecast
    R["fpos"] = R["fc"] > 0
    out["book when forecast>0 vs =0"] = R.groupby("fpos").agg(n=("book", "size"), pos=("pos", "mean"),
        book_bps=("book", lambda x: x.mean() * 1e4), next_bps=("nxt", lambda x: x.mean() * 1e4)).round(2)
    # horizon x sign of day's move, on regime, non-overlapping grids per horizon
    res = []
    for h in [1, 2, 3, 5, 10]:
        drift_h = {}
        for c in D["coin"].unique():
            s = D[(D["coin"] == c) & (D["pos_in_w"] % h == 0)][f"f{h}"].dropna()
            drift_h[c] = s.mean()
        G = D[(D["pos_in_w"] % h == 0) & D["inreg"] & D[f"f{h}"].notna() & D["z"].notna()].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift_h)
        for lab, m in [("all", G.index == G.index), ("z>0", G["z"] > 0), ("z<0", G["z"] < 0),
                       ("z>1", G["z"] > 1), ("z<-1", G["z"] < -1)]:
            x = G.loc[m, "ex"]
            t = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
            res.append({"h": h, "grp": lab, "n": len(x), "ex_mean_%": x.mean() * 100, "t": t})
        sl = stats.linregress(G["z"], G["ex"])
        res.append({"h": h, "grp": "slope on z (all)", "n": len(G), "ex_mean_%": sl.slope * 100, "t": sl.slope / sl.stderr})
    out["excess by horizon in regime"] = pd.DataFrame(res).round(3)
    return out
