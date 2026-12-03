def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [10, 15, 20]
    P = [5, 10, 20]
    means = {}
    for c, ws in bars.items():
        for h in H:
            r = []
            for w, b in ws.items():
                cl = b["close"].values
                for i in range(0, len(cl) - h, h):
                    r.append(cl[i + h] / cl[i] - 1)
            means[(c, h)] = np.mean(r) if r else np.nan
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = pd.Series(b["close"].values)
            rng = (b["high"] - b["low"]).rolling(20).mean()
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            ra = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            drops = {p: ((cl.rolling(p).max() - cl) / rng).values for p in P}
            for h in H:
                for i in range(0, len(cl) - h, h):
                    if not ra[i]:
                        continue
                    ex = cl[i + h] / cl[i] - 1 - means[(c, h)]
                    d = dict(coin=c, win=w, year=yr[i], h=h, ex=ex)
                    for p in P:
                        d[f"d{p}"] = drops[p][i]
                    rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    res = []
    for h in H:
        for p in P:
            g = df[(df.h == h)].dropna(subset=[f"d{p}", "ex"])
            r = stats.linregress(g[f"d{p}"], g["ex"])
            gp = g[g[f"d{p}"] > 0]
            rp = stats.linregress(gp[f"d{p}"], gp["ex"]) if len(gp) > 8 else None
            rho = stats.spearmanr(g[f"d{p}"], g["ex"])[0]
            top = g[g[f"d{p}"] >= g[f"d{p}"].quantile(2 / 3)]["ex"]
            res.append(dict(h=h, peak=p, n=len(g), t_all=r.slope / r.stderr, rho=rho,
                            n_pos=len(gp), t_pos=(rp.slope / rp.stderr) if rp else np.nan,
                            top3_mean=top.mean(), top3_t=top.mean() / top.std() * np.sqrt(len(top)),
                            zero_mean=g[g[f"d{p}"] <= 0]["ex"].mean(), n_zero=(g[f"d{p}"] <= 0).sum()))
    out["grid"] = pd.DataFrame(res)
    g = df[df.h == 15].dropna(subset=["d5"])
    def reg(x):
        if len(x) < 6:
            return pd.Series(dict(n=len(x), t=np.nan, mean_ex=x.ex.mean()))
        r = stats.linregress(x.d5, x.ex)
        return pd.Series(dict(n=len(x), t=r.slope / r.stderr, mean_ex=x.ex.mean()))
    out["h15_d5_by_coin"] = g.groupby("coin").apply(reg)
    out["h15_d5_by_year"] = g.groupby("year").apply(reg)
    g2 = df[df.h == 10].dropna(subset=["d5"]).copy()
    g2["bin"] = pd.cut(g2.d5, [-0.01, 0, 0.5, 1, 2, 99])
    out["h10_d5_bins"] = g2.groupby("bin")["ex"].agg(["count", "mean", "median"])
    return out
