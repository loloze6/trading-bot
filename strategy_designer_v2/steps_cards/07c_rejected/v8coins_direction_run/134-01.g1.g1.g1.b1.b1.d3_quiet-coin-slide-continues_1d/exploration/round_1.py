def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (5, 10, 20):
            g = []
            for w, b in wins.items():
                c = b["close"].reset_index(drop=True)
                idx = np.arange(0, len(c) - h, h)
                g += list(c.values[idx + h] / c.values[idx] - 1)
            drift[(coin, h)] = np.mean(g) if g else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z = r1 / sd
            sd5 = r1.rolling(5).std()
            n = len(c)
            for t in range(22, n):
                fz = z.iloc[t - 2]
                if not np.isfinite(fz):
                    continue
                reg = (b["regime_trend"].iloc[t], b["regime_agitation"].iloc[t])
                slide = (c.iloc[t] / c.iloc[t - 2] - 1) / sd.iloc[t - 2]
                d = dict(coin=coin, win=w, pos=t, fz=fz, slide=slide, sd20=sd.iloc[t - 2],
                         trend=reg[0], agit=reg[1], sharp=fz <= -2)
                for h in (2, 5, 10, 20):
                    if t + h < n:
                        d["f%d" % h] = c.iloc[t + h] / c.iloc[t] - 1
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}

    def summ(sub, h, label):
        sub = sub.dropna(subset=["f%d" % h]).copy()
        sub["cell"] = sub["pos"] // h
        sub = sub.sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
        ex = -(sub["f%d" % h] - sub["coin"].map(lambda k: drift.get((k, h), np.nan)))
        if len(ex) < 3:
            return dict(grp=label, h=h, n=len(ex))
        t = ex.mean() / (ex.std() / np.sqrt(len(ex)))
        return dict(grp=label, h=h, n=len(ex), short_excess=round(ex.mean(), 4), t=round(t, 2),
                    hit=round((ex > 0).mean(), 2))

    fc = df[(df.trend == "falling") & (df.agit == "calm")]
    res = []
    for h in (5, 10, 20):
        res.append(summ(fc[fc.sharp & (fc.slide < 0)], h, "fc sharp fail"))
        res.append(summ(fc[fc.sharp & (fc.slide >= 0)], h, "fc sharp rebound"))
        res.append(summ(fc[~fc.sharp & (fc.slide < -1.5)], h, "fc noSharp slide<-1.5"))
        res.append(summ(fc[~fc.sharp], h, "fc all other"))
    out["groups"] = pd.DataFrame(res)

    sf = fc[fc.sharp & (fc.slide < 0)].dropna(subset=["f10"]).copy()
    sf["cell"] = sf["pos"] // 10
    sf = sf.sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
    sf["ex"] = -(sf["f10"] - sf["coin"].map(lambda k: drift[(k, 10)]))
    sf["slide_q"] = pd.qcut(sf["slide"], 3, labels=["deep", "mid", "shallow"])
    sf["fz_q"] = pd.qcut(sf["fz"], 3, labels=["hardest", "mid", "mild"])
    sf["sd_q"] = pd.qcut(sf["sd20"], 3, labels=["quiet", "mid", "loud"])
    out["by_slide"] = sf.groupby("slide_q")["ex"].agg(["count", "mean"])
    out["by_falldepth"] = sf.groupby("fz_q")["ex"].agg(["count", "mean"])
    out["by_sd20"] = sf.groupby("sd_q")["ex"].agg(["count", "mean"])
    out["by_coin"] = sf.groupby("coin")["ex"].agg(["count", "mean"])
    out["corr_slide"] = str(stats.spearmanr(sf["slide"], sf["ex"]))
    out["corr_fz"] = str(stats.spearmanr(sf["fz"], sf["ex"]))
    out["corr_sd"] = str(stats.spearmanr(sf["sd20"], sf["ex"]))

    # other regimes, sharp fail, 10d
    res = []
    for (tr, ag), s in df[df.sharp & (df.slide < 0)].groupby(["trend", "agit"]):
        r = summ(s, 10, tr + " " + ag); res.append(r)
    out["fail_by_regime"] = pd.DataFrame(res)
    # sharp falls, any slide, 10d excess by fz terciles in falling calm
    sa = fc[fc.sharp].dropna(subset=["f10"]).copy()
    sa["cell"] = sa["pos"] // 10
    sa = sa.sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
    sa["ex"] = -(sa["f10"] - sa["coin"].map(lambda k: drift[(k, 10)]))
    sa["slide_q"] = pd.qcut(sa["slide"], 4)
    out["allsharp_by_slide"] = sa.groupby("slide_q")["ex"].agg(["count", "mean"])
    return out
