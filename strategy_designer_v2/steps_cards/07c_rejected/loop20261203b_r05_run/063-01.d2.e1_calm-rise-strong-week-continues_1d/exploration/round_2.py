import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in [5, 10]:
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(allr), np.std(allr, ddof=1))
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            s30 = r1.rolling(30).std()
            sc5 = (c / c.shift(5) - 1) / (s30 * np.sqrt(5))
            sc1 = r1 / s30
            reg = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            for h in [5, 10]:
                for off in range(h):
                    idx = np.arange(off, len(c) - h, h)
                    for i in idx:
                        if not reg.iloc[i] or np.isnan(sc5.iloc[i]):
                            continue
                        fr = c.iloc[i + h] / c.iloc[i] - 1
                        m, s = drift[(coin, h)]
                        rows.append(dict(coin=coin, w=w, h=h, off=off, sc5=sc5.iloc[i], sc1=sc1.iloc[i],
                                         ex=fr - m, z=(fr - m) / s, tot=fr,
                                         year=day.iloc[i].year, day=day.iloc[i]))
    d = pd.DataFrame(rows)
    out = {}

    def tday(g):
        s = g.groupby("day")["ex"].sum()
        n = len(g)
        if len(s) < 3:
            return np.nan
        return g["ex"].mean() / (s.std(ddof=1) * np.sqrt(len(s)) / n)

    # long side only, grid offset 0, graded: sc5>0 split in terciles, with/without XRP
    res = []
    for h in [5, 10]:
        for lab, g in [("all", d[(d.h == h) & (d.off == 0)]),
                       ("noXRP", d[(d.h == h) & (d.off == 0) & (d.coin != "XRPUSD")])]:
            p = g[g.sc5 > 0].copy()
            p["q"] = pd.qcut(p["sc5"], 3, labels=False)
            for q, gg in p.groupby("q"):
                res.append(dict(h=h, set=lab, q=q, n=len(gg), sc5=gg.sc5.mean(), ex=gg.ex.mean(),
                                tot=gg.tot.mean(), z=gg.z.mean(), t=tday(gg)))
            res.append(dict(h=h, set=lab, q="up_all", n=len(p), sc5=p.sc5.mean(), ex=p.ex.mean(),
                            tot=p.tot.mean(), z=p.z.mean(), t=tday(p)))
            res.append(dict(h=h, set=lab, q="rho", n=len(p), sc5=np.nan,
                            ex=stats.spearmanr(p.sc5, p.ex)[0], tot=np.nan, z=np.nan, t=np.nan))
            res.append(dict(h=h, set=lab, q="wtd_sc5xz", n=len(p), sc5=np.nan,
                            ex=(p.sc5 * p.z).mean(), tot=np.nan, z=np.nan,
                            t=(p.sc5 * p.z).mean() / ((p.sc5 * p.z).std(ddof=1) / np.sqrt(len(p)))))
    out["long_side_terciles_off0"] = pd.DataFrame(res)

    # robustness across grid offsets: top quintile of sc5 (cut on all cases of h) vs rest
    res = []
    for h in [5, 10]:
        g = d[d.h == h]
        cut = g.sc5.quantile(0.8)
        for off, gg in g.groupby("off"):
            top = gg[gg.sc5 >= cut]
            pos = gg[gg.sc5 > 0]
            res.append(dict(h=h, off=off, n_top=len(top), ex_top=top.ex.mean(),
                            ex_rest=gg[gg.sc5 < cut].ex.mean(),
                            rho_up=stats.spearmanr(pos.sc5, pos.ex)[0] if len(pos) > 5 else np.nan))
    out["offsets"] = pd.DataFrame(res)

    # top quintile all offsets pooled: by coin, by window, by year (h=5)
    g = d[d.h == 5]
    cut = g.sc5.quantile(0.8)
    top = g[g.sc5 >= cut]
    out["top_by_coin_h5"] = top.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"), z=("z", "mean"))
    out["top_by_window_h5"] = top.groupby("w").agg(n=("ex", "size"), ex=("ex", "mean"), z=("z", "mean"))
    out["top_by_year_h5"] = top.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"), z=("z", "mean"))
    out["top_vs_rest_h5_cut"] = float(cut)
    return out
