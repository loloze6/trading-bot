def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd
            fall = z.shift(2)
            slide = (c / c.shift(2) - 1) / sd.shift(2)
            n = len(b)
            for h in (5, 10, 20):
                fwd = c.shift(-h) / c - 1
                grid = np.arange(n) % h == 0
                df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(n), "h": h, "fall": fall, "slide": slide,
                                   "fwd": fwd, "grid": grid, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                                   "year": pd.to_datetime(b["timestamp"]).dt.year})
                rows.append(df)
    d = pd.concat(rows)
    d = d[d.fwd.notna() & d.fall.notna()]
    # drift per coin per h over grid
    g = d[d.grid]
    drift = g.groupby(["coin", "h"]).fwd.mean().rename("drift")
    d = d.join(drift, on=["coin", "h"])
    d["ex"] = d.fwd - d.drift
    # event classification on all bars, then take first event per grid cell
    d["cell"] = d.pos // d.h
    d["sharp"] = d.fall <= -2
    d["failed"] = d.slide <= 0
    d["cls"] = np.where(d.sharp & d.failed, "sharp_failed", np.where(d.sharp & ~d.failed, "sharp_rebound",
                np.where(~d.sharp & (d.slide <= -1), "slide_nosharp", "other")))
    d["reg"] = d.trend.astype(str) + " " + d.agit.astype(str)
    ev = d[d.cls != "other"].sort_values("pos").groupby(["coin", "w", "h", "cell", "cls"]).first().reset_index()
    def summ(x):
        t = stats.ttest_1samp(x.ex, 0).statistic if len(x) > 2 else np.nan
        return pd.Series({"n": len(x), "mean_ex": x.ex.mean(), "t": t, "mean_raw": x.fwd.mean()})
    out = {}
    out["by_cls_h_falling_calm"] = ev[ev.reg == "falling calm"].groupby(["h", "cls"]).apply(summ)
    out["by_cls_reg_h20"] = ev[ev.h == 20].groupby(["reg", "cls"]).apply(summ)
    out["by_cls_reg_h10"] = ev[ev.h == 10].groupby(["reg", "cls"]).apply(summ)
    fc = ev[(ev.reg == "falling calm") & (ev.cls == "sharp_failed")].copy()
    fc["fallq"] = fc.groupby("h").fall.transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=["sharpest", "mid", "mild"]))
    fc["slideq"] = fc.groupby("h").slide.transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=["deepest", "mid", "shallow"]))
    out["fc_sharp_failed_by_fall_tercile"] = fc.groupby(["h", "fallq"]).apply(summ)
    out["fc_sharp_failed_by_slide_tercile"] = fc.groupby(["h", "slideq"]).apply(summ)
    out["fc_sharp_failed_corr"] = fc.groupby("h").apply(lambda x: pd.Series({
        "corr_slide_ex": stats.spearmanr(x.slide, x.ex).correlation, "corr_fall_ex": stats.spearmanr(x.fall, x.ex).correlation, "n": len(x)}))
    out["fc_sharp_failed_by_coin_h20"] = fc[fc.h == 20].groupby("coin").apply(summ)
    out["fc_sharp_failed_by_year_h20"] = fc[fc.h == 20].groupby("year").apply(summ)
    return out
