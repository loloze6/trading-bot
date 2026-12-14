def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean returns over all windows, per horizon, non-overlapping
        allr = {h: [] for h in (1, 2, 3, 5)}
        frames = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float); op = b["open"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=15).std()
            rng = (hi - lo) / c
            clv = np.where(hi > lo, (c - lo) / (hi - lo), np.nan)
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "clv": clv, "wide": rng / sd20, "dmid": (2 * (c - (hi + lo) / 2) / c) / sd20,
                              "dayret": c / op - 1, "r1d_sd": r1 / sd20,
                              "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                              "fc": b["forecast"].astype(float), "year": pd.to_datetime(b["timestamp"]).dt.year})
            for h in (1, 2, 3, 5):
                fr = c.shift(-h) / c - 1
                f[f"f{h}"] = fr
                allr[h].extend(fr.iloc[::h].dropna().tolist())
            frames.append(f)
        f = pd.concat(frames)
        for h in (1, 2, 3, 5):
            f[f"x{h}"] = -(f[f"f{h}"] - np.mean(allr[h]))  # short excess
        rows.append(f)
    d = pd.concat(rows)
    fa = d[d.fa & d.dmid.notna()].copy()
    out = {}
    out["n_fa_bars"] = len(fa)
    fa["q"] = pd.qcut(fa.dmid, 5, labels=False)
    g = fa.groupby("q")
    def tstat(s):
        s = s.dropna(); return s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan
    tab = pd.DataFrame({"dmid_mean": g.dmid.mean(), "n": g.size(),
                        "x1_mean%": g.x1.mean() * 100, "x1_t": g.x1.apply(tstat),
                        "x2_mean%": fa[fa.pos % 2 == 0].groupby("q").x2.mean() * 100,
                        "x3_mean%": fa[fa.pos % 3 == 0].groupby("q").x3.mean() * 100,
                        "x5_mean%": fa[fa.pos % 5 == 0].groupby("q").x5.mean() * 100,
                        "x5_t": fa[fa.pos % 5 == 0].groupby("q").x5.apply(tstat)})
    out["short_excess by dmid quintile (FA)"] = tab
    # clv x wide 3x3
    fa["cq"] = pd.qcut(fa.clv, 3, labels=["lowC", "midC", "highC"])
    fa["wq"] = pd.qcut(fa.wide, 3, labels=["narrow", "mid", "wide"])
    out["x1 mean% clv x wide"] = fa.pivot_table(index="cq", columns="wq", values="x1", aggfunc="mean") * 100
    out["x1 n clv x wide"] = fa.pivot_table(index="cq", columns="wq", values="x1", aggfunc="count")
    out["x3 mean% clv x wide (grid3)"] = fa[fa.pos % 3 == 0].pivot_table(index="cq", columns="wq", values="x3", aggfunc="mean") * 100
    # by day return direction (up day vs down day)
    fa["updown"] = np.where(fa.dayret > 0, "up", "down")
    out["x1 by up/down day x clv"] = fa.pivot_table(index="cq", columns="updown", values="x1", aggfunc=["mean", "count"])
    # top quintile per coin and year
    top = fa[fa.q >= 3]
    out["top2q x1 by coin"] = top.groupby("coin").x1.agg(["mean", "count", tstat])
    out["top2q x1 by year"] = top.groupby("year").x1.agg(["mean", "count", tstat])
    # correlation dmid vs x1 in FA, and in other regimes
    def sp(s):
        s = s.dropna(subset=["dmid", "x1"]); return stats.spearmanr(s.dmid, s.x1)[0] if len(s) > 10 else np.nan
    d["reg"] = d.groupby(level=0).ngroup() * 0
    rk = []
    for (t, a), s in d[d.dmid.notna()].groupby([pd.Series(d.index, index=d.index).map(lambda x: 0), ]) if False else []:
        pass
    reg = d.copy(); reg["rg"] = "other"
    out["spearman dmid~x1 FA"] = sp(fa)
    out["spearman dmid~x1 all bars"] = sp(d)
    # 1-day momentum within FA: big up day (r1d_sd) quintiles
    fa["mq"] = pd.qcut(fa.r1d_sd, 5, labels=False)
    out["x1,x3 by day-return/sd quintile (FA)"] = pd.DataFrame({"r1d_sd": fa.groupby("mq").r1d_sd.mean(),
        "x1%": fa.groupby("mq").x1.mean() * 100, "x1_t": fa.groupby("mq").x1.apply(tstat),
        "x3%": fa[fa.pos % 3 == 0].groupby("mq").x3.mean() * 100, "x5%": fa[fa.pos % 5 == 0].groupby("mq").x5.mean() * 100})
    return out
