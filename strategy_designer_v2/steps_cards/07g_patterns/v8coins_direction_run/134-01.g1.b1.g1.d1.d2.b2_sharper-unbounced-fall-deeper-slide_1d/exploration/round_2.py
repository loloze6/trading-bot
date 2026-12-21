def explore(data):
    import numpy as np, pandas as pd
    H = 20
    rows = []
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                rets.append(c[i + H] / c[i] - 1)
        drift = np.mean(rets); usual = np.std(rets, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change(); vol = r.rolling(20).std()
            n = len(b)
            for t in range(23, n - H):
                v2 = vol.iloc[t - 2]
                if not np.isfinite(v2) or v2 <= 0:
                    continue
                fwd = c.iloc[t + H] / c.iloc[t] - 1
                ts = pd.Timestamp(b["timestamp"].iloc[t])
                rows.append(dict(coin=coin, win=w, t=t, cell=t // H, day=str(ts)[:10], year=ts.year,
                                 z2=r.iloc[t - 2] / v2, z0=r.iloc[t] / vol.iloc[t],
                                 r3=(c.iloc[t] / c.iloc[t - 3] - 1) / v2,
                                 minz5=(r.iloc[t - 4:t + 1] / vol.iloc[t - 4:t + 1]).min(),
                                 fwd=fwd, unus=fwd - drift, usual=usual,
                                 trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t]))
    df = pd.DataFrame(rows)

    def slope(sub, x):
        sub = sub.dropna(subset=[x, "unus"])
        y = -sub["unus"].values; X = sub[x].values
        if len(sub) < 10: return pd.Series(dict(n=len(sub)))
        Xc = X - X.mean(); b = (Xc * (y - y.mean())).sum() / (Xc ** 2).sum()
        e = y - y.mean() - b * Xc
        s = pd.Series(Xc * e).groupby(sub["day"].values).sum()
        se = np.sqrt((s ** 2).sum()) / (Xc ** 2).sum()
        return pd.Series(dict(n=len(sub), days=sub["day"].nunique(), slope=b, t=b / se))

    out = {}
    # one case per coin-window-cell: first bar of cell (grid), unconditional
    grid = df[df["t"] % H == 0]
    sl = {}
    for x in ["z2", "z0", "r3", "minz5"]:
        for ag in ["calm", "agitated"]:
            sl[(x, ag)] = slope(grid[grid["agit"] == ag], x)
    out["grid_slope_shortUnus_on_x_(neg slope=lower x->more short gain)"] = pd.DataFrame(sl).T.round(4)

    # min z over last 5 days, calm: grade buckets on the grid, short-signed unusual; difference vs rest
    gc = grid[grid["agit"] == "calm"].copy()
    gc["b"] = pd.cut(gc["minz5"], [-99, -3, -2, -1.5, -1, 99])
    out["calm_grid_by_minz5"] = gc.groupby("b").apply(lambda s: pd.Series(dict(
        n=len(s), short_unus=-s["unus"].mean(), short_tot=-s["fwd"].mean()))).round(4)
    ga = grid[grid["agit"] == "agitated"].copy()
    ga["b"] = pd.cut(ga["minz5"], [-99, -3, -2, -1.5, -1, 99])
    out["agit_grid_by_minz5"] = ga.groupby("b").apply(lambda s: pd.Series(dict(
        n=len(s), short_unus=-s["unus"].mean()))).round(4)

    # calm, sharp fall in last 5 days (event, first per cell), by trend, window, year
    ev = df[(df["agit"] == "calm") & (df["minz5"] <= -2)].sort_values("t").groupby(["coin", "win", "cell"]).head(1)
    rest = df[(df["agit"] == "calm") & (df["minz5"] > -1)].sort_values("t").groupby(["coin", "win", "cell"]).head(1)
    from scipy import stats
    out["calm_event_vs_quiet_welch"] = pd.Series(dict(n_ev=len(ev), n_rest=len(rest),
        ev_short=-ev["unus"].mean(), rest_short=-rest["unus"].mean(),
        welch_t=stats.ttest_ind(-ev["unus"], -rest["unus"], equal_var=False).statistic)).round(4)
    out["calm_event_by_trend"] = ev.groupby("trend").apply(lambda s: pd.Series(dict(n=len(s), short_unus=-s["unus"].mean(), pos_share=(s["unus"] < 0).mean()))).round(4)
    out["calm_event_by_year"] = ev.groupby("year").apply(lambda s: pd.Series(dict(n=len(s), short_unus=-s["unus"].mean()))).round(4)
    out["calm_event_by_coin"] = ev.groupby("coin").apply(lambda s: pd.Series(dict(n=len(s), short_unus=-s["unus"].mean()))).round(4)
    out["calm_event_slope_minz5"] = slope(ev, "minz5").round(4)
    return out
