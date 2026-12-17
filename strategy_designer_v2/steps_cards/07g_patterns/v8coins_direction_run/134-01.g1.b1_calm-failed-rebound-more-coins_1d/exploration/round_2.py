def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    frames = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd
            f = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "r1": r, "z": z, "zlag2": z.shift(2), "zlag1": z.shift(1),
                "rec2": (c / c.shift(2) - 1) / sd,
                "fwd": c.shift(-H) / c - 1, "next1": r.shift(-1),
                "trend": b["regime_trend"].values, "ag": b["regime_agitation"].values,
                "alloc": b["postRebalance_current_allocation"].astype(float).values})
            frames.append(f)
    d = pd.concat(frames, ignore_index=True)
    d["cell"] = d.pos // H
    d["wd"] = d.ts.dt.weekday
    d["year"] = d.ts.dt.year
    d["date"] = d.ts.dt.normalize()
    grid = d[d.pos % H == 0].dropna(subset=["fwd"])
    drift = grid.groupby("coin")["fwd"].mean()
    usual = grid.groupby("coin")["fwd"].std()
    d["ex"] = d.fwd - d.coin.map(drift)
    out = {}

    def daytd(sub, col):
        s = sub.dropna(subset=[col]).groupby("date")[col].mean()
        return len(s), s.mean(), s.mean() / (s.std() / np.sqrt(len(s)))

    # Saturday effect: day-aggregated, by year, by regime, by window
    sat = d[d.wd == 5]
    other = d[d.wd != 5]
    rows = []
    for y, g in d.groupby("year"):
        n, m, t = daytd(g[g.wd == 5], "r1")
        n2, m2, t2 = daytd(g[g.wd != 5], "r1")
        rows.append(dict(year=y, sat_days=n, sat_mean=m, sat_t=t, other_mean=m2))
    out["saturday_by_year"] = pd.DataFrame(rows).set_index("year").round(4)
    rows = []
    for (tr, ag), g in d.groupby(["trend", "ag"]):
        n, m, t = daytd(g[g.wd == 5], "r1")
        n2, m2, t2 = daytd(g[g.wd != 5], "r1")
        rows.append(dict(trend=tr, ag=ag, sat_days=n, sat_mean=m, sat_t=t, other_mean=m2, other_t=t2))
    out["saturday_by_regime"] = pd.DataFrame(rows).set_index(["trend", "ag"]).round(4)
    n, m, t = daytd(sat, "r1")
    n2, m2, t2 = daytd(other, "r1")
    out["saturday_day_aggregated"] = pd.DataFrame({"days": [n, n2], "mean": [m, m2], "t": [t, t2]}, index=["sat", "other"]).round(5)
    # Saturday graded by Friday's move? next1 after Friday z bins
    fri = d[d.wd == 4].copy()
    fri["zbin"] = pd.cut(fri.z, [-99, -1, 0, 1, 99])
    g = fri.dropna(subset=["next1"]).groupby("zbin")["next1"]
    out["sat_return_by_friday_z"] = pd.DataFrame({"n": g.size(), "mean": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(5)

    # calm sharp fall: graded? regression of ex on rec2, grid-once cases
    ev = d[(d.ag == "calm") & (d.zlag2 <= -2)].dropna(subset=["ex", "rec2"]).sort_values("pos").groupby(["coin", "w", "cell"]).head(1)
    sl = stats.linregress(ev.rec2, ev.ex)
    out["calm_sharpfall_slope_ex_on_rec2"] = pd.DataFrame({"n": [len(ev)], "slope": [sl.slope], "t": [sl.slope / sl.stderr], "mean_ex": [ev.ex.mean()]}).round(4)
    ev2 = ev.copy()
    ev2["grp"] = np.where(ev2.rec2 < 1, "rec<1", "rec>=1")
    rows = []
    for k, g in ev2.groupby("grp"):
        s = g.groupby("date")["ex"].sum()
        rows.append(dict(grp=k, n=len(g), days=len(s), mean_ex=g.ex.mean(), t_day=s.mean() / (s.std() / np.sqrt(len(s)))))
    out["calm_sharpfall_rec_split_dayt"] = pd.DataFrame(rows).set_index("grp").round(4)
    # by window half (early w1-9 vs late w10-18) for rec<1
    ev2["half"] = np.where(ev2.w.str[1:].astype(int) <= 9, "w1-9", "w10-18")
    g = ev2.groupby(["grp", "half"])["ex"]
    out["calm_sharpfall_by_half"] = pd.DataFrame({"n": g.size(), "mean": g.mean()}).round(4)
    # depth of fall graded: calm, rec<1, by zlag2
    sub = ev2[ev2.grp == "rec<1"]
    sl2 = stats.linregress(sub.zlag2, sub.ex)
    out["calm_failed_slope_on_falldepth"] = pd.DataFrame({"n": [len(sub)], "slope": [sl2.slope], "t": [sl2.slope / sl2.stderr]}).round(4)

    # book: daily return around largest gains/losses
    days = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            x = dd.copy(); x["coin"] = coin; x["w"] = w; days.append(x)
    D = pd.concat(days, ignore_index=True)
    bk = D.groupby("day")["book_return"].mean().dropna()
    out["book_daily_summary"] = pd.DataFrame({"n": [len(bk)], "mean": [bk.mean()], "sd": [bk.std()],
                                             "top5_share_of_sum": [bk.nlargest(5).sum() / bk.sum() if bk.sum() != 0 else np.nan],
                                             "bottom5_sum": [bk.nsmallest(5).sum()]}).round(5)
    return out
