def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [3, 6, 12, 18, 30]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            hi = b["high"]
            prevmax = hi.shift(1).rolling(6, min_periods=6).max()
            brk = (b["close"] > prevmax).values
            vol = b["volume"]
            vr = np.log(vol / vol.shift(1).rolling(30, min_periods=30).mean())
            dist = (b["close"] / prevmax - 1).values
            n = len(b)
            for h in H:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
            for i in range(n):
                if not brk[i] or not np.isfinite(vr.iloc[i]):
                    continue
                r = {"coin": coin, "w": w, "pos": i, "vr": vr.iloc[i], "dist": dist[i],
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                     "fc": b["forecast"].iloc[i]}
                for h in H:
                    r[f"r{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(r)
        drift[coin] = {h: np.mean(allr[h]) for h in H}
    df = pd.DataFrame(rows)
    out = {}
    res = []
    for h in H:
        d = df[df["pos"] % h == 0].dropna(subset=[f"r{h}"]).copy()
        d["ex"] = d[f"r{h}"] - d["coin"].map(lambda x: drift[x][h])
        d["q"] = pd.qcut(d["vr"], 5, labels=False)
        g = d.groupby("q")["ex"].agg(["mean", "count"])
        tot = d.groupby("q")[f"r{h}"].mean()
        for q in g.index:
            res.append({"h": h, "quint": q, "ex_mean%": g.loc[q, "mean"] * 100,
                        "tot_mean%": tot.loc[q] * 100, "n": g.loc[q, "count"],
                        "t": d[d.q == q]["ex"].mean() / d[d.q == q]["ex"].std() * np.sqrt(g.loc[q, "count"])})
    out["by_volume_quintile_horizon"] = pd.DataFrame(res)
    # heavy-only, by trend/agitation, h=12
    for h in [3, 12]:
        d = df[df["pos"] % h == 0].dropna(subset=[f"r{h}"]).copy()
        d["ex"] = d[f"r{h}"] - d["coin"].map(lambda x: drift[x][h])
        d["heavy"] = np.where(d["vr"] > 0.5, "heavy", np.where(d["vr"] < -0.3, "light", "mid"))
        out[f"h{h}_trend_x_vol"] = d.groupby(["trend", "heavy"])["ex"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
        out[f"h{h}_agit_x_vol"] = d.groupby(["agit", "heavy"])["ex"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
        d["dq"] = pd.qcut(d["dist"], 3, labels=False)
        out[f"h{h}_dist_x_vol"] = d.groupby(["dq", "heavy"])["ex"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100)
    # book: side contribution and drawdown
    side = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            a = b["postRebalance_current_allocation"].values[:-1]
            r = b["close"].pct_change().shift(-1).values[:-1]
            side.append(pd.DataFrame({"a": a, "g": a * r, "trend": b["regime_trend"].values[:-1]}))
    s = pd.concat(side)
    s["side"] = np.sign(s["a"])
    out["book_gain_by_side_trend_bps_sum"] = s.groupby(["side", "trend"])["g"].agg(["sum", "count", "mean"])
    # daily book
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(w=w, coin=coin))
    D = pd.concat(dd)
    D["yr"] = pd.to_datetime(D["day"]).dt.year
    out["book_vs_hold_by_year_daily_bps"] = D.groupby("yr")[["book_return", "coin_return"]].mean() * 1e4
    return out
