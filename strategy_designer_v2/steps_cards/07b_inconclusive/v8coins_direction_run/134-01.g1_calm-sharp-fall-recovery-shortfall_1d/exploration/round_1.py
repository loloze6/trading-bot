def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    # coin drift per horizon (non-overlapping grid, all windows)
    H = [3, 5, 10, 20]
    drift = {}; usual = {}
    for c in bars:
        for h in H:
            rs = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs += list(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
            usual[(c, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            cl = b["close"]
            r1 = cl.pct_change()
            sd = r1.rolling(20).std()
            z1 = r1 / sd
            fall_lag2 = z1.shift(2)
            slide = (cl / cl.shift(2) - 1) / sd
            calm = b["regime_agitation"] == "calm"
            for t in range(len(b)):
                if not calm.iloc[t] or pd.isna(fall_lag2.iloc[t]) or pd.isna(slide.iloc[t]):
                    continue
                rec = {"coin": c, "win": w, "t": t, "fall": fall_lag2.iloc[t],
                       "slide": slide.iloc[t], "trend": b["regime_trend"].iloc[t],
                       "year": pd.Timestamp(b["timestamp"].iloc[t]).year,
                       "day": str(pd.Timestamp(b["timestamp"].iloc[t]).date())}
                for h in H:
                    if t + h < len(b):
                        rec[f"ex{h}"] = -(cl.iloc[t + h] / cl.iloc[t] - 1 - drift[(c, h)])
                    else:
                        rec[f"ex{h}"] = np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)

    def dedup(d, h=10):
        keep = []
        for (c, w), g in d.sort_values("t").groupby(["coin", "win"]):
            last = -10**9
            for i, r in g.iterrows():
                if r["t"] - last >= h:
                    keep.append(i); last = r["t"]
        return d.loc[keep]

    def summ(d, col="ex10"):
        d = d.dropna(subset=[col])
        if len(d) < 3:
            return pd.Series({"n": len(d), "mean": np.nan, "t_day": np.nan})
        dev = d[col] - d[col].mean()
        s = dev.groupby(d["day"]).sum()
        G = len(s)
        se = np.sqrt((s**2).sum() * G / (G - 1)) / len(d) if G > 1 else np.nan
        return pd.Series({"n": len(d), "days": G, "mean": d[col].mean(), "t_day": d[col].mean() / se,
                          "hit": (d[col] > 0).mean()})

    ev = df[df["fall"] <= -2]
    slides = dedup(ev[ev["slide"] < 0])
    rebounds = dedup(ev[ev["slide"] >= 0])
    noFall = dedup(df[(df["fall"] > -1) & (df["slide"] < -1.5)])
    out = {}
    out["groups_ex10"] = pd.DataFrame({"slide_after_fall": summ(slides), "rebound_after_fall": summ(rebounds),
                                       "slide_no_fall": summ(noFall)}).T
    out["slides_by_horizon"] = pd.DataFrame({f"h{h}": summ(slides, f"ex{h}") for h in H}).T
    out["rebounds_by_horizon"] = pd.DataFrame({f"h{h}": summ(rebounds, f"ex{h}") for h in H}).T
    allev = dedup(ev)
    allev["q"] = pd.qcut(allev["slide"], 4, labels=["deepest", "q2", "q3", "rebound_most"])
    out["all_events_by_slide_quartile"] = allev.groupby("q").apply(lambda g: summ(g))
    out["slides_by_coin"] = slides.groupby("coin").apply(lambda g: summ(g))
    out["slides_by_trend"] = slides.groupby("trend").apply(lambda g: summ(g))
    out["slides_by_year"] = slides.groupby("year").apply(lambda g: summ(g))
    allev["fq"] = pd.qcut(allev["fall"], 3, labels=["sharpest", "mid", "mildest"])
    out["events_by_fall_tercile_slides_only"] = allev[allev["slide"] < 0].groupby("fq").apply(lambda g: summ(g))
    sp = stats.spearmanr(allev.dropna(subset=["ex10"])["slide"], allev.dropna(subset=["ex10"])["ex10"])
    out["spearman_slide_vs_ex10_all_events"] = f"rho {sp[0]:.3f} p {sp[1]:.3f} n {allev['ex10'].notna().sum()}"
    return out
