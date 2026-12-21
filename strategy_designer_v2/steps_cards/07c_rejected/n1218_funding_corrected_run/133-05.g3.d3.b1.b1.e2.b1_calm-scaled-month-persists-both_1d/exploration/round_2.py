def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            ret20 = c / c.shift(20) - 1
            sd20 = r1.rolling(20).std()
            sr = ret20 / (sd20 * np.sqrt(20))
            n = len(b)
            for h in (5, 10, 20):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n):
                    if pd.isna(fwd.iloc[i]) or pd.isna(sr.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, phase=i % h, grid0=(i % h == 0),
                                     day=b["timestamp"].iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     ag=b["regime_agitation"].iloc[i], tr=b["regime_trend"].iloc[i],
                                     sr=sr.iloc[i], fwd=fwd.iloc[i], fc=b["forecast"].iloc[i]))
    d = pd.DataFrame(rows)
    drift = d[d.grid0].groupby(["coin", "h"])["fwd"].mean().rename("drift")
    d = d.join(drift, on=["coin", "h"])
    d["ex"] = d["fwd"] - d["drift"]

    def tclust(g, col):
        n = len(g)
        if n < 3:
            return pd.Series(dict(n=n, days=g["day"].nunique(), mean=np.nan, t=np.nan))
        m = g[col].mean()
        dev = (g[col] - m).groupby(g["day"]).sum()
        D = len(dev)
        se = np.sqrt((dev**2).sum() * D / max(D - 1, 1)) / n
        return pd.Series(dict(n=n, days=D, mean=m, t=m / se if se > 0 else np.nan))

    out = {}
    calm = d[d.ag == "calm"].copy()
    calm["fall_ex"] = -calm["ex"]  # positive when the coin does worse than its drift
    down = calm[calm.sr < 0].copy()
    up = calm[calm.sr > 0].copy()
    # robustness over grid phases, h=20 and h=10, down side: mean of -ex
    res = []
    for h in (10, 20):
        for ph in range(h):
            g = down[(down.h == h) & (down.phase == ph)]
            s = tclust(g, "fall_ex"); s["h"] = h; s["phase"] = ph; res.append(s)
    r = pd.DataFrame(res)
    out["down side, -ex across grid phases: summary"] = r.groupby("h").agg(phases=("t", "size"), mean_t=("t", "mean"), min_t=("t", "min"), share_t_pos=("t", lambda x: (x > 0).mean()), mean_fall=("mean", "mean"))
    resu = []
    for h in (10, 20):
        for ph in range(h):
            g = up[(up.h == h) & (up.phase == ph)]
            s = tclust(g, "ex"); s["h"] = h; resu.append(s)
    ru = pd.DataFrame(resu)
    out["up side, ex across grid phases: summary"] = ru.groupby("h").agg(mean_t=("t", "mean"), min_t=("t", "min"), max_t=("t", "max"), mean_ex=("mean", "mean"))
    # graded on the down side, phase-0 grid
    for h in (10, 20):
        g = down[(down.h == h) & down.grid0].copy()
        g["mag"] = -g["sr"]
        g["tercile"] = pd.qcut(g["mag"], 3, labels=["small", "mid", "large"])
        out[f"down h{h} by fall size tercile"] = g.groupby("tercile").apply(lambda x: tclust(x, "fall_ex"))
        out[f"down h{h} spearman |sr| vs -ex"] = float(stats.spearmanr(g["mag"], g["fall_ex"])[0])
        # graded: mag * fall_ex
        g["gx"] = g["mag"] * g["fall_ex"]
        out[f"down h{h} graded mag x fall"] = tclust(g, "gx")
        out[f"down h{h} by trend"] = g.groupby("tr").apply(lambda x: tclust(x, "fall_ex"))
        out[f"down h{h} by year"] = g.groupby("year").apply(lambda x: tclust(x, "fall_ex"))
    g = down[(down.h == 20) & down.grid0]
    out["down h20 by coin"] = g.groupby("coin").apply(lambda x: tclust(x, "fall_ex"))
    # agitated down side for contrast
    ad = d[(d.ag == "agitated") & (d.sr < 0) & d.grid0].copy(); ad["fall_ex"] = -ad["ex"]
    out["agitated down side by h"] = ad.groupby("h").apply(lambda x: tclust(x, "fall_ex"))
    # same with raw fwd (total move, short side)
    out["calm down total fwd by h (grid0)"] = down[down.grid0].assign(neg=lambda x: -x.fwd).groupby("h").apply(lambda x: tclust(x, "neg"))
    return out
